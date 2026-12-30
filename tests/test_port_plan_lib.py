"""The step file `_plan-templates` and the script `hub-files.py` with its tests are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/007-plan-breakdown.md, sections 5 and 7, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import os
import re
import sys
import tempfile
import unittest
from unittest import mock

from tests.port_rules import PLUGIN, Departure, check, read
from tests.test_port_scripts import PLACE, RUN, script

SCRIPTS = os.path.join(PLUGIN, "scripts")
HUB_FILES = [Departure("section 7", "Tests: `tests/scripts/forge/test_hub_files.py`.", "Tests: `tests/test_hub_files.py`.")]

TEST_HUB_FILES = [
    PLACE[0], RUN, script("hub-files.py"),
    Departure("P5", """run python3 "<PLUGIN>/scripts/quality_profile.py" init\\n", "")""",
              """run python3 \\"" + os.path.dirname(SCRIPT) + "/quality_profile.py\\" init\\n", "")"""),
]


def module(name):
    """A script of the plugin as a module; it finds the scripts beside it."""
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(SCRIPTS, f"{name}.py"))
    loaded = importlib.util.module_from_spec(spec)
    with mock.patch.object(sys, "path", [SCRIPTS, *sys.path]):
        spec.loader.exec_module(loaded)
    return loaded


class PortPlanLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_file_is_forges(self):
        check(".claude/commands/_plan-templates.md", "lib/_plan-templates.md")

    def test_the_form_for_copies_that_the_user_decides_is_the_one_the_script_lists(self):
        """Forge's tests/templates/test_gate_rules.py: the case that runs the script on the text."""
        text = read(os.path.join(PLUGIN, "lib", "_plan-templates.md"))
        row = re.search(r"^\| \[ratchet copies=N regions.*$", text, re.M).group()
        form = re.search(r"\[N\] copies kept, the user decides: .*?(?= / )", row).group()
        self.assertIn("one definition:", form)
        with tempfile.TemporaryDirectory() as folder:
            plan = os.path.join(folder, "plan.md")
            with open(plan, "w", encoding="utf-8") as handle:
                handle.write("### Copies and Hubs\n\n| Group | Copies | Touched by | Decision |\n|---|---|---|---|\n"
                             "| the block | 3 | step 2 | %s |\n" % form.replace("[N]", "3"))
            self.assertIn("3 copies kept; decision: 3 copies kept, the user decides", module("check-canonical-sources").copies_kept(plan)[0])

    def test_a_reviewer_gets_the_rules_for_the_files_of_the_spec_and_the_plan(self):
        """The hook takes the files from the documents of the directory that the prompt names. The gate's prompt names it, and
        the headings of the two templates are ones that `rules-for.py` reads."""
        prompt = read(os.path.join(PLUGIN, "lib", "_independent-gate.md")).split("\n```\n", 1)[1].splitlines()[0]
        self.assertIn("Feature: specs/<KEY|NNN>-*.", prompt)
        rules_for = module("rules-for")
        for source, name, heading in (("skills/specify/SKILL.md", "spec.md", "Affected Areas"),
                                      ("lib/_plan-templates.md", "plan.md", "File Impact")):
            title = re.search(rf"^##+ (?:\d+[a-z]?\. )?{heading}$", read(os.path.join(PLUGIN, source)), re.M).group()
            with self.subTest(name), tempfile.TemporaryDirectory() as root:
                os.makedirs(os.path.join(root, "specs", "001-a"))
                with open(os.path.join(root, "specs", "001-a", name), "w", encoding="utf-8") as handle:
                    handle.write(f"# a\n\n{title}\n\n| x | src/db/orders.ts | y |\n")
                self.assertEqual(rules_for.spec_files(prompt.replace("specs/<KEY|NNN>-*", "specs/001-a"), root), ["src/db/orders.ts"])

    def test_hub_files(self):
        check("scripts/forge/hub-files.py", "scripts/hub-files.py", HUB_FILES)

    def test_the_tests_of_hub_files(self):
        check("tests/scripts/forge/test_hub_files.py", "../tests/test_hub_files.py", TEST_HUB_FILES)


if __name__ == "__main__":
    unittest.main()
