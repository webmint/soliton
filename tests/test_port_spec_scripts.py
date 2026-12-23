"""The scripts that the skill `specify` brings, and their tests, are Forge's after the rules of the port
(plans/003-first-skills.md, section 5): the departures of each file stand here (plans/006-research-specify.md, section 7).

Run: python3 -m unittest discover -s tests -t .
"""
import os
import unittest

from tests.port_rules import FORGE, PLUGIN, Departure, check, port, read
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import PLACE

SPEC_LINT = [
    Departure("P4", "Forge machine id", "Soliton machine id", 2),
    Departure("P4", "Forge never defines", "Soliton never defines"),
    Departure("P4", "Forge's machine ids", "Soliton's machine ids"),
    Departure("P4", "_FORGE_ID_PREFIXES", "_SOLITON_ID_PREFIXES", 2),
    Departure("P4", "from the 2.0 branch", "from Forge's 2.0 branch"),
    # Three messages of B5 and A4: they are printed, and written to `gates/spec-lint.txt` of the project.
    Departure("P5", "defines a label outside `<PLUGIN>/lib/storage-rules.md` ", "defines a label outside `storage-rules.md` "),
    Departure("P5", '"`<PLUGIN>/lib/storage-rules.md` \\"Labels\\" (a product', '"`storage-rules.md` \\"Labels\\" (a product'),
    Departure("P5", 'is not a label of `<PLUGIN>/lib/storage-rules.md` \\"Labels\\"; use ',
              'is not a label of `storage-rules.md` \\"Labels\\"; use '),
]


def run(name):
    """The departure of the line "Run:" of a test that names its own file."""
    return Departure("P2", f"discover -s tests/scripts/forge -p '{name}' -v", f"discover -s tests -t . -p '{name}' -v")


TEST_AUDIT_GATE = PLACE + [Departure("P2", "discover -s tests/scripts/forge -v", "discover -s tests -t . -v")]

# These two tests name the scripts' folder without a constant.
FOLDER = Departure("P2", 'os.path.join(REPO, "scripts", "forge")', 'os.path.join(REPO, "plugin", "scripts")')

TEST_SPEC_LINT = [
    PLACE[0], FOLDER, run("test_spec_lint.py"),
    Departure("P2", 'os.path.join(REPO, ".claude", "storage-rules.md")',
              'os.path.join(REPO, "plugin", "lib", "storage-rules.md")'),
    Departure("P4", "test_forge_machine_ids_", "test_soliton_machine_ids_"),
    Departure("P4", "the script of 1.40.0 Piece 1b-3a", "the script of Forge 1.40.0 Piece 1b-3a"),
]

TEST_SPEC_PATHS = [PLACE[0], FOLDER, run("test_spec_paths.py")]

CITATIONS = "tests/scripts/forge/test_verify_citations.py"
MOVED = ("ParseTests", "QuoteTests", "ResolveTests")


def moved():
    """The departure that leaves out the three classes on spec_refs.py: they stand in `tests/test_spec_refs.py`."""
    text = port(read(os.path.join(FORGE, CITATIONS)), "../tests/test_verify_citations.py")
    return Departure("section 7", text[text.index(f"class {MOVED[0]}("):text.index("class ReportTests(")], "")


TEST_VERIFY_CITATIONS = PLACE + [
    run("test_verify_citations.py"), moved(),
    # What only the classes that are left out need.
    Departure("section 7", " and its shared module <PLUGIN>/scripts/spec_refs.py (stdlib", " (stdlib"),
    Departure("section 7", "import json\n", ""),
]


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_audit_gate(self):
        check("scripts/forge/audit-gate.py", "scripts/audit-gate.py")

    def test_spec_lint(self):
        check("scripts/forge/spec_lint.py", "scripts/spec_lint.py", SPEC_LINT)

    def test_spec_paths(self):
        check("scripts/forge/spec_paths.py", "scripts/spec_paths.py")

    def test_verify_citations(self):
        check("scripts/forge/verify_citations.py", "scripts/verify_citations.py")


class TestsTest(unittest.TestCase):
    maxDiff = None

    def test_audit_gate(self):
        check("tests/scripts/forge/test_audit_gate.py", "../tests/test_audit_gate.py", TEST_AUDIT_GATE)

    def test_spec_lint(self):
        check("tests/scripts/forge/test_spec_lint.py", "../tests/test_spec_lint.py", TEST_SPEC_LINT)

    def test_spec_paths(self):
        check("tests/scripts/forge/test_spec_paths.py", "../tests/test_spec_paths.py", TEST_SPEC_PATHS)

    def test_verify_citations(self):
        """Forge's file without the three classes that `tests/test_spec_refs.py` has."""
        check(CITATIONS, "../tests/test_verify_citations.py", TEST_VERIFY_CITATIONS)

    def test_the_classes_left_out_are_the_three_and_stand_in_the_test_of_spec_refs(self):
        there = read(os.path.join(PLUGIN, "..", "tests", "test_spec_refs.py"))
        left_out = [line[6:line.index("(")] for line in moved().old.splitlines() if line.startswith("class ")]
        self.assertEqual(left_out, list(MOVED))
        for name in MOVED:
            self.assertIn(f"\nclass {name}(", there)


class PluginFormTest(ProjectCase):
    """What the plugin form adds: the project of the command (P6), and the plugin's paths in what is printed (P5)."""

    def test_audit_gate_without_a_binding_names_the_real_path(self):
        done = self.run_file("scripts/audit-gate.py", "status", cwd=os.path.join(self.project, "src"))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn(f'run python3 "{PLUGIN}/scripts/quality_profile.py" init', done.stdout)

    def test_audit_gate_reads_the_binding_of_the_project_the_command_runs_in(self):
        self.write(".claude/quality-profile.json", '{"auditGate": {}}')
        done = self.run_file("scripts/audit-gate.py", "status", cwd=os.path.join(self.project, "src"))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertNotIn("quality_profile.py", done.stdout)
        self.assertIn("auditGate", done.stdout)

    def test_a_label_message_names_the_storage_rules_by_the_bare_name(self):
        self.write("specs/001-a/plan.md", "# Plan\n\n**Format**: 2\n\n- **KD-1** one\n\n| a | b |\n|---|---|\n| KD-2 | x |\n\n"
                   "See KD-3.\n")
        done = self.run_file("scripts/spec_lint.py", "labels", "specs/001-a/plan.md")
        self.assertEqual(done.stdout.count('`storage-rules.md` "Labels"'), 3, done.stdout + done.stderr)
        self.assertNotIn("<PLUGIN>", done.stdout)


if __name__ == "__main__":
    unittest.main()
