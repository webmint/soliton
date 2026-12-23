"""The preset `migration` is Forge's migration-engineer without what the engineer's base already says, ported as
plans/009-setup.md, section 4, says.

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure
from tests.test_preset_db import Preset, bullets


class MigrationTest(Preset, unittest.TestCase):
    SOURCE = ".claude/templates/agents/migration-engineer.template.md"
    PRESET = "layers/migration.md"
    GONE = {
        "6. **Comments**": ["6. **Comments**"],
        "7. **Reuse check**": ["5. **Reuse check**"],
        "8. **Tests**": ["7. **Tests**"],
    }
    SAME = list(GONE)
    # The numbered lists of "Expand-Contract Pattern" and "Deprecation Workflow" stay: the text refers to its step 3.
    CHANGED = [
        Departure("heading", "\nYou are an expert migration engineer specializing in",
                  "# Migration\n\nSpecializing in"),
        Departure("heading", "## Your Workflow\n", "## Migration Workflow\n"),
        Departure("heading", "## Rules\n", "## Migration Rules\n"),
        Departure("bullet", "3. **Expand** and 4. **Migrate**", "- **Expand** and **Migrate**"),
        *bullets("1. **Analyze**", "2. **Plan**", "5. **Verify**", "1. Every step must", "2. Check constitution",
                 "3. Run a migration", "4. Document the migration path", "5. Keep the backwards"),
    ]


if __name__ == "__main__":
    unittest.main()
