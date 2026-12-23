"""The preset `infra` is Forge's devops-engineer without what the engineer's base already says, ported as
plans/009-setup.md, section 4, says.

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure
from tests.test_preset_db import Preset, bullets


class InfraTest(Preset, unittest.TestCase):
    SOURCE = ".claude/templates/agents/devops-engineer.template.md"
    PRESET = "layers/infra.md"
    GONE = {
        "5. Change only what the task needs": ["4. Change only what the task needs"],
        "6. **Comments**": ["6. **Comments**"],
    }
    SAME = ["6. **Comments**"]
    CHANGED = [
        Departure("heading", "\nYou are an expert DevOps engineer specializing in",
                  "# Infrastructure\n\nSpecializing in"),
        Departure("heading", "## Your Workflow\n", "## Infrastructure Workflow\n"),
        Departure("heading", "## Rules\n", "## Infrastructure Rules\n"),
        *bullets("1. Read existing infrastructure", "2. Check constitution", "3. Implement: reuse", "4. Check here",
                 "5. In the report", "1. Never commit", "2. Never run a deploy", "3. Pin dependency versions",
                 "4. Document all manual"),
    ]


if __name__ == "__main__":
    unittest.main()
