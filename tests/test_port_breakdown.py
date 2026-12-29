"""The skill breakdown and the agent architect are Forge's, ported by the rules of plans/003-first-skills.md, section 5,
with the departures of plans/007-plan-breakdown.md, sections 5 and 6 (BR1 to BR9, one place of P4, AR1 to AR7) and the
clause that plans/012-checks-through-gate.md asks for (GA5), listed here. The body of `architect` is the one of
`architect-lens`: ARCHITECTS_BODY in tests/test_port_plan.py. The names of agents in the assignment table and in the
skill's table for mechanical tasks are ones that `implement` launches.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import os
import re
import unittest

from tests.port_rules import GATE, MODELS, PLUGIN, SKILL_LINE, Departure, check, forge_file, read
from tests.test_port_implement import RULES_LINE
from tests.test_port_plan import ARCHITECT, ARCHITECTS_BODY, LENS

_spec = importlib.util.spec_from_file_location("mix_layer", os.path.join(PLUGIN, "hooks", "mix-layer.py"))
hook = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hook)

SKILL = "skills/breakdown/SKILL.md"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:breakdown` with the "
              "same arguments again.\"")
FRONTEND, DB, INFRA, MOBILE = (f"soliton:engineer (Layer: {name})" for name in ("frontend", "db", "infra", "mobile"))
BREAKDOWN = [
    # A bridge of plans/018-forge-1.85.md, section 4.
    Departure("V10, until 018-4", 'STOP: "Run `/soliton:fix specs/<directory>` once the change spec is approved."',
              'STOP: "Run `/soliton:light specs/<directory>`."'),
    Departure("BR1", "\n## Prerequisites\n", f"\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n## Prerequisites\n"),
    Departure("P4", "written before 1.70.9", "written before Forge 1.70.9"),
    Departure("BR7", "or autonomous mode: Phase 4 deletes them before writing.\n",
              "or autonomous mode: Phase 4 deletes them before writing.\n"
              "6. When the plan's Build Order has an end-to-end test step and `.claude/soliton/agents/` holds a layer other "
              "than `code-review` and `testing`, it holds `testing` as well; otherwise STOP: \"This project has layers, but "
              "none for the tests: `.claude/soliton/agents/testing.local.md` is missing, and the end-to-end tests need it. "
              "Add it, then run `/soliton:breakdown` with the same arguments again.\" Autonomous mode: return `blocked` "
              "with `blockers: STOP 4 (layer testing missing)`.\n"),
    Departure("BR2", "(agent: `qa-engineer`)",
              "(agent: `soliton:qa-engineer`, with `(Layer: testing)` when the project has that layer)"),
    Departure("BR3", "architect first, then frontend-engineer", f"soliton:architect first, then {FRONTEND}"),
    Departure("BR9", "#### 2. Assign Agent\n\n",
              "#### 2. Assign Agent\n\nFor every task: a row of the file-layer table in `CLAUDE.md` that names its files "
              "decides first (`_agent-assignment.md` → \"Isolated directories\").\n\n"),
    Departure("BR4", "(typically db-engineer)", f"(typically {DB})"),
    Departure("BR4", "(typically frontend-engineer if wiring UI, architect if wiring domain services)",
              f"(typically {FRONTEND} if wiring UI, soliton:architect if wiring domain services)"),
    Departure("BR4", "| frontend-engineer (or mobile-engineer for mobile routes) |",
              f"| {FRONTEND}; for mobile routes {MOBILE} |"),
    Departure("BR4", "| devops-engineer |", f"| {INFRA} |"),
    Departure("BR4", "| frontend-engineer |", f"| {FRONTEND} |"),
    Departure("BR5", "names an agent that has a file in `.claude/agents/`: when the chosen one has none, apply "
                     "`_agent-assignment.md`'s missing-agent rule (its intro).",
              "names an agent that exists as the intro of `_agent-assignment.md` says: when the chosen one doesn't, apply "
              "its missing-agent rule. Write the name as that file gives it, with the layer in brackets where there is one "
              f"(`{FRONTEND}`), without quotes or code marks: `/soliton:implement` launches the agent from this field."),
    Departure("BR6", "No agent in `.claude/agents/` fits task [N] ([the table row]): add one, then",
              "No agent fits task [N] ([the table row]): add a layer for it in `.claude/soliton/agents/` or an agent in "
              "`.claude/agents/`, then"),
    Departure("BR8", '(`CLAUDE.md` → "Talking to the User")', '(`_session-rules.md` → "Talking to the User")'),
]

AGENT = "agents/architect.md"
ARCHITECT_FOR_TASKS = [
    Departure("AR1", "is for backend-engineer and db-engineer.", "is for the engineer."),
    Departure("AR1", "following {{ARCHITECTURE}} patterns", "following the project's architecture"),
    Departure("AR1", "using {{ERROR_HANDLING}} patterns", "using the project's error-handling pattern"),
    Departure("AR2", "model: {{MODEL_THINK}}\n", f"model: {MODELS['think']}\n"),
    *ARCHITECTS_BODY,
]

# What stands in the two tables besides agents of the plugin.
PHRASES = (
    "Same agent as the data source task (typically X)",
    "Same agent as the primary consumer (typically X if wiring UI, X if wiring domain services)",
    "X; for mobile routes X",
    "X first, then X (`/soliton:breakdown`: two tasks; `/soliton:fix` runs one agent: the one whose layer holds the root "
    "cause)",
    "the Do-tier specialist of the layer the files sit in (X with that layer; when the project has no such "
    "specialist: X without the bracket if it has no layer for an engineer at all, else X)",
    "the Do-tier specialist of the layer that holds most of the files (when the project has no such specialist: X without "
    "the bracket if it has no layer for an engineer at all, else X)",
)
NAME = re.compile(r"(?<![\w/])soliton:([a-z-]+)(?: \(Layer: ([^)]*)\))?")


def table(name, header):
    """The rows of the table with this header, each a list of its cells."""
    text = read(os.path.join(PLUGIN, name))
    lines = text[text.index(header):].split("\n\n", 1)[0].splitlines()[2:]
    return [[cell.strip() for cell in line.strip("|").split(" | ")] for line in lines]


def assigned():
    """Every cell of the two tables that names who gets a task."""
    cells = [row[-1] for row in table("lib/_agent-assignment.md", "| Files in... | Agent |")]
    return cells + [row[1] for row in table(SKILL, "| Mechanical task type | Assign to |")]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/breakdown.md", SKILL, BREAKDOWN)

    def test_the_head_is_the_one_of_specify(self):
        def head(name):
            text = read(os.path.join(PLUGIN, "skills", name, "SKILL.md"))
            start = text.index("When the project has no folder `.claude/soliton/`")
            return text[start:text.index("\n## ", start)].replace(f"/soliton:{name}", "/soliton:<name>")
        self.assertEqual(head("breakdown"), head("specify"))


class ArchitectTest(unittest.TestCase):
    maxDiff = None

    def test_the_architect_is_forges(self):
        check(ARCHITECT, AGENT, ARCHITECT_FOR_TASKS)

    def test_it_differs_from_the_lens_in_name_description_and_model_only(self):
        mine, lens = (read(os.path.join(PLUGIN, agent)).splitlines() for agent in (AGENT, LENS))
        self.assertEqual(len(mine), len(lens))
        self.assertEqual([one.split(":")[0] for one, other in zip(mine, lens) if one != other],
                         ["name", "description", "model"])

    def test_no_placeholder_is_left_and_tools_and_effort_are_forges(self):
        text = read(os.path.join(PLUGIN, AGENT))
        self.assertNotIn("{{", text)
        for field in ("tools", "effort"):
            line = re.compile(rf"^{field}: .*$", re.M)
            self.assertEqual(line.findall(text)[0], line.findall(read(forge_file(ARCHITECT)))[0])

    def test_its_checks_go_through_the_script(self):
        self.assertIn(GATE, read(os.path.join(PLUGIN, AGENT)))


class NamesTest(unittest.TestCase):
    """From the tables to the launch: a name that stands there is one that `implement` lets through and the hook knows."""

    def test_every_cell_is_an_agent_or_a_known_phrase(self):
        cells = assigned()
        self.assertGreater(len(cells), 20)
        for cell in cells:
            with self.subTest(cell):
                self.assertIn(NAME.sub("X", cell), ("X", *PHRASES))

    def test_every_agent_of_the_plugin_there_exists_and_implement_takes_it(self):
        text = read(os.path.join(PLUGIN, "skills", "implement", "SKILL.md"))
        taken = re.findall(r"`soliton:([a-z-]+)`", re.search(r"^   - the task's \"Agent\" is (.*?), or has a file", text,
                                                             re.M).group(1))
        named = {agent for cell in assigned() for agent, _layer in NAME.findall(cell)}
        self.assertGreater(len(named), 3)
        self.assertLessEqual(named, set(taken))
        for agent in taken:
            self.assertTrue(os.path.isfile(os.path.join(PLUGIN, "agents", f"{agent}.md")), agent)

    def test_every_layer_there_is_one_that_the_hook_takes_for_its_agent(self):
        fixed = {agent: layer for agent, (layer, _name) in hook.FIXED.items()}
        text = "\n".join([*assigned(), read(os.path.join(PLUGIN, "lib", "_agent-assignment.md")),
                          read(os.path.join(PLUGIN, SKILL))])
        layers = {(agent, layer) for agent, layer in NAME.findall(text) if layer and layer != "<name>"}
        self.assertGreater(len(layers), 5)
        for agent, layer in layers:
            with self.subTest(agent, layer=layer):
                self.assertEqual(agent, "engineer")
                self.assertRegex(layer, rf"\A{hook.LAYER_NAME.pattern}\Z")
                self.assertNotIn(layer, fixed.values())
                self.assertTrue(os.path.isfile(os.path.join(PLUGIN, "layers", f"{layer}.md")))

    def test_an_end_to_end_task_gets_the_test_engineers_layer(self):
        self.assertEqual(hook.FIXED["soliton:qa-engineer"][0], "testing")
        for name in (SKILL, "lib/_agent-assignment.md"):
            self.assertIn("`soliton:qa-engineer`, with `(Layer: testing)` when the project has that layer",
                          read(os.path.join(PLUGIN, name)), name)


if __name__ == "__main__":
    unittest.main()
