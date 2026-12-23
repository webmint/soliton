"""The engineer and the preset `frontend` hold Forge's frontend-engineer, divided as plans/002-union.md, section 4, says.

Every line of Forge's template stands word for word, and in Forge's order, in the part that the plan gives it to, and
neither part holds a line of its own, except for the departures D3-D9 of the plan, listed here. A plan that changes a
sentence on purpose changes this list.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import GATE, MODELS

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(REPO, "reference", "forge-1.73.1", ".claude", "templates", "agents",
                      "frontend-engineer.template.md")
BASE = os.path.join(REPO, "plugin", "agents", "engineer.md")
PRESET = os.path.join(REPO, "plugin", "layers", "frontend.md")

PLACEHOLDERS = {"FRAMEWORK", "LANGUAGE", "STYLING", "STATE_MANAGEMENT", "TESTING", "BUILD_TOOL", "PROJECT_PATHS",
                "TYPE_SAFETY_RULES"}
# The lines of Forge's template that the base keeps, by number; all others go to the preset, line 60 (a heading) to both.
IN_BASE = [44, 60, 63, 68, *range(70, 76)]
IN_BOTH = [60]

# Lines of Forge's template that are in neither file as they stand.
GONE = {
    "You are an expert frontend engineer specializing in {{FRAMEWORK}} development with {{LANGUAGE}}.": "D3",
    "**Implement**: After the reuse check, write clean, typed components; project patterns guide structure and naming":
        "D6",
    "**Verify**: Run the type check, the lint and the tests you wrote; check the states the component has (loading, "
    "error, empty, populated), in the browser when one is available": "D7",
    "**Tests**: follow `.claude/commands/_test-rules.md`": "D9",
}
# Lines that Forge's template does not have.
NEW_IN_BASE = {
    "You are an expert engineer.": "D3",
    "When the first line of your prompt is `Layer: <name>`, the prompt also holds the section `## Project layer: "
    "<name>` with this project's framework, paths and conventions for your work. If that section is missing, change "
    "nothing: stop and report that the project's layer did not reach you.": "D4",
    "**Analyze**: Read existing code to understand patterns": "D5",
    "**Implement**: After the reuse check, write the change; project patterns guide structure and naming": "D6",
    f"**Verify**: Run the type check, the lint and the tests you wrote, each through {GATE}": "D7, GA1",
    "**Tests**: follow `${CLAUDE_PLUGIN_ROOT}/lib/_test-rules.md`": "D9",
}
NEW_IN_PRESET = {
    "{{FRAMEWORK}} development with {{LANGUAGE}}.": "D3",
    "**Implement**: Write clean, typed components": "D6",
    "**Verify**: Check the states the component has (loading, error, empty, populated), in the browser when one is "
    "available": "D7",
    "# Frontend": "D8",
    "## Frontend Workflow": "D8",
}


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def split(path):
    """The frontmatter as a dictionary, and the text below it."""
    _, head, body = read(path).split("---\n", 2)
    return dict(line.split(": ", 1) for line in head.splitlines()), body


def lines(text):
    """The lines that are not empty, without the number or the bullet at their start."""
    return [re.sub(r"^(?:\d+\. |- )", "", line) for line in text.splitlines() if line]


class EngineerTextTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.forge_head, _ = split(SOURCE)
        self.base_head, self.base = split(BASE)
        self.preset = read(PRESET)

    def forge(self, wanted):
        """Forge's lines below the frontmatter whose number is wanted, without the departures."""
        numbered = enumerate(read(SOURCE).splitlines(), 1)
        return [line for number, text in numbered if number > 7 and wanted(number) for line in lines(text)
                if line not in GONE]

    def test_the_base_holds_its_lines_of_forge_in_order_and_the_named_departures(self):
        held = lines(self.base)
        self.assertEqual([line for line in held if line not in NEW_IN_BASE], self.forge(lambda n: n in IN_BASE))
        self.assertEqual(sorted(line for line in held if line in NEW_IN_BASE), sorted(NEW_IN_BASE))

    def test_the_preset_holds_all_other_lines_of_forge_in_order_and_the_named_departures(self):
        held = lines(self.preset)
        self.assertEqual([line for line in held if line not in NEW_IN_PRESET],
                         self.forge(lambda n: n not in IN_BASE or n in IN_BOTH))
        self.assertEqual(sorted(line for line in held if line in NEW_IN_PRESET), sorted(NEW_IN_PRESET))

    def test_every_departure_still_names_a_line_of_forge(self):
        self.assertLessEqual(set(GONE), set(lines(read(SOURCE))))

    def test_frontmatter(self):
        self.assertEqual(list(self.base_head), list(self.forge_head))
        self.assertEqual(self.base_head["name"], "engineer")
        self.assertEqual(self.base_head["model"], MODELS["do"])
        self.assertIn("`Layer: <name>`", self.base_head["description"])
        for field in ("tools", "effort"):
            self.assertEqual(self.base_head[field], self.forge_head[field])

    def test_placeholders_stand_only_in_the_preset(self):
        self.assertNotIn("{{", read(BASE))
        self.assertEqual(set(re.findall(r"\{\{(.*?)\}\}", self.preset)), PLACEHOLDERS)

    def test_reuse_and_comment_rules_equal_forges(self):
        for number in ("5", "6"):
            rule = re.compile(rf"^{number}\. .*$", re.M)
            self.assertEqual(rule.findall(self.base), rule.findall(read(SOURCE))[-1:])


if __name__ == "__main__":
    unittest.main()
