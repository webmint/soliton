"""The helper of the port (`tests/port_rules.py`) on made-up files: it gives each form its replacements, and it finds
every difference that no departure names.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import tempfile
import unittest
from unittest import mock

from tests import port_rules
from tests.port_rules import Departure, check, check_parts, port

COMMAND = """# /frg:walk — Walk the Dog

Read `.claude/commands/_leash.md` → "Knots", then run `python3 scripts/forge/walk.py --far`.

## PHASE 1: Out

Go out, as `frg/feed.md` says.

## PHASE 2: Back

Run `scripts/forge/gate.sh back -- <command>`; `scripts/forge/walk.py` is older than Forge 1.2.
"""
SKILL = """---
description: Walk the Dog
---

# /soliton:walk — Walk the Dog

Read `${CLAUDE_PLUGIN_ROOT}/lib/_leash.md` → "Knots", then run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/walk.py" --far`.

## PHASE 1: Out

Go out, as `/soliton:feed` says.

## PHASE 2: Back

Run `"${CLAUDE_PLUGIN_ROOT}/scripts/gate.sh" back -- <command>`; `${CLAUDE_PLUGIN_ROOT}/scripts/walk.py` is older than Forge 1.2.
"""
SOURCE = ".claude/commands/frg/walk.md"
PORTED = "skills/walk/SKILL.md"
FRONTMATTER = "---\nuser-invocable: false\n---\n"


class PortTest(unittest.TestCase):
    """What becomes of a text in each form."""

    def test_a_skill(self):
        self.assertEqual(port(COMMAND, PORTED), SKILL)

    def test_a_skill_keeps_the_frontmatter_of_forges_command(self):
        head = "---\ndescription: Ready for /frg:feed.\ndisable-model-invocation: true\n---\n\n# /frg:walk — Walk\n"
        self.assertEqual(port(head, PORTED), head.replace("frg:", "soliton:"))

    def test_a_skill_without_a_title_fails(self):
        with self.assertRaisesRegex(AssertionError, "no title"):
            port("# Walk\n", PORTED)

    def test_an_agent_keeps_its_frontmatter(self):
        self.assertEqual(port("---\nname: a\n---\n\nRun `python3 scripts/forge/a.py`\n", "agents/a.md"),
                         '---\nname: a\n---\n\nRun `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/a.py"`\n')

    def test_a_step_file_loses_its_frontmatter(self):
        for ported in ("lib/_a.md", "skills/walk/back.md", "checklists/a.md"):
            self.assertEqual(port(f"{FRONTMATTER}# A\n\n---\nb\n---\n", ported), "# A\n\n---\nb\n---\n")

    def test_every_path_and_name(self):
        for forge, soliton in (
            (".claude/commands/frg/fix.md", "<PLUGIN>/skills/fix/SKILL.md"),
            (".claude/commands/_a.md", "<PLUGIN>/lib/_a.md"),
            (".claude/storage-rules.md", "<PLUGIN>/lib/storage-rules.md"),
            ("scripts/forge/a.py", "<PLUGIN>/scripts/a.py"),
            (".claude/hooks/forge/a.py", "<PLUGIN>/hooks/a.py"),
            (".claude/checklists/{a,b}.md", "<PLUGIN>/checklists/{a,b}.md"),
            (".claude/templates/agents/a.template.md", "<PLUGIN>/agents/a.md"),
            ("/frg:[command]", "/soliton:[command]"),
            ("the skill frg:fix", "the skill soliton:fix"),
            ("frg/review-pr.md", "/soliton:review-pr"),
        ):
            with self.subTest(forge):
                self.assertEqual(port(forge, "lib/_a.md"), soliton)

    def test_only_a_command_gets_quotes(self):
        for forge, soliton in (
            ("python3 .claude/hooks/forge/a.py --report", 'python3 "<PLUGIN>/hooks/a.py" --report'),
            ("run `python3\nscripts/forge/a.py init`", 'run `python3\n"<PLUGIN>/scripts/a.py" init`'),
            ("scripts/forge/gate.sh a -- python3 scripts/forge/a.py b",
             '"<PLUGIN>/scripts/gate.sh" a -- python3 "<PLUGIN>/scripts/a.py" b'),
            ("`scripts/forge/gate.sh` and `scripts/forge/a.py copies`", "`<PLUGIN>/scripts/gate.sh` and "
             "`<PLUGIN>/scripts/a.py copies`"),
        ):
            with self.subTest(forge):
                self.assertEqual(port(forge, "scripts/a.py"), soliton)

    def test_what_stays_for_a_departure(self):
        for text in ("Forge", "FORGE_X=1", "refs/forge/squash", "<project>/scripts/forge/", "`_a.md` → B",
                     ".claude/commands/**/*.md", ".claude/memory/MEMORY.md", ".claude/agents/a.md", "{{MODEL_DO}}",
                     "$ARGUMENTS"):
            with self.subTest(text):
                self.assertEqual(port(text, "lib/_a.md"), text)


class CheckTest(unittest.TestCase):
    """A port that follows the rules passes; anything else is found."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        for name in ("FORGE", "PLUGIN"):
            patch = mock.patch.object(port_rules, name, os.path.join(folder.name, name))
            patch.start()
            self.addCleanup(patch.stop)
        self.write(port_rules.FORGE, SOURCE, COMMAND)
        self.write(port_rules.PLUGIN, PORTED, SKILL)

    def write(self, root, path, text):
        os.makedirs(os.path.dirname(os.path.join(root, path)), exist_ok=True)
        with open(os.path.join(root, path), "w", encoding="utf-8", newline="") as handle:
            handle.write(text)

    def ported(self, text, path=PORTED):
        self.write(port_rules.PLUGIN, path, text)

    def test_a_faithful_port_passes(self):
        check(SOURCE, PORTED)

    def test_every_unnamed_difference_is_found(self):
        for text in (SKILL.replace("Go out", "Step out"), SKILL + "\n", SKILL[:-1], SKILL.replace("\n", "\r\n"),
                     SKILL.replace("Go out, as `/soliton:feed` says.\n", ""), COMMAND):
            self.ported(text)
            with self.assertRaisesRegex(AssertionError, "skills/walk/SKILL.md differs"):
                check(SOURCE, PORTED)

    def test_the_message_shows_the_line(self):
        self.ported(SKILL.replace("Go out", "Step out"))
        with self.assertRaisesRegex(AssertionError, r"(?s)-Go out, as.*\+Step out, as"):
            check(SOURCE, PORTED)

    def test_a_missing_file_is_found(self):
        with self.assertRaisesRegex(AssertionError, "lib/_walk.md: missing"):
            check(SOURCE, "lib/_walk.md")

    def test_departures_apply_in_their_order(self):
        self.ported(SKILL.replace("Go out, as `/soliton:feed` says", "Go far out"))
        check(SOURCE, PORTED, [Departure("W1", "Go out", "Go far out"),
                               Departure("W2", "far out, as `/soliton:feed` says", "far out")])

    def test_a_named_departure_that_was_not_made_is_found(self):
        with self.assertRaisesRegex(AssertionError, "differs"):
            check(SOURCE, PORTED, [Departure("W1", "Go out", "Go far out")])

    def test_a_departure_whose_old_text_does_not_occur_as_often_as_it_says_fails(self):
        for departure in (Departure("W1", "Stay in", "Go in"), Departure("W1", "PHASE", "STEP"),
                          Departure("W1", "PHASE", "STEP", 3), Departure("W1", "/frg:feed", "/soliton:play"),
                          Departure("W1", "", "x")):
            with self.subTest(departure), self.assertRaisesRegex(AssertionError, "departure W1: its old text occurs"):
                check(SOURCE, PORTED, [departure])
        self.ported(SKILL.replace("PHASE", "STEP"))
        check(SOURCE, PORTED, [Departure("W1", "PHASE", "STEP", 2)])

    # A file cut in parts (P8)

    READ_ON = "\nRead `${CLAUDE_PLUGIN_ROOT}/skills/walk/back.md` now.\n"
    BACK = """## PHASE 2: Back

Run `"<PLUGIN>/scripts/gate.sh" back -- <command>`; `<PLUGIN>/scripts/walk.py` is older than Forge 1.2.
"""

    def cut(self):
        self.ported(SKILL.split("## PHASE 2")[0][:-1] + self.READ_ON)
        self.ported(self.BACK, "skills/walk/back.md")
        end = "Go out, as `/soliton:feed` says.\n\n"
        return [(None, PORTED, [Departure("W1", end, end[:-1] + self.READ_ON)]),
                ("## PHASE 2: Back", "skills/walk/back.md", [])]

    def test_parts_that_are_the_whole_file_pass_each_in_its_form(self):
        check_parts(SOURCE, self.cut())

    def test_a_missing_part_is_found(self):
        parts = self.cut()
        with self.assertRaisesRegex(AssertionError, "SKILL.md differs"):
            check_parts(SOURCE, parts[:1])
        os.remove(os.path.join(port_rules.PLUGIN, "skills/walk/back.md"))
        with self.assertRaisesRegex(AssertionError, "skills/walk/back.md: missing"):
            check_parts(SOURCE, parts)

    def test_a_changed_word_in_a_part_is_found(self):
        parts = self.cut()
        self.ported(self.BACK.replace("older", "newer"), "skills/walk/back.md")
        with self.assertRaisesRegex(AssertionError, "skills/walk/back.md differs"):
            check_parts(SOURCE, parts)

    def test_a_cut_needs_a_heading_that_stands_once_and_in_order(self):
        first, back = self.cut()
        for parts in ([first, ("## PHASE 3", *back[1:])], [first, ("## PHASE 2", *back[1:])],
                      [first, back, ("## PHASE 1: Out", "skills/walk/out.md", [])]):
            with self.subTest(parts[-1][0]), self.assertRaisesRegex(AssertionError, "its first line has to stand once"):
                check_parts(SOURCE, parts)
        self.write(port_rules.FORGE, SOURCE, COMMAND + "\n## PHASE 2: Back\n")
        with self.assertRaisesRegex(AssertionError, "its first line has to stand once"):
            check_parts(SOURCE, [first, back])


if __name__ == "__main__":
    unittest.main()
