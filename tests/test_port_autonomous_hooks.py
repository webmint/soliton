"""The hooks of autonomous mode, the module they share, `nested-pending.py` and their tests are Forge's after the rules
of the port (plans/003-first-skills.md, section 5): the departures of each file stand here
(plans/010-review-pr-conduct.md, section 7).

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import subprocess
import unittest

from tests.port_rules import PLUGIN, Departure, check, forge_file, port, read
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import FINDER, PLACE

CONFIG = [
    Departure("P4", "as the Forge hooks read it", "as Soliton's hooks read it"),
    Departure("HK1", "import json\nimport os\n", "import json\nimport os\nimport sys\n" + FINDER),
    Departure("HK1", """\
def find_config(start):
    \"\"\"The config found walking up from start to the git toplevel, or None.\"\"\"
    folder = os.path.abspath(start)
    while True:
        if os.path.isfile(os.path.join(folder, CONFIG_FILE)):
            return load_config(folder)
        parent = os.path.dirname(folder)
        if os.path.exists(os.path.join(folder, ".git")) or parent == folder:
            return None
        folder = parent
""", """\
def project_folder(env, cwd):
    \"\"\"The project of $CLAUDE_PROJECT_DIR, or without it the one of cwd; None when it has no `.claude/soliton/`.\"\"\"
    folder = project_root.find_project(env.get("CLAUDE_PROJECT_DIR") or cwd)
    return folder if os.path.isdir(os.path.join(folder, ".claude", "soliton")) else None
"""),
    Departure("HK1", """\
    \"\"\"The config of $CLAUDE_PROJECT_DIR, or without it the one found from cwd; {} when there is none.\"\"\"
    project = env.get("CLAUDE_PROJECT_DIR")
    return (load_config(project) if project else find_config(cwd)) or {}
""", """\
    \"\"\"The config of that project; {} when there is none.\"\"\"
    project = project_folder(env, cwd)
    return (load_config(project) if project else None) or {}
"""),
]

PUSH_GUARD = [
    Departure("P4", "matcher Bash|Monitor, Forge-owned", "matcher Bash|Monitor, Soliton-owned"),
    Departure("P4", "Activation (Forge decision)", "Activation (Soliton decision)"),
    Departure("P4", "FORGE_PUSH_GUARD", "SOLITON_PUSH_GUARD", 5),
    Departure("HK2", """\
active only when `.claude/project-config.json` (under
$CLAUDE_PROJECT_DIR; when that is unset, the first one found walking up from the hook's cwd to
the git toplevel) has DELIVERY_MODE "autonomous", or when the
""", """\
active only when `.claude/project-config.json` of
the project has DELIVERY_MODE "autonomous", or when the
"""),
    Departure("HK2", """\
Inactive = exit 0.
""", """\
Inactive = exit 0.
The project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or
when that is unset from the hook's cwd; one without `.claude/soliton/` has no configuration.
"""),
    Departure("HK2", "from forge_config import is_autonomous, project_config  # noqa: E402  (sibling module; path set above)\n",
              "from soliton_config import is_autonomous, project_config, project_folder  # noqa: E402  (sibling module; path set above)\n"
              "import project_root  # noqa: E402  (soliton_config sets its path)\n"),
    Departure("P5", """FLOW_REF = '<PLUGIN>/lib/_autonomous-mode.md -> "Pull Requests"'""",
              """FLOW_REF = '%s/lib/_autonomous-mode.md -> "Pull Requests"' % os.path.dirname(project_root.SCRIPTS)"""),
    Departure("HK2", """\
    base = env.get("CLAUDE_PROJECT_DIR")
    folder = os.path.abspath(cwd)
    while not base:
        if os.path.isfile(os.path.join(folder, ".claude", "project-config.json")):
            base = folder
        elif os.path.dirname(folder) == folder:
            return None
        folder = os.path.dirname(folder)
""", """\
    base = project_folder(env, cwd)
"""),
]

NESTED_WAIT_GUARD = [
    Departure("P4", "matcher Agent|SubagentHandback, Forge-owned", "matcher Agent|SubagentHandback, Soliton-owned"),
    Departure("P4", "FORGE_NESTED_WAIT_GUARD", "SOLITON_NESTED_WAIT_GUARD", 4),
    Departure("P4", "<git common dir>/forge/nested-wait-guard.log", "<git common dir>/soliton/nested-wait-guard.log", 2),
    Departure("P4", 'os.path.join("forge", "nested-wait-guard.log")', 'os.path.join("soliton", "nested-wait-guard.log")'),
    # The log goes where the configuration was found: nothing of ours belongs into the git folder of a client.
    Departure("HK3", """\
