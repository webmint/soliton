"""Tests for plugin/hooks/mix-layer.py and plugin/hooks/hooks.json (stdlib unittest; Python 3.9+).

The hook is started as a process, as Claude Code does: JSON on stdin, CLAUDE_PROJECT_DIR in the environment.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from tests.port_rules import MODELS, forge_file

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(REPO, "plugin")
HOOK = os.path.join(PLUGIN, "hooks", "mix-layer.py")
FORCE = "CLAUDE_CODE_SUBAGENT_MODEL_FORCE"

_spec = importlib.util.spec_from_file_location("mix_layer", HOOK)
hook = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hook)

LAYER = "# Frontend\n\nComponents live in `src/ui/`.\n"
TASK = "Add a badge.\n\nKeep it small."
BLOCK = ("## Project layer: {}\n\nThese are this project's conventions for your role. They add to your general rules; "
         "where both speak about the same thing, the project's convention holds.\n\n{}")
R1 = ("The project's layer `{}` cannot be used: {} {}. Tell the user; do not start the agent without its layer.")
R2 = ("Name one of the project's layers in the first line of the prompt, as `Layer: <name>`. The project's layers: {}.")
R2_NAMES = " Not usable because of their names: {}."
R3 = ("This project has no layer for this agent yet. Start the agent without the `Layer:` line, or ask the user to add "
      "{}/<name>.local.md first.")
R4 = ("The project's layer could not be added ({}). Tell the user; do not start the agent without its layer.")
R5 = ("The project's layer files cannot be used because of their names: {}. A layer's name has only lower-case letters, "
      "digits and hyphens, and starts with a letter or a digit. Tell the user; do not rename the files yourself.")
R6 = ("The project has layers, but none for the reviewer: {}/code-review.local.md is missing. Tell the user; do not "
      "start the reviewer without it or with another layer.")
R6_TESTS = ("The project has layers, but none for the test engineer: {}/testing.local.md is missing. Tell the user; do not "
            "start the test engineer without it or with another layer.")


def snapshot(root):
    """Every path under root with the bytes of the files that can be read."""
    found = {}
    for folder, dirs, files in os.walk(root):
        for name in dirs + files:
            path = os.path.join(folder, name)
            try:
                with open(path, "rb") as handle:
                    found[path] = handle.read()
            except OSError:
                found[path] = None
    return found


class HookCase(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = os.path.realpath(temp.name)
        self.project = os.path.join(self.root, "project")
        self.agents = os.path.join(self.project, ".claude", "soliton", "agents")
        os.makedirs(self.project)

    def layer(self, name="frontend", content=LAYER, project=None):
        folder = os.path.join(project or self.project, ".claude", "soliton", "agents")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, name + ".local.md")
        with open(path, "wb") as handle:
            handle.write(content if isinstance(content, bytes) else content.encode("utf-8"))
        return path

    def run_raw(self, raw, project_dir=None, run_in=REPO, **more):
        """stdout of the hook. Every run must end with exit 0, say nothing on stderr and write nothing."""
        env = {**{k: v for k, v in os.environ.items() if k not in ("CLAUDE_PROJECT_DIR", FORCE)}, **more}
        if project_dir:
            env["CLAUDE_PROJECT_DIR"] = project_dir
        before = snapshot(self.root)
        done = subprocess.run([sys.executable, HOOK], input=raw, capture_output=True, env=env, cwd=run_in)
        self.assertEqual((done.returncode, done.stderr), (0, b""))
        self.assertEqual(snapshot(self.root), before)
        return done.stdout

    def launch(self, prompt, project_dir=None, cwd=None, **fields):
        """The hookSpecificOutput for a launch of the engineer, or None when the hook is silent."""
        call = {"description": "A task", "subagent_type": "soliton:engineer", "prompt": prompt, **fields}
        data = {"hook_event_name": "PreToolUse", "tool_name": "Agent", "cwd": cwd or self.project, "tool_input": call}
        out = self.run_raw(json.dumps(data).encode(), None if cwd else project_dir or self.project)
        if not out:
            return None
        answer = json.loads(out)
        self.assertEqual(list(answer), ["hookSpecificOutput"])
        return answer["hookSpecificOutput"]

    def assertMixed(self, output, prompt, name="frontend", content=LAYER, agent="soliton:engineer", **fields):
        self.assertEqual(output, {
            "hookEventName": "PreToolUse",
            "permissionDecision": "allow",
            "permissionDecisionReason": "The plugin starts its own agent with the project's layer.",
            "updatedInput": {"description": "A task", "subagent_type": agent,
                             "prompt": prompt + "\n\n" + BLOCK.format(name, content), **fields},
        })

    def assertRefused(self, output, reason):
        self.assertEqual(output, {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                  "permissionDecisionReason": reason})


class CasesTest(HookCase):
    """The cases of the hook, in their order."""

    def test_01_unreadable_input_is_silent(self):
        self.layer()
        for raw in (b"", b"not json", b"\xff\xfe\xfa", b"[]", b"null", b"{}", b'{"tool_input": null}',
                    b'{"tool_input": ["soliton:engineer"]}'):
            with self.subTest(raw=raw):
                self.assertEqual(self.run_raw(raw, self.project), b"")

    def test_02_another_agent_is_silent(self):
        self.layer()
        for agent in ("general-purpose", "engineer", "soliton:engineer-2", "other:engineer", "code-reviewer", None,
                      ["soliton:engineer"]):
            with self.subTest(agent=agent):
                self.assertIsNone(self.launch("Layer: frontend\n" + TASK, subagent_type=agent))

    def test_03_a_project_without_soliton_is_silent(self):
        os.makedirs(os.path.join(self.project, ".claude", "agents"))
        self.assertIsNone(self.launch(TASK))
        self.assertIsNone(self.launch("Layer: frontend\n" + TASK))

    def test_04_a_prompt_that_is_no_text_is_silent(self):
        self.layer()
        for prompt in (None, 7, ["Layer: frontend"]):
            with self.subTest(prompt=prompt):
                self.assertIsNone(self.launch(prompt))
        data = {"cwd": self.project, "tool_input": {"subagent_type": "soliton:engineer"}}
        self.assertEqual(self.run_raw(json.dumps(data).encode(), self.project), b"")

    def test_05_an_unusable_layer_is_refused(self):
        os.makedirs(os.path.join(self.agents, "folder.local.md"))
        for name, content, problem in (("empty", "", "is empty"), ("blank", " \r\n\t\n", "is empty"),
                                       ("latin", "caf\xe9".encode("latin-1"), "is not UTF-8"),
                                       ("folder", None, "cannot be read")):
            with self.subTest(name=name):
                path = os.path.join(self.agents, name + ".local.md") if content is None else self.layer(name, content)
                self.assertRefused(self.launch(f"Layer: {name}\n{TASK}"), R1.format(name, path, problem))

    def test_06_a_prompt_with_the_whole_block_is_silent(self):
        self.layer()
        prompt = "Layer: frontend\n" + TASK
        mixed = self.launch(prompt)["updatedInput"]["prompt"]
        self.assertIsNone(self.launch(mixed))

    def test_07_a_layer_is_mixed_in(self):
        self.layer()
        prompt = "Layer: frontend\n" + TASK
        self.assertMixed(self.launch(prompt), prompt)

    def test_08_no_layer_named_is_refused_with_the_list(self):
        self.layer("frontend")
        self.layer("backend")
        for prompt in (TASK, "", "Layer: mobile\n" + TASK, "Layer:\n" + TASK):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R2.format("backend, frontend"))

    def test_08_files_that_can_never_be_a_layer_are_named(self):
        self.layer("Frontend")
        for prompt in (TASK, "Layer: Frontend\n" + TASK, "Layer: frontend\n" + TASK):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R5.format("Frontend.local.md"))
        self.layer("Frontend2")
        os.remove(os.path.join(self.agents, "Frontend.local.md"))
        self.layer("frontend")
        self.assertRefused(self.launch(TASK), R2.format("frontend") + R2_NAMES.format("Frontend2.local.md"))

    def test_09_a_layer_line_in_a_project_without_layers_is_refused(self):
        os.makedirs(os.path.dirname(self.agents))
        for prompt in ("Layer: frontend\n" + TASK, "Layer:"):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R3.format(self.agents))
        os.makedirs(self.agents)
        self.assertRefused(self.launch("Layer: frontend\n" + TASK), R3.format(self.agents))

    def test_10_no_layer_line_in_a_project_without_layers_is_silent(self):
        os.makedirs(os.path.dirname(self.agents))
        self.assertIsNone(self.launch(TASK))
        os.makedirs(self.agents)
        with open(os.path.join(self.agents, "README.md"), "w", encoding="utf-8") as handle:
            handle.write("Not a layer.\n")
        self.assertIsNone(self.launch(TASK))

    def test_11_any_other_error_is_refused(self):
        os.makedirs(os.path.dirname(self.agents))
        with open(self.agents, "w", encoding="utf-8") as handle:
            handle.write("a file where the folder should be")
        with self.assertRaises(NotADirectoryError) as caught:
            os.listdir(self.agents)
        for prompt in (TASK, "Layer: frontend\n" + TASK):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R4.format(f"NotADirectoryError: {caught.exception}"))

    @unittest.skipIf(getattr(os, "geteuid", lambda: 0)() == 0, "needs a user that permissions apply to")
    def test_11_a_folder_that_cannot_be_opened_is_not_a_project_without_layers(self):
        self.layer()
        for folder in (self.agents, os.path.dirname(self.agents)):
            os.chmod(folder, 0)
            self.addCleanup(os.chmod, folder, 0o755)
            for prompt in (TASK, "Layer: frontend\n" + TASK):
                with self.subTest(folder=folder, prompt=prompt):
                    error = f"PermissionError: [Errno 13] Permission denied: '{self.agents}'"
                    self.assertRefused(self.launch(prompt), R4.format(error))
            os.chmod(folder, 0o755)

    def test_11_a_dangling_link_is_not_a_project_without_layers(self):
        os.makedirs(os.path.dirname(self.agents))
        os.symlink(os.path.join(self.root, "gone"), self.agents)
        error = f"FileNotFoundError: [Errno 2] No such file or directory: '{self.agents}'"
        self.assertRefused(self.launch(TASK), R4.format(error))


class MixingTest(HookCase):
    def test_every_other_field_survives(self):
        self.layer()
        prompt = "Layer: frontend\n" + TASK
        fields = {"model": "opus", "run_in_background": False, "unknown": {"a": [1, 2.5, None, "é"]}}
        self.assertMixed(self.launch(prompt, **fields), prompt, **fields)

    def test_the_layer_arrives_byte_for_byte(self):
        long = "".join(f"{n}. A convention of this project.\n" for n in range(1000))[:14000]
        self.assertEqual(len(long), 14000)
        prompt = "Layer: frontend\n" + TASK
        for label, content in (("crlf", "# Frontend\r\n\r\nOne.\r\nTwo.\r\n"), ("no newline at the end", "# Frontend\n\nOne."),
                               ("outside ascii", "\ufeff# Інтерфейс — “ui” 🎨\u2028\n"), ("long", long),
                               ("placeholder", "{{FRAMEWORK}} {} \\n %s\n"), ("white space around", "\n\n  One.  \n\n")):
            with self.subTest(label):
                self.layer(content=content)
                self.assertMixed(self.launch(prompt), prompt, content=content)

    def test_a_prompt_with_only_the_heading_is_mixed(self):
        self.layer()
        prompt = "Layer: frontend\n" + TASK + "\n\n## Project layer: frontend\n\nUse the usual conventions."
        self.assertMixed(self.launch(prompt), prompt)


class LayerLineTest(HookCase):
    def test_only_the_exact_name_on_the_first_line_mixes(self):
        self.layer()
        self.layer("x", project=os.path.join(self.project, ".claude", "soliton"))
        for prompt in ("Layer: Frontend\n" + TASK, "Layer: ../x\n" + TASK, "Layer: frontend.local.md\n" + TASK,
                       "Layer: frontend, backend\n" + TASK, "Layer:\n" + TASK, "Layer:\nfrontend", "layer: frontend\n" + TASK,
                       " Layer: frontend\n" + TASK, "\nLayer: frontend\n" + TASK, TASK + "\nLayer: frontend"):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R2.format("frontend"))

    def test_white_space_around_the_name_does_not_matter(self):
        self.layer()
        for prompt in ("Layer: frontend\r\n" + TASK, "Layer:frontend\n" + TASK, "Layer: \tfrontend  \n" + TASK,
                       "Layer: frontend"):
            with self.subTest(prompt=prompt):
                self.assertMixed(self.launch(prompt), prompt)

    def test_names_with_digits_and_hyphens(self):
        for name in ("a", "2d", "design-system-2"):
            with self.subTest(name=name):
                self.layer(name)
                self.assertMixed(self.launch(f"Layer: {name}"), f"Layer: {name}", name=name)

    def test_names_with_anything_else_are_no_layers(self):
        names = ("-x", "a.b", "front end", "front_end", "інтерфейс")
        for name in names:
            self.layer(name)
        files = ", ".join(f"{name}.local.md" for name in names)
        for prompt in (TASK, *(f"Layer: {name}\n{TASK}" for name in names)):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R5.format(files))


class ReviewerTest(HookCase):
    """The second agent (plans/003-first-skills.md, section 6): the reviewer has the layer `code-review`, and a layer of
    another agent does not exist for this one."""
    REVIEWER = "soliton:code-reviewer"

    def review(self, prompt):
        return self.launch(prompt, subagent_type=self.REVIEWER)

    def assertReviewerMixed(self):
        prompt = "Layer: code-review\n" + TASK
        self.assertMixed(self.review(prompt), prompt, name="code-review", content="# Code review\n", agent=self.REVIEWER)

    def test_both_kinds_of_layers(self):
        self.layer()
        self.layer("code-review", "# Code review\n")
        self.assertReviewerMixed()
        self.assertMixed(self.launch("Layer: frontend\n" + TASK), "Layer: frontend\n" + TASK)
        for prompt in (TASK, "Layer: code-review\n" + TASK):
            with self.subTest(agent="engineer", prompt=prompt):
                self.assertRefused(self.launch(prompt), R2.format("frontend"))
        for prompt in (TASK, "Layer: frontend\n" + TASK):
            with self.subTest(agent="reviewer", prompt=prompt):
                self.assertRefused(self.review(prompt), R2.format("code-review"))

    def test_only_a_layer_of_the_engineer(self):
        self.layer()
        for prompt in (TASK, "Layer: code-review\n" + TASK, "Layer: frontend\n" + TASK):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.review(prompt), R6.format(self.agents))
        self.layer("Mobile")  # a misnamed file beside it changes nothing
        self.assertRefused(self.review(TASK), R6.format(self.agents))

    def test_only_the_layer_of_the_reviewer(self):
        self.layer("code-review", "# Code review\n")
        self.assertReviewerMixed()
        self.assertRefused(self.review(TASK), R2.format("code-review"))
        self.assertIsNone(self.launch(TASK))
        for prompt in ("Layer: frontend\n" + TASK, "Layer: code-review\n" + TASK):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.launch(prompt), R3.format(self.agents))

    def test_only_a_misnamed_file(self):
        self.layer("Frontend")
        for prompt in (TASK, "Layer: code-review\n" + TASK):
            with self.subTest(prompt=prompt):
                self.assertRefused(self.review(prompt), R5.format("Frontend.local.md"))
                self.assertRefused(self.launch(prompt), R5.format("Frontend.local.md"))

    def test_a_misnamed_file_counts_for_both(self):
        self.layer("code-review", "# Code review\n")
        self.layer("Frontend")
        self.assertRefused(self.review(TASK), R2.format("code-review") + R2_NAMES.format("Frontend.local.md"))
        self.assertRefused(self.launch(TASK), R5.format("Frontend.local.md"))

    def test_no_layer_at_all(self):
        os.makedirs(self.agents)
        self.assertIsNone(self.review(TASK))
        self.assertRefused(self.review("Layer: code-review\n" + TASK), R3.format(self.agents))

    def test_an_unusable_layer_and_a_repeated_call(self):
        path = self.layer("code-review", "")
        self.assertRefused(self.review("Layer: code-review\n" + TASK), R1.format("code-review", path, "is empty"))
        self.layer("code-review", "# Code review\n")
        mixed = self.review("Layer: code-review\n" + TASK)["updatedInput"]["prompt"]
        self.assertIsNone(self.review(mixed))

    def test_a_project_without_soliton_is_silent(self):
        self.assertIsNone(self.review("Layer: code-review\n" + TASK))


class QaEngineerTest(HookCase):
    """The third agent (plans/005-fix.md, section 7): the test engineer has the layer `testing`. One test for each row of
    the plan's table, with the reviewer and the engineer beside it."""
    QA, REVIEWER, ENGINEER = "soliton:qa-engineer", "soliton:code-reviewer", "soliton:engineer"
    MIXED = "mixed"

    def assertAnswers(self, agent, answers):
        """answers: first line of the prompt (None: no layer line) -> the refusal, None for silence, or MIXED."""
        for name, answer in answers.items():
            with self.subTest(agent=agent, layer=name):
                prompt = TASK if name is None else f"Layer: {name}\n{TASK}"
                output = self.launch(prompt, subagent_type=agent)
                if answer is self.MIXED:
                    self.assertMixed(output, prompt, name=name, content=f"# {name}\n", agent=agent)
                elif answer is None:
                    self.assertIsNone(output)
                else:
                    self.assertRefused(output, answer)

    def layers(self, *names):
        os.makedirs(self.agents, exist_ok=True)
        for name in names:
            self.layer(name, f"# {name}\n")

    def test_every_layer_is_there(self):
        self.layers("frontend", "code-review", "testing")
        self.assertAnswers(self.QA, {None: R2.format("testing"), "testing": self.MIXED,
                                     "frontend": R2.format("testing"), "code-review": R2.format("testing")})
        self.assertAnswers(self.ENGINEER, {None: R2.format("frontend"), "testing": R2.format("frontend"),
                                           "code-review": R2.format("frontend"), "frontend": self.MIXED})
        self.assertAnswers(self.REVIEWER, {None: R2.format("code-review"), "testing": R2.format("code-review"),
                                           "code-review": self.MIXED})

    def test_its_layer_is_missing_beside_one_of_the_engineer(self):
        self.layers("frontend", "code-review")
        missing = R6_TESTS.format(self.agents)
        self.assertAnswers(self.QA, {None: missing, "testing": missing, "frontend": missing})
        self.assertAnswers(self.ENGINEER, {"testing": R2.format("frontend")})
        self.layer("Mobile")  # a misnamed file beside it changes nothing
        self.assertAnswers(self.QA, {None: missing, "testing": missing})

    def test_only_its_layer(self):
        self.layers("testing")
        self.assertAnswers(self.QA, {None: R2.format("testing"), "testing": self.MIXED})
        none = {None: None, "testing": R3.format(self.agents)}
        self.assertAnswers(self.ENGINEER, none)
        self.assertAnswers(self.REVIEWER, {**none, "code-review": R3.format(self.agents)})

    def test_only_the_layer_of_the_reviewer_or_nothing(self):
        none = {None: None, "testing": R3.format(self.agents)}
        for names in ((), ("code-review",)):
            self.layers(*names)
            with self.subTest(layers=names):
                self.assertAnswers(self.QA, none)
                self.assertAnswers(self.ENGINEER, none)

    def test_only_a_misnamed_file(self):
        self.layers("Frontend")
        misnamed = R5.format("Frontend.local.md")
        for agent in (self.QA, self.ENGINEER, self.REVIEWER):
            self.assertAnswers(agent, {None: misnamed, "testing": misnamed})

    def test_an_unusable_layer_and_a_repeated_call(self):
        path = self.layer("testing", "")
        self.assertAnswers(self.QA, {"testing": R1.format("testing", path, "is empty")})
        self.layers("testing")
        mixed = self.launch("Layer: testing\n" + TASK, subagent_type=self.QA)["updatedInput"]["prompt"]
        self.assertIsNone(self.launch(mixed, subagent_type=self.QA))

    def test_the_agents_without_a_layer_are_no_launch_of_this_hook(self):
        self.layers("frontend", "code-review", "testing")
        for agent in ("soliton:tech-writer", "soliton:runtime-debugger", "soliton:api-designer", "soliton:design-auditor"):
            self.assertAnswers(agent, {None: None, "frontend": None})


