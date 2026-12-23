"""The preset `mobile` is Forge's mobile-engineer without the lines that `soliton:engineer` already has, with the
departures of plans/009-setup.md, section 4, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import unittest

from tests.port_rules import FORGE, GATE, PLUGIN, Departure, check, port, read

SOURCE = ".claude/templates/agents/mobile-engineer.template.md"
PRESET = "layers/mobile.md"
BASE = "agents/engineer.md"

# A line of Forge's template that is gone -> the line of the base that covers it. A line that ends in "..." is given by
# its start, and there the base has the whole line word for word.
COVERED = {
    "- No hand-written type where a generated or shared one describes the shape: ...":
        "- No hand-written type where a generated or shared one describes the shape: ...",
    "1. Always read files before modifying them": "1. Always read files before modifying them",
    "2. Check `constitution.md` before making architectural decisions":
        "2. Check `constitution.md` before making structural decisions",
    "3. Check `.claude/memory/MEMORY.md` for known pitfalls": "3. Check `.claude/memory/MEMORY.md` for known pitfalls",
    "4. Change only what the task needs, and never refactor code outside its scope; replacing a copy ...":
        "4. Change only what the task needs, and never refactor code outside its scope; replacing a copy ...",
    "6. **Reuse check**: before you write a new exported symbol ...":
        "5. **Reuse check**: before you write a new exported symbol ...",
    "7. **Comments**: a doc comment only on public API ...": "6. **Comments**: a doc comment only on public API ...",
    "8. **Tests**: follow `.claude/commands/_test-rules.md`":
        "7. **Tests**: follow `${CLAUDE_PLUGIN_ROOT}/lib/_test-rules.md`",
}
# A part of a line of Forge's workflow that is gone -> the line of the base that covers it. The rest of the line stays.
COVERED_PARTS = {
    "After the reuse check, write typed code; project patterns guide structure and naming":
        "2. **Implement**: After the reuse check, write the change; project patterns guide structure and naming",
    "Run the type check, the lint and the tests you wrote.":
        f"3. **Verify**: Run the type check, the lint and the tests you wrote, each through {GATE}",
}


def forge(first, last):
    """The lines first to last of Forge's template."""
    return "".join(read(os.path.join(FORGE, SOURCE)).splitlines(True)[first - 1:last])


def ported(first, last):
    """The same lines after the common replacements, as the old text of a departure."""
    return port(forge(first, last), PRESET)


DEPARTURES = [
    Departure("lines 8-9", ported(8, 9), "# Mobile\n\n{{FRAMEWORK}} development with {{LANGUAGE}}.\n"),
    Departure("line 46", ported(46, 46), ""),
    Departure("line 54", "## Your Workflow\n", "## Mobile Workflow\n"),
    Departure("line 56", "1. **Analyze**", "- **Analyze**"),
    Departure("line 57", "2. **Plan**", "- **Plan**"),
    Departure("line 58", "3. **Implement**: After the reuse check, write typed code; project patterns guide structure "
                         "and naming\n", "- **Implement**: Write typed code\n"),
    Departure("line 59", "4. **Verify**: Run the type check, the lint and the tests you wrote. Run the app",
              "- **Verify**: Run the app"),
    Departure("line 60", "5. **Report**", "- **Report**"),
    Departure("lines 68-73", ported(68, 73), "## Mobile Rules\n\n"),
    Departure("line 74", "5. Never hardcode", "- Never hardcode"),
    Departure("lines 75-77", ported(75, 77), ""),
]
GONE = [(46, 46), (70, 73), (75, 77)]


class MobilePresetTest(unittest.TestCase):
    maxDiff = None

    def only_line(self, text, wanted):
        """The one line of the text that is `wanted`, or starts with it when it ends in "..."."""
        start = wanted.removesuffix("...")
        found = [line for line in text.splitlines() if line == wanted or start != wanted and line.startswith(start)]
        self.assertEqual(len(found), 1, wanted)
        return found[0]

    def test_the_preset_is_forges_engineer_without_the_base(self):
        check(SOURCE, PRESET, DEPARTURES)

    def test_the_base_covers_every_line_that_is_gone(self):
        source, base = read(os.path.join(FORGE, SOURCE)), read(os.path.join(PLUGIN, BASE))
        gone = [line for first, last in GONE for line in forge(first, last).splitlines()]
        self.assertEqual([self.only_line(source, line) for line in COVERED], gone)
        for old, new in COVERED.items():
            covering = self.only_line(base, new)
            if old.endswith("..."):
                self.assertEqual(covering.split(" ", 1)[1], self.only_line(source, old).split(" ", 1)[1])
        for part, line in COVERED_PARTS.items():
            self.assertEqual(source.count(part), 1, part)
            self.only_line(base, line)


if __name__ == "__main__":
    unittest.main()
