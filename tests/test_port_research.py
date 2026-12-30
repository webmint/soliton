"""The skill research is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/006-research-specify.md, section 5 (R1 to R3), U8 of plans/017-forge-1.81.md, section 7, and AG and R5 of
plans/018-forge-1.85.md, section 8, listed here. R4 is gone: Forge 1.81.0 itself asks
what it added.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import os
import re
import tempfile
import unittest

from tests.port_rules import PLUGIN, SKILL_LINE, Departure, check, read
from tests.test_port_implement import RULES_LINE

SKILL = "skills/research/SKILL.md"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:research` with the "
              "same arguments again.\"")
AFTER_ARGUMENTS = "one question before the scout). Empty: Phase 1 step 5 asks for it.\n"
RESEARCH = [
    Departure("R1", AFTER_ARGUMENTS, f"{AFTER_ARGUMENTS}\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n"),
    Departure("R2", "each under its own label line) the way `/soliton:review-pr` PHASE 1 step 6 does (same keys: "
                    "`JIRA_MCP_SERVER`, `JIRA_SITE`; in wrapper mode `gh issue view` runs inside the Source Root) and fold",
              "each under its own label line) and fold"),
    Departure("R2", "It cannot be read: proceed",
              "`jira`: use the tool of the `mcp__<JIRA_MCP_SERVER>__` server (a missing key, `\"\"` or `\"N/A\"` means "
              "`atlassian`) that reads one issue by key (on the Atlassian server: `getJiraIssue`). When that tool needs a "
              "cloudId, take it from `JIRA_SITE` (missing, `\"\"` or `\"N/A\"`: from the server's list of accessible "
              "sites; one site: use it; several: ask which). **Autonomous mode** (`_autonomous-mode.md`, point `jira-site`), "
              "several sites: proceed without the issue; the `**Issue**` line says why. `github`: `gh issue view <number> --json title,body`, in "
              "wrapper mode inside the Source Root. The issue cannot be read: proceed"),
    Departure("R2", " Several Jira sites and no `JIRA_SITE`: ask which site, as `/soliton:review-pr` does.", ""),
    # plans/010-review-pr-conduct.md: behind "It cannot be read" the line could be taken for that case.
    Departure("R2", " **Autonomous mode** (`_autonomous-mode.md`, point `jira-site`): proceed without the issue; the "
                    "`**Issue**` line says why.", ""),
    # Read by its path, the text of `specify` holds the plugin's folder as a variable that no shell knows; the command here
    # has the path, as `review-pr` gives it for the script of `review`.
    Departure("U8", "run step 0.4 of `${CLAUDE_PLUGIN_ROOT}/skills/specify/SKILL.md` now, its",
              "run step 0.4 of `${CLAUDE_PLUGIN_ROOT}/skills/specify/SKILL.md` now, its script as "
              '`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/audit-gate.py"`, its'),
    Departure("R3", "(**Commit Convention** in CLAUDE.md)", '(`_session-state.md` → "Commit Convention")'),
    # As in `light`: no agent of the plugin can be missing or be the project's own.
    Departure("AG", "launch `scout` (not installed or the project's own: `general-purpose`), and wait:",
              "launch `soliton:scout`, and wait:"),
    # Until Forge has it: without a ticket the page of a light task stayed `Open`, and the guards refused all code.
    Departure("R5", "An unfinished `light-plan.md` in it: its",
              "An unfinished `light-plan.md` in it, or in the directory of the branch `spec/<directory>` you are on when it "
              "is the same request: its"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/research.md", SKILL, RESEARCH)

    def test_a_light_task_that_goes_on_here_is_no_longer_guarded(self):
        """The hooks refuse source files while the page of a light task is open: with the state that this skill gives it, not."""
        state = re.search(r"its \*\*Status\*\* becomes `([^`]+)`", read(os.path.join(PLUGIN, SKILL))).group(1)
        spec = importlib.util.spec_from_file_location("light_task", os.path.join(PLUGIN, "hooks", "light_task.py"))
        light_task = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(light_task)
        with tempfile.TemporaryDirectory() as project:
            os.makedirs(os.path.join(project, ".git"))
            os.makedirs(os.path.join(project, "specs", "001-a"))
            with open(os.path.join(project, ".git", "HEAD"), "w", encoding="utf-8") as handle:
                handle.write("ref: refs/heads/spec/001-a\n")
            for status, guarded in (("Open", True), (state.replace("<date>", "2026-01-01"), False)):
                with open(os.path.join(project, "specs", "001-a", "light-plan.md"), "w", encoding="utf-8") as handle:
                    handle.write(f"# a\n\n**Status**: {status}\n**Way**: the full path\n")
                self.assertEqual(bool(light_task.missing_yes(project)), guarded, status)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        def line(skill):
            found = [line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                     if line.startswith("The general rules of Soliton hold")]
            self.assertEqual(len(found), 1, skill)
            return found[0]
        self.assertEqual(line(SKILL), line("skills/implement/SKILL.md"))


if __name__ == "__main__":
    unittest.main()
