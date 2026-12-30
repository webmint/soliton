"""The templates that setup fills for a project are Forge's after the rules of the port (plans/003-first-skills.md,
section 5) and the departures of plans/009-setup.md, section 7.

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import unittest

from tests.port_rules import PLUGIN, Departure, check, forge_file, read

# A file of the project holds no path of the plugin, and says whose file it names (P5).
CONSTITUTION = [
    Departure("P5", "`<PLUGIN>/lib/storage-rules.md` → \"Constitution and CLAUDE.md\"",
              "Soliton's `storage-rules.md` → \"Constitution and CLAUDE.md\""),
    Departure("P5", "`<PLUGIN>/lib/storage-rules.md` → \"Where a Rule Goes\"", "Soliton's `storage-rules.md` → \"Where a Rule Goes\""),
    Departure("P5", '`_session-rules.md` → "Key Rules"', 'Soliton\'s `_session-rules.md` → "Key Rules"', 3),
    Departure("P5", '`python3 "<PLUGIN>/scripts/rules-for.py" check`', "Soliton's `rules-for.py check`"),
]
MEMORY = [Departure("ME1", '`<PLUGIN>/lib/storage-rules.md`, "Memory Entry Rules"',
                    '"Memory Entry Rules" in Soliton\'s `storage-rules.md`')]


class TextTest(unittest.TestCase):
    maxDiff = None

    def test_constitution(self):
        check(".claude/templates/constitution.template.md", "templates/constitution.project.md", CONSTITUTION)

    def test_memory(self):
        check(".claude/templates/memory.template.md", "templates/MEMORY.project.md", MEMORY)

    def test_the_sections_that_the_two_texts_name_are_there(self):
        rules = read(os.path.join(PLUGIN, "lib", "storage-rules.md"))
        for heading in ("## Memory Entry Rules", "## Constitution and CLAUDE.md", "### Where a Rule Goes"):
            self.assertIn(f"\n{heading}\n", rules)
        self.assertIn('"Constitution and CLAUDE.md" there', read(os.path.join(PLUGIN, "templates", "MEMORY.project.md")))

    def test_no_path_of_the_plugin_gets_into_a_file_of_the_project(self):
        for name in ("constitution.project.md", "MEMORY.project.md", "settings.project.json"):
            with self.subTest(name):
                text = read(os.path.join(PLUGIN, "templates", name))
                self.assertNotIn("<PLUGIN>", text)
                self.assertNotIn("CLAUDE_PLUGIN_ROOT", text)


class SettingsTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.forge = json.loads(read(forge_file(".claude/templates/settings.template.json")))
        self.ours = json.loads(read(os.path.join(PLUGIN, "templates", "settings.project.json")))

    def test_the_marketplace_and_the_plugin_are_soliton(self):
        """SE1, and SE2: Forge's own plugin is gone."""
        self.assertEqual(self.forge.pop("enabledPlugins"), {"claude-code-setup@claude-plugins-official": True})
        self.assertEqual(self.ours.pop("enabledPlugins"), {"soliton@soliton": True})
        self.assertEqual(self.ours.pop("extraKnownMarketplaces"),
                         {"soliton": {"source": {"source": "github", "repo": "webmint/soliton"}}})
        self.assertEqual(list(self.ours), list(self.forge))

    def test_the_permissions_are_forges_without_read_and_with_skill(self):
        """SE3 and SE4."""
        forge, ours = self.forge["permissions"].pop("allow"), self.ours["permissions"].pop("allow")
        self.assertIn("Read", forge)
        self.assertNotIn("Skill", forge)
        self.assertEqual(ours.count("Skill"), 1)
        self.assertEqual([rule for rule in ours if rule != "Skill"], [rule for rule in forge if rule != "Read"])

    def test_every_other_key_is_forges(self):
        for settings in (self.forge, self.ours):
            settings.pop("enabledPlugins")
            settings["permissions"].pop("allow")
        self.ours.pop("extraKnownMarketplaces")
        self.assertEqual(self.ours, self.forge)


if __name__ == "__main__":
    unittest.main()
