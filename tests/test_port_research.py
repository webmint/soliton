"""The skill research is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/006-research-specify.md, section 5 (R1 to R3), U8 of plans/017-forge-1.81.md, section 7, and AG of
plans/018-forge-1.85.md, section 8, and 019-4 of plans/019-roles-and-tickets.md, listed here. R4 and R5 are gone: Forge 1.81.0 itself asks
what R4 added, and 1.89.0 itself finds the light task that R5 looked for.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import os
import re
import subprocess
import tempfile
import unittest

from tests.port_rules import PLUGIN, SKILL_LINE, Departure, check, read
from tests.test_port_implement import RULES_LINE

SKILL = "skills/research/SKILL.md"
# 019-4, an invention: no feature starts on a branch without Soliton.
HOLDS_SOLITON = """\
   **It has to hold Soliton.** Before the checkout, and before that question for [default-branch], look at `<start>`, the branch that would be started from or checked out (no local branch of that name: the remote's), in the project's folder (wrapper mode: the workspace; the Source Root's branch is another one):
   ```bash
   git cat-file -e "<start>:./.claude/soliton" 2>/dev/null || git check-ignore -q .claude/soliton/setup-complete
   ```
   Exit 0: go on. Otherwise check nothing out, commit nothing and stop: the feature would start without the project's rules, layers and documents. Tell the user what is missing and what to do, by the first of these that holds:
   - after `git fetch`, the same look finds it on the remote's `<start>`: pull `<start>`;
   - `git status --short` names files of `/soliton:setup`, `/soliton:constitute` or `/soliton:onboard`: commit them, on `<start>` or on another branch that is then merged into it;
   - a branch that has it, by the same look at each of `git for-each-ref --format='%(refname:short)' refs/heads refs/remotes`: merge it into `<start>`, the default branch when it is among them, else the one of the setup.

   Fetch yourself; pull, commit and merge nothing. When the branch that is checked out holds it, the user may also have the feature start there. Then the same request goes on; a report that is written stays where it is. **Autonomous mode**: return `blocked (Soliton is not on <start>)`, with this under `blockers:`.
"""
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
    Departure("019-4", "point `branch`): from `DEFAULT_BRANCH`.\n", "point `branch`): from `DEFAULT_BRANCH`.\n" + HOLDS_SOLITON),
    Departure("019-4", "goes into the report's `**Audit gate**:` line.\n", "goes into the report's `**Audit gate**:` line. **Autonomous "
              "mode**, a new spec: make the look of Phase 5 item 2 now too, at the `spec/` branch of the ticket of step 6 when "
              "there is one, else at `DEFAULT_BRANCH`, for the same reason.\n"),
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


class HoldsSolitonTest(unittest.TestCase):
    """019-4: the look before the checkout, run as it stands in the skill."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = self.project = folder.name
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "test")
        self.write("README.md")
        self.commit()

    def git(self, *args):
        subprocess.run(["git", "-C", self.top, *args], check=True, capture_output=True)

    def write(self, path, text="x\n"):
        path = os.path.join(self.project, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def commit(self):
        self.git("add", "-A")
        self.git("-c", "commit.gpgsign=false", "commit", "-q", "-m", "x")

    def holds(self, start):
        """Whether the command says that the branch `start` may be started from."""
        command = re.search(r"```bash\n(.+)\n", HOLDS_SOLITON).group(1).replace("<start>", start)
        self.assertIn(command.replace(start, "<start>", 1).strip(), read(os.path.join(PLUGIN, SKILL)))
        return subprocess.run(["bash", "-c", command], cwd=self.project, capture_output=True).returncode == 0

    def test_setup_that_lies_on_a_branch(self):
        self.git("checkout", "-q", "-b", "chore/soliton")
        self.write(".claude/soliton/setup-complete")
        self.commit()
        self.assertFalse(self.holds("main"))
        self.assertTrue(self.holds("chore/soliton"))
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "chore/soliton")
        self.assertTrue(self.holds("main"))

    def test_setup_that_is_not_committed(self):
        self.write(".claude/soliton/setup-complete")
        self.assertFalse(self.holds("main"))

    def test_a_folder_that_git_ignores(self):
        for line in (".claude/", ".claude/soliton/", "/.claude/soliton"):
            with self.subTest(line):
                self.write(".gitignore", line + "\n")
                self.write(".claude/soliton/setup-complete")
                self.assertTrue(self.holds("main"))

    def test_a_workspace_is_asked_and_not_its_inner_repository(self):
        self.write(".gitignore", "app/\n")
        self.write(".claude/soliton/setup-complete")
        self.commit()
        inner = os.path.join(self.project, "app")
        os.makedirs(inner)
        subprocess.run(["git", "init", "-q", "-b", "develop", inner], check=True, capture_output=True)
        self.assertTrue(self.holds("main"))

    def test_a_project_below_the_top_of_its_repository(self):
        self.write(".claude/soliton/setup-complete")
        self.commit()
        self.project = os.path.join(self.top, "part")
        self.write("README.md")
        self.commit()
        self.assertFalse(self.holds("main"))
        self.write(".claude/soliton/setup-complete")
        self.commit()
        self.assertTrue(self.holds("main"))


if __name__ == "__main__":
    unittest.main()
