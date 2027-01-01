"""The skill audit is Forge's command, cut in three parts, and its script audit-register.py is Forge's: ported by the rules
of plans/003-first-skills.md, section 5, with the departures of plans/014-audit.md, section 5, and of plans/019-roles-and-tickets.md,
row 019-7 (AT), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import subprocess
import unittest

from tests.port_rules import PLUGIN, Departure, check, check_parts, read
from tests.test_plugin_form import ProjectCase
from tests.test_port_implement import RULES_LINE
from tests.test_port_review import head, layer
from tests.test_port_scripts import PLACE, script

FORGES = ".claude/commands/frg/audit.md"
SKILL, REPORT, PROMPTS = "skills/audit/SKILL.md", "skills/audit/report.md", "skills/audit/prompts.md"
ROOT = "${CLAUDE_PLUGIN_ROOT}"
PHASE_1, PHASE_4 = "## PHASE 1 — Load Context & Guard", "## PHASE 4 — Stream-Consolidate, Verify, & Rank"
PREAMBLE = "## The Adversarial Preamble (verbatim, injected per agent invocation)"
CHECKLIST = "## The Mislogic Hunt Checklist (verbatim, appended to each agent prompt)"

SKILL_DEPARTURES = [
    Departure("H", f"{PHASE_1}\n", f"{head('audit')}{PHASE_1}\n"),
    Departure("AD1", """2. **Agent-existence check (cheapest fail-fast)**: check which audit-capable agents exist in `.claude/agents/`:
   - `code-reviewer.md`
   - `architect.md`
   - `qa-engineer.md`
   - `security-reviewer.md`

   If **zero** exist, stop immediately with:
   ```
   ⛔ No audit-capable agents installed. Run /soliton:setup first to install at least one of: code-reviewer, architect, qa-engineer, security-reviewer.
   ```
   If 1–3 exist, proceed and note the missing ones for the report's "Agents skipped (not installed)" section.
