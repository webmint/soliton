"""The step files of the skill `fix` are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the
departures of plans/005-fix.md, section 6 (FC1 to FC3, AA1 to AA4), of plans/007-plan-breakdown.md, section 5 (AA5 to AA7),
of plans/008-review-verify-finalize.md, section 5 (AA8), of plans/013-checked-claims.md, section 4 (AS1), and of plans/017-forge-1.81.md, section 7 (U1, and FX10, FC1 and FC3 in
the two new files), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import REPO, Departure, check, read

AS1 = re.search(r"^\*\*AS1\*\*.*?^~~~~markdown\n(.*?)^~~~~\n", read(os.path.join(REPO, "plans", "013-checked-claims.md")), re.M | re.S).group(1)

# FC1: `frg/fix.md` in the same file is replaced by P4 already.
STEP_FILES = {
    "_fix-change": [
        Departure("FC1", "fix.md", "/soliton:fix", 8),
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
        Departure("AA4, AA7", "Add them as rows `| <dir> (isolated) | <agent> only |`; every other agent treats them as "
                              "read-only.",
                  "It adds them as rows `| <dir> (isolated) | <agent> only |` to the file-layer table of its "
                  "`CLAUDE.md`; every other agent treats them as read-only. That table has the two columns of the one "
                  "above and stands under \"Available Agents\". A row without `(isolated)` gives files to an agent and "
                  "closes them to nobody. Every row names `soliton:engineer` with any layer of the project for an "
                  "engineer, another agent of the table above, or one of the project's own, and goes before the table "
                  "above and before the mechanical table of `/soliton:breakdown`."),
        Departure("AA5", "Otherwise it doesn't exist. The other agents with `soliton:`",
                  "Otherwise it doesn't exist. What `soliton:architect` stands for, likewise: that agent, when `CLAUDE.md` "
                  "names it under \"Available Agents\"; an `architect` of the project's own in `.claude/agents/`. "
                  "Otherwise it doesn't exist. The other agents with `soliton:`"),
        Departure("AA6", "no layer for an engineer at all, else `architect`;",
                  "no layer for an engineer at all, else `soliton:architect`;"),
        Departure("AA6", "| architect |", "| soliton:architect |", 2),
        Departure("AA6", "| architect first,", "| soliton:architect first,"),
        Departure("AA6", "else architect)", "else soliton:architect)", 2),
        Departure("AA6", "| security-reviewer |", "| soliton:security-reviewer |"),
        Departure("AA8", "Otherwise it doesn't exist. The other agents with `soliton:`",
                  "Otherwise it doesn't exist. What `soliton:performance-analyst` stands for, likewise: that agent, when "
                  "`CLAUDE.md` names it under \"Available Agents\"; a `performance-analyst` of the project's own in "
                  "`.claude/agents/`. Otherwise it doesn't exist. The other agents with `soliton:`"),
        Departure("AA8", "| performance-analyst |", "| soliton:performance-analyst |"),
        Departure("AA9", "Otherwise it doesn't exist. The other agents with `soliton:`",
                  "Otherwise it doesn't exist. What `soliton:api-designer` and `soliton:design-auditor` stand for, likewise: "
                  "that agent, when `CLAUDE.md` names it under \"Available Agents\"; an agent of the project's own with the "
                  "same name (`api-designer`, `design-auditor`) in `.claude/agents/`. Otherwise it doesn't exist. When "
                  "one of these four stands for the project's own agent, write its name without `soliton:`, although the row "
                  "has it. The other agents with `soliton:`"),
        Departure("AA9", "| api-designer |", "| soliton:api-designer |"),
        Departure("AA9", "| design-auditor |", "| soliton:design-auditor |"),
        Departure("V4, V8", "Agents marked `# Forge-owned` in their file get no task.",
                  "`soliton:phase-runner`, `soliton:scout` and `soliton:spec-reviewer` get no task, nor do their `-opus` and `-haiku` forms."),
        Departure("AS1", "\n\n**Mechanical tasks** (", f"\n\n{AS1}\n**Mechanical tasks** ("),
        Departure("AS1", "A row that names another agent keeps it.\n",  # corrected by the review of 013-2
                  "A row that names another agent keeps it, and a row of `CLAUDE.md`'s file-layer table still goes first.\n"),
    ],
    "_project-docs": [
        Departure("P4", "Forge gives this section,", "Soliton gives this section,"),
        # 019-5, point f: what the code cannot show, asked by `/soliton:onboard`.
        Departure("019-5", "`Not read: <files or symbols>`, and", "`Not read: <files or symbols>`, `Decided by the owner (<date>): …`, and"),
        Departure("019-5", "- A section with nothing to say holds exactly `None found.`\n",
                  "- `Decided by the owner (<date>): …` under Not here is the user's answer: a product question still open, a design "
                  "rejected, a risk taken on purpose. Write it only when the project brief of your prompt gives it to your document, "
                  "and keep each one that is there word for word: the code neither confirms nor refutes it.\n"
                  "- A section with nothing to say holds exactly `None found.`\n"),
    ],
    "_fix-docs": [
        Departure("FX10", "Launch the **tech-writer** agent (not installed: a `general-purpose` agent) with this prompt:",
                  "Launch the **`soliton:tech-writer`** agent with this prompt:"),
    ],
    "_fix-handover": [
        # VF6 of plan 017 in a new place: the Skill tool would start that skill with its PHASE 1.
        Departure("VF6", "write it in the form of `/soliton:report-bug` (its PHASES 2 and 3).",
                  "write it in the form of `/soliton:report-bug` (PHASES 2 and 3 of `<PLUGIN>/skills/report-bug/SKILL.md`: read them there, do not start the skill)."),
    ],
    "_fix-findings": [
        Departure("FC1", "`fix.md`", "`/soliton:fix`", 4),
        Departure("U1", "a `review.md` from before 1.81.0", "a `review.md` without a **Fix now** line"),
        # The section replaces 4.1, where FX8 says it.
        Departure("FC3", "Launch its agent with the prompt of `/soliton:fix` 4.1, filled",
                  "Launch its agent with the prompt of `/soliton:fix` 4.1, after the layer line when the agent has one, filled"),
    ],
}


class PortFixLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)


if __name__ == "__main__":
    unittest.main()
