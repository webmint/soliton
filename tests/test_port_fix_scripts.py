"""The scripts that the skill `fix` brings, and their tests, are Forge's after the rules of the port
(plans/003-first-skills.md, section 5): the departures of each file stand here (plans/005-fix.md, section 8).

Run: python3 -m unittest discover -s tests -t .
"""
import os
import unittest

from tests.port_rules import PLUGIN, Departure, check, forge_file, port, read
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import PLACE, script

PROJECT_DOCS = [
    Departure("PD1", "import git_read  # noqa: E402\nimport quality_profile  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402\nimport project_root  # noqa: E402\n"
              "import quality_profile  # noqa: E402  (sibling module; path set above)\n"),
    Departure("PD1", 'STRUCTURE = "<PLUGIN>/lib/_project-docs.md"\n',
              'STRUCTURE = os.path.join(os.path.dirname(project_root.SCRIPTS), "lib", "_project-docs.md")\n'),
    Departure("PD2", "argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)",
              'argparse.ArgumentParser(description=__doc__.replace("<PLUGIN>", os.path.dirname(project_root.SCRIPTS)),\n'
              "                                     formatter_class=argparse.RawDescriptionHelpFormatter)"),
    Departure("PD3", "(default: this script's project)", "(default: the one the command runs in)"),
    Departure("PD1", """"are edited, not which files are read. The form: `<PLUGIN>/lib/_project-docs.md`, \\"The Report\\".")""",
              """f"are edited, not which files are read. The form: `{STRUCTURE}`, \\"The Report\\".")"""),
    Departure("P4", "Markdown and Forge's own folders are", "Markdown and Soliton's own folders are"),
    Departure("P4", "binary, Markdown or Forge's own", "binary, Markdown or Soliton's own"),
    # The plugin's scripts are not in the project (plan 018, section 8).
    Departure("V12", 'parts[0] in NOT_SOURCE or parts[:2] == ["scripts", "forge"] or BUILT', "parts[0] in NOT_SOURCE or BUILT"),
]

SPEC_REFS = [Departure("SR1", 'prefix=".forge-"', 'prefix=".soliton-"')]

TEST_PROJECT_DOCS = [
    PLACE[0], script("project-docs.py"),
    Departure("V12", '".claude/x.py", "<PLUGIN>/scripts/x.py"):', '".claude/x.py"):'),
    Departure("V12", "0 changed source files, 7 left out", "0 changed source files, 6 left out"),
    # 005-2 brings the step file; the two items may be merged in either order.
    Departure("P11", "    def test_the_command_part_shows_the_structure_the_script_checks(",
              '    @unittest.skipIf(not os.path.isfile(pd.STRUCTURE), "not ported yet")\n'
              "    def test_the_command_part_shows_the_structure_the_script_checks("),
]

CITATIONS = "tests/scripts/forge/test_verify_citations.py"


def cut(start, end):
    """The departure that leaves out of `test_spec_refs.py` what Forge's file has from `start` up to `end`."""
    text = port(read(forge_file(CITATIONS)), "../tests/test_spec_refs.py")
    return Departure("section 8", text[text.index(start):text.index(end)], "")


# The part of Forge's file that tests spec_refs.py; the rest needs verify_citations.py and comes with it.
TEST_SPEC_REFS = [
    cut("class ReportTests(", "if __name__ =="),
    cut("    def run_main(", "    def lines("),
    Departure("section 8", "import verify_citations as vc  # noqa: E402\n", ""),
    Departure("section 8", "import io\n", ""),
    Departure("section 8", "from contextlib import redirect_stderr, redirect_stdout\n", ""),
    Departure("section 8", "Tests for <PLUGIN>/scripts/verify_citations.py and its shared module <PLUGIN>/scripts/spec_refs.py "
              "(stdlib unittest).", "Tests for <PLUGIN>/scripts/spec_refs.py (stdlib unittest)."),
    Departure("section 8", "invented source files and a gate report or spec.", "invented source files."),
    Departure("P2", "discover -s tests/scripts/forge -p 'test_verify_citations.py' -v",
              "discover -s tests -t . -p 'test_spec_refs.py' -v"),
] + PLACE


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_project_docs(self):
        check("scripts/forge/project-docs.py", "scripts/project-docs.py", PROJECT_DOCS)

    def test_spec_refs(self):
        check("scripts/forge/spec_refs.py", "scripts/spec_refs.py", SPEC_REFS)


class TestsTest(unittest.TestCase):
    maxDiff = None

    def test_project_docs(self):
        check("tests/scripts/forge/test_project_docs.py", "../tests/test_project_docs.py", TEST_PROJECT_DOCS)

    def test_spec_refs(self):
        check(CITATIONS, "../tests/test_spec_refs.py", TEST_SPEC_REFS)


class PluginFormTest(ProjectCase):
    """What the plugin form adds to `project-docs.py`: the project of the command (P6), real paths in the output (P5)."""

    def test_the_help_has_the_real_path(self):
        said = self.run_file("scripts/project-docs.py", "--help").stdout
        self.assertIn(f'python3 "{PLUGIN}/scripts/project-docs.py" index', said)
        self.assertNotIn("<PLUGIN>", said)

    def test_a_problem_in_the_project_of_the_command_names_the_real_path_of_the_structure(self):
        self.write("docs/features/cart.md", "# Cart\n\n**Covers**: the cart\n")
        done = self.run_file("scripts/project-docs.py", "stamp", "docs/features/cart.md",
                             cwd=os.path.join(self.project, "src"))
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn("docs/features/cart.md:", done.stdout)
        self.assertIn(f"The structure is defined in {PLUGIN}/lib/_project-docs.md\n", done.stdout)


if __name__ == "__main__":
    unittest.main()
