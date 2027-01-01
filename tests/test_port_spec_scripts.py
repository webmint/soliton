"""The scripts that the skill `specify` brings, and their tests, are Forge's after the rules of the port
(plans/003-first-skills.md, section 5): the departures of each file stand here (plans/006-research-specify.md, section 7).

Run: python3 -m unittest discover -s tests -t .
"""
import os
import unittest

from tests.port_rules import PLUGIN, Departure, check, forge_file, port, read
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import PLACE

# 019-4 of plans/019-roles-and-tickets.md, an invention: from which commit on finished specs count.
AUDIT_GATE = [
    Departure("019-4", "The gate is blocked when any of these holds:\n", '''- with `auditGate.countFrom`, the hash of a commit, a spec that this commit reaches is not counted either: a project that
  had finished specs before the gate came starts at none. It takes nothing from an audit: one that is not triaged blocks
  whatever its age. A commit that is not in the repository counts for nothing, and the status line says so.
The gate is blocked when any of these holds:
'''),
    Departure("019-4", "rev_range: str, pattern: str) -> list[tuple[str, str, str]]:",
              "rev_range: str, pattern: str, without: str | None = None) -> list[tuple[str, str, str]]:"),
    Departure("019-4", 'added in `rev_range`, newest first."""\n',
              'added in `rev_range`, newest first; what the commit\n    `without` reaches is left out."""\n'),
    Departure("019-4", '"--name-only", rev_range, "--",\n',
              '"--name-only", rev_range,\n              *([f"^{without}"] if without else []), "--",\n'),
    Departure("019-4", "def no_history_yet(", r'''def count_start(repo: str, gate: dict, audit: str | None) -> tuple[str | None, str | None]:
    """The commit from which on specs count (`auditGate.countFrom`) and None, or no commit and the reason why the key
    counts for nothing. Neither when the key is unset, or when the last audit, the commit `audit`, reaches that commit:
    the audit is then the later start."""
    value = gate.get("countFrom")
    if not value:
        return None, None
    if not resolves(repo, value):
        return None, f"auditGate.countFrom {value} is no commit of this repository, so it counts for nothing"
    commit = git_read.text(repo, "rev-parse", "--verify", f"{value}^{{commit}}").strip()
    if audit and (git_read.try_text(repo, "merge-base", audit, commit) or "").strip() == commit:
        return None, None
    return commit, None


def no_history_yet('''),
    Departure("019-4", '    commits = {p.rsplit("/", 1)[0]: commit for commit, _, p in added_files(repo, since, gate["mergedSpecMarker"])}\n',
              '    start, start_unknown = count_start(repo, gate, audits[0][0] if audits else None)\n'
              '    commits = {p.rsplit("/", 1)[0]: commit for commit, _, p in added_files(repo, since, gate["mergedSpecMarker"], start)}\n'),
    Departure("019-4", '        "remediationSpecs": remediation,\n',
              '        "remediationSpecs": remediation,\n        "countFrom": start,\n        "countFromUnknown": start_unknown,\n'),
    Departure("019-4", """        where = f"no history yet: {state['noHistory']}"\n""", '''        where = f"no history yet: {state['noHistory']}"
    if state.get("countFrom"):
        where += f"; counted from {state['countFrom'][:10]}"
    elif state.get("countFromUnknown"):
        where += f"; {state['countFromUnknown']}"
'''),
    # 019-5, point l: in a project in a subfolder Git names paths from the root of the repository.
    Departure("019-5", '"--name-only", rev_range,', '"--name-only", "--relative", rev_range,'),
    Departure("019-5", '"{rev}:{spec_dir}/{name}"', '"{rev}:./{spec_dir}/{name}"'),
    Departure("019-5", '"{base}:{spec_dir}/{name}"', '"{base}:./{spec_dir}/{name}"'),
    Departure("019-5", "{ref}:{last['report']}", "{ref}:./{last['report']}"),
    Departure("019-5", '"{head}:{report}"', '"{head}:./{report}"'),
    Departure("019-5", "{state['ref']}:{last['report']}", "{state['ref']}:./{last['report']}"),
    Departure("019-5", '"{ref}:{name}"', '"{ref}:./{name}"'),
]

