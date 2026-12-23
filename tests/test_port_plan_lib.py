"""The step file `_plan-templates` and the script `hub-files.py` with its tests are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/007-plan-breakdown.md, sections 5 and 7, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure, check
from tests.test_port_scripts import PLACE, RUN, script

HUB_FILES = [Departure("section 7", "Tests: `tests/scripts/forge/test_hub_files.py`.", "Tests: `tests/test_hub_files.py`.")]

TEST_HUB_FILES = [
    PLACE[0], RUN, script("hub-files.py"),
    Departure("P5", """run python3 "<PLUGIN>/scripts/quality_profile.py" init\\n", "")""",
              """run python3 \\"" + os.path.dirname(SCRIPT) + "/quality_profile.py\\" init\\n", "")"""),
]


class PortPlanLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_file_is_forges(self):
        check(".claude/commands/_plan-templates.md", "lib/_plan-templates.md")

    def test_hub_files(self):
        check("scripts/forge/hub-files.py", "scripts/hub-files.py", HUB_FILES)

    def test_the_tests_of_hub_files(self):
        check("tests/scripts/forge/test_hub_files.py", "../tests/test_hub_files.py", TEST_HUB_FILES)


if __name__ == "__main__":
    unittest.main()
