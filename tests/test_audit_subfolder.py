"""plugin/scripts/audit-gate.py in a project that lies in a subfolder of its repository (plans/019-roles-and-tickets.md, row
019-5, point l): Git names paths from the root of the repository, the binding names them from the project.

`tests/test_audit_gate.py` is Forge's file and is compared with it; what Soliton adds stands here, on its test repository.

Run: python3 -m unittest tests.test_audit_subfolder
"""
import json
import os
import unittest

from tests.test_audit_gate import TRIAGE, Repo, profile_with

TABLE = (f"# Audit\n\n{TRIAGE}\n\n| Theme | Blocks | Machine check | Issue |\n|---|---|---|---|\n"
         "| T1 copies | yes | lint: no-copies | - |\n| T2 names | no | none: taste | - |\n")


class SubfolderRepo(Repo):
    """The test repository with its project in `apps/shop/`; the root of the repository holds other work of the same names."""

    def __init__(self, folder="apps/shop"):
        super().__init__()
        self.top, self.path = self.path, os.path.join(self.path, folder)
        os.makedirs(self.path)
        self.git("rm", "-rq", "--", os.path.join(self.top, ".claude"))
        self.write(".claude/quality-profile.json", json.dumps(profile_with("")))
        self.commit("move the project")

    def outside(self, rel, text="# other\n"):
        """A file of the repository that is none of the project."""
        inside, self.path = self.path, self.top
        self.write(rel, text)
        self.commit(f"other: {rel}")
        self.path = inside

    def cleanup(self):
        self.path = self.top
        super().cleanup()


class SubfolderTest(unittest.TestCase):
    def setUp(self):
        self.repo = self.project(SubfolderRepo())

    def project(self, repo):
        self.addCleanup(repo.cleanup)
        return repo

    def test_a_finished_spec_is_counted_and_the_gate_blocks(self):
        for name in ("001-a", "002-b"):
            self.repo.merge_spec(name)
        self.assertEqual(self.repo.run("start-line").stdout, "Audit gate: started at 2/3 after none\n")
        self.repo.merge_spec("003-c")
        self.assertEqual(self.repo.state()["specs"], ["specs/001-a", "specs/002-b", "specs/003-c"])
        self.assertEqual(self.repo.run("start-line").returncode, 1)

    def test_what_lies_outside_the_project_does_not_count(self):
        self.repo.outside("specs/001-other/summary.md")
        self.repo.outside("audits/2026-01-09-audit.md")
        state = self.repo.state()
        self.assertEqual((state["specsSinceAudit"], state["auditsOnRef"], state["lastAudit"]), (0, 0, None))

    def test_an_audit_report_is_found_and_its_triage_is_read(self):
        self.repo.merge_spec("001-a")
        self.repo.audit("2026-01-10")
        self.repo.merge_spec("002-b")
        state = self.repo.state()
        self.assertEqual((state["lastAudit"]["report"], state["auditsOnRef"], state["triage"], state["specs"]),
                         ("audits/2026-01-10-audit.md", 1, True, ["specs/002-b"]))
        self.repo.audit("2026-01-20", triage=False)
        done = self.repo.run("start-line")
        self.assertEqual(done.returncode, 1)
        self.assertIn(f"blocked: the last audit report has no '{TRIAGE}' section", done.stdout)

    def test_the_triage_is_checked_and_its_theme_can_be_remediated(self):
        self.repo.write("audits/2026-01-10-audit.md", TABLE)
        self.repo.commit("chore: audit")
        checked = self.repo.run("triage-check")
        self.assertEqual((checked.returncode, checked.stdout),
                         (0, "triage-check: audits/2026-01-10-audit.md: passed (0 problem(s))\n"), checked.stderr)
        self.assertEqual(self.repo.run("start-line", "--remediation", "T1").stdout,
                         "Audit gate: remediation of audits/2026-01-10-audit.md (T1)\n")
        self.assertIn("refused: T2 is not a blocking theme", self.repo.run("start-line", "--remediation", "T2").stdout)

    def test_a_remediation_spec_is_not_counted(self):
        self.repo.audit("2026-01-10")
        self.repo.merge_spec("001-fix", "Audit gate: remediation of audits/2026-01-10-audit.md (T1)\n")
        self.repo.merge_spec("002-b")
        state = self.repo.state()
        self.assertEqual((state["specs"], state["remediationSpecs"]), (["specs/002-b"], ["specs/001-fix"]))

    def test_a_remediation_spec_whose_folder_was_renamed_is_not_counted(self):
        """It is read at the commit that added its summary."""
        self.repo.audit("2026-01-10")
        self.repo.merge_spec("001-fix", "Audit gate: remediation of audits/2026-01-10-audit.md (T1)\n")
        self.repo.git("mv", "specs/001-fix", "specs/009-fix")
        self.repo.commit("rename")
        self.assertIn("specs/001-fix", self.repo.state()["remediationSpecs"])

    def test_the_start_of_the_count_holds(self):
        for number in range(1, 6):
            self.repo.merge_spec(f"00{number}-old")
        start = self.repo.git("rev-parse", "main").strip()
        data = profile_with("")
        data["auditGate"]["countFrom"] = start
        self.repo.write(".claude/quality-profile.json", json.dumps(data))
        self.assertEqual(self.repo.run("start-line").stdout, "Audit gate: started at 0/3 after none\n")
        self.repo.merge_spec("006-new")
        state = self.repo.state()
        self.assertEqual((state["specs"], state["countFrom"]), (["specs/006-new"], start))

    def test_the_check_of_a_change(self):
        for name in ("001-a", "002-b", "003-c"):
            self.repo.merge_spec(name)
        self.repo.git("checkout", "-q", "-b", "spec/004-d")
        self.repo.write("specs/004-d/spec.md", "# spec\n")
        self.repo.commit("spec")
        refused = self.repo.run("check-pr", "--base", "main")
        self.assertEqual(refused.returncode, 1)
        self.assertIn("specs/004-d/spec.md: new development is blocked", refused.stdout)
        self.repo.write("specs/004-d/spec.md", "# spec\nAudit gate: started at 2/3 after none\n")
        self.repo.commit("started before")
        self.assertEqual(self.repo.run("check-pr", "--base", "main").returncode, 0)

    def test_a_light_plan_beside_a_spec_of_the_base_starts_nothing(self):
        for name in ("001-a", "002-b"):
            self.repo.merge_spec(name)
        self.repo.write("specs/003-c/spec.md", "# spec\n")
        self.repo.commit("spec")
        self.repo.git("checkout", "-q", "-b", "spec/003-c")
        self.repo.write("specs/003-c/light-plan.md", "# plan\n")
        self.repo.commit("plan")
        self.assertIn("no new spec in this change", self.repo.run("check-pr", "--base", "main").stdout)

    def test_an_audit_that_a_change_adds_is_read(self):
        self.repo.git("checkout", "-q", "-b", "chore/audit")
        self.repo.write("audits/2026-01-10-audit.md", TABLE)
        self.repo.commit("chore: audit")
        done = self.repo.run("check-pr", "--base", "main")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("audits/2026-01-10-audit.md: triage check passed", done.stdout)

    def test_a_folder_whose_name_git_quotes(self):
        repo = self.project(SubfolderRepo("apps/мій shop"))
        repo.merge_spec("001-a")
        self.assertEqual(repo.state()["specs"], ["specs/001-a"])


if __name__ == "__main__":
    unittest.main()
