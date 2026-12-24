"""The skill fix, the agents qa-engineer, tech-writer and runtime-debugger and the preset `testing` are Forge's, ported by
the rules of plans/003-first-skills.md, section 5, with the departures of plans/005-fix.md, sections 5 and 7, and of
plans/012-checks-through-gate.md, section 5 (GS3), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, FORGE, GATE, MODELS, PLUGIN, SKILL_LINE, Departure, check, port, read
from tests.test_port_implement import READ_AGAIN, RULES_LINE, between

AGAIN = "then run `/soliton:fix` with the same arguments again."
FIX = [
    Departure("FX1, P5, FX2", "## Shared Steps\n\n",
              "## Shared Steps\n\nFirst of all: when the project has no folder `.claude/soliton/`, STOP: \"This project "
              "is not set up for Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, "
              f"{AGAIN}\" Autonomous mode: return `blocked` with `blockers: STOP 4 (not set up for Soliton)`.\n\n"
              f"{SKILL_LINE}\n\n{RULES_LINE}\n\n"),
    Departure("FX3", "`<AGENT>` the agent 2.3 selected;",
              "`<AGENT>` the agent 2.3 selected, launched as 4.1 says, with its layer line;"),
    Departure("FX4", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"'),
    Departure("FX5", "stops the run before the diagnosis; Phase 3 runs it again.\n",
              "stops the run before the diagnosis; Phase 3 runs it again.\n"
              "5. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two "
              "as well; otherwise STOP: \"This project has layers, but none for [the review | the tests | the review and "
              "the tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add "
              f"what is missing, {AGAIN}\" Autonomous mode: return `blocked` with `blockers: STOP 4 (layer [name] "
              "missing)`.\n"),
    Departure("FX6", "Launch the **runtime-debugger** agent with the bug description (not installed: trace the error "
                     "yourself)",
              "Launch the **`soliton:runtime-debugger`** agent with the bug description"),
    Departure("FX7", "**Fix agent**: [selected agent name]",
              "**Fix agent**: [selected agent name, with its layer: soliton:engineer (Layer: frontend)]"),
    Departure("FX8", "You are the orchestrator — delegate the fix, do not write implementation code yourself.\n",
              "You are the orchestrator — delegate the fix, do not write implementation code yourself.\n\n"
              "A fix agent `<agent> (Layer: <name>)`: launch `<agent>`, and make `Layer: <name>` the first line of the "
              "prompt, before the text below. Do the same in every repair of this fix. Never write, quote or sum up the "
              "layer yourself: the plugin adds it.\n"),
    Departure("FX9", "Launch the **qa-engineer** agent as",
              "Launch the **`soliton:qa-engineer`** agent, with `Layer: testing` as the first line of its prompt when the "
              "project has that layer, as"),
    Departure("FX10", "Launch the **tech-writer** agent (not installed: a `general-purpose` agent) with this prompt:",
              "Launch the **`soliton:tech-writer`** agent with this prompt:"),
    Departure("FX11", "Follow the **Commit Convention** section in CLAUDE.md (format and attribution rules).",
              'Follow `_session-rules.md` → "Commit Convention" and `CLAUDE.md` → "Attribution".'),
    Departure("FX11", "following the **Commit Convention** in CLAUDE.md:",
              'following `_session-rules.md` → "Commit Convention" and `CLAUDE.md` → "Attribution":'),
    Departure("FX12", *READ_AGAIN),
]

TEMPLATES = ".claude/templates/agents"
QA, WRITER, DEBUGGER = "agents/qa-engineer.md", "agents/tech-writer.md", "agents/runtime-debugger.md"
PRESET = "layers/testing.md"
STACK = {"FRAMEWORK", "LANGUAGE", "TESTING", "PROJECT_PATHS"}

TECH_WRITER = [
    Departure("TW1", "model: sonnet\n", f"model: {MODELS['verify']}\n"),
    Departure("TW2", "what to do with a document in free form.\n",
              f"what to do with a document in free form.\n\n{AGENT_LINE}\n"),
    Departure("TW3", "{{PROJECT_PATHS}}",
              "The project's source folders are in `CLAUDE.md` → \"Project Structure\", below the Source Root it names."),
    Departure("GS3", "wrong docs are worse than no docs\n",
              f"wrong docs are worse than no docs; a check you run (type check, lint, tests) goes through {GATE}\n"),
]

RUNTIME_DEBUGGER = [
    Departure("RD1", "model: {{MODEL_DO}}\n", f"model: {MODELS['do']}\n"),
    Departure("RD2", "deep expertise in {{FRAMEWORK}}, {{LANGUAGE}}, and browser/server debugging",
              "deep expertise in the project's framework and language (`CLAUDE.md` → \"Project Overview\") and in "
              "browser/server debugging"),
    Departure("RD3", "in a running application.\n", f"in a running application.\n\n{AGENT_LINE}\n"),
    Departure("GA4", "for server logs, linting, building, verification\n",
              f"for server logs, linting, building, verification; type checks, lint, builds and tests through {GATE}\n"),
]

# plans/012-checks-through-gate.md, section 6: the agents that have Bash and do not name the script -> the reason.
_REVIEWER = ("its prompt holds the whole task, no prompt of the plugin asks it for a type check, a lint, a build or a test, "
             "and the intent check forbids builds and tests")
NO_GATE = {
    "explorer.md": "only searches",
    "independent-reviewer.md": _REVIEWER,
    "independent-reviewer-opus.md": _REVIEWER,
}


def template(agent):
    """The path in Forge of the template of a plugin's agent."""
    return f"{TEMPLATES}/{os.path.basename(agent)[:-len('.md')]}.template.md"


