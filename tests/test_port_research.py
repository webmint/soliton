"""The skill research is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/006-research-specify.md, section 5 (R1 to R3), and U8 of plans/017-forge-1.81.md, section 7, listed here. R4 is gone: Forge 1.81.0 itself asks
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
AFTER_ARGUMENTS = "Can be vague; when empty, Phase 1 step 5 asks for it.\n"
SPLIT_AND_SIZE_CHECK = '''
## Split

[Only when a size signal fired (Phase 4, Size Check): the signals and numbers; the question and answer word for word, dated, the (Recommended) mark and its reason kept; after a split, each other request of the split as written in the answer (the recommended option has one), one per line; omit the section otherwise]
```

### Size Check

Read `${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → "Feature Size" now and apply it on your estimate of the spec's parts, criteria and Affected Areas rows.

- **The parts** come from the request (its Request (verbatim) block, issue description included, in the order written): its listed items, or, when it lists none, its stated behaviours, in that order. What a part is, the options, the recommended option and autonomous mode: "Feature Size".
- **After the answer**: print the `**This part**:` line (after a split) and the `## Split` section: the saved report is the report above plus these lines; nothing else is rewritten.
'''
RESEARCH = [
    Departure("R1", AFTER_ARGUMENTS, f"{AFTER_ARGUMENTS}\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n"),
    Departure("R2", "each under its own label line) the way `/soliton:review-pr` PHASE 1 step 6 does (same keys: "
                    "`JIRA_MCP_SERVER`, `JIRA_SITE`; in wrapper mode `gh issue view` runs inside the Source Root) and fold",
              "each under its own label line) and fold"),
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
    # Read by its path, the text of `specify` holds the plugin's folder as a variable that no shell knows; the command here
    # has the path, as `review-pr` gives it for the script of `review`.
    Departure("U8", "run step 0.4 of `${CLAUDE_PLUGIN_ROOT}/skills/specify/SKILL.md` now, its",
              "run step 0.4 of `${CLAUDE_PLUGIN_ROOT}/skills/specify/SKILL.md` now, its script as "
              '`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/audit-gate.py"`, its'),
    Departure("R3", "(follow the **Commit Convention** section in CLAUDE.md)",
              '(follow `_session-state.md` → "Commit Convention")'),
    # Bridges of plans/018-forge-1.85.md, section 4: a request is divided or kept whole, and only `specify` counts.
    Departure("V10, until 018-4", " (the Size Check's recommended split is about scope, not approach)",
              ''),
    Departure("V10, until 018-4", 'Never paraphrase it; a split leaves it whole (the part goes in `**This part**:`).',
              'Never paraphrase it.'),
    Departure("V10, until 018-4", "its only writes are the report, its directory, the spec branch and one commit (Phase 5)",
              "its only writes are the report, its directory, the **Status** of a light task's page there, the spec branch and "
              "one commit (Phase 5)"),
    # The page of a light task that goes on here must leave `Open`, or the guards refuse the code of the full path.
    Departure("V10, until 018-4", 'Phase 5 "If yes" item 1 reuses it. Nor is',
              'Phase 5 "If yes" item 1 reuses it. An unfinished `light-plan.md` in it, or in the directory of the branch '
              '`spec/<directory>` you are on when it is the same request: its `## Ticket` is the request, and its `## Task` and `## Answers` go word for word into the Request block, so that nobody asks them again; its '
              "**Status** becomes `Full path (<date>)` when the report is written (Phase 5); its **Way** and **Scope** lines go into the report's header. Nor is"),
    Departure("V10, until 018-4", "then commit it alone (follow", "then commit it, with a `light-plan.md` that takes its new **Status** "
              "now (Phase 1 step 7) and nothing else (follow"),
    Departure("V10, until 018-4", '`git add specs/<directory>/research-report.md && git commit',
              '`git add specs/<directory>/research-report.md [specs/<directory>/light-plan.md] && git commit'),
    Departure("V10, until 018-4", 'the conductor resumes that spec instead.\n',
              'the conductor resumes that spec instead. A report or spec that covers this request and is **divided** (`${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → "Feature Size"): stop as that section says.\n'),
    Departure("V10, until 018-4", 'read it immediately, and run the **Size Check** below. Do NOT save',
              'read it immediately. Do NOT save'),
    Departure("V10, until 018-4", '**This part**: [after a split (Phase 4, Size Check): the part this report covers; omit otherwise]\n',
              ''),
    Departure("V10, until 018-4", SPLIT_AND_SIZE_CHECK, "```\n"),
    Departure("V10, until 018-4", 'in Phase 4, with the lines its Size Check added. Now',
              'in Phase 4. Now'),
    Departure("V10, until 018-4", '\nAfter a split, the next steps also list each other request of the split: `/soliton:research "<its request from Split>"`.\n',
              ''),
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
