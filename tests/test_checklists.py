"""The five checklists are Forge's with the departures C1 to C6 of plans/004-general-part.md, section 6, C7 of
plans/006-research-specify.md, section 5, C8 to C10 of plans/007-plan-breakdown.md, section 5, C11 of
plans/008-review-verify-finalize.md, section 5, and U6 of plans/017-forge-1.81.md, section 7; the ids of all checklists
hold together; the template for the project's part has the form that the general files describe.

Run: python3 -m unittest discover -s tests -t .
"""
import glob
import os
import re
import unittest

from tests.port_rules import NOT_PORTED, PLUGIN, Departure, check, read
from tests.test_repo import plugin_files

TEMPLATE = os.path.join(PLUGIN, "templates", "checklist.local.md")
GATES = ("spec-gate", "plan-gate", "breakdown-gate")

# Forge's patterns (tests/templates/test_checklist_ids.py), with any number of digits. Ids up to 500 are the plugin's,
# from 501 on the project's.
ID = r"(?:(?:SG|BG|TR|TL)-|PG-[ASQ])\d+"
DEFINED = re.compile(rf"^- \*\*({ID})\*\*", re.M)
CITED = re.compile(r"(?<![\w-])((?:SG|BG|TR|TL)-\d+|PG-[ASQ]-?\d+)(?![\w-])", re.I)
LAST_GENERAL_ID = 500

# Forge's scripts/forge/check-enforcement-map.py: how a script sees that a checklist is switched off.
GATE_OFF = re.compile(r"(?mi)^\*\*Gate\*\*:\s*off\b")


BELOW_900 = " below 900 (from 900 on: Forge items whose number this project had given to its own)"


def departures(gate, *own):
    """C1 to C3 and the name of the harness (P4), which every general checklist has, and those of this one."""
    local = f"`.claude/soliton/checklists/{gate}.local.md`"
    lenses = " Each lens reads its own section there too." if gate == "plan-gate" else ""
    in_their_lens = " in their lens" if gate == "plan-gate" else ""
    return [
        Departure("C1", "**Gate**: on — set to `off` to skip this gate (the file is project-owned; deleting it does not "
                        "work, `update.sh` restores missing checklists).",
                  f"**Gate**: on. A project switches this gate off with `**Gate**: off` in its own part, {local}."),
        Departure("C2", "**How to use**:\n",
                  f"**How to use**:\n- **The project's part**: read {local} as well, when it exists. Its items count "
                  "like the ones below. An item below that it marks `off:` does not apply; a line there with the id of "
                  f"an item below and only an origin changes nothing.{lenses}\n"),
        Departure("C3", f"New items take the next free id{in_their_lens}{BELOW_900}; ids are never reused. An escape that an "
                        "existing item already covers adds its origin to that item instead of a new item.",
                  "New items go into the project's part and take the next free id there, from 501 on (`plan-gate`: in "
                  "their lens); ids are never reused. An escape that an existing item already covers adds its origin "
                  "to that item instead of a new item; for an item of this file that is a line in the project's part."),
        Departure("P4", "shipped with Forge", "shipped with Soliton"),
        *own,
    ]


CHECKLISTS = {
    "spec-gate": departures(
        "spec-gate",
        Departure("C5", "a rule in `CLAUDE.md`, `.claude/rules/` or `constitution.md`,",
                  'a rule in `CLAUDE.md`, the general rules (`_session-rules.md` → "Key Rules"), `.claude/rules/` or '
                  "`constitution.md`,"),
        Departure("C5", "(`CLAUDE.md`, `.claude/rules/`, `constitution.md`,",
                  "(`CLAUDE.md`, the general rules, `.claude/rules/`, `constitution.md`,"),
        Departure("C7", "`spec-reviewer`; a fresh context;",
                  'as `_independent-gate.md` → "Reviewers" and "Model" say; a fresh context;')),
    "plan-gate": departures(
        "plan-gate",
        Departure("C8", "`architect` (Architect lens, PG-A), `security-reviewer` (Security lens, PG-S), `qa-engineer` "
                        "(QA lens, PG-Q)",
                  "`soliton:architect-lens` (Architect lens, PG-A), `soliton:security-reviewer` (Security lens, PG-S), "
                  "`soliton:qa-engineer` (QA lens, PG-Q)")),
    "breakdown-gate": departures(
        "breakdown-gate",
        Departure("C9", "(`qa-engineer`)", "(`soliton:qa-engineer`)"),
        Departure("C4, C10", "every task's agent has a file in `.claude/agents/`",
                  "every task's agent exists as the intro of `_agent-assignment.md` says; `soliton:engineer` names a layer "
                  "in brackets when the project has one for an engineer, `soliton:qa-engineer` names `testing` when the "
                  "project has that layer, and no other agent names one"),
        Departure("U6", "agents: the agent's file)", "agents: the agent and its layer)"),
        Departure("C6", '`spec-reviewer` on `sonnet` (`_independent-gate.md` → "Model")',
                  'as `_independent-gate.md` → "Reviewers" and "Model" say')),
    "task-review": departures(
        "task-review",
        Departure("C5", "complies with `CLAUDE.md`, the rules in `.claude/rules/` and `constitution.md`,",
                  'complies with `CLAUDE.md`, the general rules (`_session-rules.md` → "Key Rules"), the rules in '
                  "`.claude/rules/` and `constitution.md`,"),
        Departure("C11", "**Reviewer**: `code-reviewer`;", "**Reviewer**: `soliton:code-reviewer`;")),
    "test-lens": departures(
        "test-lens",
        Departure("C11", "`code-reviewer` in the code review, `qa-engineer` in the test assessment",
                  "`soliton:code-reviewer` in the code review, `soliton:qa-engineer` in the test assessment")),
}


