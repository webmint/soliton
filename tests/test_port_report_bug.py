"""The skill report-bug is Forge's command under the rules of the port, without a departure (plans/003-first-skills.md,
section 6).

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import check


class ReportBugTest(unittest.TestCase):
    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/report-bug.md", "skills/report-bug/SKILL.md")


if __name__ == "__main__":
    unittest.main()