nested-wait-guard.log` of the
    project (outside the working tree; no log when the project is not a git repository).
""", """\
nested-wait-guard.log` of the
    project's repository (the project as under "Activation"; in a wrapper project so the wrapper's, never the client's),
    or without a project of the one at $CLAUDE_PROJECT_DIR, or when that is unset at the payload's cwd (outside the
    working tree; no log when that is not in a git repository).
"""),
    Departure("HK3", """\
        if not is_active(os.environ, cwd):
            return 0
""", """\
        if not is_active(os.environ, cwd):
            return 0
        root = project_folder(os.environ, cwd) or root
"""),
    Departure("HK3", """\
active only when `.claude/project-config.json` (under $CLAUDE_PROJECT_DIR; when that is
unset, the first one found walking up from the payload's cwd to the git toplevel) has DELIVERY_MODE "autonomous", or
when the""", """\
active only when `.claude/project-config.json` of the project (the one that
`<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or when that is unset from the payload's cwd; one
without `.claude/soliton/` has no configuration) has DELIVERY_MODE "autonomous", or
when the"""),
    Departure("HK3", "from forge_config import is_autonomous, project_config  # noqa",
              "from soliton_config import is_autonomous, project_config, project_folder  # noqa"),
    # What is not true in an interactive session, where every nested agent runs in the background.
    Departure("AM5", """\
several calls in one message still run in parallel, and there is nothing left to wait for.
""", """\
several calls in one message still run in parallel, and there is nothing left to wait for. In an
   interactive session the field does not exist and every agent runs in the background; there only 2 acts.
"""),
    Departure("AM5", """\
"without run_in_background: the report comes back as the tool result. For parallel agents, put "
                  "several Agent calls in one message.")
""", """\
"without run_in_background: the report comes back as the tool result, in an interactive "
                  "session later as a message. For parallel agents, put several Agent calls in one message.")
"""),
]

CONDUCTOR_START = [
    Departure("P4", "SessionStart hook, Forge-owned", "SessionStart hook, Soliton-owned"),
    Departure("P4", "FORGE_CONDUCTOR", "SOLITON_CONDUCTOR", 2),
    Departure("P4", "Forge conductor mode is on", "Soliton conductor mode is on"),
    Departure("HK4", """\
SessionStart runs for the main
session only, never for subagents, so phase runners never see the note.
""", """\
SessionStart also runs in a
subagent that has compacted itself, with an `agent_id` in the input; there the hook prints
nothing, so phase runners never see the note.
"""),
    Departure("HK4", """\
The
project is $CLAUDE_PROJECT_DIR; when that is unset, the first config found walking up from the
current directory to the git toplevel. Anything else, or any error: print nothing.
""", """\
The
project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or
when that is unset from the current directory; one without `.claude/soliton/` has no config.
Anything else, or any error: print nothing. Input that cannot be read counts as the main
session's, so the note is still printed.
"""),
    Departure("HK4", '"""\nimport os\nimport sys\n', '"""\nimport json\nimport os\nimport sys\n'),
    Departure("HK4", "from forge_config import is_autonomous, project_config  # noqa: E402  (sibling module; path set above)\n",
              "from soliton_config import is_autonomous, project_config  # noqa: E402  (sibling module; path set above)\n"
              "import project_root  # noqa: E402  (soliton_config sets its path)\n"),
    Departure("P13", "(for example a coordinator that dispatches tickets to other sessions)",
              "(for example one that only hands work to other sessions)"),
    Departure("P5", 'that role wins and this note does not apply."""\n',
              'that role wins and this note does not apply."""\n'
              'NOTE = NOTE.replace("<PLUGIN>", os.path.dirname(project_root.SCRIPTS))\n'),
    Departure("HK4", "\n\ndef main():\n", """

def in_subagent(stream):
    \"\"\"Whether the input names a subagent; input that cannot be read names none.\"\"\"
    try:
        data = json.load(stream)
    except (OSError, ValueError):
        return False
    return isinstance(data, dict) and bool(data.get("agent_id"))


def main():
"""),
    Departure("HK4", "        text = note(os.environ, os.getcwd())\n",
              '        text = "" if in_subagent(sys.stdin) else note(os.environ, os.getcwd())\n'),
]

NESTED_PENDING = [
    Departure("P2", 'HOOK_RELATIVE = os.path.join(".claude", "hooks", "forge", "nested-wait-guard.py")\n', ""),
    Departure("P2", """\
    \"\"\"The guard next to this script (`<project>/scripts/forge/` -> `<project>/.claude/hooks/forge/`), else the one
    under $CLAUDE_PROJECT_DIR.\"\"\"
    local = os.path.join(os.path.dirname(os.path.dirname(HERE)), HOOK_RELATIVE)
    project = os.environ.get("CLAUDE_PROJECT_DIR")
    if not os.path.isfile(local) and project:
        return os.path.join(project, HOOK_RELATIVE)
    return local
""", """\
    \"\"\"The guard in the plugin's `hooks/`, beside the folder of this script.\"\"\"
    return os.path.join(os.path.dirname(HERE), "hooks", "nested-wait-guard.py")
"""),
]


def hook_test(name):
    """The departures of every hook's test: where it stands, how it is run, and which file it tests."""
    return [
        Departure("P2", "discover -s tests/hooks -v", "discover -s tests -t . -v"),
        Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))",
                  "REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))"),
        Departure("P2", f'os.path.join(REPO, ".claude", "hooks", "forge", "{name}")',
                  f'os.path.join(REPO, "plugin", "hooks", "{name}")'),
        # The registration: `HooksJsonTest` of 010-6 takes the place of these cases.
        Departure("section 7", 'FRAGMENT = os.path.join(REPO, ".claude", "hooks", "forge", "settings-hooks.json")\n', ""),
    ]


def cut(source, ported, start, end):
    """The departure that leaves out what the Forge file `source` has from `start` up to `end`."""
    text = port(read(forge_file(source)), ported)
    begin = text.index(start)
    return Departure("section 7", text[begin:text.index(end, begin)], "")


PUSH_TEST = ("tests/hooks/test_push_guard.py", "../tests/test_push_guard.py")
WAIT_TEST = ("tests/hooks/test_nested_wait_guard.py", "../tests/test_nested_wait_guard.py")
START_TEST = ("tests/hooks/test_conductor_start.py", "../tests/test_conductor_start.py")
PENDING_TEST = ("tests/scripts/forge/test_nested_pending.py", "../tests/test_nested_pending.py")

TEST_PUSH_GUARD = hook_test("push-guard.py") + [
    cut(*PUSH_TEST, "class RegistrationTest(", "if __name__ =="),
    Departure("P4", "FORGE_PUSH_GUARD", "SOLITON_PUSH_GUARD", 8),
    Departure("P4", "branch names follow the Forge defaults", "branch names follow the Soliton defaults"),
    Departure("section 7", 'os.makedirs(os.path.join(self.project, ".claude"))',
              'os.makedirs(os.path.join(self.project, ".claude", "soliton"))'),
]

TEST_NESTED_WAIT_GUARD = hook_test("nested-wait-guard.py") + [
    cut(*WAIT_TEST, "class Registration(", "if __name__ =="),
    Departure("P2", "tests/scripts/forge/test_nested_pending.py", "tests/test_nested_pending.py"),
    Departure("P4", "FORGE_NESTED_WAIT_GUARD", "SOLITON_NESTED_WAIT_GUARD", 7),
    Departure("P4", '".git", "forge", "nested-wait-guard.log"', '".git", "soliton", "nested-wait-guard.log"', 2),
    Departure("section 7", """\
        subprocess.run(["git", "init", "-q", self.tmp], check=True)
        self.r = Rec()
""", """\
        subprocess.run(["git", "init", "-q", self.tmp], check=True)
        os.makedirs(os.path.join(self.tmp, ".claude", "soliton"))
        self.r = Rec()
"""),
]

TEST_CONDUCTOR_START = hook_test("conductor-start.py") + [
    cut(*START_TEST, "    def test_fragment_registers_the_hook_on_session_start(", "\nif __name__ =="),
    Departure("P4", "FORGE_CONDUCTOR", "SOLITON_CONDUCTOR", 3),
    Departure("P5", 'self.assertIn("<PLUGIN>/lib/_door.md", out)',
              'self.assertIn(os.path.join(REPO, "plugin", "lib", "_door.md"), out)'),
    Departure("P2", 'self.assertNotIn("/soliton:conduct", out)', 'self.assertNotIn("skills/conduct", out)'),
    Departure("section 7", '        os.makedirs(os.path.join(self.proj, ".claude"))\n',
              '        os.makedirs(os.path.join(self.proj, ".claude", "soliton"))\n'),
    # The project outside is Soliton's and the repository inside is not, or the hook would be silent without the walk.
    Departure("section 7", """\
        os.makedirs(outer, exist_ok=True)
""", """\
        os.makedirs(os.path.join(outer, "soliton"))
        os.rmdir(os.path.join(self.proj, ".claude", "soliton"))
"""),
    # Git keeps no empty folder, so the mark needs a file to be in the worktree.
    Departure("section 7", """\
        git("add", ".claude/project-config.json", cwd=self.proj)
""", """\
        with open(os.path.join(self.proj, ".claude", "soliton", "frontend.local.md"), "w") as fh:
            fh.write("# Frontend\\n")
        git("add", ".claude", cwd=self.proj)
"""),
]

TEST_NESTED_PENDING = PLACE + [
    Departure("P2", 'os.path.join(REPO, "tests", "hooks", "test_nested_wait_guard.py")',
              'os.path.join(REPO, "tests", "test_nested_wait_guard.py")'),
    Departure("P2", "tested in tests/hooks/test_nested_wait_guard.py", "tested in tests/test_nested_wait_guard.py"),
    Departure("P2", "discover -s tests/scripts/forge -p", "discover -s tests -t . -p"),
    Departure("P2", 'os.path.join(REPO, ".claude", "hooks", "forge", "nested-wait-guard.py")',
              'os.path.join(REPO, "plugin", "hooks", "nested-wait-guard.py")'),
]


class HooksTest(unittest.TestCase):
    maxDiff = None

    def test_the_shared_module(self):
        check(".claude/hooks/forge/forge_config.py", "hooks/soliton_config.py", CONFIG)

    def test_push_guard(self):
        check(".claude/hooks/forge/push-guard.py", "hooks/push-guard.py", PUSH_GUARD)

    def test_nested_wait_guard(self):
        check(".claude/hooks/forge/nested-wait-guard.py", "hooks/nested-wait-guard.py", NESTED_WAIT_GUARD)

    def test_conductor_start(self):
        check(".claude/hooks/forge/conductor-start.py", "hooks/conductor-start.py", CONDUCTOR_START)

    def test_nested_pending(self):
        check("scripts/forge/nested-pending.py", "scripts/nested-pending.py", NESTED_PENDING)


class TestsTest(unittest.TestCase):
    """The tests are ported too (P1)."""
    maxDiff = None

    def test_push_guard(self):
        check(*PUSH_TEST, TEST_PUSH_GUARD)

    def test_nested_wait_guard(self):
        check(*WAIT_TEST, TEST_NESTED_WAIT_GUARD)

    def test_conductor_start(self):
        check(*START_TEST, TEST_CONDUCTOR_START)

    def test_nested_pending(self):
        check(*PENDING_TEST, TEST_NESTED_PENDING)


class PluginFormTest(ProjectCase):
    """What the plugin form adds: silence without `.claude/soliton/`, the project of `project_root.py`, real paths, and
    a start note that is not for subagents."""

    def config(self, **values):
        self.write(".claude/project-config.json", json.dumps({"DELIVERY_MODE": "autonomous", **values}))

    def push(self, command="git push origin main", cwd=None, **env):
        cwd = cwd or self.project
        return self.run_file("hooks/push-guard.py", cwd=cwd, **env,
                             payload={"tool_name": "Bash", "tool_input": {"command": command}, "cwd": cwd})

    def launch(self, **env):
        """A launch in the background by a subagent, which the hand-back guard refuses."""
        return self.run_file("hooks/nested-wait-guard.py", **env, payload={
            "tool_name": "Agent", "agent_id": "a1", "tool_input": {"run_in_background": True}, "cwd": self.project})

    def start(self, payload=None, **env):
        return self.run_file("hooks/conductor-start.py", payload=payload, **env)

    def said(self, done):
        return done.returncode, done.stdout, done.stderr

    def test_each_hook_is_silent_without_the_folder_of_soliton(self):
        self.config()
        for env in ({}, {"CLAUDE_PROJECT_DIR": self.project}):
            for hook in (self.push, self.launch, self.start):
                with self.subTest(hook=hook.__name__, env=env):
                    self.assertEqual(self.said(hook(**env)), (0, "", ""))
        self.mark()
        for env in ({}, {"CLAUDE_PROJECT_DIR": self.project}):
            with self.subTest(env=env):
                self.assertEqual(self.push(**env).returncode, 2)
                self.assertEqual(self.launch(**env).returncode, 2)
                self.assertIn("conductor", self.start(**env).stdout)

    def test_the_switches_turn_the_guards_on_without_the_folder_of_soliton(self):
        self.assertEqual(self.push(SOLITON_PUSH_GUARD="1").returncode, 2)
        self.assertEqual(self.launch(SOLITON_NESTED_WAIT_GUARD="1").returncode, 2)

    def test_a_refused_push_names_the_real_path_of_the_rules(self):
        self.mark()
        self.config()
        said = self.push().stderr
        self.assertIn(f'({PLUGIN}/lib/_autonomous-mode.md -> "Pull Requests")', said)
        self.assertNotIn("<PLUGIN>", said)

    def test_the_wrapper_of_a_source_repository_is_found_from_inside_it(self):
        self.mark()
        self.config(SOURCE_ROOT="client")
        client = os.path.join(self.project, "client")
        subprocess.run(["git", "init", "-q", client], check=True)
        done = self.push("git push origin spec/x", cwd=client)
        self.assertEqual((done.returncode, done.stderr[:16]), (2, "push guard [G8]:"))

    def test_the_log_of_the_hand_back_guard_goes_to_the_wrapper_and_never_to_the_client(self):
        self.mark()
        self.config(SOURCE_ROOT="client")
        client = os.path.join(self.project, "client")
        subprocess.run(["git", "init", "-q", client], check=True)
        payload = {"tool_name": "SubagentHandback", "agent_id": "a1", "tool_input": {"message": "done"}, "cwd": client}
        for env in ({}, {"CLAUDE_PROJECT_DIR": client}):
            with self.subTest(env=env):
                done = self.run_file("hooks/nested-wait-guard.py", cwd=client, payload=payload, **env)
                self.assertEqual(done.returncode, 0)
                log = os.path.join(self.project, ".git", "soliton", "nested-wait-guard.log")
                self.assertIn("fail-open", read(log))
                os.remove(log)
                self.assertFalse(os.path.exists(os.path.join(client, ".git", "soliton")))

    def test_the_start_note_has_the_real_path_and_no_other_place_for_it(self):
        self.mark()
        self.config()
        said = self.start().stdout
        self.assertIn(f"read {PLUGIN}/lib/_door.md and take the way it names", said)
        self.assertNotIn("<PLUGIN>", said)

    def test_the_start_note_is_not_for_a_subagent_that_compacted_itself(self):
        self.mark()
        self.config()
        compact = {"hook_event_name": "SessionStart", "source": "compact", "session_id": "s-1"}
        self.assertEqual(self.said(self.start({**compact, "agent_id": "a1", "agent_type": "general-purpose"})), (0, "", ""))
        self.assertIn("conductor", self.start(compact).stdout)

    def test_the_start_note_shows_with_input_that_cannot_be_read(self):
        self.mark()
        self.config()
        hook = os.path.join(PLUGIN, "hooks", "conductor-start.py")
        env = {key: value for key, value in os.environ.items() if not key.startswith(("CLAUDE_", "SOLITON_"))}
        for raw in (b"", b"{broken", b"\xff\xfe", b'["agent_id"]'):
            with self.subTest(raw=raw):
                done = subprocess.run(["python3", hook], input=raw, cwd=self.project, env=env, capture_output=True)
                self.assertEqual((done.returncode, done.stderr), (0, b""))
                self.assertIn(b"conductor", done.stdout)

    def test_the_files_are_executable_as_in_forge(self):
        for source, ported in ((".claude/hooks/forge/forge_config.py", "hooks/soliton_config.py"),
                               *((f".claude/hooks/forge/{name}.py", f"hooks/{name}.py")
                                 for name in ("push-guard", "nested-wait-guard", "conductor-start"))):
            with self.subTest(ported):
                self.assertEqual(os.access(os.path.join(PLUGIN, ported), os.X_OK),
                                 os.access(forge_file(source), os.X_OK))


if __name__ == "__main__":
    unittest.main()