class ChoiceTest(HookCase):
    """The project's choice of model and effort (plans/011-agent-models.md, section 5)."""
    REASON = "The plugin starts its own agent with the project's model or effort."
    WRONG = "Soliton: `{}` in {} is `{}`. It takes only {}. `{}` starts with its own {}. Tell the user; do not change the file yourself."
    ALIASES, LEVELS = "`opus`, `sonnet`, `haiku`, `fable`", "`low`, `medium`, `high`, `xhigh`, `max`"
    BROKEN = ("Soliton: {} cannot be read, so the project's choice of model and effort does not count. `{}` starts with "
              "its own. Tell the user; do not change the file yourself.")
    ALL = {"MODEL_THINK": "fable", "MODEL_DO": "haiku", "MODEL_VERIFY": "opus",
           "EFFORT_THINK": "max", "EFFORT_DO": "xhigh", "EFFORT_VERIFY": "low"}

    def setUp(self):
        super().setUp()
        os.makedirs(self.agents)
        self.config = os.path.join(self.project, ".claude", "project-config.json")

    def choose(self, content=None, **keys):
        with open(self.config, "wb") as handle:
            handle.write(json.dumps(keys).encode() if content is None else content)

    def answer(self, agent="engineer", prompt=TASK, env=None, **fields):
        """The whole answer of the hook, None for silence."""
        call = {"description": "A task", "subagent_type": f"soliton:{agent}", "prompt": prompt, **fields}
        data = {"hook_event_name": "PreToolUse", "tool_name": "Agent", "cwd": self.project, "tool_input": call}
        out = self.run_raw(json.dumps(data).encode(), self.project, **(env or {}))
        return json.loads(out) if out else None

    def expected(self, agent="engineer", prompt=TASK, said=None, reason=REASON, **fields):
        output = {"hookEventName": "PreToolUse"}
        if fields:
            output.update(permissionDecision="allow", permissionDecisionReason=reason,
                          updatedInput={"description": "A task", "subagent_type": f"soliton:{agent}", "prompt": prompt,
                                        **fields})
        if said:
            return {"systemMessage": said, "hookSpecificOutput": {**output, "additionalContext": said}}
        return {"hookSpecificOutput": output}

    def wrong(self, key, value, agent="engineer"):
        field = "model" if key.startswith("MODEL") else "effort"
        return self.WRONG.format(key, self.config, value, self.ALIASES if field == "model" else self.LEVELS,
                                 f"soliton:{agent}", field)

    def test_each_agent_gets_the_values_of_its_keys(self):
        for agent, (model, effort) in hook.SETTINGS.items():
            for keys in ([model], [effort], [model, effort]):
                self.choose(**{key: self.ALL[key] for key in keys if key})
                fields = {field: self.ALL[key] for field, key in (("model", model), ("effort", effort)) if key and key in keys}
                with self.subTest(agent=agent, keys=keys):
                    self.assertEqual(self.answer(agent), self.expected(agent, **fields) if fields else None)

    def test_the_keys_of_the_other_tiers_do_not_count(self):
        for agent, keys in hook.SETTINGS.items():
            self.choose(**{key: value for key, value in self.ALL.items() if key not in keys})
            with self.subTest(agent=agent):
                self.assertIsNone(self.answer(agent))

    def test_an_agent_of_another_plugin_or_of_the_project_is_silent(self):
        self.choose(**self.ALL)
        for agent in ("architect", "other:architect", "engineer", "soliton:nobody", "soliton:", "general-purpose"):
            with self.subTest(agent=agent):
                self.assertIsNone(self.launch(TASK, subagent_type=agent))

    def test_a_project_moved_from_forge(self):
        """Forge's setup wrote its three keys and knew none for the effort."""
        self.choose(MODEL_THINK="opus", MODEL_DO="sonnet", MODEL_VERIFY="sonnet", DELIVERY_MODE="interactive")
        for agent, model in (("architect", "opus"), ("engineer", "sonnet"), ("runtime-debugger", "sonnet"),
                             ("code-reviewer", "sonnet"), ("qa-engineer", "sonnet"), ("tech-writer-opus", "opus")):
            with self.subTest(agent=agent):
                self.assertEqual(self.answer(agent), self.expected(agent, model=model))
        for agent in ("tech-writer", "explorer"):
            with self.subTest(agent=agent):
                self.assertIsNone(self.answer(agent))

    def test_the_reviewer_is_on_opus_and_still_follows_verify(self):
        """Row 019-1: its own model is not that of the tier, and a project's choice for the tier counts as before."""
        with open(os.path.join(REPO, "plugin", "agents", "code-reviewer.md"), encoding="utf-8") as handle:
            self.assertIn(f"\nmodel: {MODELS['think']}\n", handle.read())
        self.choose(MODEL_VERIFY="")
        self.assertIsNone(self.answer("code-reviewer"))
        self.choose(MODEL_VERIFY="sonnet")
        self.assertEqual(self.answer("code-reviewer"), self.expected("code-reviewer", model="sonnet"))

    def test_what_the_call_names_itself_wins(self):
        self.choose(**self.ALL)
        for given, added in (({"model": "opus"}, {"effort": "xhigh"}), ({"effort": "high"}, {"model": "haiku"})):
            with self.subTest(given=given):
                self.assertEqual(self.answer(**given), self.expected(**given, **added))
        self.assertIsNone(self.answer(model="opus", effort="high"))

    def test_a_field_that_the_call_names_brings_no_message(self):
        self.choose(MODEL_DO="claude-haiku-5-5", EFFORT_DO="hihg")
        self.assertIsNone(self.answer(model="opus", effort="high"))
        self.assertEqual(self.answer(model="opus"), self.expected(said=self.wrong("EFFORT_DO", "hihg")))
        self.assertEqual(self.answer(effort="high"), self.expected(said=self.wrong("MODEL_DO", "claude-haiku-5-5")))
        self.choose(b"{")
        self.assertIsNone(self.answer(model="opus", effort="high"))

    def test_layer_and_choice_in_one_answer(self):
        self.choose(**self.ALL)
        prompt, content = "Layer: frontend\n" + TASK, "\ufeff# Інтерфейс\r\n\n  One.  \n"
        self.layer(content=content)
        mixed = prompt + "\n\n" + BLOCK.format("frontend", content)
        reason = "The plugin starts its own agent with the project's layer."
        self.assertEqual(self.answer(prompt=prompt), self.expected(prompt=mixed, reason=reason, model="haiku", effort="xhigh"))
        self.assertEqual(self.answer(prompt=mixed), self.expected(prompt=mixed, model="haiku", effort="xhigh"))
        self.choose(MODEL_DO="best", EFFORT_DO="xhigh")
        self.assertEqual(self.answer(prompt=prompt), self.expected(prompt=mixed, reason=reason, effort="xhigh",
                                                                   said=self.wrong("MODEL_DO", "best")))

    def test_a_refusal_is_the_same_with_and_without_a_choice(self):
        self.layer()
        self.layer("empty", "")
        launches = [("engineer", TASK), ("engineer", "Layer: empty\n" + TASK), ("code-reviewer", TASK), ("qa-engineer", TASK)]
        without = [self.answer(*launch) for launch in launches]
        self.assertEqual([output["hookSpecificOutput"]["permissionDecision"] for output in without], ["deny"] * 4)
        for content in (json.dumps(self.ALL).encode(), b'{"MODEL_DO": 7, "MODEL_VERIFY": 7}', b"{"):
            self.choose(content)
            with self.subTest(content=content):
                self.assertEqual([self.answer(*launch) for launch in launches], without)

    def test_no_choice_is_silent(self):
        self.assertIsNone(self.answer())
        for value in (None, "", "  \t"):
            self.choose(MODEL_DO=value, EFFORT_DO=value, SOURCE_ROOT=".")
            with self.subTest(value=value):
                self.assertIsNone(self.answer())
        self.choose()
        self.assertIsNone(self.answer())

    def test_every_word_counts_in_any_case_and_with_white_space_around(self):
        for field, key in (("model", "MODEL_DO"), ("effort", "EFFORT_DO")):
            for word in hook.WORDS[field]:
                self.choose(**{key: f" {word.upper()}\n"})
                with self.subTest(word):
                    self.assertEqual(self.answer(), self.expected(**{field: word}))

    def test_a_wrong_value_is_said_and_not_passed_on(self):
        for value, shown in (("claude-haiku-5-5", "claude-haiku-5-5"), ("Hihg", "Hihg"), (5, "5"), (0, "0"), (True, "true"),
                             (["opus"], '["opus"]'), ({"a": 1}, '{"a": 1}'), ("default", "default"), ("inherit", "inherit")):
            with self.subTest(value=value):
                model, effort = self.wrong("MODEL_DO", shown), self.wrong("EFFORT_DO", shown)
                self.choose(MODEL_DO=value)
                self.assertEqual(self.answer(), self.expected(said=model))
                self.choose(MODEL_DO=value, EFFORT_DO="low")
                self.assertEqual(self.answer(), self.expected(said=model, effort="low"))
                self.choose(MODEL_DO="opus", EFFORT_DO=value)
                self.assertEqual(self.answer(), self.expected(said=effort, model="opus"))
                self.choose(MODEL_DO=value, EFFORT_DO=value)
                self.assertEqual(self.answer(), self.expected(said=f"{model}\n{effort}"))
        self.choose(MODEL_THINK="high", EFFORT_THINK="opus")  # each word in the other's place
        self.assertEqual(self.answer("architect"), self.expected("architect", said="\n".join(
            (self.wrong("MODEL_THINK", "high", "architect"), self.wrong("EFFORT_THINK", "opus", "architect")))))

    def test_a_file_that_cannot_be_read(self):
        said = {agent: self.expected(agent, said=self.BROKEN.format(self.config, f"soliton:{agent}"))
                for agent in ("engineer", "architect", "phase-runner")}
        for content in (b"", b"{", b"[]", b"null", b'"opus"', b"\xff\xfe", b"[" * 100_000):
            self.choose(content)
            with self.subTest(content=content[:10]):
                self.assertEqual({agent: self.answer(agent) for agent in said}, said)
                self.assertIsNone(self.answer("tech-writer"))
        os.remove(self.config)
        os.symlink(os.path.join(self.root, "gone"), self.config)
        self.assertEqual(self.answer(), said["engineer"])
        os.remove(self.config)
        os.makedirs(self.config)
        self.assertEqual(self.answer(), said["engineer"])
        self.layer()  # the layer is mixed in all the same
        output = self.answer(prompt="Layer: frontend\n" + TASK)
        self.assertEqual(output["systemMessage"], self.BROKEN.format(self.config, "soliton:engineer"))
        self.assertIn(LAYER, output["hookSpecificOutput"]["updatedInput"]["prompt"])

    def test_one_model_that_the_user_has_set_for_all_agents(self):
        self.choose(**self.ALL)
        for value in ("1", "true", "opus"):
            with self.subTest(value=value):
                self.assertEqual(self.answer(env={FORCE: value}), self.expected(effort="xhigh"))
        for value in ("", "0", "false", "FALSE", "no", "Off"):
            with self.subTest(value=value):
                self.assertEqual(self.answer(env={FORCE: value}), self.expected(model="haiku", effort="xhigh"))
        self.choose(MODEL_DO="claude-haiku-5-5")
        self.assertIsNone(self.answer(env={FORCE: "1"}))
        self.choose(b"{")
        self.assertIsNone(self.answer("phase-runner", env={FORCE: "1"}))

    def test_a_project_without_soliton_is_silent(self):
        self.choose(**self.ALL)
        shutil.rmtree(os.path.dirname(self.agents))
        for agent in hook.SETTINGS:
            with self.subTest(agent=agent):
                self.assertIsNone(self.answer(agent))

    def test_every_other_field_survives(self):
        self.choose(MODEL_DO="opus")
        fields = {"run_in_background": False, "unknown": {"a": [1, 2.5, None, "é"]}}
        self.assertEqual(self.answer(**fields), self.expected(**fields, model="opus"))

    def test_a_prompt_that_is_no_text_is_silent(self):
        self.choose(**self.ALL)
        self.assertIsNone(self.answer("architect", prompt=None))


