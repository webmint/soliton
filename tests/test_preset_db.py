"""The preset `db` is Forge's db-engineer without what the engineer's base already says, ported as
plans/009-setup.md, section 4, says. `Preset` holds the checks; the tests of `infra` and `migration` use it too.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import FORGE, PLUGIN, Departure, check, port, read


def the_line(text, start):
    """The one line of the text that begins with `start`, with its line end."""
    found = [line for line in text.splitlines(True) if line.startswith(start)]
    if len(found) != 1:
        raise AssertionError(f"{len(found)} lines begin with {start!r}, not 1")
    return found[0]


def bullets(*starts):
    """A departure for each numbered item that becomes a bullet, by the first words of the item."""
    return [Departure("bullet", start, re.sub(r"^\d+\. ", "- ", start)) for start in starts]


class Preset:
    """The checks of one preset. A line is named by its number and its first words.

    SOURCE: Forge's template. PRESET: the ported file. CHANGED: the departures that change a line.
    GONE: the start of each line of Forge that the preset leaves out -> the starts of the base's lines that cover it.
    SAME: those of GONE that stand word for word in the base.
    """
    maxDiff = None

    def setUp(self):
        self.source = port(read(os.path.join(FORGE, self.SOURCE)), self.PRESET)
        self.base = read(os.path.join(PLUGIN, "agents", "engineer.md"))

    def test_the_preset_is_forges_template_with_the_named_departures(self):
        gone = [Departure("gone", the_line(self.source, start), "") for start in self.GONE]
        check(self.SOURCE, self.PRESET, gone + self.CHANGED)

    def test_the_base_has_a_line_for_every_line_that_is_gone(self):
        for start, covering in self.GONE.items():
            self.assertTrue(covering, start)
            for line in covering:
                the_line(self.base, line)

    def test_the_long_rules_that_are_gone_stand_word_for_word_in_the_base(self):
        for start in self.SAME:
            removed = the_line(self.source, start).replace("<PLUGIN>", "${CLAUDE_PLUGIN_ROOT}")
            [covering] = self.GONE[start]
            self.assertEqual(re.sub(r"^\d+\. ", "", removed).rstrip("\n"),
                             re.sub(r"^\d+\. ", "", the_line(self.base, covering)).rstrip("\n"))


class DbTest(Preset, unittest.TestCase):
    SOURCE = ".claude/templates/agents/db-engineer.template.md"
    PRESET = "layers/db.md"
    GONE = {
        "5. Run the lint and the tests you wrote":
            ["3. **Verify**: Run the type check, the lint and the tests you wrote"],
        "1. Always read files before modifying them; check `.claude/memory/MEMORY.md` for known pitfalls":
            ["1. Always read files before modifying them", "3. Check `.claude/memory/MEMORY.md` for known pitfalls"],
        "4. Change only what the task needs; replacing a copy your change needs with the shared definition is inside it":
            ["4. Change only what the task needs, and never refactor code outside its scope; replacing a copy "
             "your change needs with the shared definition is inside it"],
        "5. **Reuse check**": ["5. **Reuse check**"],
        "6. **Comments**": ["6. **Comments**"],
        "7. **Tests**": ["7. **Tests**"],
    }
    SAME = ["5. **Reuse check**", "6. **Comments**", "7. **Tests**"]
    CHANGED = [
        Departure("heading", "\nYou are an expert database engineer with deep knowledge of",
                  "# Database\n\nDeep knowledge of"),
        Departure("heading", "## Your Workflow\n", "## Database Workflow\n"),
        Departure("heading", "## Rules\n", "## Database Rules\n"),
        *bullets("1. Read existing schema", "2. Check constitution", "3. Design schema changes",
                 "4. Write the migration", "2. Never delete data", "3. State the purpose"),
    ]


if __name__ == "__main__":
    unittest.main()
