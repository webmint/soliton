"""Runs `tests/test_gate.sh`, Forge's test of `gate.sh`, and tries what the plugin form adds: the project that
`project_root.py` finds.

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = os.path.join(REPO, "plugin", "scripts", "gate.sh")


class GateTest(unittest.TestCase):
    def test_the_ported_cases(self):
        done = subprocess.run(["bash", os.path.join(REPO, "tests", "test_gate.sh")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_in_the_source_repository_of_a_wrapper_the_wrapper_is_the_project(self):
        with tempfile.TemporaryDirectory() as folder:
            wrapper = os.path.realpath(folder)
            app = os.path.join(wrapper, "app")
            os.makedirs(os.path.join(app, "src"))
            os.makedirs(os.path.join(wrapper, ".claude"))
            for repository in (wrapper, app):
                subprocess.run(["git", "init", "-q", repository], check=True)
            with open(os.path.join(wrapper, ".claude", "project-config.json"), "w", encoding="utf-8") as handle:
                json.dump({"SOURCE_ROOT": "app"}, handle)
            env = {key: value for key, value in os.environ.items() if not key.startswith("SOLITON_")}
            done = subprocess.run([GATE, "where", "-C", "app/src", "--", "pwd"], cwd=app, env=env, capture_output=True,
                                  text=True)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            with open(os.path.join(wrapper, ".claude", ".gate-logs", "where.log"), encoding="utf-8") as handle:
                self.assertEqual(handle.read().strip(), os.path.join(app, "src"))
            self.assertFalse(os.path.exists(os.path.join(app, ".claude")))

    def test_without_the_finder_nothing_runs(self):
        with tempfile.TemporaryDirectory() as folder:
            alone = shutil.copy(GATE, folder)
            done = subprocess.run([alone, "alone", "--", "touch", "ran"], cwd=folder, capture_output=True, text=True)
            self.assertEqual((done.returncode, os.listdir(folder)), (2, ["gate.sh"]), done.stdout + done.stderr)

    def test_the_usage_gives_the_whole_path(self):
        done = subprocess.run(["bash", "scripts/gate.sh"], cwd=os.path.join(REPO, "plugin"), capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr),
                         (2, f'usage: "{GATE}" <name> [-C <dir>] -- <command> [args...]\n'))


if __name__ == "__main__":
    unittest.main()
