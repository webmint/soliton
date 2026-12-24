"""The skill research is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/006-research-specify.md, section 5 (R1 to R4), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import unittest

from tests.port_rules import PLUGIN, SKILL_LINE, Departure, check, read
from tests.test_port_implement import RULES_LINE

SKILL = "skills/research/SKILL.md"
BUDGET = 20000  # P8: Forge's budget for a command, in bytes
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:research` with the "
              "same arguments again.\"")
AFTER_ARGUMENTS = "Can be vague; when empty, Phase 1 step 5 asks for it.\n"
RESEARCH = [
    Departure("R1", AFTER_ARGUMENTS, f"{AFTER_ARGUMENTS}\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n"),
    Departure("R2", "read that issue the way `/soliton:review-pr` PHASE 1 step 6 does (same keys: `JIRA_MCP_SERVER`, "
                    "`JIRA_SITE`; in wrapper mode `gh issue view` runs inside the Source Root) and fold",
              "read that issue and fold"),
    Departure("R2", "The issue cannot be read (tools not available)",
              "`jira`: use the tool of the `mcp__<JIRA_MCP_SERVER>__` server (a missing key, `\"\"` or `\"N/A\"` means "
              "`atlassian`) that reads one issue by key (on the Atlassian server: `getJiraIssue`). When that tool needs a "
              "cloudId, take it from `JIRA_SITE` (missing, `\"\"` or `\"N/A\"`: from the server's list of accessible "
              "sites; one site: use it; several: ask which). **Autonomous mode** (`_autonomous-mode.md`, point `jira-site`), "
              "several sites: proceed without the issue; the `**Issue**` line says why. `github`: `gh issue view <number> --json title,body`, in "
              "wrapper mode inside the Source Root. The issue cannot be read (tools not available)"),
    Departure("R2", " Several Jira sites and no `JIRA_SITE`: ask which site, as `/soliton:review-pr` does.", ""),
    # plans/010-review-pr-conduct.md: behind "The issue cannot be read" the line could be taken for that case.
    Departure("R2", " **Autonomous mode** (`_autonomous-mode.md`, point `jira-site`): proceed without the issue; the "
                    "`**Issue**` line says why.", ""),
    Departure("R4", "options 1 and 2 of `/soliton:specify` 0.3 (the next commands work on the spec branch), which create "
                    "`spec/<directory>` now",
              "ask the user: 1. Switch to [default-branch] (Recommended: the spec starts from the code everyone builds "
              "on), 2. Branch off the current branch (the next commands work on the spec branch); both create "
              "`spec/<directory>` now"),
    Departure("R3", "(follow the **Commit Convention** section in CLAUDE.md)",
              '(follow `_session-rules.md` → "Commit Convention")'),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/research.md", SKILL, RESEARCH)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        def line(skill):
            found = [line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                     if line.startswith("The general rules of Soliton hold")]
            self.assertEqual(len(found), 1, skill)
            return found[0]
        self.assertEqual(line(SKILL), line("skills/implement/SKILL.md"))

    def test_the_skill_stays_within_forges_budget(self):
        self.assertLess(len(read(os.path.join(PLUGIN, SKILL)).encode()), BUDGET)


if __name__ == "__main__":
    unittest.main()