class SettingsTest(unittest.TestCase):
    """The table: which agent follows which key."""

    def test_every_agent_of_the_plugin_has_its_line(self):
        agents = {name[:-len(".md")] for name in os.listdir(os.path.join(PLUGIN, "agents")) if name.endswith(".md")}
        self.assertEqual(agents - set(hook.SETTINGS), set(), "add a line to SETTINGS in plugin/hooks/mix-layer.py")

    def test_the_agents_with_a_layer_have_theirs(self):
        self.assertLessEqual({agent[len("soliton:"):] for agent in (hook.ENGINEER, *hook.FIXED)}, set(hook.SETTINGS))

    def test_the_agents_outside_the_three_tiers(self):
        """The rows of the plan's table that no file and no text of the plugin states a second time. An independent
        reviewer that followed the choice could run on the session's own model."""
        tiers = {(f"MODEL_{tier}", f"EFFORT_{tier}") for tier in ("THINK", "DO", "VERIFY")}
        self.assertEqual({agent: keys for agent, keys in hook.SETTINGS.items() if keys not in tiers}, {
            "architect-lens": ("MODEL_DO", "EFFORT_THINK"),
            "tech-writer-opus": ("MODEL_THINK", None),
            "phase-runner-opus": ("MODEL_THINK", None),
            "phase-runner": ("MODEL_DO", None),
            **dict.fromkeys(("tech-writer", "independent-reviewer", "independent-reviewer-opus", "spec-reviewer",
                             "spec-reviewer-opus", "scout", "explorer", "phase-runner-haiku"), (None, None)),
        })

    def test_the_key_of_the_model_is_forges(self):
        same = []
        for agent, (model, _effort) in hook.SETTINGS.items():
            path = forge_file(f".claude/templates/agents/{agent}.template.md")
            if os.path.isfile(path):
                with open(path, encoding="utf-8") as handle, self.subTest(agent):
                    said = re.search(r"^model: (?:\{\{(\w+)\}\}|sonnet)$", handle.read(), re.M)
                    self.assertEqual(model, said.group(1))
                same.append(agent)
        self.assertEqual(sorted(same), ["ac-verifier", "api-designer", "architect", "code-reviewer", "design-auditor",
                                        "performance-analyst", "qa-engineer", "runtime-debugger", "security-reviewer", "tech-writer"])


