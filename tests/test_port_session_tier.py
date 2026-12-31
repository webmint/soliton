"""The check of what a session runs on: the script, the hook that writes down what Claude Code reports, and their tests are
Forge's after the rules of the port (plans/003-first-skills.md, section 5): the departures of each file stand here
(plans/019-roles-and-tickets.md, section 10, Z1 and Z2).

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure, check
from tests.test_port_autonomous_hooks import hook_test
from tests.test_port_scripts import FINDER, PLACE, own_cases, script

# Z1: the project comes from the finder, and the project's own efforts count, which Forge has no key for.
SESSION_TIER = [
    Departure("P4", "that a command needs? (Forge-owned)", "that a command needs? (Soliton-owned)"),
    Departure("Z1", "(`.claude/project-config.json`, default opus) at effort high. `light`",
              "(`.claude/project-config.json`, default opus) at its `EFFORT_THINK` (default high). `light`"),
    Departure("Z1", "      effort medium, else says", "      `EFFORT_DO` (default medium), else says"),
    Departure("Z1", "`best` and `opusplan` count as opus.\n",
              "`best` and `opusplan` count as opus.\n"
              "An `EFFORT_THINK` or `EFFORT_DO` that is no effort counts as missing. The project is the one that the command runs in.\n"),
    Departure("Z1", "from typing import NamedTuple, Tuple\n\n"
              "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n",
              "from typing import NamedTuple, Tuple\n\n"
              "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
              "import project_root  # noqa: E402  (sibling module; path set above)\n\n"
              "REPO = project_root.find_project()\n"),
    Departure("Z1", "\n\ndef note_path(kind: str, session: str) -> str:\n", """

def tier_effort(project: str, key: str, default: str) -> str:
    \"\"\"The project's effort for a tier; a value that is none counts as missing, as in mix-layer.py.\"\"\"
    value = load(project, ".claude", "project-config.json").get(key)
    effort = value.strip().lower() if isinstance(value, str) else ""
    return effort if effort in EFFORTS else default


def note_path(kind: str, session: str) -> str:
"""),
    Departure("Z1", "def below_text(seen: Seen, model: str, less: Tuple[bool, bool], forced: bool) -> str:",
              "def below_text(seen: Seen, model: str, effort: str, less: Tuple[bool, bool], forced: bool) -> str:"),
    Departure("Z1", 'runs, high or more is wanted.")', 'runs, {effort} or more is wanted.")'),
    Departure("Z1", 'menus.append("open `/effort` and choose high")', 'menus.append(f"open `/effort` and choose {effort}")'),
    Departure("Z1", "{start_command(model, 'high')}", "{start_command(model, effort)}"),
    Departure("Z1", """\
    model = tier_model(project, "MODEL_DO", "sonnet")
    if max(compare(seen, model, "medium")) <= 0:
""", """\
    model, effort = tier_model(project, "MODEL_DO", "sonnet"), tier_effort(project, "EFFORT_DO", "medium")
    if max(compare(seen, model, effort)) <= 0:
"""),
    # The build of a light plan and that of a fix (Forge 1.92.0).
    Departure("Z1", """\
    model = tier_model(project, "MODEL_DO", "sonnet")
    if seen.subagent or max(compare(seen, model, "medium")) <= 0:
""", """\
    model, effort = tier_model(project, "MODEL_DO", "sonnet"), tier_effort(project, "EFFORT_DO", "medium")
    if seen.subagent or max(compare(seen, model, effort)) <= 0:
"""),
    Departure("Z1", "{start_command(model, 'medium')}", "{start_command(model, effort)}", 2),
    Departure("Z1", """\
    model = tier_model(project, "MODEL_THINK", "opus")
    less_model, less_effort = (False, False) if builds else (part < 0 for part in compare(seen, model, "high"))
""", """\
    model, effort = tier_model(project, "MODEL_THINK", "opus"), tier_effort(project, "EFFORT_THINK", "high")
    less_model, less_effort = (False, False) if builds else (part < 0 for part in compare(seen, model, effort))
"""),
    Departure("Z1", "below_text(seen, model, (less_model, less_effort), bool(forced))",
              "below_text(seen, model, effort, (less_model, less_effort), bool(forced))"),
    Departure("Z1", "Planning wants {model}, effort high; ", "Planning wants {model}, effort {effort}; ", 2),
    Departure("Z1", "Below planning ({model}, effort high)", "Below planning ({model}, effort {effort})"),
]

# Z2: it acts on the plugin's path of the script and writes only into projects of Soliton's.
SESSION_MODEL = [
    Departure("P4", "PreToolUse hook on Bash, Forge-owned", "PreToolUse hook on Bash, Soliton-owned"),
    Departure("Z2", """\
The project is $CLAUDE_PROJECT_DIR, else the current directory. A session that entered a git worktree works on another copy,
whose script reads beside itself: when the call's `cwd` lies in such a copy, the note is written there too. An error ends it with the traceback: run-hook.sh lets the
command run all the same and says so.
""", """\
The project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, else from the current directory.
The script looks for it from the folder that it runs in, so the project of the call's `cwd` gets the note too when it is another
one: the session entered a git worktree. A project without `.claude/soliton/` gets none. An error ends it with the traceback:
run-hook.sh lets the command run all the same and says so.
"""),
    Departure("Z2", "import time\n\n", "import time\n" + FINDER + "\n"),
    Departure("Z2", 'SCRIPT = "<PLUGIN>/scripts/session-tier.py"', 'SCRIPT = "scripts/session-tier.py"  # as every command of Soliton\'s ends its path'),
    Departure("Z2", '''\
def copy_around(cwd):
    """The folder with Forge's script that holds `cwd`, not beyond its git top level; "" when there is none."""
    folder = os.path.abspath(cwd) if cwd else ""
    while folder:
        if os.path.isfile(os.path.join(folder, SCRIPT)):
            return folder
        parent = os.path.dirname(folder)
        if parent == folder or os.path.exists(os.path.join(folder, ".git")):
            return ""
        folder = parent
    return ""