""",
              "2. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two as "
              "well; otherwise STOP: \"This project has layers, but none for [the review | the tests | the review and the "
              "tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add what is "
              "missing, then run `/soliton:audit` with the same arguments again.\"\n"),
    Departure("AD2", "against the day Forge was installed)", "against the day Soliton was set up)"),
    Departure("AD6", "(Phase 5 step 1's rule)", "(Phase 5 step 1's rule: `audits/YYYY-MM-DD-audit.md`; if exists, append `-2`, "
                                               "`-3`, ... until unused)"),
    Departure("AD1", "Run all available agents on the same input set", "Run all four agents on the same input set"),
    Departure("AD3", "## PHASE 3 — Launch Adversarial Agents\n\n",
              f"## PHASE 3 — Launch Adversarial Agents\n\nRead `{ROOT}/skills/audit/prompts.md` whole now: it holds the "
              "Adversarial Preamble and the Mislogic Hunt Checklist.\n\n"),
    Departure("AD1", "For each **available** agent (from Phase 1 step 2), build", "For each of the four agents of 3.1, build"),
    Departure("AD3", "(verbatim, see below)", "(verbatim, from `prompts.md`)", 2),
    Departure("AG", "2. Start the prompt with the **Adversarial Preamble** (verbatim, from `prompts.md`).",
              "2. Start the prompt with the **Adversarial Preamble** (verbatim, from `prompts.md`); a layer line (3.1) stands "
              "before it."),
    Departure("AD4", "8. Instruct the agent to write its findings to `audits/.tmp-{agent-name}.md` (a module",
              "8. Instruct the agent to write its findings to `audits/.tmp-{agent-name}.md` (its name without `soliton:`; a "
              "module"),
    Departure("AG", "**code-reviewer** (primary", f"**`soliton:code-reviewer`**{layer('code-review')} (primary"),
    Departure("AG", "**architect** (cross-module", "**`soliton:architect`** (cross-module"),
    Departure("AG", "**qa-engineer** (logic", f"**`soliton:qa-engineer`**{layer('testing')} (logic"),
    Departure("AG", "**security-reviewer** (drift", "**`soliton:security-reviewer`** (drift"),
    Departure("AG", "code-reviewer + architect → wait", "`soliton:code-reviewer` + `soliton:architect` → wait"),
    Departure("AG", "qa-engineer + security-reviewer → wait", "`soliton:qa-engineer` + `soliton:security-reviewer` → wait"),
    Departure("AG", "pass by the `architect` agent", "pass by the `soliton:architect` agent"),
    Departure("AD1", " Without an installed `architect`, skip the lens and note it in the report.", ""),
    Departure("AG", "up to three `architect` passes", "up to three `soliton:architect` passes"),
    Departure("AD3", '"future" abstraction: no signal, no finding.\n```\n\n',
              '"future" abstraction: no signal, no finding.\n```\n\n'
              "### 3.6 — Before the findings (every mode)\n\n"
              f"Read `{ROOT}/skills/audit/report.md` whole now, before you read an agent's findings, and follow it: PHASE 4 "
              "checks and ranks them, PHASE 5 writes the report, PHASE 6 prints the summary.\n"),
    # 019-11: in a project in a subfolder Git names paths from the root of the repository. `--relative` would leave out a search
    # scope beside the project without a word.
    Departure("019-11", "<integration ref> -- <search scopes>`)",
              "<integration ref> -- <search scopes>`, which names them from the top of the repository: write each as seen from the Source Root)"),
    Departure("019-11", "`git diff --cached --name-only` and the new ones",
              "`git diff --cached --name-only` (both name them from the top of the repository: write each as seen from the Source Root) and the new ones"),
]

REPORT_DEPARTURES = [
    # AT: row 019-7 of plans/019-roles-and-tickets.md, an invention: no issue before the user's yes to its text.
    Departure("AT", "The fixing change closes the issue.",
              "The fixing change closes the issue. When you file them, each issue is shown first by itself, its title, labels and full text "
              "the last thing in a turn, with the question in words at its end, and is created only after the user's yes to that text: "
              "the yes in the triage is one to the row. No tool call follows the text: of a text before one the user may get only a "
              "short summary."),
    Departure("AD5", "(broad mode; skip when `<PLUGIN>/checklists/` does not exist and list the proposed items in the report "
                     "only)", "(broad mode)"),
    Departure("AD5", "item to that gate's checklist `<PLUGIN>/checklists/<gate>.md` (item format per",
              "item to the project's part of that gate's checklist, `.claude/soliton/checklists/<gate>.local.md` (item "
              "format per"),
    Departure("AD5", "the same checklists `/soliton:finalize`'s learning step writes):",
              "the same files `/soliton:finalize`'s learning step writes). When the file is missing, make it from "
              "`<PLUGIN>/templates/checklist.local.md`, with the headings that the template asks for. The item is:"),
    Departure("AD5", "with the next free id below 900 and", "with the next free id from 501 on and"),
    Departure("AD5", "deduplicated: when an existing item covers it, add the origin to that item instead.",
              "deduplicated, against the general checklist (`<PLUGIN>/checklists/<gate>.md`) too: when an existing item covers "
              "it, add the origin to that item instead; for a general item that is the line `- **<ID>** — <origin>` in the "
              "project's part."),
    Departure("P5", '`python3 "<PLUGIN>/scripts/audit-gate.py" triage-check` looks for it',
              "`audit-gate.py triage-check` looks for it"),
]

DAY = "the day `.claude/template-version` was first committed (the"
REGISTER = [
    Departure("AD2", f"""{DAY}
      Forge install), today when it never was.""",
              """the day the first file under `.claude/soliton/` was
      committed (Soliton's setup), today when none was."""),
    Departure("P6", "import git_read  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402  (sibling module; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("P6", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n",
              "REPO = project_root.find_project()\n"),
    Departure("AD2", "The UTC day `.claude/template-version` was first committed (the Forge install); today when it never was or\n",
              "The UTC day the first file under `.claude/soliton/` was committed (Soliton's setup); today when none was or\n"),
    Departure("AD2", '"--", ".claude/template-version")', '"--", ".claude/soliton")', 2),
    Departure("AD2", """print("audit-register: the install is not in this repository's history, so only lines not committed "
                          f"before today ({since}) count as new code; pass --since YYYY-MM-DD for another day", file=sys.stderr)""",
              """print("audit-register: nothing under .claude/soliton/ is committed in this repository yet, so only lines "
                          f"not committed before today ({since}) count as new code. Commit what /soliton:setup wrote, or "
                          "pass --since YYYY-MM-DD for another day", file=sys.stderr)"""),
]

