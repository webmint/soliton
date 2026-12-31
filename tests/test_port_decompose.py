"""The skill decompose is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/015-decompose.md, section 4, and plans/019-roles-and-tickets.md, section 10 (Z4, Z5) and row 019-7 (ST, SH), listed
here; so are its script, the form of a ticket, the form of its file and what its reader does. The step files _decompose-parts and _decompose-tracker
stand in test_port_spec_lib.py; here is what the skill, the first of them and the skill research say of each other.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, check_parts, forge_file, read
from tests.test_port_review import head
from tests.test_port_scripts import PLACE, script

FORGES = ".claude/commands/frg/decompose.md"
SKILL, APPROVE, PARTS = "skills/decompose/SKILL.md", "skills/decompose/approve.md", "lib/_decompose-parts.md"
PHASE_1, PHASE_5 = "## PHASE 1: Load Context", "## PHASE 5: Review"
DECOMPOSE = [
    # Z5: the command is cut in two by P8. The first four phases refer to 5 and 6 already: PHASE 3 leaves by "keep it whole", and the
    # script that PHASE 4 calls wants the tree in the form of PHASE 5.
    Departure("Z5", "## Arguments\n",
              "**PHASES 5 to 8** stand in `${CLAUDE_PLUGIN_ROOT}/skills/decompose/approve.md`. Read it whole before you write the "
              "first line of the file, or leave by \"keep it whole\": PHASE 6 has the file's name, its place and its form, PHASE 5 the form of the tree and what "
              "\"keep it whole\" asks for. Read it again after a compaction, and when a file is taken up again (Arguments, item 2).\n\n## Arguments\n"),
    Departure("H", f"{PHASE_1}\n", f"{head('decompose')}{PHASE_1}\n"),
    Departure("P4", "or a file from before 1.90.0 (there", "or a file without `## Added by the session` (there"),
    Departure("Z4", "Then launch `spec-reviewer` once for the whole tree (`model`: `sonnet`; missing, or the project's own: `general-purpose`), and wait:",
              "Then launch `soliton:spec-reviewer`, which runs on Sonnet, once for the whole tree, and wait:"),
    # ST, SH: row 019-7, inventions. ST: a single ticket. SH: what is accepted is shown first.
    Departure("ST", "the user's yes. Run by the user, or where a Forge command says so.",
              "the user's yes. Also a single ticket, when the user asks for a ticket or an issue and not for the work. Run by the user, "
              "where a Soliton skill says so, or by the session when a ticket is asked for."),
    Departure("ST", '"Feature Size"). A phase runner', '"Feature Size"), or at once when a single ticket is asked for. A phase runner'),
    Departure("ST", '**`<start>`**, here and in',
              "**A single ticket**: the user's words ask for a ticket or an issue, not for the work and not for a division "
              '("write me a ticket for …"). One leaf is then the result, also when something is broken: PHASE 3 cuts nothing, '
              'and its "not a decomposition" does not hold. Nothing about dividing is asked: not "When to divide", not which '
              'parts there are, and no part is offered as a task of its own; how far the ticket goes is asked as ever. Only '
              'when it is very large by the scale, or touches several parts of `RELATED_WORKSPACES`, say so and propose to '
              'divide; the user decides. Kept as one ticket, `_decompose-parts.md` does not hold. PHASE 5 says what takes the '
              'place of the question about the tree; all else holds. When the look for earlier work (PHASE 2) finds the whole outcome '
              'there already, or an open ticket that asks for the same, say what and where, and ask whether a ticket is still wanted; without one '
              'the run ends, and a file that it began is removed; wanted all the same, the leaf is written. No work and no repair is started: PHASE 8 names the '
              "command that would, `/soliton:light` with `<start>`, or for something broken `/soliton:fix` with the leaf's "
              'request in quotes, a key beside it: that skill reads no issue. The words leave open whether one ticket, several '
              'or the work is meant: ask once. '
              'Without such words an intent is one to divide.\n\n**`<start>`**, here and in'),
    Departure("ST", '/soliton:decompose PROJ-123  ←',
              '/soliton:decompose "write me a ticket for <what>"   ← a single ticket\n/soliton:decompose PROJ-123  ←'),
    Departure("SH", 'nothing added: say so, with the words that hold every leaf.',
              'nothing added: no stop, say so, with the words that hold every leaf, at the head of the next message that is '
              'shown. **Shown**, here and in PHASE 5, means: the message that holds it in full is the last thing in the turn, '
              'with the question in words at its end and the answers to choose from. No tool call follows it: of a text before '
              'one the user may get only a short summary. What stands only in a question, its options or the file is not '
              'shown, so it is not confirmed, and the file does not call it so. The whole list comes first; at its end stands '
              'the first question about an item, or whether all stands.'),
    Departure("SH", "one question in a message (`_task-forming.md` section 2); a choice",
              "one question in a message (`_task-forming.md` section 2), the later ones with the question tool; a choice"),
]
APPROVE_DEPARTURES = [
    Departure("SH", 'Show in the console:\n',
              'Show in full (**Shown**, PHASE 3), also when an earlier question or the file held a part of it:\n'),
    Departure("SH", "Then ask (`AskUserQuestion`): **accept**",
              "Then ask, in the same message: **accept**"),
    Departure("SH", "Ask (`AskUserQuestion`): **approve**", "Ask in the same way: **approve**"),
    Departure("SH", 'Accepted are the cut',
              'A plain yes accepts, at a ticket it approves; a yes with a condition is a change. What was not shown is not '
              'accepted, and the **Task** line does not call it confirmed. Accepted are the cut'),
    Departure("ST", '- **Cancel**: stop.\n',
              '- **Cancel**: stop.\n\n**A single ticket** (on a resume: the intent asks for one, and the tree has one leaf): '
              "nothing is asked about the tree. Points 1 and 2 open the ticket's own message, and its **approve** confirms the "
              'task too.\n'),
]
STEP_FILES = {
    "_ticket-form": [Departure("P4", "**No Forge traces**", "**No Soliton traces**")],
    "_decompose-file": [],
    "_decompose-reader": [],
    "_decompose-earlier": [],
}
DECOMPOSITION = [Departure("P4", "`/soliton:specify`). Forge-owned.", "`/soliton:specify`). Soliton-owned.")]
TEST_DECOMPOSITION = [
    Departure("P2", "Tests for <PLUGIN>/scripts/decomposition.py", "Tests for plugin/scripts/decomposition.py"),
    Departure("P2", "python3 tests/scripts/forge/test_decomposition.py", "python3 tests/test_decomposition.py"),
    PLACE[0], script("decomposition.py"),
]
LEAF = ["Context:", "Outcome:", "Stays separate:", "Already true:", "Decided:", "Out of scope:", "Depends on:", "Open questions:"]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        """The line on the general rules and the stop without Soliton are in `head`, the same for every skill."""
        check_parts(FORGES, [(None, SKILL, DECOMPOSE), (PHASE_5, APPROVE, APPROVE_DEPARTURES)])

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)

    def test_the_script_and_its_test_are_forges(self):
        check("scripts/forge/decomposition.py", "scripts/decomposition.py", DECOMPOSITION)
        check("tests/scripts/forge/test_decomposition.py", "../tests/test_decomposition.py", TEST_DECOMPOSITION)
        self.assertEqual(os.access(os.path.join(PLUGIN, "scripts", "decomposition.py"), os.X_OK), os.access(forge_file("scripts/forge/decomposition.py"), os.X_OK))

    def test_the_session_may_start_it(self):
        """Forge 1.82.0: also the session, once the task is formed or after a Size Check."""
        fields = self.text.split("\n---\n", 1)[0].splitlines()[1:]
        self.assertEqual([line.split(":", 1)[0] for line in fields], ["description", "argument-hint"])

    def test_what_the_step_file_replaces_stands_in_the_skill(self):
        replaced = read(os.path.join(PLUGIN, PARTS)).split("## What This File Overrides\n", 1)[1].split("\n## ", 1)[0]
        lines = re.findall(r"^- (PHASE \d)(.*)$", replaced, re.M)
        self.assertEqual(len(lines), 7)
        whole = self.text + "\n" + read(os.path.join(PLUGIN, APPROVE))
        phrases = 0
        for phase, line in lines:
            section = whole.split(f"\n## {phase}: ", 1)[1].split("\n## PHASE ", 1)[0]
            for quoted in re.findall(r'"([^"]+)"', re.sub(r'→ (?:"[^"]+"(?:, )?)+', "", line)):  # behind an arrow: the new rule
                for phrase in quoted.split(" … "):
                    with self.subTest(phase, phrase=phrase):
                        self.assertIn(phrase, section)
                        phrases += 1
        self.assertGreaterEqual(phrases, 10)

    def test_a_compaction_cuts_neither_part(self):
        """Z5: Claude Code cuts a skill at 20,000 characters."""
        for name in (SKILL, APPROVE):
            self.assertLess(len(read(os.path.join(PLUGIN, name))), 19000)

    def test_the_sections_that_the_step_file_names_are_its_own(self):
        parts = read(os.path.join(PLUGIN, PARTS))
        replaced = parts.split("## What This File Overrides\n", 1)[1].split("\n## ", 1)[0]
        named = {name for line in replaced.splitlines() if " → " in line for name in re.findall(r'"([^"]+)"', line.rsplit(" → ", 1)[1])}
        self.assertLessEqual(named, set(re.findall(r"^## (.+)$", parts, re.M)))
        self.assertGreaterEqual(len(named), 5)

    def test_research_finds_the_labels_of_a_leaf(self):
        template = read(os.path.join(PLUGIN, "lib/_ticket-form.md")).split("## The Leaf\n", 1)[1].split("```\n", 2)[1]
        self.assertEqual(re.findall(r"^([A-Z][a-z ]+:)", template, re.M), LEAF)
        research = read(os.path.join(PLUGIN, "skills/research/SKILL.md"))
        self.assertIn("starts with `Depends on:`", research)
        self.assertIn("another label of `/soliton:decompose`'s leaf template (`Open questions:`)", research)
        self.assertEqual(LEAF.index("Open questions:"), LEAF.index("Depends on:") + 1)
        for file in (PARTS, "lib/_research-report.md"):  # where an agreement leaf stops
            self.assertIn("## Proposed interface", read(os.path.join(PLUGIN, file)))


if __name__ == "__main__":
    unittest.main()
