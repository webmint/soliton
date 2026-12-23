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
            self.assertEqual(guard.thresholds(10_000), (150_000, 170_000))

    def test_larger_context_than_window_assumes_large_window(self):
        with Env(**CLEAN):
            self.assertEqual(guard.thresholds(300_000), (750_000, 850_000))

    def test_absolute_overrides(self):
        with Env(SOLITON_CONTEXT_WINDOW=None, SOLITON_CONTEXT_WARN=100, SOLITON_CONTEXT_STOP=200):
            self.assertEqual(guard.thresholds(50), (100, 200))

    def test_silent_below_warn(self):
        code, out = self.run_hook(self.transcript([assistant(10_000)]))
        self.assertEqual((code, out), (0, ""))

    def test_wind_down_message(self):
        code, out = self.run_hook(self.transcript([assistant(160_000)]))
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertNotIn("systemMessage", data)
        self.assertIn("Wind down", data["hookSpecificOutput"]["additionalContext"])

    def test_stop_message(self):
        code, out = self.run_hook(self.transcript([assistant(180_000)]))
        data = json.loads(out)
        self.assertIn("STOP at the nearest safe point", data["hookSpecificOutput"]["additionalContext"])
        self.assertIn("systemMessage", data)

    def test_a_stop_below_the_default_warning_still_stops(self):
        out = self.run_hook(self.transcript([assistant(120_000)]), SOLITON_CONTEXT_STOP=100_000)[1]
        self.assertIn("STOP at the nearest safe point", json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def test_silent_inside_a_subagent(self):
        payload = json.dumps({"transcript_path": self.transcript([assistant(180_000)]), "agent_id": "A1"})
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

    def test_window_env(self):
        code, out = self.run_hook(self.transcript([assistant(160_000)]), SOLITON_CONTEXT_WINDOW=1_000_000)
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
        self.assertIsNone(guard.context_tokens(path))
        self.assertEqual(self.run_hook(path), (0, ""))

    def test_the_first_answer_after_a_compaction_counts(self):
        self.assertEqual(guard.context_tokens(self.transcript([assistant(180_000), BOUNDARY, SUMMARY, assistant(60_000)])), 60_000)
        out = self.run_hook(self.transcript([assistant(10_000), BOUNDARY, SUMMARY, assistant(160_000)]))[1]
        self.assertIn("~160k tokens", json.loads(out)["hookSpecificOutput"]["additionalContext"])

    def test_the_last_of_two_compactions_decides(self):
        rows = [assistant(180_000), BOUNDARY, SUMMARY, assistant(160_000), BOUNDARY, SUMMARY]
        self.assertEqual(self.run_hook(self.transcript(rows)), (0, ""))
        self.assertEqual(guard.context_tokens(self.transcript(rows + [assistant(50_000)])), 50_000)

    def test_a_compaction_inside_a_subagent_does_not_count(self):
        path = self.transcript([assistant(180_000), dict(BOUNDARY, isSidechain=True), assistant(20_000, sidechain=True)])
        self.assertEqual(guard.context_tokens(path), 180_000)
        self.assertIn("~180k tokens", self.run_hook(path)[1])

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
        self.assertIn("size not known yet", proc.stdout)
        self.assertNotIn("113", proc.stdout)

    # The limits for a 1M window (011-1)
    def test_the_two_limits_that_setup_writes_for_a_1m_window(self):
        """MT8 of plans/011-agent-models.md: without a window its messages stay true."""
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
                self.assertNotIn("Window assumed", text)

    def test_without_limits_the_message_names_those_for_a_1m_window(self):
        """MT10. SOLITON_CONTEXT_WINDOW at 1000000 would mean limits of 750k and 850k."""
        advice = "set SOLITON_CONTEXT_WARN to 200000 and SOLITON_CONTEXT_STOP to 250000 in the env block"
        for tokens in (160_000, 180_000):
            text = json.loads(self.run_hook(self.transcript([assistant(tokens)]))[1])["hookSpecificOutput"]["additionalContext"]
            self.assertIn("Window assumed 200k", text)
            self.assertIn(advice, text)
            self.assertNotIn("SOLITON_CONTEXT_WINDOW", text)


if __name__ == "__main__":
    unittest.main()
