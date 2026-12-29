"""Tests for <PLUGIN>/hooks/rules-check.py (stdlib unittest; Python 3.9+).

Run: python3 -m unittest discover -s tests -t . -v
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOK = os.path.join(REPO, "plugin", "hooks", "rules-check.py")


class RulesCheckTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = os.path.join(temp.name, "my project")
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))

    def run_hook(self, with_env=True, payload="{}"):
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
        if with_env:
            env["CLAUDE_PROJECT_DIR"] = self.project
        done = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True, env=env, cwd=self.project)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout) if done.stdout else None

    def light(self, page, source="compact", branch="spec/001-a"):
        """What the hook tells Claude at this start, with this page on this branch."""
        for rel, text in ((".git/HEAD", f"ref: refs/heads/{branch}\n"), ("specs/001-a/light-plan.md", page)):
            os.makedirs(os.path.dirname(os.path.join(self.project, rel)), exist_ok=True)
            with open(os.path.join(self.project, rel), "w", encoding="utf-8") as handle:
                handle.write(text)
        out = self.run_hook(payload=json.dumps({"hook_event_name": "SessionStart", "source": source}))
        return out["hookSpecificOutput"]["additionalContext"] if out else ""

    def test_after_a_compaction_an_open_light_task_is_told_to_read_its_page_and_rules_again(self):
        page = "# a\n**Status**: Approved by user (2026-01-01)\n\n## Files\n- src/a.ts (new) \u2014 x\n"
        told = self.light(page)
        self.assertIn("specs/001-a/light-plan.md", told)
        self.assertIn(f'python3 "{REPO}/plugin/scripts/light-step.py" rules specs/001-a', told)
        self.assertLess(len(told), 900 + len(REPO))
        forming = self.light("# a\n**Status**: Open\n")  # no files yet: there are no rules to read
        self.assertIn("specs/001-a/light-plan.md", forming)
        self.assertNotIn("light-step.py", forming)
        for args in ((page, "startup"), (page, "resume"), (page.replace("Approved by user (2026-01-01)", "Complete"),), (page, "compact", "main")):
            self.assertEqual(self.light(*args), "", args[1:])
        os.rmdir(os.path.join(self.project, ".claude", "soliton"))
        self.assertEqual(self.light(page), "", "no project of Soliton's")


if __name__ == "__main__":
    unittest.main()