class ProjectFolderTest(HookCase):
    PROMPT = "Layer: frontend\n" + TASK

    def setUp(self):
        super().setUp()
        self.sub = os.path.join(self.project, "packages", "web")
        os.makedirs(self.sub)

    def both_ways(self, folder):
        """The answers with folder as CLAUDE_PROJECT_DIR, and as the input's cwd without that variable."""
        return self.launch(self.PROMPT, project_dir=folder), self.launch(self.PROMPT, cwd=folder)

    def test_found_from_a_subfolder_of_the_repository(self):
        os.makedirs(os.path.join(self.project, ".git"))
        self.layer()
        for output in self.both_ways(self.project) + self.both_ways(self.sub):
            self.assertMixed(output, self.PROMPT)

    def test_a_refusal_names_the_folder_that_was_found(self):
        os.makedirs(os.path.join(self.project, ".git"))
        os.makedirs(self.agents)
        for output in self.both_ways(self.sub):
            self.assertRefused(output, R3.format(self.agents))

    def test_the_first_folder_on_the_way_up_wins(self):
        os.makedirs(os.path.join(self.project, ".git"))
        self.layer()
        self.layer(content="The web package.\n", project=self.sub)
        for output in self.both_ways(self.sub):
            self.assertMixed(output, self.PROMPT, content="The web package.\n")

    def test_the_search_stops_at_the_top_of_the_repository(self):
        self.layer(project=self.root)
        os.makedirs(os.path.join(self.root, ".git"))
        with open(os.path.join(self.project, ".git"), "w", encoding="utf-8") as handle:
            handle.write("gitdir: elsewhere\n")  # a worktree's .git is a file
        self.assertEqual(self.both_ways(self.sub) + self.both_ways(self.project), (None,) * 4)

    def test_outside_a_repository_only_the_starting_folder_counts(self):
        self.layer()
        self.assertEqual(self.both_ways(self.sub), (None, None))
        for output in self.both_ways(self.project):
            self.assertMixed(output, self.PROMPT)

    def test_the_variable_goes_before_the_cwd(self):
        self.layer()
        data = {"cwd": self.root, "tool_input": {"subagent_type": "soliton:engineer", "prompt": TASK}}
        self.assertIn(b"deny", self.run_raw(json.dumps(data).encode(), self.project))
        data["cwd"] = self.project
        self.assertEqual(self.run_raw(json.dumps(data).encode(), self.root), b"")

    def test_without_the_variable_and_the_cwd_it_is_silent(self):
        self.layer()
        data = {"tool_input": {"subagent_type": "soliton:engineer", "prompt": self.PROMPT}}
        self.assertEqual(self.run_raw(json.dumps(data).encode(), run_in=self.project), b"")