def general_checklists():
    """name -> text"""
    return {os.path.basename(path)[:-len(".md")]: read(path)
            for path in sorted(glob.glob(os.path.join(PLUGIN, "checklists", "*.md")))}


def defined_ids():
    return [found for text in general_checklists().values() for found in DEFINED.findall(text)]


def number(checklist_id):
    return int(re.search(r"\d+$", checklist_id).group())


class GeneralChecklistsTest(unittest.TestCase):
    maxDiff = None

    def test_the_checklists_are_forges(self):
        for name, listed in CHECKLISTS.items():
            with self.subTest(name):
                check(f".claude/checklists/{name}.md", f"checklists/{name}.md", listed)

    def test_ids_found_in_every_checklist(self):
        checklists = general_checklists()
        self.assertEqual(set(checklists), set(CHECKLISTS))
        for name, text in checklists.items():
            self.assertGreater(len(DEFINED.findall(text)), 5, name)

    def test_no_id_is_used_twice_and_none_is_in_the_projects_range(self):
        ids = defined_ids()
        self.assertEqual(sorted({i for i in ids if ids.count(i) > 1}), [])
        self.assertEqual([i for i in ids if number(i) > LAST_GENERAL_ID], [])

    def test_every_cited_general_id_exists(self):
        ids = set(defined_ids())
        self.assertEqual([f"{path}: {cited}" for path, text in plugin_files() for cited in CITED.findall(text)
                          if number(cited) <= LAST_GENERAL_ID and cited not in ids], [])

    def test_a_gate_reviewer_is_given_every_file_its_checklist_reads(self):
        """The prompt is built from the table "Reviewers"; the checklist's line Inputs promises the same files."""
        if "lib/_independent-gate.md" in NOT_PORTED:
            self.skipTest("_independent-gate.md is not ported yet")
        table = read(os.path.join(PLUGIN, "lib", "_independent-gate.md"))
        for gate in GATES:
            row = re.search(rf"^\| {gate} \|.*$", table, re.M).group()
            inputs = re.search(r"^\*\*Inputs\*\*:.*$", general_checklists()[gate], re.M).group()
            for name in ("CLAUDE.md", "constitution.md", "history.md", "contracts.md", "data-model.md",
                         "docs/architecture.md", "quality-profile.json", "_agent-assignment.md", "CI configuration",
                         "_test-rules.md", "breakdown-check.txt"):
                self.assertEqual(name in inputs, name in row, f"{gate}: {name}")

    def test_no_general_checklist_reads_as_switched_off(self):
        for name, text in general_checklists().items():
            self.assertIsNone(GATE_OFF.search(text), name)


class ProjectsPartTest(unittest.TestCase):
    def setUp(self):
        self.text = read(TEMPLATE)

    def test_the_switch_is_on_and_off_is_seen(self):
        self.assertIsNone(GATE_OFF.search(self.text))
        self.assertEqual(self.text.count("\n**Gate**: on\n"), 1)
        self.assertIsNotNone(GATE_OFF.search(self.text.replace("\n**Gate**: on\n", "\n**Gate**: off\n")))

    def test_the_examples_have_the_item_format(self):
        examples = [line.replace("-NN**", "-01**") for line in re.findall(r"`(- \*\*[^`]+)`", self.text)]
        forms = [rf"- \*\*{ID}\*\* (?!off:|—).+ — .+", rf"- \*\*{ID}\*\* off: .+", rf"- \*\*{ID}\*\* — .+"]
        self.assertEqual(len(examples), len(forms))
        for example, form in zip(examples, forms):
            self.assertRegex(example, rf"\A{form}\Z")

    def test_it_holds_no_item_and_names_no_general_id(self):
        self.assertEqual(DEFINED.findall(self.text), [])
        self.assertEqual(CITED.findall(self.text), ["TR-501", "PG-A501"])
        self.assertIn(f"an id from {LAST_GENERAL_ID + 1} ", self.text)
        self.assertTrue(self.text.endswith("\n\n## Items\n"))

    def test_the_headings_for_the_plan_gate_are_its_lenses(self):
        named = [heading for heading in re.findall(r"`(## [^`]+)`", self.text) if heading != "## Items"]
        self.assertEqual(named, re.findall(r"^## .+$", general_checklists()["plan-gate"], re.M))


if __name__ == "__main__":
    unittest.main()
