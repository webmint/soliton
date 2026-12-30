"""Tests for <PLUGIN>/hooks/context-guard.py (stdlib unittest; Python 3.9+).

Run: python3 -m unittest discover -s tests -t . -v
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOOK = os.path.join(REPO, "plugin", "hooks", "context-guard.py")

spec = importlib.util.spec_from_file_location("context_guard", HOOK)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


def assistant(tokens, sidechain=False):
    return {"type": "assistant", "isSidechain": sidechain,
            "message": {"usage": {"input_tokens": tokens, "cache_creation_input_tokens": 0,
                                  "cache_read_input_tokens": 0, "output_tokens": 0}}}


class Env:
    """Temporarily set or clear environment variables."""

    def __init__(self, **values):
        self.values = values
        self.saved = {}

    def __enter__(self):
        for key, value in self.values.items():
            self.saved[key] = os.environ.get(key)
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = str(value)

    def __exit__(self, *exc):
        for key, value in self.saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


CLEAN = dict(SOLITON_CONTEXT_WINDOW=None, SOLITON_CONTEXT_WARN=None, SOLITON_CONTEXT_STOP=None)
# Two of the rows that a compaction writes.
BOUNDARY = {"type": "system", "subtype": "compact_boundary", "isSidechain": False, "content": "Conversation compacted"}
SUMMARY = {"type": "user", "isCompactSummary": True, "message": {"content": "This session is being continued"}}


class ContextGuardTest(unittest.TestCase):
    def setUp(self):
        self.project = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.project)
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))

    def transcript(self, entries):
        fd, path = tempfile.mkstemp(suffix=".jsonl")
        with os.fdopen(fd, "w") as f:
            for entry in entries:
                f.write(json.dumps(entry) + "\n")
        self.addCleanup(os.remove, path)
        return path

    def run_hook(self, path, **env):
        full = dict(os.environ, CLAUDE_PROJECT_DIR=self.project)
        for key in CLEAN:
            full.pop(key, None)
        full.update({k: str(v) for k, v in env.items()})
        proc = subprocess.run([sys.executable, HOOK], input=json.dumps({"transcript_path": path}),
                              capture_output=True, text=True, env=full)
        return proc.returncode, proc.stdout

    def test_counts_latest_main_session_turn_and_skips_sidechains(self):
        path = self.transcript([assistant(1000), assistant(5000), assistant(99999, sidechain=True),
                                {"type": "user", "message": {"content": "x"}}])
        self.assertEqual(guard.context_tokens(path), 5000)

    def test_default_window_thresholds(self):
        with Env(**CLEAN):
            self.assertEqual(guard.thresholds(), (187_500, 212_500))

    def test_messages_below_at_and_above_each_limit(self):
        """One limit: it never jumps, and no size above it is silent."""
        cases = [(187_499, None), (187_500, "Wind down"), (187_501, "Wind down"),
                 (212_499, "Wind down"), (212_500, "STOP"), (212_501, "STOP"),
                 (249_999, "STOP"), (250_001, "STOP"), (400_000, "STOP"), (1_000_001, "STOP"), (3_000_000, "STOP")]
        with Env(**CLEAN):
            for tokens, wanted in cases:
                with self.subTest(tokens=tokens):
                    out = guard.message_for(tokens)
                    if wanted is None:
                        self.assertIsNone(out)
                        continue
                    text = out["hookSpecificOutput"]["additionalContext"]
                    self.assertIn(wanted, text)
                    self.assertIn("(stop at 212k)", text)
                    self.assertNotIn("SOLITON_CONTEXT", text)

    def test_a_context_above_an_own_window_still_stops(self):
        with Env(**dict(CLEAN, SOLITON_CONTEXT_WINDOW=400_000)):
            self.assertIsNone(guard.message_for(299_999))
            for tokens in (340_000, 400_001, 2_000_000):
                self.assertIn("(stop at 340k)", guard.message_for(tokens)["hookSpecificOutput"]["additionalContext"])

    def test_absolute_overrides(self):
        with Env(SOLITON_CONTEXT_WINDOW=None, SOLITON_CONTEXT_WARN=100, SOLITON_CONTEXT_STOP=200):
            self.assertEqual(guard.thresholds(), (100, 200))

    def test_one_absolute_limit_moves_the_other(self):
        for env, wanted in ((dict(SOLITON_CONTEXT_STOP=600_000), (529_411, 600_000)),
                            (dict(SOLITON_CONTEXT_STOP=600_000, SOLITON_CONTEXT_WINDOW=1_000_000), (529_411, 600_000)),
                            (dict(SOLITON_CONTEXT_WARN=400_000), (400_000, 453_333))):
            with Env(**dict(CLEAN, **env)):
                self.assertEqual(guard.thresholds(), wanted)

    def test_phase_boundary_is_250k_at_most_unless_the_project_set_an_absolute_limit(self):
        for env, wanted in (({}, 187_500), (dict(SOLITON_CONTEXT_WINDOW=1_000_000), 250_000), (dict(SOLITON_CONTEXT_WINDOW=200_000), 150_000),
                            (dict(SOLITON_CONTEXT_WARN=400_000), 400_000),
                            (dict(SOLITON_CONTEXT_WINDOW=1_000_000, SOLITON_CONTEXT_STOP=600_000), 529_411)):
            with Env(**dict(CLEAN, **env)):
                self.assertEqual(guard.phase_boundary(), wanted, env)

    def test_values_with_a_suffix_or_separators(self):
        for value, window in (("400k", 400_000), ("1M", 1_000_000), ("400_000", 400_000), ("400,000", 400_000), ("lots", 250_000), ("0", 250_000)):
            with Env(**dict(CLEAN, SOLITON_CONTEXT_WINDOW=value)):
                self.assertEqual(guard.thresholds()[1], int(window * 0.85), value)

    def test_the_size_from_before_a_compaction_does_not_count(self):
        boundary = {"type": "system", "subtype": "compact_boundary", "isSidechain": False}
        path = self.transcript([assistant(300_000), boundary, {"type": "user", "message": {"content": "summary"}}])
        self.assertEqual(guard.context_tokens(path), 0)
        self.assertEqual(self.run_hook(path), (0, ""))
        self.assertEqual(guard.context_tokens(self.transcript([assistant(300_000), boundary, assistant(40_000)])), 40_000)
        side = dict(boundary, isSidechain=True)
        self.assertEqual(guard.context_tokens(self.transcript([assistant(300_000), side])), 300_000)

    def test_silent_below_warn(self):
        code, out = self.run_hook(self.transcript([assistant(10_000)]))
        self.assertEqual((code, out), (0, ""))

    def test_wind_down_message(self):
        code, out = self.run_hook(self.transcript([assistant(200_000)]))
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertNotIn("systemMessage", data)
        self.assertIn("Wind down", data["hookSpecificOutput"]["additionalContext"])

    def test_stop_message(self):
        code, out = self.run_hook(self.transcript([assistant(300_000)]))
        data = json.loads(out)
        self.assertIn("STOP at the nearest safe point", data["hookSpecificOutput"]["additionalContext"])
        self.assertIn("systemMessage", data)

    def test_a_stop_below_the_default_warning_still_stops(self):
        out = self.run_hook(self.transcript([assistant(120_000)]), SOLITON_CONTEXT_STOP=100_000)[1]
        self.assertIn("STOP at the nearest safe point", json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def test_silent_inside_a_subagent(self):
        payload = json.dumps({"transcript_path": self.transcript([assistant(300_000)]), "agent_id": "A1"})
        proc = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True,
                              env=dict(os.environ, CLAUDE_PROJECT_DIR=self.project))
        self.assertEqual((proc.returncode, proc.stdout), (0, ""))

    def test_report_prefers_the_current_session(self):
        with tempfile.TemporaryDirectory() as config:
            folder = os.path.join(config, "projects", "-p")
            os.makedirs(folder)
            for name, tokens in (("mine", 1000), ("other", 2000)):
                with open(os.path.join(folder, name + ".jsonl"), "w") as f:
                    f.write(json.dumps(assistant(tokens)) + "\n")
            os.utime(os.path.join(folder, "mine.jsonl"), (1, 1))
            for session, wanted in (("mine", "mine"), ("gone", "other"), (None, "other")):
                with Env(CLAUDE_CONFIG_DIR=config, CLAUDE_PROJECT_DIR="/p", CLAUDE_CODE_SESSION_ID=session):
                    self.assertEqual(os.path.basename(guard.newest_transcript()), wanted + ".jsonl")

    def light(self, status, age=3600):
        root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, root)
        os.makedirs(os.path.join(root, ".claude", "soliton"))
        os.makedirs(os.path.join(root, ".git"))
        os.makedirs(os.path.join(root, "specs", "001-a"))
        with open(os.path.join(root, ".git", "HEAD"), "w") as f:
            f.write("ref: refs/heads/spec/001-a\n")
        page = os.path.join(root, "specs", "001-a", "light-plan.md")
        with open(page, "w") as f:
            f.write(f"# a\n**Status**: {status}\n")
        os.utime(page, (time.time() - age,) * 2)
        return root

    def said(self, root, tokens, **env):
        path = self.transcript([assistant(tokens)])
        done = subprocess.run([sys.executable, HOOK], input=json.dumps({"transcript_path": path, "cwd": root}), capture_output=True,
                              text=True, env={**{k: v for k, v in os.environ.items() if not k.startswith(("SOLITON_", "DISABLE_"))}, "CLAUDE_PROJECT_DIR": root, **env})
        return done.stdout

    def test_a_light_task_is_told_to_update_its_page_and_never_to_stop(self):
        for status in ("Open", "Approved by user (2026-01-01)"):
            root = self.light(status)
            self.assertEqual(self.said(root, 190_000), "")
            told = self.said(root, 215_000)
            self.assertIn("Bring specs/001-a/light-plan.md up to date", told)
            self.assertIn("Do not stop, and do not ask the user for /compact", told)
            self.assertNotIn("STOP", told)

    def test_a_page_just_written_gets_no_note(self):
        self.assertEqual(self.said(self.light("Open", age=5), 215_000), "")

    def test_the_stop_stays_where_state_would_be_lost(self):
        self.assertIn("STOP", self.said(self.light("Full path (2026-01-01)"), 215_000))
        for name in ("DISABLE_COMPACT", "DISABLE_AUTO_COMPACT"):
            self.assertIn("STOP", self.said(self.light("Open"), 215_000, **{name: "1"}))

    def test_compaction_switched_off_in_a_settings_file(self):
        root, home = self.light("Open"), tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, home)

        def write(folder, name, value):
            with open(os.path.join(folder, name), "w") as f:
                f.write(value)
        env = {"CLAUDE_CONFIG_DIR": home}
        write(home, "settings.json", '{"autoCompactEnabled": false}')
        self.assertIn("STOP", self.said(root, 215_000, **env))
        write(os.path.join(root, ".claude"), "settings.json", '{"autoCompactEnabled": true}')  # the project wins over the user
        self.assertNotIn("STOP", self.said(root, 215_000, **env))
        write(os.path.join(root, ".claude"), "settings.local.json", '{"autoCompactEnabled": false}')  # and the local file over both
        self.assertIn("STOP", self.said(root, 215_000, **env))
        write(os.path.join(root, ".claude"), "settings.local.json", "broken")
        self.assertNotIn("STOP", self.said(root, 215_000, **env))

    def test_a_closed_light_task_is_told_nothing(self):
        self.assertEqual(self.said(self.light("Complete"), 215_000), "")

    def test_window_env(self):
        code, out = self.run_hook(self.transcript([assistant(300_000)]), SOLITON_CONTEXT_WINDOW=1_000_000)
        self.assertEqual(out, "")

    def test_never_fails_on_garbage(self):
        proc = subprocess.run([sys.executable, HOOK], input="not json", capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, "")

    def test_missing_transcript_is_silent(self):
        code, out = self.run_hook("/nonexistent/transcript.jsonl")
        self.assertEqual((code, out), (0, ""))

    # After a compaction (003-8)
    def test_silent_while_a_compaction_is_newer_than_the_usage(self):
        path = self.transcript([assistant(180_000), BOUNDARY, SUMMARY])
        self.assertEqual(guard.context_tokens(path), 0)
        self.assertEqual(self.run_hook(path), (0, ""))

    def test_the_first_answer_after_a_compaction_counts(self):
        self.assertEqual(guard.context_tokens(self.transcript([assistant(180_000), BOUNDARY, SUMMARY, assistant(60_000)])), 60_000)
        out = self.run_hook(self.transcript([assistant(10_000), BOUNDARY, SUMMARY, assistant(190_000)]))[1]
        self.assertIn("~190k tokens", json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def test_the_last_of_two_compactions_decides(self):
        rows = [assistant(190_000), BOUNDARY, SUMMARY, assistant(190_000), BOUNDARY, SUMMARY]
        self.assertEqual(self.run_hook(self.transcript(rows)), (0, ""))
        self.assertEqual(guard.context_tokens(self.transcript(rows + [assistant(50_000)])), 50_000)

    def test_a_compaction_inside_a_subagent_does_not_count(self):
        path = self.transcript([assistant(190_000), dict(BOUNDARY, isSidechain=True), assistant(20_000, sidechain=True)])
        self.assertEqual(guard.context_tokens(path), 190_000)
        self.assertIn("~190k tokens", self.run_hook(path)[1])

    def test_a_session_that_goes_on_after_a_compaction(self):
        """The rows in the order of a real session: the hook of its first tool calls ran before their answer was written."""
        rows, said = [], []
        for row in (assistant(113_000), {"type": "last-prompt"}, BOUNDARY, SUMMARY, {"type": "attachment", "attachment": {}},
                    {"type": "user", "message": {"content": [{"type": "text", "text": "go on"}]}},
                    assistant(68_000), assistant(97_000), assistant(104_000)):
            rows.append(row)
            said.append(bool(self.run_hook(self.transcript(rows), SOLITON_CONTEXT_WARN=100_000)[1]))
        self.assertEqual(said, [True, True, False, False, False, False, False, False, True])

    def test_report_after_a_compaction_names_no_size(self):
        with tempfile.TemporaryDirectory() as config:
            folder = os.path.join(config, "projects", "-p")
            os.makedirs(folder)
            with open(os.path.join(folder, "mine.jsonl"), "w") as f:
                f.write("".join(json.dumps(row) + "\n" for row in (assistant(113_000), BOUNDARY, SUMMARY)))
            proc = subprocess.run([sys.executable, HOOK, "--report"], capture_output=True, text=True,
                                  env=dict(os.environ, CLAUDE_CONFIG_DIR=config, CLAUDE_PROJECT_DIR="/p",
                                           CLAUDE_CODE_SESSION_ID="mine"))
        self.assertEqual(proc.returncode, 1)
        self.assertIn("just compacted", proc.stdout)
        self.assertNotIn("113", proc.stdout)

    # Limits of the project's own (011-1)
    def test_the_two_limits_that_setup_wrote_for_a_1m_window_stay(self):
        """MT8 of plans/011-agent-models.md: such a project keeps them, and they win."""
        env = dict(CLEAN, SOLITON_CONTEXT_WARN=200_000, SOLITON_CONTEXT_STOP=250_000)
        for tokens, said in ((199_999, None), (200_000, "Wind down"), (249_999, "Wind down"), (250_000, "STOP"), (600_000, "STOP")):
            with self.subTest(tokens):
                out = self.run_hook(self.transcript([assistant(tokens)]), **env)[1]
                if said is None:
                    self.assertEqual(out, "")
                    continue
                text = json.loads(out)["hookSpecificOutput"]["additionalContext"]
                self.assertIn(said, text)
                self.assertIn("(stop at 250k)", text)

if __name__ == "__main__":
    unittest.main()
