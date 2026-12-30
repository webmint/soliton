"""What the plugin form adds to the ported scripts and hooks (plans/003-first-skills.md, P5, P6 and section 7): the
variable for the commands of the project's binding, the real path in what is printed, the project of a command, and
hooks that are silent without `.claude/soliton/`. The rest of their behaviour is in Forge's own tests.

Run: python3 -m unittest discover -s tests -t .
"""
import ast
import json
import os
import subprocess
import sys
import tempfile
import unittest

PLUGIN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugin")
COMMIT = 'git commit -m "[WIP] Task 3: Spin the widget — complete"'


class ProjectCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project = os.path.join(os.path.realpath(folder.name), "project")
        os.makedirs(os.path.join(self.project, "src"))
        subprocess.run(["git", "init", "-q", self.project], check=True)

    def write(self, name, text):
        path = os.path.join(self.project, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def mark(self):
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))

    def run_file(self, name, *args, cwd=None, payload=None, **env):
        """Run a file of the plugin in an environment without the session's own variables."""
        clean = {key: value for key, value in os.environ.items() if not key.startswith(("CLAUDE_", "SOLITON_"))}
        return subprocess.run([sys.executable, os.path.join(PLUGIN, name), *args], cwd=cwd or self.project,
                              env={**clean, **env}, input=json.dumps(payload) if payload else "", capture_output=True,
                              text=True)


class ScriptsTest(ProjectCase):
    def ratchets(self, command):
        self.write(".claude/quality-profile.json", json.dumps(
            {"baselineFile": "baseline.json", "ratchets": [{"name": "todo", "countCommand": command}]}))

    def test_a_ratchet_command_finds_a_script_of_the_plugin(self):
        self.write("src/a.txt", "TODO\nTODO\ndone\n")
        self.ratchets('python3 "$CLAUDE_PLUGIN_ROOT/scripts/count-tools.py" matches TODO src')
        done = self.run_file("scripts/ratchet.py", "report", cwd=os.path.join(self.project, "src"))
        self.assertIn("| todo | 2 |", done.stdout, done.stderr)

    def test_a_ratchet_command_gets_this_plugin_and_not_another_one(self):
        self.ratchets('test "$CLAUDE_PLUGIN_ROOT" != /elsewhere && echo 1')
        done = self.run_file("scripts/ratchet.py", "report", CLAUDE_PLUGIN_ROOT="/elsewhere")
        self.assertIn("| todo | 1 |", done.stdout, done.stderr)

    def test_every_script_and_hook_can_be_read_by_the_oldest_python(self):
        """A path in quotes, put where Forge has one without, ends a string of a script."""
        for folder in ("scripts", "hooks"):
            for name in sorted(os.listdir(os.path.join(PLUGIN, folder))):
                if name.endswith(".py"):
                    with self.subTest(name):
                        with open(os.path.join(PLUGIN, folder, name), encoding="utf-8") as handle:
                            ast.parse(handle.read(), name, feature_version=(3, 9))

    def test_a_printed_command_has_the_real_path(self):
        self.ratchets("echo 5")
        self.write("baseline.json", '{"baselines": {}}')
        update = f'`python3 "{PLUGIN}/scripts/ratchet.py" update todo`'
        self.assertIn(f"MISSING: run {update}", self.run_file("scripts/ratchet.py", "check").stdout)
        self.write("baseline.json", '{"baselines": {"todo": 7}}')
        self.assertIn(f"LOWER: commit it with {update}", self.run_file("scripts/ratchet.py", "check").stdout)

    def test_the_help_of_new_exports_has_the_real_path(self):
        said = self.run_file("scripts/new-exports.py", "--help").stdout
        self.assertIn(f'python3 "{PLUGIN}/scripts/new-exports.py"', said)
        self.assertNotIn("<PLUGIN>", said)

    def test_the_usage_of_count_tools_can_be_copied_into_the_binding(self):
        said = self.run_file("scripts/count-tools.py").stderr
        self.assertIn('python3 "$CLAUDE_PLUGIN_ROOT/scripts/count-tools.py" matches', said)
        self.assertNotIn("<PLUGIN>", said)

    def test_an_answer_recorded_at_the_plan_of_this_plugin_counts(self):
        plan = self.write("specs/001-a/plan.md", "")
        self.write(".claude/quality-profile.json", "{}")
        sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
        self.addCleanup(sys.path.remove, os.path.join(PLUGIN, "scripts"))
        checker = __import__("check-canonical-sources")
        for heading, counts in (("/soliton:plan HARD GATE, 2026-12-17", True), ("/frg:plan HARD GATE, 2026-12-17", True),
                                ("/plan HARD GATE, 2026-08-17", True), ("/other:plan HARD GATE, 2026-12-17", False)):
            with self.subTest(heading):
                self.write("specs/001-a/history.md", f"### Q-1 Keep the wrappers? ({heading})\nA: keep\n")
                self.assertEqual(checker.user_answered(plan), counts)

    def test_a_script_takes_the_project_the_command_runs_in(self):
        self.mark()
        done = self.run_file("scripts/task-review.py", "check", cwd=os.path.join(self.project, "src"))
        self.assertEqual(done.returncode, 2)
        self.assertIn(os.path.join(self.project, ".claude", "wip.md"), done.stderr)


