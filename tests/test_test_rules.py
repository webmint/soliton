"""The ported test rules equal Forge's file after the replacements of plans/002-union.md, section 4, and nothing else differs.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(REPO, "reference", "forge-1.73.1", ".claude", "commands", "_test-rules.md")
PORTED = os.path.join(REPO, "plugin", "lib", "_test-rules.md")

FRONTMATTER = "---\ndisable-model-invocation: true\nuser-invocable: false\n---\n"
REPLACEMENTS = [
    ("/frg:", "/soliton:"),
    ("frg/breakdown.md", "/soliton:breakdown"),
    (".claude/commands/_test-rules.md", "_test-rules.md"),
    ("Like every Forge text", "Like every Soliton text"),
]


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


class TestRulesTest(unittest.TestCase):
    maxDiff = None

    def test_ported_file_equals_the_reference_after_the_replacements(self):
        expected = read(SOURCE)
        self.assertTrue(expected.startswith(FRONTMATTER))
        expected = expected[len(FRONTMATTER):]
        for old, new in REPLACEMENTS:
            self.assertIn(old, expected)
            expected = expected.replace(old, new)
        self.assertEqual(read(PORTED), expected)


if __name__ == "__main__":
    unittest.main()