TEST_REGISTER = [
    PLACE[0], script("audit-register.py"),
    Departure("AD2", "test_install_date_is_the_first_template_version_commit", "test_install_date_is_the_first_commit_under_soliton"),
    Departure("AD2", 'self.write(".claude/template-version", "1.0.0\\n")\n        self.commit("install forge", ',
              'self.write(".claude/soliton/setup-complete", "Soliton: 1.0.0\\n")\n        self.commit("set up soliton", '),
]


class PortAuditTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_and_its_two_parts_are_forges_command(self):
        check_parts(FORGES, [(None, SKILL, SKILL_DEPARTURES), (PHASE_4, REPORT, REPORT_DEPARTURES), (PREAMBLE, PROMPTS, [])])

    def test_the_register(self):
        check("scripts/forge/audit-register.py", "scripts/audit-register.py", REGISTER)

    def test_the_tests_of_the_register(self):
        check("tests/scripts/forge/test_audit_register.py", "../tests/test_audit_register.py", TEST_REGISTER)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        skill = read(os.path.join(PLUGIN, SKILL))
        self.assertEqual([line for line in skill.splitlines() if line.startswith("The general rules of Soliton hold")],
                         [RULES_LINE])

    def test_the_stop_for_a_missing_layer_is_the_one_of_review(self):
        def stop(name):
            found = re.findall(r"^\d+a?\. (When `\.claude/soliton/agents/` holds .*? with the same arguments again\.\")$",
                               read(os.path.join(PLUGIN, "skills", name, "SKILL.md")), re.M)
            self.assertEqual(len(found), 1, name)
            return found[0].replace(f"/soliton:{name}`", "/soliton:<name>`")
        self.assertEqual(stop("audit"), stop("review"))

    def test_every_agent_is_one_of_the_plugin_and_writes_the_file_that_phase_4_reads(self):
        skill, report = (read(os.path.join(PLUGIN, part)) for part in (SKILL, REPORT))
        focus = re.findall(r"^\*\*`soliton:([a-z-]+)`\*\*", skill, re.M)
        self.assertEqual(focus, ["code-reviewer", "architect", "qa-engineer", "security-reviewer"])
        self.assertEqual(set(re.findall(r"`soliton:([a-z-]+)`", skill)), set(focus))
        for agent in focus:
            tools = re.search(r"^tools: (.*)$", read(os.path.join(PLUGIN, "agents", f"{agent}.md")), re.M).group(1)
            self.assertIn("Write", tools.split(", "), agent)
        read_by_name = re.search(r"^For each agent in `\[([^\]]+)\]`", report, re.M).group(1).split(", ")
        self.assertEqual(sorted(read_by_name), sorted([*focus, "structural"]))

    def test_the_path_of_the_report_is_the_rule_of_phase_5(self):
        """AD6: the register gets the path before the part with the rule is read."""
        rule = "if exists, append `-2`, `-3`, ... until unused"
        self.assertIn(rule, read(os.path.join(PLUGIN, SKILL)))
        self.assertIn(rule, read(os.path.join(PLUGIN, REPORT)).replace(". If exists", "; if exists"))