class HooksJsonTest(HookCase):
    # (event, matcher, script with its arguments) -> timeout
    REGISTERED = {
        **{("SessionStart", None, f"general-rules.py {part}"): 10 for part in (1, 2, 3)},
        ("SessionStart", None, "context-guard.py"): 10,
        ("SessionStart", None, "conductor-start.py"): 10,
        ("SessionStart", None, "rules-check.py"): 10,
        **{("SubagentStart", None, f"general-rules.py {part}"): 10 for part in (1, 2, 3)},
        **{("SubagentStart", None, f"rules-inject.py part {part}"): 15 for part in range(1, 16)},
        ("PreToolUse", "Agent", "mix-layer.py"): 10,
        ("PreToolUse", "Agent", "rules-inject.py record"): 15,
        ("PreToolUse", "Bash", "task-review-guard.py"): 30,
        ("PreToolUse", "Bash", "session-model.py"): 10,
        ("PreToolUse", "Bash|Monitor", "push-guard.py"): 10,
        ("PreToolUse", "Edit|Write|NotebookEdit", "runner-guard.py"): 15,
        ("PreToolUse", "Agent|SubagentHandback", "nested-wait-guard.py"): 10,
        ("PreToolUse", "Read", "allow-plugin-read.py"): 10,
        ("PostToolUse", "Agent", "rules-inject.py done"): 15,
        ("PostToolBatch", None, "rules-inject.py done"): 15,
        ("PostToolBatch", None, "context-guard.py"): 10,
    }

    def setUp(self):
        super().setUp()
        with open(os.path.join(PLUGIN, "hooks", "hooks.json"), encoding="utf-8") as handle:
            self.text = handle.read()
        self.handlers = {}
        for event, entries in json.loads(self.text)["hooks"].items():
            for entry in entries:
                for handler in entry["hooks"]:
                    script, arguments = re.search(r'(?:\|\| python3 |sh "\$f" %s |; then f=)"\$\{CLAUDE_PLUGIN_ROOT\}/hooks/([\w-]+\.py)"((?: \w+)*)' % event,
                                                  handler["command"]).groups()
                    key = event, entry.get("matcher"), script + arguments
                    self.assertNotIn(key, self.handlers)
                    self.handlers[key] = handler
        self.plugin = os.path.join(self.root, "a plugin")

    def copy_plugin(self):
        for folder in ("hooks", "scripts", "lib"):
            shutil.copytree(os.path.join(PLUGIN, folder), os.path.join(self.plugin, folder),
                            ignore=shutil.ignore_patterns("__pycache__"))

    def run_command(self, key, data, **env):
        """The command of a hook as Claude Code runs it: (exit code, stdout, stderr)."""
        env = dict(os.environ, CLAUDE_PLUGIN_ROOT=self.plugin, CLAUDE_PROJECT_DIR=self.project, **env)
        done = subprocess.run(["sh", "-c", self.handlers[key]["command"]], input=json.dumps(data).encode(),
                              capture_output=True, env=env, cwd=self.project)
        return done.returncode, done.stdout, done.stderr

    def launch_call(self):
        self.layer()
        return {"cwd": self.project, "tool_input": {"subagent_type": "soliton:engineer", "prompt": "Layer: frontend"}}

    def test_the_hooks_that_are_registered(self):
        self.assertEqual({key: handler["timeout"] for key, handler in self.handlers.items()}, self.REGISTERED)
        # The rules reach an agent in the parts that the script counts.
        with open(os.path.join(PLUGIN, "hooks", "rules-inject.py"), encoding="utf-8") as handle:
            self.assertIn("\nPARTS = 15\n", handle.read())
        # V17: which hooks go through run-hook.sh. V15: the push guard gives up before Claude Code stops it and lets the call through.
        self.assertEqual(sorted(key[2] for key, handler in self.handlers.items() if "run-hook.sh" in handler["command"]), [
            "conductor-start.py", "context-guard.py", "context-guard.py", "nested-wait-guard.py", "rules-check.py",
            "rules-inject.py record", "runner-guard.py", "session-model.py", "task-review-guard.py"])
        with open(os.path.join(PLUGIN, "hooks", "push-guard.py"), encoding="utf-8") as handle:
            self.assertLess(int(re.search(r"^DEADLINE = (\d+)", handle.read(), re.M).group(1)), self.REGISTERED["PreToolUse", "Bash|Monitor", "push-guard.py"])

    def test_every_hook_that_forge_registers_is_registered_the_same_way(self):
        with open(forge_file(".claude/hooks/forge/settings-hooks.json"), encoding="utf-8") as handle:
            groups = json.load(handle)["hooks"]
        forges = {}
        for event, entries in groups.items():
            for entry in entries:
                for handler in entry["hooks"]:
                    script, arguments = re.search(r'/hooks/forge/([\w-]+\.py)"(?:; .* "\$f")?((?: \w+\b(?!>))*)', handler["command"]).groups()
                    forges[event, entry.get("matcher"), script + arguments] = handler["timeout"]
        self.assertEqual(len(forges), 27)
        self.assertEqual({key: self.REGISTERED.get(key) for key in forges}, forges)
        # The others: what Forge keeps in the project's files, and the hooks of the plugin form.
        self.assertEqual({what.split()[0] for _event, _matcher, what in set(self.REGISTERED) - set(forges)},
                         {"general-rules.py", "mix-layer.py", "allow-plugin-read.py"})

    def test_every_script_it_names_exists(self):
        scripts = re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^\"\\\s]+)", self.text)
        self.assertEqual(set(scripts), {f"hooks/{what.split()[0]}" for _event, _matcher, what in self.REGISTERED} | {"hooks/run-hook.sh"})
        for script in scripts:
            self.assertTrue(os.path.isfile(os.path.join(PLUGIN, script)), script)

    def test_a_failure_of_a_hook_never_stops_a_call(self):
        for key, handler in self.handlers.items():
            with self.subTest(key):
                self.assertEqual((handler["type"], handler["onFailure"]), ("command", "continue"))

    def test_a_command_is_silent_when_the_script_is_gone(self):
        os.makedirs(self.plugin)
        data = self.launch_call()
        for key in self.handlers:
            with self.subTest(key):
                code, out, err = self.run_command(key, data)
                self.assertEqual((code, err), (0, b""))
                # Without the plugin's files one entry, at the start, says so for all (V17).
                self.assertEqual(b"hooks/run-hook.sh is missing" in out if out else None, True if key[::2] == ("SessionStart", "context-guard.py") else None)

    def test_each_part_of_the_general_rules_is_given_through_its_command(self):
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        for event, more in (("SessionStart", {"source": "startup"}), ("SubagentStart", {"agent_type": "a"})):
            for part, name in (("1", "_session-rules.md"), ("2", "_session-flow.md"), ("3", "_session-state.md")):
                with self.subTest(event=event, part=part):
                    data = {"hook_event_name": event, "cwd": self.project, **more}
                    code, out, err = self.run_command((event, None, f"general-rules.py {part}"), data)
                    self.assertEqual((code, err), (0, b""))
                    given = json.loads(out)["hookSpecificOutput"]
                    self.assertEqual(given["hookEventName"], event)
                    with open(os.path.join(PLUGIN, "lib", name), encoding="utf-8", newline="") as handle:
                        self.assertTrue(given["additionalContext"].endswith("\n\n" + handle.read()))

    def test_the_mixing_hook_runs(self):
        self.copy_plugin()
        code, out, err = self.run_command(("PreToolUse", "Agent", "mix-layer.py"), self.launch_call())
        self.assertEqual((code, err), (0, b""))
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["updatedInput"]["prompt"],
                         "Layer: frontend\n\n" + BLOCK.format("frontend", LAYER))

    def test_the_reading_hook_runs(self):
        self.copy_plugin()
        data = {"tool_name": "Read", "tool_input": {"file_path": os.path.join(self.plugin, "lib", "_writing.md")}}
        code, out, err = self.run_command(("PreToolUse", "Read", "allow-plugin-read.py"), data)
        self.assertEqual((code, err), (0, b""))
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["permissionDecision"], "allow")

    def test_the_task_review_guard_refuses_through_its_command(self):
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        data = {"tool_name": "Bash", "cwd": self.project,
                "tool_input": {"command": 'git commit -m "[WIP] Task 1: A badge \u2014 complete"'}}
        code, out, err = self.run_command(("PreToolUse", "Bash", "task-review-guard.py"), data)
        self.assertEqual((code, out), (2, b""))
        self.assertIn(b"commit refused", err)

    def autonomous(self):
        """In place of Forge's cases on the registration in its settings-hooks.json (plans/010-review-pr-conduct.md, section 7)."""
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"), exist_ok=True)
        with open(os.path.join(self.project, ".claude", "project-config.json"), "w", encoding="utf-8") as handle:
            json.dump({"DELIVERY_MODE": "autonomous"}, handle)

    # What each hook of autonomous mode acts on, by its key in REGISTERED.
    AUTONOMOUS = {
        ("PreToolUse", "Bash|Monitor", "push-guard.py"): {"tool_name": "Bash", "tool_input": {"command": "git push origin main"}},
        ("PreToolUse", "Agent|SubagentHandback", "nested-wait-guard.py"): {
            "tool_name": "Agent", "agent_id": "a1", "tool_input": {"prompt": "x", "run_in_background": True}},
        ("SessionStart", None, "conductor-start.py"): {"hook_event_name": "SessionStart", "source": "startup"},
    }

    def test_the_two_guards_refuse_and_the_start_note_shows_in_autonomous_mode(self):
        self.autonomous()
        push, wait, start = [self.run_command(key, {**data, "cwd": self.project}) for key, data in self.AUTONOMOUS.items()]
        self.assertEqual((push[:2], wait[:2], start[0], start[2]), ((2, b""), (2, b""), 0, b""))
        self.assertIn(b"push guard [", push[2])
        self.assertIn(b"[nested-wait-guard] Launch refused", wait[2])
        self.assertIn(b"Soliton conductor mode is on", start[1])

    def test_the_three_hooks_of_autonomous_mode_are_silent_in_a_project_without_it(self):
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        for key, data in self.AUTONOMOUS.items():
            with self.subTest(key):
                self.assertEqual(self.run_command(key, {**data, "cwd": self.project}), (0, b"", b""))

    def test_the_context_guard_speaks_through_its_command(self):
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        transcript = os.path.join(self.root, "session.jsonl")
        with open(transcript, "w", encoding="utf-8") as handle:
            handle.write(json.dumps({"type": "assistant", "message": {"usage": {"input_tokens": 4200}}}) + "\n")
        data = {"tool_name": "Bash", "cwd": self.project, "transcript_path": transcript}
        code, out, err = self.run_command(("PostToolBatch", None, "context-guard.py"), data, SOLITON_CONTEXT_WARN="4000", CLAUDE_CONFIG_DIR=self.root)
        self.assertEqual((code, err), (0, b""))
        self.assertIn("Wind down", json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def light_task(self, status):
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"), exist_ok=True)
        subprocess.run(["git", "init", "-q", "-b", "spec/001-a", self.project], check=True)
        os.makedirs(os.path.join(self.project, "specs", "001-a"))
        with open(os.path.join(self.project, "specs", "001-a", "light-plan.md"), "w", encoding="utf-8") as handle:
            handle.write(f"# A\n**Status**: {status}\n**Next**: Step 4\n**Way**: light\n\n## Files\n### Step 1: x\n- src/a.ts (new)\n")

    def test_no_code_before_the_yes_through_the_command_of_the_runner_guard(self):
        data = {"tool_name": "Write", "tool_input": {"file_path": os.path.join(self.project, "src", "a.ts")}, "cwd": self.project}
        guard = ("PreToolUse", "Edit|Write|NotebookEdit", "runner-guard.py")
        self.light_task("Open")
        code, out, err = self.run_command(guard, data)
        self.assertEqual((code, out), (2, b""))
        self.assertIn(b"the user's yes", err)
        page = os.path.join(self.project, "specs", "001-a", "light-plan.md")
        self.assertEqual(self.run_command(guard, {**data, "tool_input": {"file_path": page}}), (0, b"", b""))

    def test_after_a_compaction_the_light_task_is_read_again(self):
        self.light_task("Approved by user (2026-01-01)")
        check = ("SessionStart", None, "rules-check.py")
        code, out, err = self.run_command(check, {"hook_event_name": "SessionStart", "source": "compact", "cwd": self.project})
        self.assertEqual((code, err), (0, b""))
        told = json.loads(out)["hookSpecificOutput"]["additionalContext"]
        self.assertIn(f'python3 "{os.path.realpath(self.plugin)}/scripts/light-step.py" rules specs/001-a', told)
        self.assertEqual(self.run_command(check, {"hook_event_name": "SessionStart", "source": "startup", "cwd": self.project})[1], b"")

    def test_the_projects_rules_reach_an_agent_through_the_commands(self):
        self.copy_plugin()
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        with open(os.path.join(self.project, "constitution.md"), "w", encoding="utf-8") as handle:
            handle.write("## 2. A\n\n### 2.1 X\n\n- RULE-LINE\n")
        data = {"cwd": self.project, "session_id": "s", "prompt_id": "p", "tool_name": "Agent", "tool_use_id": "t",
                "tool_input": {"subagent_type": "soliton:code-reviewer", "prompt": "Review `src/a.ts`"}}
        temp = {"TMPDIR": self.root}
        self.assertEqual(self.run_command(("PreToolUse", "Agent", "rules-inject.py record"), data, **temp), (0, b"", b""))
        start = {"cwd": self.project, "session_id": "s", "prompt_id": "p", "agent_id": "a1", "agent_type": "soliton:code-reviewer"}
        code, out, err = self.run_command(("SubagentStart", None, "rules-inject.py part 1"), start, **temp)
        self.assertEqual((code, err), (0, b""))
        self.assertIn("RULE-LINE", json.loads(out)["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(self.run_command(("SubagentStart", None, "rules-inject.py part 15"), start, **temp), (0, b"", b""))
        for event, matcher in (("PostToolUse", "Agent"), ("PostToolBatch", None)):
            self.assertEqual(self.run_command((event, matcher, "rules-inject.py done"), data, **temp), (0, b"", b""))


if __name__ == "__main__":
    unittest.main()
