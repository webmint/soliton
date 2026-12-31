"""`auditGate.countFrom` of plugin/scripts/audit-gate.py (plans/019-roles-and-tickets.md, row 019-4, an invention): from
which commit on finished specs count, in a project that had some before the gate came.

`tests/test_audit_gate.py` is Forge's file and is compared with it; what Soliton adds stands here, on its test repository.

Run: python3 -m unittest tests.test_audit_count_from
"""
import json
import unittest

from tests.test_audit_gate import PROFILE, Repo, quality_profile


class CountFromTest(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.cleanup)

    def tip(self, ref="main"):
        return self.repo.git("rev-parse", ref).strip()

    def specs(self, first, last):
        for number in range(first, last + 1):
            self.repo.merge_spec(f"{number:03}-feature")

    def count_from(self, value):
        """The key in the binding of the working tree, which the script reads."""
        data = json.loads(json.dumps(PROFILE))
        data["auditGate"]["countFrom"] = value
        self.repo.write(".claude/quality-profile.json", json.dumps(data))

    def test_the_specs_before_the_commit_do_not_count_and_the_next_ones_do(self):
        self.specs(1, 8)
        blocked = self.repo.run("start-line")
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("8 specs merged since the last audit (threshold 3)", blocked.stdout)
        start = self.tip()
        self.count_from(start)
        done = self.repo.run("start-line")
        self.assertEqual((done.returncode, done.stdout), (0, "Audit gate: started at 0/3 after none\n"), done.stderr)
        self.assertIn(f"specs since last audit 0/3 (no audit yet; counted from {start[:10]})", self.repo.run("status").stdout)
        self.specs(9, 10)
        self.assertEqual(self.repo.state()["specs"], ["specs/009-feature", "specs/010-feature"])
        self.specs(11, 11)
        self.assertEqual(self.repo.run("start-line").returncode, 1)

    def test_a_spec_that_a_branch_from_before_brings_in_later_counts(self):
        """Not the date decides and not the place in the list, but whether the commit reaches the spec."""
        self.repo.git("checkout", "-q", "-b", "older")
        self.specs(1, 1)
        self.repo.git("checkout", "-q", "main")
        self.specs(2, 2)
        self.count_from(self.tip())
        self.repo.git("-c", "commit.gpgsign=false", "merge", "-q", "--no-ff", "-m", "merge", "older")
        self.assertEqual(self.repo.state()["specs"], ["specs/001-feature"])

    def test_without_the_key_and_with_an_empty_one_all_count(self):
        self.specs(1, 4)
        self.assertEqual(self.repo.state()["specsSinceAudit"], 4)
        self.count_from("")
        self.assertEqual(self.repo.state()["specsSinceAudit"], 4)
        self.assertNotIn("counted from", self.repo.run("status").stdout)

    def test_a_commit_that_is_not_there_counts_for_nothing_and_the_status_line_says_so(self):
        self.specs(1, 4)
        self.count_from("0123456789" * 4)
        why = f"auditGate.countFrom {'0123456789' * 4} is no commit of this repository, so it counts for nothing"
        status = self.repo.run("status")
        self.assertEqual(status.returncode, 0, status.stderr)
        self.assertIn(f"4/3 (no audit yet; {why})", status.stdout)
        start = self.repo.run("start-line")
        self.assertEqual(start.returncode, 1)
        self.assertIn(why, start.stdout)

    def test_a_later_audit_is_the_later_start(self):
        self.specs(1, 4)
        self.count_from(self.tip())
        self.specs(5, 6)
        self.repo.audit("2026-01-02")
        self.specs(7, 7)
        state = self.repo.state()
        self.assertEqual((state["specs"], state["countFrom"]), (["specs/007-feature"], None))
        self.assertNotIn("counted from", self.repo.run("status").stdout)

    def test_an_older_audit_that_is_not_triaged_still_blocks(self):
        self.specs(1, 1)
        self.repo.audit("2026-01-02", triage=False)
        self.specs(2, 6)
        self.count_from(self.tip())
        done = self.repo.run("start-line")
        self.assertEqual(done.returncode, 1)
        self.assertEqual([line for line in done.stdout.splitlines() if line.startswith("blocked:")],
                         ["blocked: the last audit report has no '## Theme triage' section"])

    def test_the_check_of_a_change_counts_the_same(self):
        self.specs(1, 5)
        self.count_from(self.tip())
        self.repo.git("checkout", "-q", "-b", "spec/006-feature")
        self.repo.write("specs/006-feature/spec.md", "# spec\n")
        self.repo.commit("spec")
        self.assertEqual(self.repo.run("check-pr", "--base", "main").returncode, 0)

    def test_only_the_hash_of_a_commit_is_valid(self):
        def problems(value):
            data = json.loads(json.dumps(PROFILE))
            data["auditGate"]["countFrom"] = value
            return quality_profile.validate(data, repo=self.repo.path)
        for value in ("", self.tip(), self.tip()[:10]):
            self.assertEqual(problems(value), [], value)
        for value in ("main", "origin/main", "v1.0", "HEAD~3"):
            self.assertEqual(problems(value), ["auditGate.countFrom: must be the hash of a commit, not a branch or a tag"])
        self.assertEqual(problems(5), ["auditGate.countFrom: expected str"])

    def test_a_new_binding_does_not_have_the_key(self):
        """Setup asks before it writes it."""
        self.assertNotIn("countFrom", quality_profile.DEFAULT_AUDIT_GATE)


if __name__ == "__main__":
    unittest.main()
