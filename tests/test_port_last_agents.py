"""The agents api-designer and design-auditor are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the
departures of plans/016-last-agents.md, section 4, listed here. That each has its line in the hook: tests/test_mix_layer.py;
that the tables and `implement` name them: tests/test_port_breakdown.py.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import FORGE, GATE, MODELS, PLUGIN, Departure, check, read

PATHS = "The project's source folders are in `CLAUDE.md` → \"Project Structure\", below the Source Root it names."
TEST_RULES = "8. **Tests**: follow `${CLAUDE_PLUGIN_ROOT}/lib/_test-rules.md`"
STYLING = "5. Check constitution for design/styling rules"
CHECKS = f"check you run (type check, lint, tests) goes through {GATE}"
AGENTS = {
    "api-designer": [
        Departure("DE1", "model: {{MODEL_THINK}}\n", f"model: {MODELS['think']}\n"),
        Departure("DE2", "specializing in {{API_LAYER}} API design and contract-first development.",
                  "specializing in API design for the project's API layer (`CLAUDE.md` → \"Architecture\") and contract-first "
                  "development."),
        Departure("DE3", "{{PROJECT_PATHS}}", PATHS),
        Departure("GA9", TEST_RULES, f"{TEST_RULES}; a {CHECKS}"),
    ],
    "design-auditor": [
        Departure("DU1", "model: {{MODEL_DO}}\n", f"model: {MODELS['do']}\n"),
        Departure("DU2", "{{PROJECT_PATHS}}", PATHS),
        Departure("GA10", STYLING, f"{STYLING}\n6. A {CHECKS}"),
    ],
}


class LastAgentsTest(unittest.TestCase):
    maxDiff = None

    def test_the_agents_are_forges(self):
        for name, departures in AGENTS.items():
            with self.subTest(name):
                check(f".claude/templates/agents/{name}.template.md", f"agents/{name}.md", departures)

    def test_no_placeholder_is_left_and_tools_and_effort_are_forges(self):
        for name in AGENTS:
            text = read(os.path.join(PLUGIN, "agents", f"{name}.md"))
            template = read(os.path.join(FORGE, ".claude", "templates", "agents", f"{name}.template.md"))
            with self.subTest(name):
                self.assertNotIn("{{", text)
                for field in ("tools", "effort"):
                    line = re.compile(rf"^{field}: .*$", re.M)
                    self.assertEqual(line.findall(text)[0], line.findall(template)[0])

    def test_every_agent_of_forges_has_its_counterpart(self):
        """The six engineers are `engineer` with a layer; every other template is an agent of the same name."""
        names = {file[:-len(".template.md")] for file in os.listdir(os.path.join(FORGE, ".claude", "templates", "agents"))}
        self.assertEqual(len(names), 16)
        for name in names:
            with self.subTest(name):
                layer = {"devops-engineer": "infra"}.get(name, name[:-len("-engineer")])
                own = os.path.isfile(os.path.join(PLUGIN, "agents", f"{name}.md"))
                self.assertTrue(own or name.endswith("-engineer") and os.path.isfile(os.path.join(PLUGIN, "layers", f"{layer}.md")))


if __name__ == "__main__":
    unittest.main()
