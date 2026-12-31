"""Tests for <PLUGIN>/hooks/session-model.py (stdlib unittest; Python 3.9+).

Run: python3 -m unittest discover -s tests -t . -v
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(REPO, "plugin", "hooks")
HOOK = os.path.join(FOLDER, "session-model.py")
SCRIPT = os.path.join(REPO, "plugin", "scripts", "session-tier.py")
CALL = f'python3 "{SCRIPT}" light'


class SessionModelTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = os.path.join(temp.name, "my project")
        self.note = os.path.join(self.project, ".claude", ".gate-logs", "session-model-s1.json")
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))

    def run_hook(self, command=CALL, with_env=True, **fields):
        payload = {"session_id": "s1", "tool_name": "Bash", "tool_input": {"command": command}, "cwd": self.project, **fields}
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
        if with_env:
            env["CLAUDE_PROJECT_DIR"] = self.project
        done = subprocess.run([sys.executable, "-S", HOOK], input=json.dumps(payload), capture_output=True, text=True, env=env,
                              cwd=self.project)
        self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "", ""))
        if not os.path.exists(self.note):
            return None
        with open(self.note, encoding="utf-8") as handle:
            return json.load(handle)

    def test_it_hands_over_what_it_saw(self):
        seen = self.run_hook(model="claude-opus-5-6", effort={"level": "high"})
        self.assertLess(abs(time.time() - seen.pop("time")), 60)
        self.assertEqual(seen, {"session": "s1", "model": "claude-opus-5-6", "effort": "high", "subagent": False})

    def test_what_it_did_not_see_is_empty(self):
        for fields in ({}, {"model": None, "effort": None}, {"model": 5, "effort": "high"}, {"effort": {"level": ["x"]}}):
            with self.subTest(fields=fields):
                seen = self.run_hook(**fields)
                self.assertEqual((seen["model"], seen["effort"]), ("", ""))

    def test_a_subagent_is_known_by_its_id(self):
        self.assertTrue(self.run_hook(agent_id="a1", agent_type="runner")["subagent"])
        self.assertFalse(self.run_hook(agent_type="reviewer")["subagent"])  # a session started with --agent

    def test_other_commands_leave_no_trace(self):
        self.assertIsNone(self.run_hook("git status"))
        self.assertIsNone(self.run_hook("ls", tool_input=None))

    def test_each_call_writes_the_file_anew(self):
        self.run_hook(model="claude-opus-5-6")
        size = os.path.getsize(self.note)
        for _ in range(3):
            self.assertEqual(self.run_hook(f"cd . && {CALL}", model="claude-opus-5-7", with_env=False)["model"], "claude-opus-5-7")
        self.assertLess(abs(os.path.getsize(self.note) - size), 10)
        self.assertEqual(os.listdir(os.path.dirname(self.note)), ["session-model-s1.json"])

    def test_each_session_has_its_own_note_under_a_safe_name(self):
        self.run_hook()
        self.run_hook(session_id="../../s 2")
        self.run_hook(session_id="")
        self.assertEqual(sorted(os.listdir(os.path.dirname(self.note))), ["session-model-______s_2.json", "session-model-s1.json"])

    def test_notes_older_than_a_day_go_but_not_what_is_not_a_note(self):
        folder = os.path.dirname(self.note)
        os.makedirs(folder)
        old = ("session-model-a.json", "session-as-is-a.json", "session-as-is-s1.json", "session-model-a.json.12", "gate-timing.tsv", "unit.log")
        for name in old + ("session-model-b.json",):
            open(os.path.join(folder, name), "w", encoding="utf-8").close()
            if name in old:
                os.utime(os.path.join(folder, name), (time.time() - 90000,) * 2)
        self.run_hook()
        self.assertEqual(sorted(os.listdir(folder)),  # the answer of the running session holds as long as it runs
                         ["gate-timing.tsv", "session-as-is-s1.json", "session-model-b.json", "session-model-s1.json", "unit.log"])

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", *args], cwd=self.project, check=True, capture_output=True)

    def test_in_a_worktree_entered_in_mid_session_the_script_sees_the_note(self):
        os.makedirs(os.path.join(self.project, "src", "deep"))
        for keep in ((".claude", "soliton", "keep"), ("src", "deep", "keep")):
            open(os.path.join(self.project, *keep), "w", encoding="utf-8").close()
        self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-qm", "c")
        tree = os.path.join(os.path.dirname(self.project), "a tree")
        self.git("worktree", "add", "-q", "-b", "t", tree)
        for cwd in (tree, os.path.join(tree, "src", "deep")):
            shutil.rmtree(os.path.join(tree, ".claude", ".gate-logs"), ignore_errors=True)
            self.assertEqual(self.run_hook(model="claude-sonnet-5-5", effort={"level": "medium"}, cwd=cwd)["model"], "claude-sonnet-5-5")
            done = subprocess.run([sys.executable, SCRIPT, "light"], cwd=cwd, capture_output=True, text=True,
                                  env={**os.environ, "CLAUDE_CODE_SESSION_ID": "s1"})
            self.assertEqual(done.returncode, 1, done.stdout)

    def test_another_repository_without_soliton_gets_no_note(self):
        other = os.path.join(self.project, "client")
        os.makedirs(os.path.join(other, ".git"))
        self.assertIsNotNone(self.run_hook(cwd=other))
        self.assertEqual(os.listdir(other), [".git"])
        self.assertIsNotNone(self.run_hook(cwd=os.path.join(self.project, "gone")))

    def test_git_ignores_the_file(self):
        with open(os.path.join(REPO, "plugin", "skills", "setup", "write.md"), encoding="utf-8") as handle:
            self.assertIn(".claude/.gate-logs/", handle.read())

    def test_it_is_registered_before_bash(self):
        with open(os.path.join(FOLDER, "hooks.json"), encoding="utf-8") as handle:
            groups = json.load(handle)["hooks"]["PreToolUse"]
        hits = [(g["matcher"], h) for g in groups for h in g["hooks"] if "session-model.py" in h["command"]]
        self.assertEqual([matcher for matcher, _ in hits], ["Bash"])
        self.assertIn("run-hook.sh", hits[0][1]["command"])
        self.assertIn("timeout", hits[0][1])

    def test_an_answer_in_use_grows_no_older(self):
        """The user's answer is written once: each note of its session keeps it for another day."""
        path = os.path.join(self.project, ".claude", ".gate-logs", "session-as-is-s1.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("{}")
        os.utime(path, (time.time() - 90000,) * 2)
        self.run_hook(session_id="s1")
        self.assertLess(time.time() - os.path.getmtime(path), 60)


# Which project gets the note (Z2)
class PlaceTest(unittest.TestCase):
    setUp, run_hook = SessionModelTest.setUp, SessionModelTest.run_hook

    def test_a_repository_without_soliton_gets_nothing(self):
        os.rmdir(os.path.join(self.project, ".claude", "soliton"))
        for with_env in (True, False):
            self.assertIsNone(self.run_hook(with_env=with_env))
        self.assertEqual(os.listdir(os.path.join(self.project, ".claude")), [])

    def test_a_session_that_started_in_a_folder_of_the_project(self):
        subprocess.run(["git", "init", "-q", self.project], check=True)
        deep = os.path.join(self.project, "src", "deep")
        os.makedirs(deep)
        self.assertIsNotNone(self.run_hook(cwd=deep, with_env=False))
        self.assertFalse(os.path.exists(os.path.join(deep, ".claude")))

    def test_the_command_as_a_skill_writes_it(self):
        self.assertIsNotNone(self.run_hook('python3 "/a b/plugins/cache/soliton/0.4.0/scripts/session-tier.py" plan specs/001-a'))


if __name__ == "__main__":
    unittest.main()
