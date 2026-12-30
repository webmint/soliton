"""The skill evaluate is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures listed
here (plans/018-forge-1.85.md). The cases of Forge's test_evaluate.py that look at two files together stand here too; the
comparison proves the others.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, read
from tests.test_port_implement import RULES_LINE
from tests.test_port_review import head

SKILL = "skills/evaluate/SKILL.md"
EVALUATE = [
    Departure("H", "## Step 1: The Tickets\n", f"{head('evaluate')}## Step 1: The Tickets\n"),
    # U8 of plan 018: the agent reads the file itself, where the plugin's folder stands as a variable.
    Departure("U8", "in full first and do what it says", "in full first (its paths that begin with a variable lie in "
              "`${CLAUDE_PLUGIN_ROOT}`) and do what it says"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/evaluate.md", SKILL, EVALUATE)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        self.assertEqual([line for line in self.text.splitlines() if line.startswith("The general rules of Soliton hold")],
                         [RULES_LINE])

    def test_only_the_user_starts_it(self):
        self.assertIn("\ndisable-model-invocation: true\n", self.text.split("\n---\n", 1)[0] + "\n")

    def test_its_file_goes_where_the_storage_rules_say(self):
        path = "decompositions/YYYY-MM-DD-evaluation.md"
        self.assertIn(path, self.text)
        self.assertIn("YYYY-MM-DD-evaluation.md ", read(os.path.join(PLUGIN, "lib", "storage-rules.md")))
        self.assertIn(f"/soliton:evaluate     → creates {path} ", read(os.path.join(PLUGIN, "lib", "storage-rules.md")))

    def test_nothing_to_compare_with_is_told_by_the_script_too(self):
        for text in (self.text, read(os.path.join(PLUGIN, "scripts", "delivered-sizes.py"))):
            self.assertIn("nothing to compare with", text)

    def test_the_sizes_are_those_of_the_door(self):
        classes = re.findall(r"^\| (small|middle|large|very large) \|", read(os.path.join(PLUGIN, "lib", "_door.md")), re.M)
        self.assertEqual(classes, ["small", "middle", "large", "very large"])
        self.assertIn("S small, M middle, L large, XL very large", self.text)


if __name__ == "__main__":
    unittest.main()
