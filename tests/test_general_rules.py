"""The general rules of plans/004-general-part.md in the three parts of plans/018-forge-1.85.md (V2): which section of
Forge's rules file goes where, what Soliton adds to them, and the hook that delivers the parts (plan 004, section 5).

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

from tests.port_rules import PLUGIN, REPO, Departure, forge_file, port, read
from tests.test_mix_layer import snapshot

PARTS = {"1": "_session-rules.md", "2": "_session-flow.md", "3": "_session-state.md"}
TEMPLATE = "templates/CLAUDE.project.md"
FORGES, FORGES_TEMPLATE = ".claude/rules/forge.md", ".claude/templates/CLAUDE.template.md"

# The sections of Forge's rules file, in the order in which each part has them.
RULES_SECTIONS = ["Prompts for Agents", "Key Rules"]
FLOW_SECTIONS = ["Workflow Commands", "Enforced Quality Gates", "Talking to the User"]  # the third moved here with Forge 1.92.0: part 1 was full
STATE_SECTIONS = ["Artifact Storage", "Session Continuity"]
# Forge's paragraph above its first section says whose file it is; here the hook's paragraph does.
FORGES_HEAD = "# Forge Rules\n\nHow work runs in this project, "

# The project's template: the lines of Forge's, first and last (plan 004, section 4). Of those that are not here, the
# commit convention (without its attribution, which is the project's) is general and stands in part 3. The paragraph that
# names Forge's rules file has no counterpart: a hook brings the rules (plan 018, section 5).
PROJECT_LINES = [(1, 3), (7, 17), (21, 36), (38, 38), (40, 40), (44, 44), (56, 57), (65, 69)]
COMMIT_LINES = [(44, 54), (59, 63)]
WRAPPER_LINE = 19  # stands for the Wrapper Mode text of the setup wizard, which goes into part 3 (G1)
WRAPPER_TEXT = (341, 349)  # its lines in the setup wizard

RULES_TITLE = "# General rules, part 1: how to work"
RULES = [
    Departure("G5", "a Forge command gives", "a Soliton skill gives"),
    Departure("G7", "goes to Explore subagents (the Agent tool's `model`: `MODEL_LIGHT` of "
                    "`.claude/project-config.json`, missing = `haiku`), in parallel",
              "goes to `soliton:explorer` agents, in parallel"),
    # plans/012-checks-through-gate.md, section 5
    Departure("GS1", '`"<PLUGIN>/scripts/gate.sh" <name> -- <command>` (a check',
              '`"<PLUGIN>/scripts/gate.sh" <name> -- <command>`, also a check that no step asks for: a look before the '
              "work, one more after the last commit, a run with the old code or on a copy (a check"),
    Departure("GS1", "a trailing `| head` is dropped", "a trailing `| head`, `| tail` or `| grep` is dropped"),
    Departure("GS2", "relative to the project root, never to the current directory",
              "relative to the project root, or the full path of a temporary copy, never relative to the current "
              "directory"),
]

FLOW_TITLE = "# General rules, part 2: the workflow, and talking to the user"
FLOW = [
    Departure("G4", "This file reaches", "This text reaches"),
    Departure("P4", "Forge's machine ids", "Soliton's machine ids"),
    # row 019-7 of plans/019-roles-and-tickets.md, an invention: a single ticket, and no issue by another way
    Departure("ST", 'and the whole final review.\n',
              'and the whole final review.\n\n**A ticket that the user asks for** is written by `/soliton:decompose`, a single '
              'one too, and nothing else creates an issue in a tracker, unless the user dictated its whole text or has it file '
              'the blocking themes of an audit, each after a yes to its text. `/soliton:report-bug` writes into `bugs/`, not '
              'into a tracker.\n'),
    Departure("ST", '(a large intent into parts, each a feature of its own)',
              '(a large intent into parts, each a feature of its own; or a single ticket)'),
    Departure("X13", "`/soliton:setup` (re-run to regenerate the config files)",
              "`/soliton:setup` (run it again to add what is missing)"),
    Departure("G2", "Each command is described in its own file under `.claude/commands/`.",
              "Each is a skill of this plugin: start it, and do not act it out."),
    Departure("G3", "to `<PLUGIN>/checklists/<gate>.md`",
              "to `<PLUGIN>/checklists/<gate>.md` and the project's part of it, "
              "`.claude/soliton/checklists/<gate>.local.md`"),
    Departure("G3", "to that gate's checklist", "to the project's part of that gate's checklist"),
    Departure("G3", "the project adjusts its checklist, or switches it off on the `**Gate**:` line",
              "the project adjusts its part, or switches the gate off on the `**Gate**:` line there"),
    # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
    Departure("SH", '(`<PLUGIN>/lib/storage-rules.md` → "Labels").\n',
              '(`<PLUGIN>/lib/storage-rules.md` → "Labels").\n- **What the user accepts stands last**: a plan, a '
              'list, a diagnosis, the words of a rule, whatever an answer accepts, stands whole in the last text '
              'of its turn, with the question under it in words. No tool call follows it: of a text before one the '
              'user may get only a short summary. So run and write first what has to be done, then show. Of '
              'something long that stands in a file: its path, and in the message what the answer decides. The '
              'question tool stays for a question that itself holds everything it decides. The rule binds the '
              'session that asks the user; a subagent, a runner among them, only hands its text on.\n'),
]

STATE_TITLE = "# General rules, part 3: records, compaction and commits"
STATE = [
    Departure("G9", "a Forge command is still running", "a Soliton skill is still running"),
    Departure("G9", "unless the command's full text appears after the summary (one that ends by saying that it was truncated "
                    "is not the full text), re-read it from "
                    "`.claude/commands/frg/<name>.md` at the project root",
              "unless the skill's full text appears after the summary (one that ends by saying that it was truncated is not "
              "the full text), load it again with the Skill tool "
              "(`soliton:<name>`, with the same arguments; `conduct` and `evaluate` are not loaded by the Skill tool: read "
              "`<PLUGIN>/skills/<name>/SKILL.md`)"),
    Departure("P4", "FORGE_CONTEXT_", "SOLITON_CONTEXT_"),
]
WRAPPER = [
    Departure("G1", "## Wrapper Mode\n",
              "## Wrapper Mode\n\nThis section holds only when the project's `CLAUDE.md` names a Source Root other than "
              "`.`. When it is `.` or not given, skip the section, its rules included.\n"),
    Departure("G1", "`{{SOURCE_ROOT}}/`", "the Source Root", 3),
    Departure("G1", "`{{SOURCE_ROOT}}/src/components/Button.tsx`", "`<Source Root>/src/components/Button.tsx`"),
]

# Section 5, "The text".
INTRO = ("This project uses Soliton: it has the folder `.claude/soliton/`. Below is part {} of 3 of the general rules "
         "that come with the Soliton plugin, its file `{}`. The project's own part is `CLAUDE.md` and "
         "`constitution.md`. The general rules add to it; where both speak about the same thing, the project's text "
         "holds. `<PLUGIN>`, here and in the plugin's files, is `{}`, and so is `${{CLAUDE_PLUGIN_ROOT}}` in a skill that "
         "you read as a file: write the path itself in commands and prompts. In a file of the project, a commit message or "
         "a report, write only the name of a plugin file, never this path.")  # GR1 of plans/010-review-pr-conduct.md: the words on the variable
LONGEST = 9500  # Claude Code takes 10,000 characters from one string of a hook
PLUGIN_PATH_LENGTH = 150

SESSION, SUBAGENT = "SessionStart", "SubagentStart"
NO_CLAUDE_MD = ("Explore", "Plan", "soliton:explorer")


def forges_sections():
    """Forge's rules file: what stands above its first section, and each section by its heading."""
    first, *rest = re.split(r"^(?=## )", read(forge_file(FORGES)), flags=re.M)
    return first, {text[len("## "):text.index("\n")]: text.rstrip("\n") for text in rest}