class TaskReviewGuardTest(ProjectCase):
    def guard(self, cwd=None, **env):
        cwd = cwd or self.project
        done = self.run_file("hooks/task-review-guard.py", cwd=cwd, **env, payload={
            "tool_name": "Bash", "tool_input": {"command": COMMIT}, "cwd": cwd})
        return done.returncode, done.stdout + done.stderr

    def test_silent_without_the_mark(self):
        self.write(".claude/wip.md", "Feature: a\nTask: 3\n")
        self.assertEqual(self.guard(CLAUDE_PROJECT_DIR=self.project), (0, ""))

    def test_with_the_mark_a_commit_without_a_marker_file_is_refused(self):
        self.mark()
        code, line = self.guard()
        self.assertEqual(code, 2)
        self.assertIn("no .claude/wip.md", line)

    def test_a_commit_inside_the_source_repository_of_a_wrapper(self):
        app = os.path.join(self.project, "app")
        subprocess.run(["git", "init", "-q", app], check=True)
        self.write(".claude/project-config.json", '{"SOURCE_ROOT": "app"}')
        self.assertEqual(self.guard(cwd=app), (0, ""))
        self.mark()
        self.assertEqual(self.guard(cwd=app)[0], 2)

    def test_without_git_it_allows(self):
        self.mark()
        self.assertEqual(self.guard(PATH=self.project), (0, ""))


class ContextGuardTest(ProjectCase):
    def setUp(self):
        super().setUp()
        self.transcript = self.write("t.jsonl", json.dumps(
            {"type": "assistant", "message": {"usage": {"input_tokens": 200_000}}}) + "\n")

    def guard(self, cwd, **env):
        done = self.run_file("hooks/context-guard.py", cwd=os.path.dirname(self.project), **env,
                             payload={"transcript_path": self.transcript, "cwd": cwd})
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return done.stdout

    def test_silent_without_the_mark(self):
        self.assertEqual(self.guard(self.project), "")
        self.assertEqual(self.guard(self.project, CLAUDE_PROJECT_DIR=self.project), "")

    def test_with_the_mark_it_names_the_step_file_by_its_real_path(self):
        self.mark()
        for said in (self.guard(os.path.join(self.project, "src")), self.guard("/", CLAUDE_PROJECT_DIR=self.project)):
            text = json.loads(said)["hookSpecificOutput"]["additionalContext"]
            path = os.path.join(PLUGIN, "lib", "_multi-task-continuation.md")
            self.assertIn(f'"Context health" in {path}.', text)
            self.assertTrue(os.path.isfile(path))

    def test_report_finds_the_project_of_the_command(self):
        config = os.path.join(os.path.dirname(self.project), "config")
        folder = os.path.join(config, "projects", "".join(c if c.isascii() and c.isalnum() else "-" for c in self.project))
        os.makedirs(folder)
        os.rename(self.transcript, os.path.join(folder, "mine.jsonl"))
        done = self.run_file("hooks/context-guard.py", "--report", cwd=os.path.join(self.project, "src"),
                             CLAUDE_CONFIG_DIR=config)
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertIn("mine.jsonl", done.stdout)


if __name__ == "__main__":
    unittest.main()
