"""Tests for plugin/hooks/run-hook.sh through the real entries of hooks.json, run by /bin/sh as Claude Code
does (stdlib unittest; Python 3.9+).

Run: python3 -m unittest discover -s tests -t . -p 'test_run_hook.py'
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRAGMENT = os.path.join(REPO, "plugin", "hooks", "hooks.json")
SESSION = "11111111-2222-3333-4444-555555555555"
PLACE = re.compile(r'hooks/([\w-]+\.py)"')


def entries():
    """(event, hook file, command) of every entry that goes through run-hook.sh."""
    with open(FRAGMENT, encoding="utf-8") as handle:
        hooks = json.load(handle)["hooks"]
    return [(event, PLACE.search(hook["command"]).group(1), hook["command"])
            for event, groups in hooks.items() for group in groups for hook in group["hooks"] if "run-hook.sh" in hook["command"]]


class RunHookTest(unittest.TestCase):
    SHELL = "/bin/sh"

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.project, self.state = os.path.join(self.tmp, "a project"), os.path.join(self.tmp, "state")
        self.plugin = os.path.join(self.tmp, "a plugin")
        self.hooks = os.path.join(self.plugin, "hooks")
        for folder in ("hooks", "scripts"):
            shutil.copytree(os.path.join(REPO, "plugin", folder), os.path.join(self.plugin, folder), ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
        self.config = os.path.join(self.tmp, "config")
        self.transcript = os.path.join(self.config, "projects", "p", SESSION + ".jsonl")
        self.usage(1_000)
        self.shell = os.path.join(self.tmp, "shell")  # the `sh` that the entry calls is the same shell
        os.makedirs(self.shell)
        os.symlink(self.SHELL, os.path.join(self.shell, "sh"))

    def write(self, path, text):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def usage(self, tokens, *more):
        turn = {"type": "assistant", "message": {"id": "m", "usage": {"input_tokens": tokens}}}
        self.write(self.transcript, "".join(json.dumps(entry, separators=(",", ":")) + "\n" for entry in (turn, *more)))

    def run_entry(self, event, hook, payload=None, session=SESSION, **env):
        command = next(c for e, h, c in entries() if (e, h) == (event, hook))
        given = {"hook_event_name": event, "session_id": session, "transcript_path": self.transcript, "cwd": self.project,
                 "tool_name": "Bash", "tool_input": {"command": "ls", "file_path": "a.py"}, **(payload or {})}
        base = {k: v for k, v in os.environ.items() if not k.startswith(("SOLITON_", "CLAUDE", "DISABLE_"))}
        base["PATH"] = self.shell + os.pathsep + base["PATH"]
        base.update(CLAUDE_PROJECT_DIR=self.project, CLAUDE_PLUGIN_ROOT=self.plugin, CLAUDE_CODE_SESSION_ID=session, CLAUDE_CONFIG_DIR=self.config,
                    SOLITON_RULES_STATE=self.state, PYTHONDONTWRITEBYTECODE="1", **env)
        raw = env.pop("RAW", None)
        done = subprocess.run([self.SHELL, "-c", command], input=raw if raw is not None else json.dumps(given), capture_output=True,
                              text=True, cwd=self.project, env=base)
        return done.returncode, json.loads(done.stdout) if done.stdout.strip() else None, done.stderr

    def damage(self, hook, text):
        self.write(os.path.join(self.hooks, hook), text)

    def said(self, *args, **more):
        code, out, _ = self.run_entry(*args, **more)
        self.assertEqual(code, 0)
        return out["systemMessage"] if out else ""

    def test_working_hooks_say_nothing(self):
        self.assertEqual(len(entries()), 9)
        for event, hook, _ in entries():
            with self.subTest(event=event, hook=hook):
                self.assertEqual(self.run_entry(event, hook), (0, None, ""))
        self.assertFalse(os.path.exists(self.state))

    def test_every_broken_hook_says_so_once_and_blocks_nothing(self):
        for number, (event, hook, _) in enumerate(entries()):
            with self.subTest(event=event, hook=hook):
                self.damage(hook, "def broken(:\n")
                session = f"session-{number}"
                code, out, err = self.run_entry(event, hook, session=session)
                self.assertEqual(code, 0)
                self.assertIn(f"Soliton hook failed: {hook} (SyntaxError: invalid syntax", out["systemMessage"])
                self.assertIn("start a new session", out["systemMessage"])
                self.assertNotIn("What it checks", out["systemMessage"])
                self.assertEqual(out["hookSpecificOutput"]["hookEventName"], event)
                self.assertIn(f"Soliton hook failed: {hook}", out["hookSpecificOutput"]["additionalContext"])
                self.assertIn("SyntaxError", err)  # the debug log gets the whole error
                again = self.said(event, hook, session=session)
                self.assertEqual(bool(again), event == "SessionStart")

    def test_the_reason(self):
        cases = {
            "raise SystemExit(3)": "python3 ended with code 3",
            "import os; os.kill(os.getpid(), 9)": "python3 ended with code 137",
            "import light_tusk": "ModuleNotFoundError: No module named 'light_tusk'",
            "int('secret of the user')": "(ValueError)",
            "open('/no/private place')": "(FileNotFoundError: [Errno 2] No such file or directory)",
            "open(\"/no/user's private place\")": "(FileNotFoundError: [Errno 2] No such file or directory)",
            "open(b'/no/private place')": "(FileNotFoundError: [Errno 2] No such file or directory)",
            "import json; json.loads('{secret')": "(json.decoder.JSONDecodeError)",
            "raise RuntimeError('a\\nsecret: of \"two\" lines')": "python3 ended with code 1",
        }
        for number, (text, reason) in enumerate(cases.items()):
            with self.subTest(text=text):
                self.damage("context-guard.py", text)
                told = self.said("PostToolBatch", "context-guard.py", session=f"s{number}")
                self.assertIn(reason, told)
                self.assertNotRegex(told, "of the user|private place|of .two.")

    def test_a_missing_file_blocks_nothing_and_is_named(self):
        for event, hook, _ in entries():
            path = os.path.join(self.hooks, hook)
            if os.path.exists(path):
                os.remove(path)
            with self.subTest(hook=hook, event=event):
                self.assertIn(f"{hook} (its file is missing", self.said(event, hook, session=hook + event))

    def test_a_missing_sibling(self):
        os.remove(os.path.join(self.hooks, "light_task.py"))
        self.assertIn("No module named 'light_task'", self.said("PostToolBatch", "context-guard.py"))

    def test_without_python3_there_is_one_message(self):
        tools = os.path.join(self.tmp, "bin")
        os.makedirs(tools)
        os.symlink(self.SHELL, os.path.join(tools, "sh"))
        for tool in ("id", "mkdir", "cut", "sed"):
            os.symlink(shutil.which(tool), os.path.join(tools, tool))
        told = [self.said(event, hook, PATH=tools) for event, hook, _ in entries() if event == "SessionStart"]
        self.assertEqual(len([t for t in told if t]), 1)
        self.assertIn("python3 was not found", told[0])
        self.assertEqual([self.said(event, hook, PATH=tools) for event, hook, _ in entries() if event != "SessionStart"], [""] * 6)

    def test_a_missing_or_damaged_run_hook_blocks_nothing_and_the_start_says_so(self):
        path = os.path.join(self.hooks, "run-hook.sh")
        with open(path, encoding="utf-8") as handle:
            whole = handle.read()
        middle = whole.index("case $name in")
        states = {
            "missing": None,
            "conflict at the top": "<<<<<<< HEAD\n" + whole + "=======\n>>>>>>> other\n",
            "conflict in the message": whole[:middle] + "<<<<<<< HEAD\n=======\n>>>>>>> other\n" + whole[middle:],
            "line ends of Windows": whole.replace("\n", "\r\n"),
            "cut off inside a block": whole[:middle + 40],
            "unreadable": whole,
        }
        for state, text in states.items():
            if os.path.exists(path):
                os.remove(path)
            if text is not None:
                with open(path, "w", encoding="utf-8", newline="") as handle:
                    handle.write(text)
            if state == "unreadable":
                if os.getuid() == 0:
                    continue
                os.chmod(path, 0)
            for event, hook, _ in entries():
                with self.subTest(state=state, event=event, hook=hook):
                    code, out, _ = self.run_entry(event, hook)
                    self.assertEqual(code, 0)
                    self.assertEqual("run-hook.sh is missing or damaged" in str(out), (event, hook) == ("SessionStart", "context-guard.py"))

    def test_a_hook_that_ends_with_2_refuses_only_before_a_tool(self):
        for number, (event, hook, _) in enumerate(entries()):
            with self.subTest(event=event, hook=hook):
                self.damage(hook, "import sys\nsys.stderr.write('refused')\nsys.exit(2)\n")
                code, out, err = self.run_entry(event, hook, session=f"s{number}")
                self.assertEqual((code, err.strip()), (2 if event == "PreToolUse" else 0, "refused"))
                self.assertEqual(bool(out), event != "PreToolUse")

    def test_input_that_cannot_be_read(self):
        self.assertIn("(json.decoder.JSONDecodeError)", self.said("PostToolBatch", "context-guard.py", RAW="not json"))

    def test_told_at_the_start_is_not_told_again_after_a_turn(self):
        self.damage("context-guard.py", "x(")
        self.assertTrue(self.said("SessionStart", "context-guard.py"))
        self.assertEqual(self.said("PostToolBatch", "context-guard.py"), "")

    def test_parallel_calls_say_it_once(self):
        self.damage("task-review-guard.py", "x(")
        with ThreadPoolExecutor(4) as pool:
            told = list(pool.map(lambda _: self.said("PreToolUse", "task-review-guard.py"), range(4)))
        self.assertEqual(len([t for t in told if t]), 1)

    def test_where_no_mark_can_be_made_the_transcript_decides(self):
        self.write(self.state, "a file in the place of the folder")
        self.damage("context-guard.py", "x(")
        quoted = {"type": "user", "message": {"content": '{"type":"hook_additional_context"} Soliton hook failed: context-guard.py'}}
        self.usage(1_000, quoted)
        first = self.run_entry("PostToolBatch", "context-guard.py")[1]
        self.assertTrue(first)
        self.usage(1_000, {"type": "attachment", "attachment": {
            "type": "hook_additional_context", "content": [first["hookSpecificOutput"]["additionalContext"]]}})
        self.assertEqual(self.said("PostToolBatch", "context-guard.py"), "")
        os.remove(self.transcript)
        self.assertEqual(self.said("PostToolBatch", "context-guard.py"), "")
        self.assertTrue(self.said("SessionStart", "context-guard.py"))

    def test_output_and_refusal_pass_through(self):
        self.usage(300_000)
        self.assertIn("stop requested", self.said("PostToolBatch", "context-guard.py"))
        commit = {"tool_input": {"command": 'git commit -m "[WIP] Task 1: a — complete"'}}
        code, out, err = self.run_entry("PreToolUse", "task-review-guard.py", commit)
        self.assertEqual((code, out), (2, None))
        self.assertIn("commit refused", err)

    def test_an_error_of_the_light_check_is_told_and_the_review_still_judged(self):
        self.damage("light_task.py", "def field(*a): return ''\ndef open_page(*a): return None\n"
                                     "def missing_yes(*a): raise RuntimeError('x')\n")
        self.assertIn("task-review-guard.py (RuntimeError)",
                      self.said("PreToolUse", "task-review-guard.py", {"tool_input": {"command": "git commit -m a"}}))
        commit = {"tool_input": {"command": 'git commit -m "[WIP] Task 1: a — complete"'}}
        self.assertEqual(self.run_entry("PreToolUse", "task-review-guard.py", commit)[0], 2)


@unittest.skipUnless(os.path.exists("/bin/dash"), "no dash here")
class RunHookInDashTest(RunHookTest):
    SHELL = "/bin/dash"


# The four other places a session can start in (V17)

class RunHookPlacesTest(unittest.TestCase):
    """The plugin may be on in every repository: the message comes only where `.claude/soliton/` is found on the way up."""

    def setUp(self):
        self.case = RunHookTest()
        self.addCleanup(self.case.doCleanups)
        self.case.setUp()
        project, tmp = self.case.project, self.case.tmp
        client, self.beside = os.path.join(project, "client"), os.path.join(tmp, "beside")
        for repository in (project, client, self.beside):
            os.makedirs(os.path.join(repository, "src"))
            subprocess.run(["git", "init", "-q", repository], check=True)
        self.case.write(os.path.join(project, ".claude", "project-config.json"), '{"DELIVERY_MODE": "manual", "SOURCE_ROOT": "client"}')
        os.symlink(os.path.join(client, "src"), os.path.join(tmp, "link"))
        self.places = {"workspace": project, "source repository": client, "folder in it": os.path.join(client, "src"), "link to it": os.path.join(tmp, "link")}

    def outputs(self, folder, session):
        """What each entry says from this folder, by (event, hook); none may refuse a call."""
        said, self.case.project = {}, folder
        for number, (event, hook, _) in enumerate(entries()):
            code, out, _ = self.case.run_entry(event, hook, session=f"{session}-{number}")
            self.assertEqual(code, 0, (event, hook, folder))
            said[event, hook] = out["systemMessage"] if out else ""
        return said

    def test_whole_hooks_are_silent_everywhere(self):
        for name, folder in {**self.places, "beside": self.beside}.items():
            with self.subTest(name):
                self.assertEqual(set(self.outputs(folder, name).values()), {""})

    def test_broken_hooks_are_named_from_each_place_and_never_beside_it(self):
        for _, hook, _ in entries():
            self.case.damage(hook, "x(")
        for name, folder in self.places.items():
            with self.subTest(name):
                for (_, hook), said in self.outputs(folder, name).items():
                    self.assertIn(f"Soliton hook failed: {hook} (SyntaxError", said)
        self.assertEqual(set(self.outputs(self.beside, "beside").values()), {""})

    def test_without_run_hook_or_the_whole_plugin_the_start_speaks_once_and_never_beside(self):
        for state, path in (("run-hook.sh", os.path.join(self.case.hooks, "run-hook.sh")), ("plugin", self.case.plugin)):
            shutil.rmtree(path) if os.path.isdir(path) else os.remove(path)
            for name, folder in self.places.items():
                with self.subTest(state=state, place=name):
                    said = {key: text for key, text in self.outputs(folder, name).items() if text}
                    self.assertEqual(set(said), {("SessionStart", "context-guard.py")})
                    self.assertIn("hooks/run-hook.sh is missing or damaged", said["SessionStart", "context-guard.py"])
            self.assertEqual(set(self.outputs(self.beside, "beside").values()), {""})

    def test_the_start_note_that_failed_is_named_with_the_real_path_of_the_door(self):
        self.case.damage("conductor-start.py", "x(")
        self.assertIn(f"goes through {self.case.plugin}/lib/_door.md.", self.case.said("SessionStart", "conductor-start.py"))

    def test_a_project_without_the_folder_of_soliton_gets_no_message(self):
        os.rmdir(os.path.join(self.case.project, ".claude", "soliton"))
        for _, hook, _ in entries():
            self.case.damage(hook, "x(")
        self.assertEqual(set(self.outputs(self.case.project, "none").values()), {""})


if __name__ == "__main__":
    unittest.main()