class GateTest(ProjectCase):
    """From what setup writes to what `specify` asks, and the day that the register counts from."""

    def setUp(self):
        super().setUp()
        self.git("config", "user.email", "t@example.com")
        self.git("config", "user.name", "t")
        self.git("symbolic-ref", "HEAD", "refs/heads/main")
        # A made-up `gh` that knows of no issue: the real one is never started.
        folder = os.path.join(os.path.dirname(self.project), "bin")
        os.makedirs(folder)
        with open(os.path.join(folder, "gh"), "w", encoding="utf-8") as handle:
            handle.write("#!/bin/sh\necho '[]'\n")
        os.chmod(os.path.join(folder, "gh"), 0o755)
        self.path = folder + os.pathsep + os.environ["PATH"]

    def git(self, *args, **env):
        subprocess.run(["git", "-C", self.project, *args], check=True, capture_output=True, env={**os.environ, **env})

    def commit(self, message, **env):
        self.git("add", "-A")
        self.git("commit", "-qm", message, **env)

    def run_script(self, name, *args):
        return self.run_file(f"scripts/{name}", *args, PATH=self.path)

    def test_the_gate_that_setup_writes_asks_for_an_audit_after_three_features_and_opens_after_it(self):
        self.write(".claude/soliton/setup-complete", "x\n")
        done = self.run_script("quality_profile.py", "init", "--integration-ref", "main", "--profile", ".claude/quality-profile.json")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.commit("set up")
        start = self.run_script("audit-gate.py", "start-line")
        self.assertEqual((start.returncode, start.stdout), (0, "Audit gate: started at 0/3 after none\n"), start.stderr)
        for number in "123":
            self.write(f"specs/00{number}-x/summary.md", "x\n")
            self.commit(f"feature {number}")
        start = self.run_script("audit-gate.py", "start-line")
        self.assertEqual(start.returncode, 1, start.stderr)
        self.assertIn("blocked: 3 specs merged since the last audit (threshold 3)", start.stdout)
        # The columns are those of the report's form.
        table = re.search(r"^## Theme triage\n[^|]*(\| Theme .*\n\|---.*\n)", read(os.path.join(PLUGIN, REPORT)), re.M).group(1)
        report = "audits/2026-12-24-audit.md"
        self.write(report, f"# Audit\n\n## Theme triage\n{table}| T1 a rule twice | F-1 | touch-rule | no | no | a catalog test | - |\n")
        self.commit("audit")
        check = self.run_script("audit-gate.py", "triage-check", "--report", report)
        self.assertEqual((check.returncode, check.stdout), (0, f"triage-check: {report}: passed (0 problem(s))\n"), check.stderr)
        start = self.run_script("audit-gate.py", "start-line")
        self.assertEqual((start.returncode, start.stdout), (0, f"Audit gate: started at 0/3 after {report}\n"), start.stderr)

    def test_the_day_is_that_of_the_first_file_under_soliton_and_without_one_the_user_is_told(self):
        line = "export const total = (rows) => rows.length;"
        self.write("src/a.js", f"{line}\n")
        day = {"GIT_AUTHOR_DATE": "2026-03-04T10:00:00Z", "GIT_COMMITTER_DATE": "2026-03-04T10:00:00Z"}
        self.commit("code", **day)
        findings = self.write("audits/.tmp-findings.md", '[{"severity": "High", "file": "src/a.js", "line": 1, "rule": "naming-lie", '
                                                         f'"title": "x", "evidence": "{line}"}}]')
        add = ("audit-register.py", "add", "--report", "audits/2026-12-24-audit.md", "--findings", findings)
        done = self.run_script(*add)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('"age": "old"', done.stdout)
        self.assertIn("nothing under .claude/soliton/ is committed in this repository yet", done.stderr)
        self.write(".claude/soliton/agents/backend.local.md", "x\n")  # a layer made by hand counts like setup's own file
        self.git("add", ".claude/soliton")
        self.git("commit", "-qm", "a layer", GIT_AUTHOR_DATE="2026-03-04T12:00:00Z", GIT_COMMITTER_DATE="2026-03-04T12:00:00Z")
        done = self.run_script(*add)
        self.assertIn('"age": "new"', done.stdout)
        self.assertEqual(done.stderr, "")


if __name__ == "__main__":
    unittest.main()
