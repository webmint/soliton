"""The skill implement, the agent code-reviewer and the preset `code-review` are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of its section 6 (I1 to I6, `code-reviewer`), listed here. In
place of I2 stands the line on the general rules of plans/004-general-part.md, section 4, and the first point of I4
stands before it, as in plans/005-fix.md (FX1): without the folder the hook that brings the rules is silent by design.
IM1 to IM5a are that plan's, section 5; IM6 is plans/007-plan-breakdown.md's: two agents more, and with them the message
is worded so that it holds for Soliton's agents that take no task; IM7 is plans/008-review-verify-finalize.md's, one
agent more.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, FORGE, GATE, MODELS, PLUGIN, SKILL_LINE, Departure, check, port, read

AGAIN = "then run `/soliton:implement` with the same arguments again."
NOT_SET_UP = ("First of all: when the project has no folder `.claude/soliton/`, STOP: \"This project is not set up for "
              f"Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, {AGAIN}\" Autonomous mode: return "
              "`blocked` with `blockers: STOP 4 (not set up for Soliton)`.")
RULES_LINE = ("The general rules of Soliton hold for the whole run. A hook puts them into your context at the start of a "
              "session, as \"General rules, part 1\" and \"part 2\". If they are not there, the plugin's hooks did not "
              "run: tell the user so, and read `${CLAUDE_PLUGIN_ROOT}/lib/_session-rules.md` and "
              "`${CLAUDE_PLUGIN_ROOT}/lib/_session-flow.md` now. If you may not read them, stop.")
# In `fix` too: "both parts" are the two step files, but the general rules, which stand before it here, have two parts.
READ_AGAIN = ("After a compaction, read both parts again (`_source-repo.md` in wrapper mode only) before the next step.",
              "After a compaction, read `_implement-pipeline.md` again, and in wrapper mode `_source-repo.md`, before the "
              "next step.")
IMPLEMENT = [
    Departure("I4, I1, general rules", "## Shared Steps\n\n",
              f"## Shared Steps\n\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n"),
    Departure("I3", "`<AGENT>` the task's agent;",
              "`<AGENT>` the task's agent, launched as 3.1 says, with its layer line;"),
    Departure("P4", "from before 1.70.8", "from before Forge 1.70.8"),
    Departure(
        "I4, IM1 to IM8",
        "5. Every queued task's \"Agent\" has a file in `.claude/agents/`; otherwise STOP with: \"Task [N] names agent "
        f"`[name]`, which is not in `.claude/agents/`. Correct the task's Agent field, {AGAIN}\" Autonomous mode: return "
        "`blocked` with `blockers: STOP 4 (agent [name] missing)`.\n",
        "5. Every queued task can be launched. Check in this order, and STOP at the first that fails:\n"
        "   - the task's \"Agent\" is `soliton:engineer`, `soliton:qa-engineer`, `soliton:runtime-debugger`, "
        "`soliton:architect`, `soliton:security-reviewer`, `soliton:performance-analyst`, `soliton:api-designer` or "
        "`soliton:design-auditor`, or has a file in `.claude/agents/`; otherwise: \"Task [N] names agent `[name]`, which is neither in `.claude/agents/` nor one of "
        f"Soliton's agents for tasks. Correct the task's Agent field, {AGAIN}\"\n"
        "   - only `soliton:engineer` and `soliton:qa-engineer` have a layer; otherwise: \"Task [N] gives agent `[name]` "
        "a layer, but only `soliton:engineer` and `soliton:qa-engineer` take one. Correct the task's Agent field, "
        f"{AGAIN}\"\n"
        "   - its layer has the file `.claude/soliton/agents/<name>.local.md` and is one for this agent: `testing` for "
        "`soliton:qa-engineer`, any but `code-review` and `testing` for `soliton:engineer`; otherwise: \"Task [N] names "
        "layer `[name]`, which is no layer for that agent in `.claude/soliton/agents/`. Correct the task's Agent field "
        f"or add the layer, {AGAIN}\"\n"
        "   - when `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`: `soliton:engineer` "
        "has a layer in every queued task, and there is a layer `code-review`; otherwise: \"Task [N] gives "
        "`soliton:engineer` no layer, and this project has some: [names, without `code-review` and `testing`]. Correct "
        f"the task's Agent field, {AGAIN}\" or \"This project has layers but none for the review: "
        f"`.claude/soliton/agents/code-review.local.md` is missing. Add the layer, {AGAIN}\"\n"
        "   - when `.claude/soliton/agents/` holds a layer other than `code-review`: `soliton:qa-engineer` has the layer "
        "`testing` in every queued task that names it; otherwise: \"Task [N] gives `soliton:qa-engineer` no layer, and "
        "this project has layers. Write `soliton:qa-engineer (Layer: testing)` into the task's Agent field, "
        f"{AGAIN}\"\n\n"
        "   Autonomous mode: return `blocked` with `blockers: STOP 4 (agent [name] missing)` or `(layer [name] "
        "missing)`.\n"),
    Departure("I5", "or \"trivial\" work. You are the orchestrator: you delegate, verify, and coordinate; agents write "
                    "the code.\n",
              "or \"trivial\" work. You are the orchestrator: you delegate, verify, and coordinate; agents write the "
              "code.\n\nAn Agent field `<agent> (Layer: <name>)`: launch `<agent>`, and make `Layer: <name>` the first "
              "line of the prompt, before the text below. Do the same in every repair of this task. Never write, quote "
              "or sum up the layer yourself: the plugin adds it.\n"),
    Departure("IM5a", READ_AGAIN[0], READ_AGAIN[1]),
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
            Departure("GA2", "before giving any feedback\n",
                      f"before giving any feedback; a check you run (type check, lint, tests) goes through {GATE}\n"),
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
