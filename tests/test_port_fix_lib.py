"""The step files of the skill `fix` are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the
departures of plans/005-fix.md, section 6 (FC1 to FC3, AA1 to AA4).

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure, check

# FC1: `frg/fix.md` in the same file is replaced by P4 already.
STEP_FILES = {
    "_fix-change": [
        Departure("FC1", "fix.md", "/soliton:fix", 6),
        Departure("FC2", "**Agent**: [selected agent]",
                  "**Agent**: [selected agent, with its layer: soliton:engineer (Layer: frontend)]"),
        Departure("FC3", 'Open with "You are making an approved change."',
                  'Open with "You are making an approved change.", after the layer line when the agent has one.'),
    ],
    "_agent-assignment": [
        Departure("AA1", "If the specific agent doesn't exist in `.claude/agents/` (not all projects generate all "
                         "agents), use the Do-tier specialist of the layer the files sit in (`backend-engineer`, "
                         "`frontend-engineer`, `mobile-engineer`), else `architect`; when none",
                  "What `soliton:engineer (Layer: <name>)` stands for, the first that the project has: its layer file "
                  "`.claude/soliton/agents/<name>.local.md`: that agent with that layer; an agent of its own for that "
                  "work in `.claude/agents/` (`backend-engineer`, `db-engineer`): that agent; no layer for an engineer "
                  "at all (`code-review` and `testing` are none): `soliton:engineer` without the bracket. Otherwise it "
                  "doesn't exist. The other agents with `soliton:` always exist, and a name without it is an agent of "
                  "the project's own, which exists when it has a file in `.claude/agents/`. If the specific agent "
                  "doesn't exist (not all projects have all layers and agents), use the Do-tier specialist of the "
                  "layer the files sit in (`soliton:engineer` with the project's layer for them, whatever its name, or "
                  "the project's own agent for them), else `soliton:engineer` without the bracket when the project has "
                  "no layer for an engineer at all, else `architect`; when none"),
        Departure("AA2", "| backend-engineer |", "| soliton:engineer (Layer: backend) |"),
        Departure("AA2", "| frontend-engineer |", "| soliton:engineer (Layer: frontend) |"),
        Departure("AA2", "| mobile-engineer |", "| soliton:engineer (Layer: mobile) |"),
        Departure("AA2", "| architect first, then frontend-engineer (",
                  "| architect first, then soliton:engineer (Layer: frontend) ("),
        Departure("AA2", "| runtime-debugger |", "| soliton:runtime-debugger |"),
        Departure("AA2", "| db-engineer |", "| soliton:engineer (Layer: db) |"),
        Departure("AA2", "| devops-engineer |", "| soliton:engineer (Layer: infra) |"),
        Departure("AA2", "| migration-engineer |", "| soliton:engineer (Layer: migration) |"),
        Departure("AA2", "(backend-engineer, frontend-engineer, mobile-engineer, …; architect",
                  "(soliton:engineer with that layer; architect"),
        Departure("AA2", "architect when the project has none)",
                  "when the project has no such specialist: soliton:engineer without the bracket if it has no layer "
                  "for an engineer at all, else architect)", 2),
        Departure("AA3", "goes to `qa-engineer`",
                  "goes to `soliton:qa-engineer`, with `(Layer: testing)` when the project has that layer"),
        Departure("AA4", "Add them as rows `| <dir> (isolated) | <agent> only |`;",
                  "It adds them as rows `| <dir> (isolated) | <agent> only |` to the file-layer table of its "
                  "`CLAUDE.md`, and a row there goes before the table above;"),
    ],
    "_project-docs": [],
}


class PortFixLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)


if __name__ == "__main__":
    unittest.main()
