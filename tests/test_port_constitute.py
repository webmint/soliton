"""The skill constitute is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/009-setup.md, section 6 (CO1 to CO5), and of plans/013-checked-claims.md, section 4 (CT1 to CT7), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, REPO, SKILL_LINE, Departure, check, read

SKILL = "skills/constitute/SKILL.md"
TEMPLATE = "templates/constitution.project.md"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:constitute` again.\"")


def checked(after, n=1):
    """The n-th block after the words `after` in plans/013-checked-claims.md, section 4."""
    text = read(os.path.join(REPO, "plans", "013-checked-claims.md")).split("\n## 4. The texts\n", 1)[1].split(after, 1)[1]
    return re.findall(r"^~~~~markdown\n(.*?)^~~~~\n", text, re.M | re.S)[n - 1]


def corrected(text, old, new):
    """A block of the plan with a correction made after the first run of 013-2 (docs/measurements/013-checked-claims.md, c5)."""
    if text.count(old) != 1:
        raise AssertionError(f"not once in the plan's block: {old!r}")
    return text.replace(old, new)


CONSTITUTE = [
    Departure("CO1", "## Prerequisites\n", f"{NOT_SET_UP}\n\n{SKILL_LINE}\n\n## Prerequisites\n"),
    Departure("CO2", "- `.claude/agents/` must contain at least one agent\n", ""),
    Departure("CO3", "`.claude/templates/constitution.template.md`", "`${CLAUDE_PLUGIN_ROOT}/" + TEMPLATE + "`", 2),
    Departure("CO4", "with each `{{…}}` filled from `.claude/project-config.json` (`{{DATE}}`: today)",
              "with each `{{…}}` filled from `CLAUDE.md` (`{{TESTING}}`: from the layer `testing`, else from the code; "
              "`{{DATE}}`: today)"),
    Departure("CO5", "`lintConfigs`, `gateFiles`)",
              "`lintConfigs`, `gateFiles`, for Soliton's checklists in the form that the example in "
              "`check-enforcement-map.py` shows)"),
    Departure("CT1", "across different parts of the codebase and extract:",
              "across different parts of the codebase and extract what to look for; how far it holds, you count (E-PHASE 2):"),
    Departure("CT2", "- Existing `CONTRIBUTING.md` or `CODE_OF_CONDUCT.md`\n",
              "- Existing `CONTRIBUTING.md` or `CODE_OF_CONDUCT.md`\n\n" + checked("\nCT2:\n")),
    Departure("CT3", "gets a concrete code example from it. Tag rules with their source:",
              "gets a concrete code example from it.\n\n" + checked("\nCT3:\n") + "\nTag rules with their source:"),
    Departure("CT4", "rules already in place\n",
              "rules already in place, and only what they refuse: the rest is a rule of its own with its own tag\n"),
    Departure("CT5", "the **Pattern** and **Framework** lines of 3.2 and 3.4 stay.",
              "the values that setup filled in (section 1, the **Pattern** and **Framework** lines of 3.2 and 3.4) stay, unless "
              "the code contradicts them: then correct them, on a re-run after asking."),
    Departure("CT6", "**HARD GATE**", corrected(
        checked("\nCT6, the paragraph"), "line, old → new.",
        "line, old → new, both whole, word for word; only what is contradicted changes, the rest stays.") +
        "\n**HARD GATE**"),
    Departure("CT6", "- **Section 4.2.1**: the project's own NEVER DO list\n",
              "- **Section 4.2.1**: the project's own NEVER DO list\n" + corrected(
                  checked("\nCT6, the paragraph", 2),
                  "each line of `CLAUDE.md`, the memory and the layers that says something else, old → new;",
                  "each listed line and its file, old → new, both whole;") +
              "- **[When places break a rule]**: each place: old code or intended?\n"),  # CT3's question, by the review of 013-2
    Departure("CT6", "Should I make any changes?\"",
              "Should I make any changes? [When lines are listed: And may I change those lines?]\""),
    Departure("CT7", "references the constitution\n",
              "references the constitution, and change the listed lines of the other files that the user said yes to, as listed, "
              "and nothing else there\n"),  # "as listed": with the correction of CT6
    Departure("CT7", "`.claude/quality-profile.json` and the memory entry;",
              "`.claude/quality-profile.json`, the memory entry and the other files you changed;"),
    # A bridge of plans/018-forge-1.85.md, section 4: a named task goes through the door.
    Departure("V10, until 018-3", "in a greenfield one the first `/soliton:research`",
              "in a greenfield one the first task, named in a new session"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/constitute.md", SKILL, CONSTITUTE)

    def test_every_value_of_the_template_is_where_the_skill_looks_for_it(self):
        """CO4: a field of the project's CLAUDE.md, but for the two that the skill explains itself."""
        def names(path):
            return set(re.findall(r"\{\{([A-Z_]+)\}\}", read(os.path.join(PLUGIN, path))))
        explained = {"DATE", "TESTING"}
        self.assertLessEqual({f"{{{{{name}}}}}" for name in explained}, set(re.findall(r"\{\{[A-Z_]+\}\}", self.text)))
        self.assertEqual(names(TEMPLATE) - names("templates/CLAUDE.project.md"), explained)

    def test_the_example_that_the_skill_points_to_names_soliton_s_checklists(self):
        """CO5."""
        example = read(os.path.join(PLUGIN, "scripts", "check-enforcement-map.py")).split("Example binding", 1)[1]
        self.assertIn('"gateFiles": ["$CLAUDE_PLUGIN_ROOT/checklists/*.md"]', example.split('"""', 1)[0])


if __name__ == "__main__":
    unittest.main()
