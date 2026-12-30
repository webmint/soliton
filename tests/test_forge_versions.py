"""Between Forge 1.81.2 and 1.85.0 nothing gets lost (plans/018-forge-1.85.md, sections 5 and 8): every file of Forge that
differs between the two snapshots is ported from 1.85.0, waits for its row, or has no counterpart, with the reason.

Run: python3 -m unittest discover -s tests -t .
"""
import filecmp
import importlib
import inspect
import os
import re
import unittest
from unittest import mock

from tests import port_rules
from tests.port_rules import FORGE, FORGE_BEFORE, REPO, STILL_BEFORE, forge_file

# Files that no `check` compares as a whole: a test of their own cuts them in pieces, and that test takes them in.
IN_PIECES = {
    ".claude/commands/frg/setup-wizard.md": "test_port_setup.py",
    ".claude/templates/CLAUDE.template.md": "test_general_rules.py",
    ".claude/templates/settings.template.json": "test_port_setup_templates.py",
    ".mcp.json": "test_port_setup.py",
    "scripts/chrome-devtools-mcp.sh": "test_port_setup.py",
    ".claude/templates/agents/frontend-engineer.template.md": "test_engineer_text.py",
    ".claude/commands/_test-rules.md": "test_test_rules.py",
    ".claude/rules/forge.md": "test_general_rules.py",
    ".claude/hooks/forge/settings-hooks.json": "test_mix_layer.py",
}

OWN_DOCS = "Soliton has its own README and changelog; each row brings them up to date for what it changes"
INSTALLER = "the installer and `update.sh`: the plugin's own update takes their place"
FORGES_OWN = "Forge's own notes and development"
OWN_AGENT = "a plugin's agents carry its prefix, so no agent of a project can take their names"
BY_THE_TEXTS = "the comparison of the texts proves it; the cases it cannot prove are ported with their row"
NO_COUNTERPART = {
    **dict.fromkeys(("README.md", "CHANGELOG.md", "docs/README.md", "docs/agents.md", "docs/autonomous-mode.md",
                     "docs/feature-flow-build-to-finish.md", "docs/feature-flow-spec-to-tasks.md", "docs/light-path.md",
                     "docs/machine-checks.md", "docs/other-commands.md", "docs/setup-and-configuration.md"), OWN_DOCS),
    **dict.fromkeys((".claude/template-checksums", ".claude/template-manifest.json", ".claude/template-version", "install.sh",
                     "update.sh", "docs/install-update-files.md", "tests/installer/test_install_update.sh"), INSTALLER),
    **{path: INSTALLER for name in ("finish_update", "mcp_answers", "merge_checklists", "merge_derived", "move_forge_rules")
       for path in (f"tools/{name}.py", f"tests/tools/test_{name}.py")},
    **dict.fromkeys(("DEVELOPMENT-STATUS.md", ".claude/settings.json", ".claude/commands/release.md"), FORGES_OWN),
    **dict.fromkeys((".claude/hooks/forge/own_agent.py", "tests/hooks/test_own_agent.py"), OWN_AGENT),
    **dict.fromkeys((f"tests/templates/test_{name}.py" for name in (
        "agent_shared_rules", "base_ref_chain", "checklist_ids", "decompose", "evaluate", "fewer_repeats", "final_review",
        "forge_rules", "gate_rules", "light", "new_document_rules", "no_quotas", "project_templates", "rules_home",
        "runner_agent", "spec_reviewer_agent", "tests_and_gates_agree", "unknown_results_and_rounds")), BY_THE_TEXTS),
}


def files(top):
    return {os.path.relpath(os.path.join(folder, name), top).replace(os.sep, "/")
            for folder, _, names in os.walk(top) for name in names if name != ".DS_Store"}


def changed():
    """The files that only one of the snapshots has, or whose content differs."""
    before, now = files(FORGE_BEFORE), files(FORGE)
    return before ^ now | {name for name in before & now
                           if not filecmp.cmp(os.path.join(FORGE_BEFORE, name), os.path.join(FORGE, name), shallow=False)}


def compared():
    """The files of Forge that some test compares with their port: what its call of `check` or `check_parts` names."""
    found = set()

    def record(source, _parts):
        found.add(source)

    for name in sorted(os.listdir(os.path.join(REPO, "tests"))):
        path = os.path.join(REPO, "tests", name)
        if not re.fullmatch(r"test_\w+\.py", name) or os.path.samefile(path, __file__):
            continue
        if not re.search(r"^from tests\.port_rules import .*\bcheck\b", port_rules.read(path), re.M):
            continue
        module = importlib.import_module(f"tests.{name[:-3]}")
        # `check` calls the one in port_rules; a test that cuts a file in parts has the name in its own module too.
        with mock.patch.object(port_rules, "check_parts", record), mock.patch.object(module, "check_parts", record, create=True):
            for case in vars(module).values():
                if not (isinstance(case, type) and issubclass(case, unittest.TestCase) and case.__module__ == module.__name__):
                    continue
                for method in unittest.TestLoader().getTestCaseNames(case):
                    if re.search(r"(?<![\w.])check(?:_parts)?\(", inspect.getsource(getattr(case, method))):
                        case(method).run(unittest.TestResult())  # its own run says whether it passes
    return found


class VersionsTest(unittest.TestCase):
    maxDiff = None

    def test_every_changed_file_is_ported_or_waits_or_has_no_counterpart(self):
        ported = {name for name in compared() | set(IN_PIECES) if name not in STILL_BEFORE}
        self.assertEqual(sorted(changed() - ported - set(STILL_BEFORE) - set(NO_COUNTERPART)), [])
        self.assertEqual(sorted(set(NO_COUNTERPART) & (ported | set(STILL_BEFORE))), [])

    def test_a_file_cut_in_parts_counts_as_compared(self):
        self.assertIn(".claude/commands/frg/audit.md", compared())

    def test_the_lists_name_only_changed_files(self):
        self.assertEqual(sorted({*STILL_BEFORE, *NO_COUNTERPART} - changed()), [])

    def test_a_file_cut_in_pieces_is_read_by_its_test(self):
        for source, test in IN_PIECES.items():
            with self.subTest(source):
                self.assertIn(source, port_rules.read(os.path.join(REPO, "tests", test)))

    def test_every_row_and_every_changed_file_is_in_the_plan(self):
        plan = port_rules.read(os.path.join(REPO, "plans", "018-forge-1.85.md"))
        for row in set(STILL_BEFORE.values()):
            self.assertIn(f"\n| {row} |", plan)
        self.assertEqual([name for name in sorted(changed()) if f"`{name}`" not in plan and f"`{os.path.basename(name)}`" not in plan], [])

    def test_every_file_waits_for_the_row_that_the_plan_gives_it(self):
        plan = port_rules.read(os.path.join(REPO, "plans", "018-forge-1.85.md")).split("### The 173 files")[1]
        rows = {row: next(line for line in plan.splitlines() if line.endswith(f"| {row} |")) for row in set(STILL_BEFORE.values())}
        self.assertEqual([name for name, row in STILL_BEFORE.items() if f"`{os.path.basename(name)}`" not in rows[row]], [])

    def test_which_snapshot_a_file_is_read_from(self):
        self.assertEqual(forge_file("scripts/forge/rules-for.py"), os.path.join(FORGE, "scripts/forge/rules-for.py"))
        for source in STILL_BEFORE:
            self.assertEqual(forge_file(source), os.path.join(FORGE_BEFORE, source))


if __name__ == "__main__":
    unittest.main()
