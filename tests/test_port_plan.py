"""The skill plan and the agents architect-lens and security-reviewer are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/007-plan-breakdown.md, sections 5 and 6 (PN1, PN2, one
place of P4, AR2 to AR7, SE1 to SE3) and the clause that plans/012-checks-through-gate.md asks for (GA5, GA6), listed here.
That the Architect lens is an agent of its own is an invention: its body is the architect's, its description is new.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, GATE, MODELS, PLUGIN, SKILL_LINE, Departure, check, forge_file, read
from tests.test_port_implement import RULES_LINE

SKILL = "skills/plan/SKILL.md"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:plan` with the "
              "same arguments again.\"")
PLAN = [
    Departure("V13", "A change spec (`**Type**: change`, from before 1.82.0) has", "A change spec (`**Type**: change`) has"),
    Departure("PN1", "\n## Prerequisites\n", f"\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n## Prerequisites\n"),
    Departure("P4", "gated before 1.37.1", "gated before Forge 1.37.1"),
    Departure("PN2", "The old approval and gate report lapse.\n",
              "The old approval and gate report lapse.\n"
              "4. When the plan-gate runs its QA lens (the gate is on, the spec is not structural) and "
              "`.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds `testing` as well; "
              "otherwise STOP: \"This project has layers, but none for the tests: "
              "`.claude/soliton/agents/testing.local.md` is missing, and the review of the plan needs it. Add it, then run "
              "`/soliton:plan` with the same arguments again.\" Autonomous mode: return `blocked` with `blockers: STOP 4 "
              "(layer testing missing)`.\n"),
    # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
    Departure("SH", 'runner: its "Conductor Mode"). With the gate result, tell the user in words the plan\'s path, the '
              'supporting ',
              'runner: its "Conductor Mode"). The message that opens the approval and ends with the first item '
              "also holds, in words, the plan's path, the supporting "),
]

ARCHITECT, SECURITY = (f".claude/templates/agents/{name}.template.md" for name in ("architect", "security-reviewer"))
LENS, REVIEWER = "agents/architect-lens.md", "agents/security-reviewer.md"
PATHS = 'The project\'s source folders are in `CLAUDE.md` → "Project Structure", below the Source Root it names.'
OVERVIEW = '`CLAUDE.md` → "Project Overview"'
THE_PROJECTS = 'the project\'s (`CLAUDE.md` → "Architecture")'
# The body of `architect`, the agent for tasks, too (tests/test_port_breakdown.py).
ARCHITECTS_BODY = [
    Departure("AR3", "specializing in {{FRAMEWORK}} development with {{LANGUAGE}}. Your primary workspace covers the "
                     "core/backend layers of the application.\n",
              f"specializing in development with the project's framework and language ({OVERVIEW}). Your primary workspace "
              f"covers the core/backend layers of the application.\n\n{AGENT_LINE}\n"),
    Departure("AR4", "- **Architecture**: {{ARCHITECTURE}}\n", f"- **Architecture**: {THE_PROJECTS}\n"),
    Departure("AR4", "- **Language**: {{LANGUAGE}} with strict typing\n",
              f"- **Language**: the project's ({OVERVIEW}), with strict typing\n"),
    Departure("AR4", "- **Error Handling**: {{ERROR_HANDLING}}\n", f"- **Error Handling**: {THE_PROJECTS}\n"),
    Departure("AR4", "- **API Layer**: {{API_LAYER}}\n", f"- **API Layer**: {THE_PROJECTS}\n"),
    Departure("AR4", "- **Testing**: {{TESTING}}\n",
              '- **Testing**: the project\'s (`constitution.md` → "Testing Requirements")\n'),
    Departure("AR5", "{{PROJECT_PATHS}}", PATHS),
    Departure("AR6", "- Use {{ERROR_HANDLING}} pattern consistently\n",
              "- Use the project's error-handling pattern consistently\n"),
    Departure("AR7", "{{TYPE_SAFETY_RULES}}", 'the rules of `constitution.md` → "Type Safety"'),
    Departure("GA5", "1. Always read files before modifying them\n",
              f"1. Always read files before modifying them; a check you run (type check, lint, tests) goes through {GATE}\n"),
]
DESCRIPTION = re.compile(r'^description: ".*"$', re.M)
ARCHITECT_LENS = [
    Departure("section 6", "name: architect\n", "name: architect-lens\n"),
    Departure("section 6", DESCRIPTION.search(read(forge_file(ARCHITECT))).group(),
              'description: "The architect as a reviewer, on Sonnet: the Architect lens of Soliton\'s plan-gate. The skill '
              '`plan` launches it with a complete prompt of its own. Not for a task of the user\'s or for a design '
              'question."'),
    Departure("AR2", "model: {{MODEL_THINK}}\n", f"model: {MODELS['do']}\n"),
    *ARCHITECTS_BODY,
]
SECURITY_REVIEWER = [
    Departure("SE1", "model: {{MODEL_THINK}}\n", f"model: {MODELS['think']}\n"),
    Departure("SE2", "application security for {{FRAMEWORK}} with {{LANGUAGE}}.\n",
              f"application security for the project's framework and language ({OVERVIEW}).\n\n{AGENT_LINE}\n"),
    Departure("SE3", "{{PROJECT_PATHS}}", PATHS),
    Departure("GA6", "and what the prompt asks for, not the form above\n",
              "and what the prompt asks for, not the form above. A check you run (type check, lint, tests) goes through "
              f"{GATE}\n"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/plan.md", SKILL, PLAN)

    def test_the_head_is_the_one_of_specify(self):
        def head(name):
            text = read(os.path.join(PLUGIN, "skills", name, "SKILL.md"))
            start = text.index("When the project has no folder `.claude/soliton/`")
            return text[start:text.index("\n## ", start)].replace(f"/soliton:{name}", "/soliton:<name>")
        self.assertEqual(head("plan"), head("specify"))

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        for skill in (SKILL, "skills/implement/SKILL.md"):
            self.assertEqual([line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                              if line.startswith("The general rules of Soliton hold")], [RULES_LINE], skill)


class AgentsTest(unittest.TestCase):
    maxDiff = None

    def test_the_lens_is_forges_architect(self):
        check(ARCHITECT, LENS, ARCHITECT_LENS)

    def test_the_security_reviewer_is_forges(self):
        check(SECURITY, REVIEWER, SECURITY_REVIEWER)

    def test_no_placeholder_is_left_and_tools_and_effort_are_forges(self):
        for source, agent in ((ARCHITECT, LENS), (SECURITY, REVIEWER)):
            with self.subTest(agent):
                text = read(os.path.join(PLUGIN, agent))
                self.assertNotIn("{{", text)
                for field in ("tools", "effort"):
                    line = re.compile(rf"^{field}: .*$", re.M)
                    self.assertEqual(line.findall(text)[0], line.findall(read(forge_file(source)))[0])

    def test_the_lens_has_the_engineers_rules_on_reuse_and_comments(self):
        """Forge's tests/templates/test_agent_shared_rules.py: the short rules are the same words in every agent."""
        def rule(name, agent):
            found = re.findall(rf"^\d+\. \*\*{name}\*\*: (.*)$", read(os.path.join(PLUGIN, agent)), re.M)
            self.assertEqual(len(found), 1, f"{agent}: {name}")
            return found[0]
        for name in ("Reuse check", "Comments"):
            self.assertEqual(rule(name, LENS), rule(name, "agents/engineer.md"))

    def test_the_script_for_checks_is_named_where_a_review_keeps_it(self):
        """In a review the checklist replaces the lens's workflow, its output format and the rules on writing code."""
        text = read(os.path.join(PLUGIN, LENS))
        self.assertIn("replace the workflow, the output format and the rules on writing code below", text)
        self.assertIn(GATE, text.split("\n## Rules\n", 1)[1])

    def test_the_named_sections_of_the_constitution_exist(self):
        headings = re.findall(r"^#+ (?:[\d.]+ )?(.+?)(?: \[.*\])?$",
                              read(os.path.join(PLUGIN, "templates", "constitution.project.md")), re.M)
        named = re.findall(r'`constitution\.md` → "([^"]+)"', read(os.path.join(PLUGIN, LENS)))
        self.assertEqual(sorted(named), ["Testing Requirements", "Type Safety"])
        self.assertLessEqual(set(named), set(headings))

    def test_the_gate_and_its_checklist_name_the_three_lenses(self):
        gate = read(os.path.join(PLUGIN, "lib", "_independent-gate.md"))
        row = re.search(r"^\| plan-gate \|.*$", gate, re.M).group()
        runs = re.search(r"^\*\*Runs\*\*:.*$", read(os.path.join(PLUGIN, "checklists", "plan-gate.md")), re.M).group()
        for agent, lens in (("architect-lens", "Architect"), ("security-reviewer", "Security"), ("qa-engineer", "QA")):
            self.assertTrue(os.path.isfile(os.path.join(PLUGIN, "agents", f"{agent}.md")), agent)
            for text in (row, runs):
                self.assertIn(f"`soliton:{agent}` ({lens} lens", text)


if __name__ == "__main__":
    unittest.main()