def rule(pattern, path):
    found = re.findall(rf"^\d+\. \*\*{pattern}\*\*: (.*)$", read(path), re.M)
    if len(found) != 1:
        raise AssertionError(f"{path}: {len(found)} rules named {pattern}")
    return found[0]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/fix.md", "skills/fix/SKILL.md", FIX)


class QaEngineerTest(unittest.TestCase):
    """The template divided as section 7 of the plan says: a line with a stack placeholder in the layer, the rest in the
    base."""
    maxDiff = None

    def setUp(self):
        self.source = read(os.path.join(FORGE, template(QA)))
        self.stack = between(self.source, "## Core Expertise\n", "## What You Are Asked For\n")

    def test_the_base_is_forges_without_the_stack(self):
        engineer = read(os.path.join(PLUGIN, "agents", "engineer.md"))
        section_missing = re.search(r"^When the first line of your prompt is .*$", engineer, re.M).group()
        check(template(QA), QA, [
            Departure("P14", "model: {{MODEL_VERIFY}}\n", f"model: {MODELS['verify']}\n"),
            Departure("QA1", "and diagnosing test failures.\\n\\nExamples:",
                      "and diagnosing test failures. In a project with layers, the first line of its prompt is "
                      "`Layer: testing`.\\n\\nExamples:"),
            Departure("QA2, QA3", "You are an expert QA engineer specializing in {{FRAMEWORK}} with {{LANGUAGE}}.\n",
                      f"You are an expert QA engineer.\n\n{section_missing}\n\n{AGENT_LINE}\n"),
            Departure("lines 11-20", self.stack, ""),
            Departure("GA3", "unrun tests don't count\n",
                      f"unrun tests don't count; every test run and type check goes through {GATE}\n"),
            Departure("plan 008, section 5", "so `ac-verifier` and", "so `soliton:ac-verifier` and"),
        ])

    def test_the_preset_holds_the_stack(self):
        self.assertEqual(read(os.path.join(PLUGIN, PRESET)),
                         "# Testing\n\nSpecializing in {{FRAMEWORK}} with {{LANGUAGE}}.\n\n"
                         + port(self.stack, PRESET).rstrip("\n") + "\n")

    def test_the_preset_has_the_four_placeholders(self):
        self.assertEqual(set(re.findall(r"\{\{(.*?)\}\}", read(os.path.join(PLUGIN, PRESET)))), STACK)

    def test_the_comment_rule_is_the_engineers(self):
        self.assertEqual(rule("Comments", os.path.join(PLUGIN, QA)),
                         rule("Comments", os.path.join(PLUGIN, "agents", "engineer.md")))


class AgentsTest(unittest.TestCase):
    maxDiff = None

    def test_the_writer_is_forges(self):
        check(template(WRITER), WRITER, TECH_WRITER)

    def test_the_debugger_is_forges(self):
        check(template(DEBUGGER), DEBUGGER, RUNTIME_DEBUGGER)

    def test_every_agent_that_runs_checks_names_the_gate(self):
        """Every agent that has Bash, by its `tools` or because it lists none, names the script once or is in NO_GATE."""
        with_bash = set()
        for name in sorted(os.listdir(os.path.join(PLUGIN, "agents"))):
            text = read(os.path.join(PLUGIN, "agents", name))
            tools = re.search(r"^tools:(.*)$", text.split("\n---\n", 1)[0], re.M)
            if tools:
                self.assertRegex(tools.group(1), r"^ \w", f"{name}: a form of `tools` that this test does not read")
                if not re.search(r"\bBash\b", tools.group(1)):
                    continue
            with_bash.add(name)
            with self.subTest(name):
                self.assertEqual(text.count(GATE), 0 if name in NO_GATE else 1)
        self.assertEqual(set(NO_GATE) - with_bash, set())

    def test_no_placeholder_is_left_and_tools_and_effort_are_forges(self):
        for agent in (QA, WRITER, DEBUGGER):
            with self.subTest(agent):
                text = read(os.path.join(PLUGIN, agent))
                self.assertNotIn("{{", text)
                for field in ("tools", "effort"):
                    line = re.compile(rf"^{field}: .*$", re.M)
                    self.assertEqual(line.findall(text)[0], line.findall(read(os.path.join(FORGE, template(agent))))[0])


if __name__ == "__main__":
    unittest.main()