# A2: the first item of an approval opens it (`_approval.md`, section 1), and a Context may have several lines.
OPENING = '''def _context(block: str) -> str:
    """The whole `Context:` of an item: its line and the lines after it, up to the next key or the options."""
    match = re.search(r"(?ms)^Context:(.*?)(?=^(?:Kind|Axis|Ask):|^- |\\Z)", block)
    return match.group(1).strip() if match else ""


def _opening_problems(block: str, count: int, feature: str, artifact: str) -> List[str]:
    """The first item opens the approval: its Context has the gate result first, then a line with the reader's version and
    the number of items."""
    title = block.splitlines()[0].strip()
    path = "{}/gates/{}-reader.md".format(os.path.basename(os.path.normpath(feature)), artifact)
    lines = _context(block).splitlines()
    at = next((index for index, line in enumerate(lines) if path in line), None)
    if at is None:
        return ["R6 items `{}`: its Context does not name the reader's version (`specs/{}`); the first item tells the user "
                "the gate result, the fixes no reviewer saw, this path and the number of items (a line that begins with `- ` "
                "ends the Context)".format(title, path)]
    if at == 0:
        return ["R6 items `{}`: its Context has no line before the one with the reader's version; the gate result comes "
                "first, in a line of its own".format(title)]
    if str(count) not in re.findall(r"\\d+", re.sub(r"\\S*" + re.escape(path), " ", lines[at])):
        return ["R6 items `{}`: the line with the reader's version does not say how many items there are ({}, as a "
                "digit)".format(title, count)]
    if not "".join(lines[at + 1:]).strip():
        return ["R6 items `{}`: nothing follows the line with the reader's version; the item's own sentences come after "
                "it".format(title)]
    return []


'''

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
    Departure("A2", "def reader_check(", OPENING + "def reader_check("),
    Departure("A2", "[1:]\n    for block in blocks:\n        title =",
              "[1:]\n    if blocks:\n        problems.extend(_opening_problems(blocks[0], len(blocks), feature, artifact))\n"
              "    for block in blocks:\n        title ="),
    Departure("A2", '        options = re.findall(r"(?m)^- (.+)$", block)\n',
              '        fields["context"] = _context(block)\n        options = re.findall(r"(?m)^- (.+)$", block)\n'),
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
    # The first item now opens the approval.
    Departure("A2", "Context: A failed post saves nothing.\n",
              "Context: No review ran: the gate is off.\nspecs/900-widget/gates/plan-reader.md, 3 items\n\n"
              "A failed post saves nothing.\n"),
    # Two cases without that opening, or with another number of items.
    Departure("A2", """\
        for items in ("## Q1" + READER_ITEMS.split("## Q1")[1], READER_ITEMS.split("## S2")[0]):
""", """\
        opening = "Context: No review ran: the gate is off.\\nspecs/900-widget/gates/plan-reader.md, 1 item\\n\\n"
        for items in ("## Q1" + READER_ITEMS.split("## Q1")[1].replace("Context: ", opening),
                      READER_ITEMS.split("## S2")[0].replace("3 items", "1 item")):
"""),
    Departure("A2", """\
        self.write("gates/plan-items.md", READER_ITEMS + item.format(""))
""", """\
        items = READER_ITEMS.replace("3 items", "4 items")
        self.write("gates/plan-items.md", items + item.format(""))
"""),
    Departure("A2", 'READER_ITEMS + item.format(" (Recommended)")', 'items + item.format(" (Recommended)")'),
]

TEST_SPEC_PATHS = [PLACE[0], FOLDER, run("test_spec_paths.py")]

CITATIONS = "tests/scripts/forge/test_verify_citations.py"
MOVED = ("ParseTests", "QuoteTests", "ResolveTests")


def moved():
    """The departure that leaves out the three classes on spec_refs.py: they stand in `tests/test_spec_refs.py`."""
    text = port(read(forge_file(CITATIONS)), "../tests/test_verify_citations.py")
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
        check("scripts/forge/audit-gate.py", "scripts/audit-gate.py", AUDIT_GATE)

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


