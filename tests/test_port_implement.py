"""The skill implement, the agent code-reviewer and the preset `code-review` are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of its section 6 (I1 to I6, `code-reviewer`), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, FORGE, MODELS, PLUGIN, SKILL_LINE, Departure, check, port, read

AGAIN = "then run `/soliton:implement` with the same arguments again."
IMPLEMENT = [
    Departure("I1", "## Shared Steps\n\n", f"## Shared Steps\n\n{SKILL_LINE}\n\n"),
    Departure("I2", "`<RECORD>` yes.\n",
              "`<RECORD>` yes. Read `${CLAUDE_PLUGIN_ROOT}/lib/_session-rules.md` now as well: it holds for the whole "
              "run.\n"),
    Departure("I2", "read both parts again (", "read these parts again ("),
    Departure("I3", "`<AGENT>` the task's agent;",
              "`<AGENT>` the task's agent, launched as 3.1 says, with its layer line;"),
    Departure("P4", "from before 1.70.8", "from before Forge 1.70.8"),
    Departure(
        "I4",
        "5. Every queued task's \"Agent\" has a file in `.claude/agents/`; otherwise STOP with: \"Task [N] names agent "
        f"`[name]`, which is not in `.claude/agents/`. Correct the task's Agent field, {AGAIN}\" Autonomous mode: return "
        "`blocked` with `blockers: STOP 4 (agent [name] missing)`.\n",
        "5. Every queued task can be launched. Check in this order, and STOP at the first that fails:\n"
        "   - the project has the folder `.claude/soliton/`; otherwise: \"This project is not set up for Soliton: there "
        f"is no `.claude/soliton/`. See the plugin's README, {AGAIN}\"\n"
        "   - the task's \"Agent\" is `soliton:engineer` or has a file in `.claude/agents/`; otherwise: \"Task [N] names "
        "agent `[name]`, which is neither Soliton's nor in `.claude/agents/`. Correct the task's Agent field, "
        f"{AGAIN}\"\n"
        "   - only `soliton:engineer` has a layer; otherwise: \"Task [N] gives agent `[name]` a layer, but only "
        f"`soliton:engineer` takes one. Correct the task's Agent field, {AGAIN}\"\n"
        "   - its layer has the file `.claude/soliton/agents/<name>.local.md` and is not `code-review`; otherwise: "
        "\"Task [N] names layer `[name]`, which is no layer for an engineer in `.claude/soliton/agents/`. Correct the "
        f"task's Agent field or add the layer, {AGAIN}\"\n"
        "   - when `.claude/soliton/agents/` holds a layer other than `code-review`: `soliton:engineer` has a layer in "
        "every queued task, and there is a layer `code-review`; otherwise: \"Task [N] gives `soliton:engineer` no "
        f"layer, and this project has some: [names]. Correct the task's Agent field, {AGAIN}\" or \"This project has "
        "layers but none for the review: `.claude/soliton/agents/code-review.local.md` is missing. Add the layer, "
        f"{AGAIN}\"\n\n"
        "   Autonomous mode: return `blocked` with `blockers: STOP 4 (agent [name] missing)`, `(layer [name] missing)` "
        "or `(not set up for Soliton)`.\n"),
    Departure("I5", "or \"trivial\" work. You are the orchestrator: you delegate, verify, and coordinate; agents write "
                    "the code.\n",
              "or \"trivial\" work. You are the orchestrator: you delegate, verify, and coordinate; agents write the "
              "code.\n\nAn Agent field `<agent> (Layer: <name>)`: launch `<agent>`, and make `Layer: <name>` the first "
              "line of the prompt, before the text below. Do the same in every repair of this task. Never write, quote "
              "or sum up the layer yourself: the plugin adds it.\n"),
    Departure("I6", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"'),
]

SOURCE = ".claude/templates/agents/code-reviewer.template.md"
REVIEWER = "agents/code-reviewer.md"
PRESET = "layers/code-review.md"
LAYER_LINE = 'In a project with layers, the first line of its prompt is `Layer: code-review`.'
TYPES = "### 3. Type Safety\n"
EXPERTISE = " with expertise in {{FRAMEWORK}}, {{LANGUAGE}}, and {{ARCHITECTURE}}."


def between(text, first, following):
    """The piece of text from its line `first` up to the line `following`."""
    start = text.index(f"\n{first}") + 1
    return text[start:text.index(f"\n{following}", start) + 1]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/implement.md", "skills/implement/SKILL.md", IMPLEMENT)


class ReviewerTest(unittest.TestCase):
    """The template divided as section 6 of the plan says: a line with a stack placeholder in the layer, the rest in
    the base."""
    maxDiff = None

    def setUp(self):
        self.source = read(os.path.join(FORGE, SOURCE))
        self.stack = between(self.source, "## Core Expertise\n", "## Review Checklist\n")

    def test_the_base_is_forges_reviewer_without_the_stack(self):
        engineer = read(os.path.join(PLUGIN, "agents", "engineer.md"))
        section_missing = re.search(r"^When the first line of your prompt is .*$", engineer, re.M).group()
        check(SOURCE, REVIEWER, [
            Departure("P14", "model: {{MODEL_VERIFY}}\n", f"model: {MODELS['verify']}\n"),
            Departure("description", "before commits/PRs.\\n\\nExamples:",
                      f"before commits/PRs. {LAYER_LINE}\\n\\nExamples:"),
            Departure("line 9", f"You are a senior code reviewer{EXPERTISE}\n",
                      f"You are a senior code reviewer.\n\n{section_missing}\n\n{AGENT_LINE}\n"),
            Departure("lines 11-20", self.stack, ""),
            Departure("line 39", TYPES + "{{TYPE_SAFETY_RULES}}\n",
                      TYPES + "- The type rules of the project layer, when there is one; else those of "
                              "`constitution.md`\n"),
        ])

    def test_the_preset_holds_the_stack(self):
        self.assertEqual(read(os.path.join(PLUGIN, PRESET)),
                         "# Code review\n\nExpertise in {{FRAMEWORK}}, {{LANGUAGE}}, and {{ARCHITECTURE}}.\n\n"
                         + port(self.stack, PRESET) + TYPES + "{{TYPE_SAFETY_RULES}}\n")

    def test_every_placeholder_of_forge_stands_only_in_the_preset(self):
        placeholders = set(re.findall(r"\{\{(.*?)\}\}", self.source)) - {"MODEL_VERIFY"}
        self.assertEqual(set(re.findall(r"\{\{(.*?)\}\}", read(os.path.join(PLUGIN, PRESET)))), placeholders)
        self.assertNotIn("{{", read(os.path.join(PLUGIN, REVIEWER)))


if __name__ == "__main__":
    unittest.main()
