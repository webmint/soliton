"""The skill decompose is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/015-decompose.md, section 4, listed here. Its step files _decompose-parts and _decompose-tracker stand in
test_port_spec_lib.py; here is what the skill, the first of them and the skill research say of each other.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, read
from tests.test_port_review import head

SKILL, PARTS = "skills/decompose/SKILL.md", "lib/_decompose-parts.md"
DECOMPOSE = [
    Departure("H", "## PHASE 1: Load Context\n", f"{head('decompose')}## PHASE 1: Load Context\n"),
    Departure("P4", "or where a Forge command says so.", "or where a Soliton skill says so."),
    Departure("P4", "**No Forge traces**", "**No Soliton traces**"),
]
LEAF = ["Context:", "Outcome:", "Out of scope:", "Decided:", "Depends on:", "Open questions:"]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        """The line on the general rules and the stop without Soliton are in `head`, the same for every skill."""
        check(".claude/commands/frg/decompose.md", SKILL, DECOMPOSE)

    def test_the_session_may_start_it(self):
        """Forge 1.82.0: also the session, once the task is formed or after a Size Check."""
        fields = self.text.split("\n---\n", 1)[0].splitlines()[1:]
        self.assertEqual([line.split(":", 1)[0] for line in fields], ["description", "argument-hint"])

    def test_what_the_step_file_replaces_stands_in_the_skill(self):
        replaced = read(os.path.join(PLUGIN, PARTS)).split("## What This File Overrides\n", 1)[1].split("\n## ", 1)[0]
        lines = re.findall(r"^- (PHASE \d)(.*)$", replaced, re.M)
        self.assertEqual(len(lines), 9)
        phrases = 0
        for phase, line in lines:
            section = self.text.split(f"\n## {phase}: ", 1)[1].split("\n## PHASE ", 1)[0]
            for quoted in re.findall(r'"([^"]+)"', re.sub(r'→ (?:"[^"]+"(?:, )?)+', "", line)):  # behind an arrow: the new rule
                for phrase in quoted.split(" … "):
                    with self.subTest(phase, phrase=phrase):
                        self.assertIn(phrase, section)
                        phrases += 1
        self.assertGreaterEqual(phrases, 13)

    def test_the_sections_that_the_step_file_names_are_its_own(self):
        parts = read(os.path.join(PLUGIN, PARTS))
        replaced = parts.split("## What This File Overrides\n", 1)[1].split("\n## ", 1)[0]
        named = {name for line in replaced.splitlines() if " → " in line for name in re.findall(r'"([^"]+)"', line.rsplit(" → ", 1)[1])}
        self.assertLessEqual(named, set(re.findall(r"^## (.+)$", parts, re.M)))
        self.assertGreaterEqual(len(named), 5)

    def test_research_finds_the_labels_of_a_leaf(self):
        template = self.text.split("**A leaf**:\n```\n", 1)[1].split("```", 1)[0]
        self.assertEqual(re.findall(r"^([A-Z][a-z ]+:)", template, re.M), LEAF)
        research = read(os.path.join(PLUGIN, "skills/research/SKILL.md"))
        self.assertIn("starts with `Depends on:`", research)
        self.assertIn("another label of `/soliton:decompose`'s leaf template (`Open questions:`)", research)
        self.assertEqual(LEAF.index("Open questions:"), LEAF.index("Depends on:") + 1)
        for file in (PARTS, "skills/research/SKILL.md"):  # where an agreement leaf stops
            self.assertIn("## Proposed interface", read(os.path.join(PLUGIN, file)))


if __name__ == "__main__":
    unittest.main()
