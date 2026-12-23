"""Tests for plugin/hooks/mix-layer.py and plugin/hooks/hooks.json (stdlib unittest; Python 3.9+).

The hook is started as a process, as Claude Code does: JSON on stdin, CLAUDE_PROJECT_DIR in the environment.

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(REPO, "plugin")
HOOK = os.path.join(PLUGIN, "hooks", "mix-layer.py")

LAYER = "# Frontend\n\nComponents live in `src/ui/`.\n"
TASK = "Add a badge.\n\nKeep it small."
BLOCK = ("## Project layer: {}\n\nThese are this project's conventions for your role. They add to your general rules; "
         "where both speak about the same thing, the project's convention holds.\n\n{}")
R1 = ("The project's layer `{}` cannot be used: {} {}. Tell the user; do not start the agent without its layer.")
R2 = ("Name one of the project's layers in the first line of the prompt, as `Layer: <name>`. The project's layers: {}.")
R2_NAMES = " Not usable because of their names: {}."
R3 = ("This project has no layers yet. Start the agent without the `Layer:` line, or ask the user to add "
      "{}/<name>.local.md first.")
R4 = ("The project's layer could not be added ({}). Tell the user; do not start the agent without its layer.")
R5 = ("The project's layer files cannot be used because of their names: {}. A layer's name has only lower-case letters, "
      "digits and hyphens, and starts with a letter or a digit. Tell the user; do not rename the files yourself.")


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

    def run_raw(self, raw, project_dir=None, run_in=REPO):
        """stdout of the hook. Every run must end with exit 0, say nothing on stderr and write nothing."""
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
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

    def assertMixed(self, output, prompt, name="frontend", content=LAYER, **fields):
        self.assertEqual(output, {
            "hookEventName": "PreToolUse",
            "permissionDecision": "allow",
            "permissionDecisionReason": "The plugin starts its own agent with the project's layer.",
            "updatedInput": {"description": "A task", "subagent_type": "soliton:engineer",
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
        for agent in ("general-purpose", "engineer", "soliton:engineer-2", "other:engineer", None, ["soliton:engineer"]):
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
    def setUp(self):
        super().setUp()
        with open(os.path.join(PLUGIN, "hooks", "hooks.json"), encoding="utf-8") as handle:
            self.text = handle.read()
        self.entry, = json.loads(self.text)["hooks"]["PreToolUse"]
        self.handler, = self.entry["hooks"]

    def run_command(self, plugin_root):
        self.layer()
        data = {"cwd": self.project, "tool_input": {"subagent_type": "soliton:engineer", "prompt": "Layer: frontend"}}
        env = dict(os.environ, CLAUDE_PLUGIN_ROOT=plugin_root, CLAUDE_PROJECT_DIR=self.project)
        done = subprocess.run(["sh", "-c", self.handler["command"]], input=json.dumps(data).encode(),
                              capture_output=True, env=env)
        self.assertEqual((done.returncode, done.stderr), (0, b""))
        return done.stdout

    def test_every_script_it_names_exists(self):
        scripts = re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([^\"\\\s]+)", self.text)
        self.assertIn("hooks/mix-layer.py", scripts)
        for script in scripts:
            self.assertTrue(os.path.isfile(os.path.join(PLUGIN, script)), script)

    def test_a_failure_of_the_hook_never_stops_an_agent(self):
        self.assertEqual((self.entry["matcher"], self.handler["onFailure"]), ("Agent", "continue"))

    def test_the_command_runs_the_script(self):
        plugin = os.path.join(self.root, "a plugin")
        shutil.copytree(os.path.join(PLUGIN, "hooks"), os.path.join(plugin, "hooks"))
        output = json.loads(self.run_command(plugin))["hookSpecificOutput"]
        self.assertEqual(output["updatedInput"]["prompt"], "Layer: frontend\n\n" + BLOCK.format("frontend", LAYER))

    def test_the_command_is_silent_when_the_script_is_gone(self):
        plugin = os.path.join(self.root, "a plugin")
        os.makedirs(plugin)
        self.assertEqual(self.run_command(plugin), b"")


if __name__ == "__main__":
    unittest.main()
