"""The preset `core` is Forge's architect, the agent that had a project's core there, without what the engineer's base
already says and without what belongs to the architect's own work, ported as plans/013-checked-claims.md, section 4, says.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import FORGE, PLUGIN, REPO, Departure, check, port, read
from tests.test_preset_db import the_line

SOURCE = ".claude/templates/agents/architect.template.md"
PRESET = "layers/core.md"
BASE = "agents/engineer.md"

# The number of a line of Forge's template that is gone -> the starts of the base's lines that cover it.
COVERED = {
    49: ["## Your Workflow"],
    51: ["1. **Analyze**: Read existing code to understand patterns"],
    52: ["4. Change only what the task needs, and never refactor code outside its scope"],
    53: ["2. **Implement**: After the reuse check, write the change; project patterns guide structure and naming"],
    54: ["3. **Verify**: Run the type check, the lint and the tests you wrote"],
    59: ["2. **Implement**: After the reuse check, write the change; project patterns guide structure and naming"],
    60: ["7. **Tests**: follow `${CLAUDE_PLUGIN_ROOT}/lib/_test-rules.md`"],
    85: ["## Rules"],
    87: ["1. Always read files before modifying them"],
    88: ["2. Check `constitution.md` before making structural decisions"],
    89: ["3. Check `.claude/memory/MEMORY.md` for known pitfalls"],
    90: ["4. Change only what the task needs, and never refactor code outside its scope"],
    91: ["5. **Reuse check**"],
    92: ["6. **Comments**"],
}
SAME = [89, 90, 91, 92]  # word for word in the base
# First and last line -> why the preset does not have them: they are the architect's own.
ARCHITECTS_OWN = {
    (16, 16): "the API layer: code of the core has none",
    (23, 27): "what the architect is asked for, as a reviewer, for a task and for a design question",
    (62, 83): "the output format of a design question",
}


def forge(first, last):
    """The lines first to last of Forge's template."""
    return "".join(read(os.path.join(FORGE, SOURCE)).splitlines(True)[first - 1:last])


def ported(first, last):
    """The same lines after the common replacements, as the old text of a departure."""
    return port(forge(first, last), PRESET)


DEPARTURES = [
    Departure("lines 8-9", ported(8, 9), "# Core\n\n{{LANGUAGE}} code that other packages or applications build on.\n"),
    Departure("line 16", ported(16, 16), ""),
    Departure("lines 23-28", ported(23, 28), ""),
    Departure("lines 49-55", ported(49, 55), ""),
    Departure("lines 59-92", ported(59, 92), ""),
]


class CorePresetTest(unittest.TestCase):
    maxDiff = None

    def test_the_preset_is_forges_architect_with_the_named_departures(self):
        check(SOURCE, PRESET, DEPARTURES)

    def test_the_preset_is_the_plans_text(self):
        plan = read(os.path.join(REPO, "plans", "013-checked-claims.md")).split("\n### The preset `core`\n", 1)[1]
        self.assertEqual(read(os.path.join(PLUGIN, PRESET)), re.search(r"^~~~~markdown\n(.*?)^~~~~\n", plan, re.M | re.S).group(1))

    def test_every_line_that_is_gone_has_its_place(self):
        preset = read(os.path.join(PLUGIN, PRESET)).splitlines()
        own = {n for first, last in ARCHITECTS_OWN for n in range(first, last + 1)}
        lines = forge(1, 1000).splitlines()
        gone = {n for n, line in enumerate(lines, 1) if n > 9 and line and line not in preset}
        written = {n for n in own if lines[n - 1]}
        self.assertEqual(gone, set(COVERED) | written)
        self.assertEqual(written & set(COVERED), set())

    def test_the_base_covers_what_is_left_to_it(self):
        base = read(os.path.join(PLUGIN, BASE))
        for number, covering in COVERED.items():
            with self.subTest(number):
                for start in covering:
                    the_line(base, start)
        for number in SAME:
            [covering] = COVERED[number]
            self.assertEqual(forge(number, number), the_line(base, covering))


if __name__ == "__main__":
    unittest.main()