def sections(names):
    return "\n\n".join(forges_sections()[1][name] for name in names)


def template_lines():
    return read(forge_file(FORGES_TEMPLATE)).split("\n")


def lines_of(ranges):
    """Pieces of Forge's template, with an empty line between two."""
    lines = template_lines()
    return "\n\n".join("\n".join(lines[first - 1:last]) for first, last in ranges)


def wrapper_text():
    wizard = read(forge_file(".claude/commands/frg/setup-wizard.md")).split("\n")
    return "\n".join(wizard[WRAPPER_TEXT[0] - 1:WRAPPER_TEXT[1]])


def output_of(part, plugin=PLUGIN):
    """What the hook gives for a part: the paragraph, an empty line, the file as it stands."""
    name = PARTS[part]
    return INTRO.format(part, name, os.path.realpath(plugin)) + "\n\n" + read(os.path.join(plugin, "lib", name))


class TextsTest(unittest.TestCase):
    maxDiff = None

    def test_every_section_of_forges_goes_into_one_part(self):
        first, found = forges_sections()
        self.assertTrue(first.startswith(FORGES_HEAD))
        self.assertEqual(first.count("\n\n"), 2, "one paragraph above the first section")
        self.assertEqual(sorted(RULES_SECTIONS + FLOW_SECTIONS + STATE_SECTIONS), sorted(found))

    def test_part_1_is_forges(self):
        self.assertEqual(read(os.path.join(PLUGIN, "lib", PARTS["1"])),
                         RULES_TITLE + "\n\n" + port(sections(RULES_SECTIONS) + "\n", f"lib/{PARTS['1']}", RULES))

    def test_part_2_is_forges(self):
        self.assertEqual(read(os.path.join(PLUGIN, "lib", PARTS["2"])),
                         FLOW_TITLE + "\n\n" + port(sections(FLOW_SECTIONS) + "\n", f"lib/{PARTS['2']}", FLOW))

    def test_part_3_is_forges_with_the_wrapper_mode_and_the_commit_convention(self):
        wrapper, target = wrapper_text(), f"lib/{PARTS['3']}"
        self.assertEqual([wrapper.split("\n")[0], wrapper.split("\n")[-1][:3]], ["## Wrapper Mode", "4. "])
        self.assertEqual(template_lines()[WRAPPER_LINE - 1], "{{WRAPPER_MODE_SECTION}}")
        commits = lines_of(COMMIT_LINES)
        self.assertTrue(commits.startswith("## Commit Convention\n"))
        self.assertEqual(read(os.path.join(PLUGIN, target)), "\n\n".join([
            STATE_TITLE, port(sections(STATE_SECTIONS), target, STATE), port(wrapper, target, WRAPPER), port(commits, target)]) + "\n")

    def test_the_projects_template_is_forges_word_for_word(self):
        self.assertEqual(read(os.path.join(PLUGIN, TEMPLATE)), lines_of(PROJECT_LINES) + "\n")

    def test_the_template_has_forges_placeholders_and_the_general_part_none(self):
        placeholder = re.compile(r"\{\{\w+\}\}")
        forges = set(placeholder.findall("\n".join(template_lines()))) - {"{{WRAPPER_MODE_SECTION}}"}
        self.assertEqual(len(forges), 19)
        self.assertEqual(sorted(placeholder.findall(read(os.path.join(PLUGIN, TEMPLATE)))), sorted(forges))
        for name in PARTS.values():
            self.assertNotIn("{{", read(os.path.join(PLUGIN, "lib", name)), name)

    def test_every_skill_that_the_flow_names_is_there(self):
        flow = port(sections(["Workflow Commands"]), f"lib/{PARTS['2']}")
        named = set(re.findall(r"/soliton:([a-z-]+)", flow))
        self.assertEqual(len(named), 21)
        self.assertEqual([name for name in sorted(named) if not os.path.exists(os.path.join(PLUGIN, "skills", name))], [])

    def test_the_skills_that_the_skill_tool_does_not_load_are_named(self):
        """The case that plan 004 left to the ones that bring them. The session starts `decompose` itself since 018-2."""
        skills = os.path.join(PLUGIN, "skills")
        closed = {name for name in os.listdir(skills) if os.path.isfile(os.path.join(skills, name, "SKILL.md"))
                  and "\ndisable-model-invocation: true\n" in read(os.path.join(skills, name, "SKILL.md")).split("\n---\n", 1)[0] + "\n"}
        self.assertEqual(closed, {"conduct", "evaluate"})
        state = read(os.path.join(PLUGIN, "lib", PARTS["3"])).split("### After a Compaction\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("`conduct` and `evaluate` are not loaded by the Skill tool: read `<PLUGIN>/skills/<name>/SKILL.md`", state)

    def test_each_part_fits_into_one_string_of_a_hook(self):
        for part, name in PARTS.items():
            text = INTRO.format(part, name, "/" * PLUGIN_PATH_LENGTH) + "\n\n" + read(os.path.join(PLUGIN, "lib", name))
            self.assertLessEqual(len(text), LONGEST, name)


class ExplorerTest(unittest.TestCase):
    """The agent that Always 11 sends a wide search to: an invention, so the plan is what it is compared with. A
    later plan that changes the agent on purpose changes this test."""

    def test_the_agent_is_the_one_of_the_plan(self):
        plan = read(os.path.join(REPO, "plans", "004-general-part.md"))
        text = plan.split("### `soliton:explorer`\n", 1)[1].split("~~~~markdown\n", 1)[1].split("~~~~\n", 1)[0]
        self.assertTrue(text.startswith("---\nname: explorer\n"))
        self.assertEqual(read(os.path.join(PLUGIN, "agents", "explorer.md")), text)


class HookCase(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = os.path.realpath(temp.name)
        self.project = os.path.join(self.root, "project")
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        self.sessions = os.path.join(self.root, "sessions")
        self.session = os.path.join(self.sessions, "s1.jsonl")
        self.plugin = PLUGIN

    def own_plugin(self):
        """A copy of the hook and the parts, in a folder whose name a shell or a format string could trip over."""
        self.plugin = os.path.join(self.root, "a plugin {0}")
        shutil.copytree(os.path.join(PLUGIN, "hooks"), os.path.join(self.plugin, "hooks"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(self.plugin, "lib"))
        for name in PARTS.values():
            shutil.copy(os.path.join(PLUGIN, "lib", name), os.path.join(self.plugin, "lib"))
        return self.plugin

    def run_raw(self, raw, part="1", project_dir=None, run_in=REPO):
        """stdout of the hook. Every run must end with exit 0, say nothing on stderr and write nothing."""
        env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_PROJECT_DIR", "PYTHONDONTWRITEBYTECODE")}
        if project_dir:
            env["CLAUDE_PROJECT_DIR"] = project_dir
        hooks = os.path.join(self.plugin, "hooks")
        before = snapshot(self.root), snapshot(hooks)
        done = subprocess.run([sys.executable, os.path.join(hooks, "general-rules.py"), part], input=raw,
                              capture_output=True, env=env, cwd=run_in)
        self.assertEqual((done.returncode, done.stderr), (0, b""))
        self.assertEqual((snapshot(self.root), snapshot(hooks)), before)
        self.assertTrue(done.stdout.isascii())
        return done.stdout

    def start(self, event, part="1", project_dir=None, cwd=None, **fields):
        """The hook's answer to an event, or None when it is silent."""
        data = {"session_id": "s1", "transcript_path": self.session, "cwd": cwd or self.project,
                "hook_event_name": event, **fields}
        out = self.run_raw(json.dumps(data).encode(), part, None if cwd else project_dir or self.project)
        return json.loads(out) if out else None

    def session_start(self, source="startup", part="1", **fields):
        return self.start(SESSION, part, source=source, **fields)

    def subagent_start(self, kind="general-purpose", part="1", agent_id="a1", **fields):
        return self.start(SUBAGENT, part, agent_type=kind, agent_id=agent_id, **fields)

    def compacted_subagent(self, kind, part="1", **fields):
        """A subagent that has compacted itself: SessionStart, with its id and type and the session's transcript."""
        return self.session_start("compact", part, agent_type=kind, agent_id="a1", **fields)

    def assertGiven(self, output, part="1", event=SESSION):
        self.assertEqual(output, {"hookSpecificOutput": {"hookEventName": event,
                                                         "additionalContext": output_of(part, self.plugin)}})

    # Transcripts, with the rows that Claude Code 2.1.356 writes

    def held(self, *texts):
        return {"type": "attachment", "attachment": {"type": "hook_additional_context", "content": list(texts)}}

    BOUNDARY = {"type": "system", "subtype": "compact_boundary"}

    def transcript(self, *rows, agent=None):
        path = os.path.join(self.sessions, "s1", "subagents", f"agent-{agent}.jsonl") if agent else self.session
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.writelines((row if isinstance(row, str) else json.dumps(row)) + "\n" for row in rows)


class CasesTest(HookCase):
    """The cases of section 5, in their order."""

    def test_1_unreadable_input_and_other_events_are_silent(self):
        for raw in (b"", b"not json", b"\xff\xfe\xfa", b"[]", b"null", b"7", b"{}", b'{"hook_event_name": null}'):
            with self.subTest(raw=raw):
                self.assertEqual(self.run_raw(raw, project_dir=self.project), b"")
        for event in ("PreToolUse", "SubagentStop", "SessionEnd", ["SessionStart"]):
            with self.subTest(event=event):
                self.assertIsNone(self.start(event))

    def test_2_a_project_without_soliton_is_silent(self):
        os.rmdir(os.path.join(self.project, ".claude", "soliton"))
        self.assertIsNone(self.session_start())
        self.assertIsNone(self.subagent_start())
        self.assertIsNone(self.compacted_subagent("general-purpose"))

    def test_3_a_subagent_without_claude_md_and_a_fork_get_nothing_at_their_start(self):
        for kind in (*NO_CLAUDE_MD, "fork"):
            for part in PARTS:
                with self.subTest(kind=kind, part=part):
                    self.assertIsNone(self.subagent_start(kind, part))

    def test_3_a_subagent_without_claude_md_gets_nothing_after_it_compacted_itself(self):
        for kind in NO_CLAUDE_MD:
            for part in PARTS:
                with self.subTest(kind=kind, part=part):
                    self.assertIsNone(self.compacted_subagent(kind, part))

    def test_3_a_compacted_fork_gets_the_rules_that_it_had_inherited(self):
        self.assertGiven(self.compacted_subagent("fork"))

    def test_3_a_main_session_that_runs_as_such_an_agent_gets_the_rules(self):
        for source in ("startup", "compact"):
            for kind in (*NO_CLAUDE_MD, "fork"):
                with self.subTest(source=source, kind=kind):
                    self.assertGiven(self.session_start(source, agent_type=kind))

    def test_4_a_resumed_session_that_holds_the_part_is_silent(self):
        self.transcript(self.held(output_of("2"), output_of("3"), output_of("1")), {"type": "user"})
        for source in ("resume", "fork"):
            for part in PARTS:
                with self.subTest(source=source, part=part):
                    self.assertIsNone(self.session_start(source, part))

    def test_4_a_session_that_is_not_resumed_does_not_look(self):
        self.transcript(self.held(output_of("1")))
        for source in ("startup", "clear", "compact", None, ["resume"]):
            with self.subTest(source=source):
                self.assertGiven(self.session_start(source))

    def test_4_the_last_compaction_decides(self):
        rules = self.held(output_of("1"))
        self.transcript(rules, self.BOUNDARY)
        self.assertGiven(self.session_start("resume"))
        self.transcript(rules, self.BOUNDARY, rules, self.BOUNDARY, self.held(output_of("2")))
        self.assertGiven(self.session_start("resume"))
        self.transcript(self.BOUNDARY, rules)
        self.assertIsNone(self.session_start("resume"))

    def test_4_only_the_whole_output_as_a_hooks_context_counts(self):
        text = output_of("1")
        for label, row in (("the other part", self.held(output_of("2"))),
                           ("without its last character", self.held(text[:-1])),
                           ("the file without the paragraph", self.held(text.split("\n\n", 1)[1])),
                           ("another version's folder", self.held(text.replace(os.path.realpath(PLUGIN), "/old"))),
                           ("a message", {"type": "user", "message": {"content": [text]}}),
                           ("another attachment", {"attachment": {"type": "file", "content": [text]}})):
            with self.subTest(label):
                self.transcript(row)
                self.assertGiven(self.session_start("resume"))

    def test_4_a_transcript_that_cannot_be_read_never_costs_the_rules(self):
        self.assertGiven(self.session_start("resume"))
        for path in (None, 7.5, "", self.root, "\0"):
            with self.subTest(path=path):
                self.assertGiven(self.session_start("resume", transcript_path=path))
                self.assertGiven(self.subagent_start(transcript_path=path), event=SUBAGENT)
        odd = ("not json", "", "7", "[]", "null", {"attachment": []},
               {"attachment": {"type": "hook_additional_context"}},
               {"attachment": {"type": "hook_additional_context", "content": None}})
        self.transcript("[" * 200000)
        self.assertGiven(self.session_start("resume"))
        self.transcript(*odd)
        self.assertGiven(self.session_start("resume"))
        self.transcript(*odd, self.held(output_of("1")), *odd)
        self.assertIsNone(self.session_start("resume"))
        with open(self.session, "ab") as handle:
            handle.write(b"\xff\n")
        self.assertIsNone(self.session_start("resume"))

    def test_4_a_resumed_subagent_that_holds_the_part_is_silent(self):
        rules = self.held(*map(output_of, PARTS))
        for label, rows in (("compacted before", (rules, self.BOUNDARY, rules)), ("not compacted", (rules,))):
            self.transcript(*rows, agent="a1")
            for part in PARTS:
                with self.subTest(label, part=part):
                    self.assertIsNone(self.subagent_start(part=part))

    def test_4_a_subagent_that_does_not_hold_the_part_gets_it(self):
        rules = self.held(output_of("1"))
        self.transcript(rules, self.BOUNDARY, agent="a1")
        self.assertGiven(self.subagent_start(), event=SUBAGENT)
        # What the session or another subagent holds does not count.
        self.transcript(rules)
        self.transcript(rules, agent="a2")
        self.assertGiven(self.subagent_start(), event=SUBAGENT)
        for agent_id in ("a3", "", None):
            self.assertGiven(self.subagent_start(agent_id=agent_id), event=SUBAGENT)
        self.assertGiven(self.start(SUBAGENT), event=SUBAGENT)

    def test_5_the_part_is_given(self):
        for part in PARTS:
            for source in ("startup", "resume", "clear", "compact"):
                with self.subTest(part=part, source=source):
                    self.assertGiven(self.session_start(source, part), part)
            for kind in ("general-purpose", "soliton:engineer", "a-project-agent", None, ["Explore"]):
                with self.subTest(part=part, kind=kind):
                    self.assertGiven(self.subagent_start(kind, part), part, SUBAGENT)
                    self.assertGiven(self.compacted_subagent(kind, part), part)

    def test_5_the_text_arrives_byte_for_byte_with_the_folder_of_this_plugin(self):
        plugin = self.own_plugin()
        text = "\ufeffОдин — “two” 🎨\u2028\r\n{plugin} {} %s\n\n  end"
        with open(os.path.join(plugin, "lib", PARTS["1"]), "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        output = self.session_start()
        self.assertGiven(output)
        given = output["hookSpecificOutput"]["additionalContext"]
        self.assertTrue(given.endswith(f"\n\n{text}"))
        self.assertIn(f"is `{plugin}`, and so is `${{CLAUDE_PLUGIN_ROOT}}` in a skill that you read as a file: write the path itself in commands and prompts.", given)

    def test_5_the_folder_is_the_real_one(self):
        plugin = self.own_plugin()
        self.plugin = os.path.join(self.root, "a link")
        os.symlink(plugin, self.plugin)
        self.assertIn(f"is `{plugin}`, and", self.session_start()["hookSpecificOutput"]["additionalContext"])

    def test_6_an_error_is_told_to_a_session_and_not_to_a_subagent(self):
        path = os.path.join(self.own_plugin(), "lib", PARTS["2"])
        os.remove(path)
        told = {"systemMessage": "Soliton: part 2 of the general rules could not be loaded (FileNotFoundError: [Errno 2] "
                                 f"No such file or directory: '{path}'). This session works without it."}
        for source in ("startup", "resume", "compact"):
            self.assertEqual(self.session_start(source, "2"), told)
        self.assertIsNone(self.subagent_start(part="2"))
        self.assertIsNone(self.start(SUBAGENT, "2"))
        self.assertIsNone(self.compacted_subagent("general-purpose", "2"))
        self.assertGiven(self.session_start())


class ProjectFolderTest(HookCase):
    """The search is that of the mixing hook; tests/test_mix_layer.py has all its cases."""

    def setUp(self):
        super().setUp()
        self.sub = os.path.join(self.project, "packages", "web")
        os.makedirs(self.sub)

    def test_found_from_a_subfolder_of_the_repository(self):
        os.makedirs(os.path.join(self.project, ".git"))
        self.assertGiven(self.session_start(project_dir=self.sub))
        self.assertGiven(self.session_start(cwd=self.sub))

    def test_the_search_stops_at_the_top_of_the_repository(self):
        os.makedirs(os.path.join(self.sub, ".git"))
        self.assertIsNone(self.session_start(project_dir=self.sub))
        self.assertIsNone(self.session_start(cwd=self.sub))

    def test_outside_a_repository_only_the_starting_folder_counts(self):
        self.assertIsNone(self.session_start(project_dir=self.sub))
        self.assertGiven(self.session_start(project_dir=self.project))

    def test_the_variable_goes_before_the_cwd_and_without_both_it_is_silent(self):
        data = {"hook_event_name": SESSION, "source": "startup", "cwd": self.project}
        self.assertEqual(self.run_raw(json.dumps(data).encode(), project_dir=self.root), b"")
        del data["cwd"]
        self.assertEqual(self.run_raw(json.dumps(data).encode(), run_in=self.project), b"")


if __name__ == "__main__":
    unittest.main()