class OpeningTest(ProjectCase):
    """A2: the first item tells the user what they need before any answer, and `reader` refuses items without it."""

    PATH = "specs/GH-2-a/gates/{}-reader.md"
    REVIEWED = "Review: 1 critical and 2 warnings, all fixed.\nNot seen by a reviewer: the wording of the total.\n"

    def reader(self, opening, artifact="spec", items=2):
        """Run the check on `items` statements, the first with `opening` before its own sentence."""
        self.write(f"specs/GH-2-a/{artifact}.md", "# A\n")
        self.write(f"specs/GH-2-a/gates/{artifact}-reader.md", "All of it in words.\n")
        self.write(f"specs/GH-2-a/gates/{artifact}-items.md", "# Items\n\n" + "\n".join(
            f"## Item {n}\nKind: statement\nContext: {opening if n == 1 else ''}The list has a total.\n"
            f"Ask: The total is shown: correct?\n- Correct\n- Not quite\n" for n in range(1, items + 1)))
        return self.run_file("scripts/spec_lint.py", "reader", "specs/GH-2-a", artifact)

    def passes(self, *args, **kwargs):
        done = self.reader(*args, **kwargs)
        self.assertEqual((done.returncode, done.stderr), (0, ""), done.stdout)

    def refuses(self, message, *args, **kwargs):
        done = self.reader(*args, **kwargs)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn(message, done.stdout)
        self.assertIn("reader: 1 problem(s)", done.stdout)

    def test_the_spec_and_the_plan_pass_with_the_path_and_the_number(self):
        for artifact in ("spec", "plan"):
            with self.subTest(artifact):
                path = self.PATH.format(artifact)
                self.passes(f"{self.REVIEWED}In plain words: `{path}`, 2 questions follow.\n\n", artifact)

    def test_without_a_review_one_line_says_so(self):
        for line in ("The review is switched off in this project.", "A small change: its spec gets no review."):
            with self.subTest(line):
                self.passes(f"{line}\n{self.PATH.format('spec')}, 2 items\n\n")

    def test_the_path_is_missing(self):
        self.refuses("R6 items `Item 1`: its Context does not name the reader's version (`specs/GH-2-a/gates/spec-reader.md`)",
                     f"{self.REVIEWED}2 questions follow.\n\n")
        self.refuses("R6 items `Item 1`: its Context does not name the reader's version",
                     f"{self.REVIEWED}{self.PATH.format('plan')}, 2 items\n\n")

    def test_the_number_is_missing_or_wrong(self):
        for end in ("", ", 3 items", ", two items"):
            with self.subTest(end):
                self.refuses("does not say how many items there are (2, as a digit)",
                             f"{self.REVIEWED}{self.PATH.format('spec')}{end}\n\n")

    def test_a_number_of_the_gate_result_or_of_the_path_is_not_the_number_of_items(self):
        self.refuses("does not say how many items there are (2, as a digit)",
                     f"Review: 2 warnings.\nNothing is left.\n`{self.PATH.format('spec')}`\n\n")

    def test_the_gate_result_has_a_line_before_the_path(self):
        self.refuses("the gate result comes first, in a line of its own",
                     f"Review: 2 warnings, see {self.PATH.format('spec')}, 2 items. ")

    def test_the_opening_does_not_stand_for_the_sentences_of_the_item(self):
        self.refuses("the item's own sentences come after it",
                     f"{self.REVIEWED}{self.PATH.format('spec')}, 2 items\nAsk: A total? Correct?\nKind: statement\n")

    def test_no_items_at_all(self):
        self.refuses("R5 items: no item found (`## Item N`); the first round asks the user something", "", items=0)

    def test_a_later_line_of_the_context_is_checked_too(self):
        self.refuses("R4 items `Item 1`: code `AC-3` outside brackets in Context",
                     f"{self.REVIEWED}{self.PATH.format('spec')}, 2 items\n\nAC-3 says it. ")


if __name__ == "__main__":
    unittest.main()
