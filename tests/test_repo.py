"""Repository invariants: the marketplace lists the plugin it ships, Orca's hook exists, ported files keep no Forge paths.

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(REPO, "plugin")

# Paths that only exist in a Forge install or in the snapshot; a file ported into the plugin must not point to them.
FORGE_PATHS = re.compile(r"reference/forge-|scripts/forge/|\.claude/commands/_|\.claude/commands/frg/|\.claude/templates/")


def load(path):
    with open(os.path.join(REPO, path), encoding="utf-8") as handle:
        return json.load(handle)


class MarketplaceTest(unittest.TestCase):
    def test_every_listed_plugin_exists_with_the_same_name(self):
        market = load(".claude-plugin/marketplace.json")
        self.assertTrue(market["plugins"])
        for entry in market["plugins"]:
            source = os.path.normpath(os.path.join(REPO, entry["source"]))
            manifest = os.path.join(source, ".claude-plugin", "plugin.json")
            self.assertTrue(os.path.isfile(manifest), manifest)
            self.assertEqual(load(os.path.relpath(manifest, REPO))["name"], entry["name"])


class OrcaTest(unittest.TestCase):
    def test_setup_hook_script_exists(self):
        with open(os.path.join(REPO, "orca.yaml"), encoding="utf-8") as handle:
            text = handle.read()
        scripts = re.findall(r"show-toplevel\)/([^\"]+)\"", text)
        self.assertIn("scripts/orca/setup.sh", scripts)
        for script in scripts:
            self.assertTrue(os.path.isfile(os.path.join(REPO, script)), script)


class PortedFilesTest(unittest.TestCase):
    def test_plugin_files_keep_no_forge_paths(self):
        offenders = []
        for root, _dirs, files in os.walk(PLUGIN):
            for name in files:
                path = os.path.join(root, name)
                try:
                    with open(path, encoding="utf-8") as handle:
                        text = handle.read()
                except UnicodeDecodeError:
                    continue
                for number, line in enumerate(text.splitlines(), 1):
                    if FORGE_PATHS.search(line):
                        offenders.append(f"{os.path.relpath(path, REPO)}:{number}: {line.strip()}")
        self.assertEqual(offenders, [], "\n".join(offenders))


if __name__ == "__main__":
    unittest.main()
