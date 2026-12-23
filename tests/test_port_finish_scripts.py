"""The scripts that the skills `review` and `finalize` bring, and their tests, are Forge's after the rules of the port
(plans/003-first-skills.md, section 5): the departures of each file stand here (plans/008-review-verify-finalize.md,
section 7).

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import subprocess
import unittest

from tests.port_rules import PLUGIN, Departure, check
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import MISSING, PLACE, RUN, script

TASK_EVIDENCE = [
    # The message about a missing review record is printed.
    Departure("P5", "import git_read  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402  (sibling module; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("P5", "reviews/task-{number}.md, <PLUGIN>/scripts/task-review.py)",
              "reviews/task-{number}.md, {project_root.SCRIPTS}/task-review.py)"),
]

TEST_COMMENT_CLAIMS = [PLACE[0], script("comment-claims.py")]
TEST_TASK_EVIDENCE = PLACE + [RUN, MISSING]
TEST_DECISION_RECORDS = PLACE + [RUN, MISSING]


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_comment_claims(self):
        check("scripts/forge/comment-claims.py", "scripts/comment-claims.py")

    def test_check_task_evidence(self):
        check("scripts/forge/check-task-evidence.py", "scripts/check-task-evidence.py", TASK_EVIDENCE)

    def test_check_decision_records(self):
        check("scripts/forge/check-decision-records.py", "scripts/check-decision-records.py")


class TestsTest(unittest.TestCase):
    maxDiff = None

    def test_comment_claims(self):
        check("tests/scripts/forge/test_comment_claims.py", "../tests/test_comment_claims.py", TEST_COMMENT_CLAIMS)

    def test_check_task_evidence(self):
        check("tests/scripts/forge/test_check_task_evidence.py", "../tests/test_check_task_evidence.py",
              TEST_TASK_EVIDENCE)

    def test_check_decision_records(self):
        check("tests/scripts/forge/test_check_decision_records.py", "../tests/test_check_decision_records.py",
              TEST_DECISION_RECORDS)


class PluginFormTest(ProjectCase):
    """What the plugin form adds: the project of the command (P6), and the plugin's paths in what is printed (P5)."""

    def setUp(self):
        super().setUp()
        self.src = os.path.join(self.project, "src")

    def commit(self):
        for args in (["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c",
                                     "commit.gpgsign=false", "commit", "-q", "-m", "base"]):
            subprocess.run(["git", "-C", self.project, *args], check=True, capture_output=True)

    def test_a_missing_review_record_names_the_real_path_of_the_script(self):
        self.write(".claude/quality-profile.json", "{}")
        self.commit()
        self.write("specs/001-a/tasks/001-one.md",
                   "# Task 001: One\n\n**Status**: Complete\n\n## Completion Notes\n\n**Notes**: gates green.\n")
        done = self.run_file("scripts/check-task-evidence.py", "--base", "HEAD", cwd=self.src)
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertEqual(done.stdout, "task-evidence: 001-a task 001: marked Complete without a code review record "
                                      f"(specs/001-a/reviews/task-001.md, {PLUGIN}/scripts/task-review.py)\n")

    def test_decision_records_are_those_of_the_project_the_command_runs_in(self):
        self.write(".claude/quality-profile.json", json.dumps({"decisionRecords": {
            "log": "docs/log.md", "frozenOn": "2026-01-10", "fragments": "docs/decisions", "fragmentName": "^fix-.+$"}}))
        self.write("docs/log.md", "| Date | Decision |\n|---|---|\n| 2026-01-01 | one |\n")
        done = self.run_file("scripts/check-decision-records.py", "--list", cwd=self.src)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("docs/log.md | | 2026-01-01 | one |\n", done.stdout)

    def test_comment_claims_reads_the_change_of_the_project_the_command_runs_in(self):
        self.write(".claude/quality-profile.json", "{}")
        self.write("src/orders.ts", "export function loadOrders() {\n  return 1;\n}\n")
        self.write("src/view.ts", "// Shows what loadOrders returns.\nexport const view = 1;\n")
        self.commit()
        self.write("src/orders.ts", "export function loadOrders() {\n  return 2;\n}\n")
        self.write("src/view.ts", "// Shows what loadOrders returns.\nexport const view = 2;\n")
        done = self.run_file("scripts/comment-claims.py", "--base", "HEAD", cwd=self.src)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("src/view.ts:1: names loadOrders (src/orders.ts)\n", done.stdout)


if __name__ == "__main__":
    unittest.main()