''', '''\
def projects(cwd):
    """The projects of Soliton's that the session and the call's `cwd` lie in: mostly one, none in another repository."""
    starts = [os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd(), cwd]
    found = dict.fromkeys(project_root.find_project(start) for start in starts if start)
    return [project for project in found if os.path.isdir(os.path.join(project, ".claude", "soliton"))]
'''),
    Departure("Z2", """\
    project = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    write(project, name, note)
    around = copy_around(text(payload.get("cwd")))
    if around and os.path.realpath(around) != os.path.realpath(project):
        write(around, name, note)
""", """\
    for project in projects(text(payload.get("cwd"))):
        write(project, name, note)
"""),
]

TIER_TEST = ("tests/scripts/forge/test_session_tier.py", "../tests/test_session_tier.py")
TEST_SESSION_TIER = [
    PLACE[0],
    Departure("P2", "discover -s tests/scripts/forge -p", "discover -s tests -t . -p"),
    script("session-tier.py"),
    Departure("P2", 'os.path.join(REPO, ".claude", "hooks", "forge", "session-model.py")',
              'os.path.join(REPO, "plugin", "hooks", "session-model.py")'),
    # Z2: the hook writes only into a project of Soliton's.
    Departure("Z2", """\
                   "tool_input": {"command": "python3 "<PLUGIN>/scripts/session-tier.py" light"}}
""", """\
                   "tool_input": {"command": f'python3 "{SCRIPT}" light'}}
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
"""),
]

MODEL_TEST = ("tests/hooks/test_session_model.py", "../tests/test_session_model.py")
TEST_SESSION_MODEL = hook_test("session-model.py")[:2] + [
    Departure("P2", 'os.path.join(REPO, ".claude", "hooks", "forge")', 'os.path.join(REPO, "plugin", "hooks")'),
    Departure("Z2", """\
CALL = "python3 "<PLUGIN>/scripts/session-tier.py" light"
""", """\
SCRIPT = os.path.join(REPO, "plugin", "scripts", "session-tier.py")
CALL = f'python3 "{SCRIPT}" light'
"""),
    Departure("Z2", "        os.makedirs(self.project)\n", '        os.makedirs(os.path.join(self.project, ".claude", "soliton"))\n'),
    # The script is the plugin's; a worktree is a project of its own because Soliton's folder is in it.
    Departure("Z2", """\
        scripts = os.path.join(self.project, "scripts", "forge")
        os.makedirs(os.path.join(scripts, "deep"))
        shutil.copy(os.path.join(REPO, "scripts", "forge", "session-tier.py"), scripts)
        open(os.path.join(scripts, "deep", "keep"), "w", encoding="utf-8").close()
""", """\
        os.makedirs(os.path.join(self.project, "src", "deep"))
        for keep in ((".claude", "soliton", "keep"), ("src", "deep", "keep")):
            open(os.path.join(self.project, *keep), "w", encoding="utf-8").close()
"""),
    Departure("Z2", 'os.path.join(tree, "scripts", "forge", "deep")', 'os.path.join(tree, "src", "deep")'),
    Departure("Z2", 'shutil.rmtree(os.path.join(tree, ".claude"), ignore_errors=True)',
              'shutil.rmtree(os.path.join(tree, ".claude", ".gate-logs"), ignore_errors=True)'),
    Departure("Z2", '[sys.executable, "<PLUGIN>/scripts/session-tier.py", "light"], cwd=tree', '[sys.executable, SCRIPT, "light"], cwd=cwd'),
    Departure("Z2", "def test_another_repository_without_the_script_gets_no_note(self):", "def test_another_repository_without_soliton_gets_no_note(self):"),
    Departure("Z2", """\
        os.makedirs(os.path.join(self.project, "scripts", "forge"))
        open(os.path.join(self.project, "scripts", "forge", "session-tier.py"), "w", encoding="utf-8").close()
""", ""),
    # Forge's repository uses Forge itself; `write.md` of setup puts the line into a project, and `HooksJsonTest` has the entry.
    Departure("Z2", """\
    def test_git_ignores_the_file(self):
        with open(os.path.join(REPO, ".gitignore"), encoding="utf-8") as handle:
            self.assertIn(".claude/.gate-logs/\\n", handle.read())
""", """\
    def test_git_ignores_the_file(self):
        with open(os.path.join(REPO, "plugin", "skills", "setup", "write.md"), encoding="utf-8") as handle:
            self.assertIn(".claude/.gate-logs/", handle.read())
"""),
    Departure("P2", 'os.path.join(FOLDER, "settings-hooks.json")', 'os.path.join(FOLDER, "hooks.json")'),
]


class SessionTierTest(unittest.TestCase):
    maxDiff = None

    def test_the_script(self):
        check("scripts/forge/session-tier.py", "scripts/session-tier.py", SESSION_TIER)

    def test_the_hook(self):
        check(".claude/hooks/forge/session-model.py", "hooks/session-model.py", SESSION_MODEL)

    def test_the_test_of_the_script(self):
        check(*TIER_TEST, TEST_SESSION_TIER + [own_cases(TIER_TEST[1], "The project's own efforts, and its place (Z1)")])

    def test_the_test_of_the_hook(self):
        check(*MODEL_TEST, TEST_SESSION_MODEL + [own_cases(MODEL_TEST[1], "Which project gets the note (Z2)")])


if __name__ == "__main__":
    unittest.main()
