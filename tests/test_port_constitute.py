"""The skill constitute is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/009-setup.md, section 6 (CO1 to CO5), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, SKILL_LINE, Departure, check, read

SKILL = "skills/constitute/SKILL.md"
TEMPLATE = "templates/constitution.project.md"
BUDGET = 20000  # P8: Forge's budget for a command, in bytes
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:constitute` again.\"")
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
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/constitute.md", SKILL, CONSTITUTE)

    def test_the_skill_stays_within_forges_budget(self):
        self.assertLess(len(self.text.encode()), BUDGET)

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
