"""The scripts and hooks that are new in Forge 1.85.0 (the light path, the delivery of the project's rules) and their tests
are Forge's after the rules of the port (plans/003-first-skills.md, section 5): the departures of each file stand here
(plans/018-forge-1.85.md, section 8). `HooksJsonTest` holds their registration.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib
import json
import os
import re
import subprocess
import sys
import unittest
from unittest import mock

from tests.port_rules import PLUGIN, THIS_PLAN, Departure, check, forge_file, port, read
from tests.test_plugin_form import ProjectCase
from tests.test_port_autonomous_hooks import cut
from tests.test_port_scripts import PLACE, RUN, script, without


def load(folder, name):
    """A file of the plugin as a module, also one with a dash in its name."""
    path = os.path.join(PLUGIN, folder)
    with mock.patch.object(sys, "path", [path, *sys.path]):
        return importlib.import_module(name)


OWNED = Departure("P4", "Forge-owned", "Soliton-owned")

AGENTS_MD = [
    OWNED,
    Departure("P4", "and a Forge project\nhas one", "and a Soliton project\nhas one"),
    Departure("P6", '"--root", default="."', '"--root", default=quality_profile.REPO'),
]

DELIVERED_SIZES = [
    Departure("P2", "Tests: `tests/scripts/forge/test_delivered_sizes.py`", "Tests: `tests/test_delivered_sizes.py`"),
    Departure("P4", "the squash of a Forge feature", "the squash of a Soliton feature"),
    # The plugin's scripts and hooks are not in the project.
    Departure("V12", "(`.md`,\n`docs/`, `specs/`, ...), Forge's own scripts and hooks, lock files,",
              "(`.md`,\n`docs/`, `specs/`, ...), lock files,"),
    Departure("V12", r"docs|scripts/forge|\.claude/hooks/forge|\.claude/memory", r"docs|\.claude/memory"),
]

LIGHT_STEP = [
    OWNED,
    Departure("P4", "FORGE_", "SOLITON_", 8),
    Departure("V12", "Not counted: Forge's records\n      and scripts, and the files", "Not counted: Soliton's records\n      and the files"),
    Departure("V12", '(*code_state.NOT_CODE, "scripts/forge", os.path.relpath', '(*code_state.NOT_CODE, os.path.relpath'),
    Departure("V12", '[":(exclude)docs", ":(exclude)scripts/forge"]', '[":(exclude)docs"]'),
    # The step files and the scripts are the plugin's. The file of rules is read as it is, so `<PLUGIN>` is filled in.
    Departure("V12", "import git_read  # noqa: E402  (sibling modules; path set above)\n",
              "import git_read  # noqa: E402  (sibling modules; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("V12", 'COMMANDS = os.path.join(".claude", "commands")\n',
              'PLUGIN = os.path.dirname(project_root.SCRIPTS)\nCOMMANDS = os.path.join(PLUGIN, "lib")\n'),
    Departure("V12", 'os.path.join(project, "scripts", "forge", "rules-for.py")', 'os.path.join(project_root.SCRIPTS, "rules-for.py")'),
    Departure("V12", "text = read(os.path.join(project, COMMANDS, name))\n", 'text = read(os.path.join(COMMANDS, name)).replace("<PLUGIN>", PLUGIN)\n'),
    Departure("V12", 'text = read(os.path.join(project, COMMANDS, "_source-repo.md"))\n',
              'text = read(os.path.join(COMMANDS, "_source-repo.md")).replace("<PLUGIN>", PLUGIN)\n'),
    Departure("V12", '\nSOURCE_HEAD = "', '\nSOURCE_HEAD = f"'),
    Departure("V12", "The other steps stand in `<PLUGIN>/lib/_source-repo.md`.", "The other steps stand in `{COMMANDS}/_source-repo.md`."),
    Departure("V12", "Run those of {step} through `<PLUGIN>/scripts/gate.sh`.", "Run those of {step} through `{project_root.SCRIPTS}/gate.sh`."),
    Departure("Z3", 'more: `python3 "<PLUGIN>/scripts/decomposition.py" ticket {name}`)" if', 'more: `python3 \\"{project_root.SCRIPTS}/decomposition.py\\" ticket {name}`)" if'),
    Departure("Z3", 'on their yes `python3 "<PLUGIN>/scripts/decomposition.py" approve {name} 1`"', 'on their yes `python3 \\"{project_root.SCRIPTS}/decomposition.py\\" approve {name} 1`"'),
    # 019-11: in a project in a subfolder Git names paths from the root of the repository.
    Departure("019-11", '"--no-renames", "--numstat", base',
              '"--no-renames", "--relative", "--numstat", base'),
]

RULES_ARRIVED = [
    OWNED,
    Departure("P6", "import sys\n\nHERE = os.path.dirname(os.path.abspath(__file__))\n",
              "import sys\n\nHERE = os.path.dirname(os.path.abspath(__file__))\nsys.path.insert(0, HERE)\nimport project_root  # noqa: E402\n\n"),
    Departure("P6", 'default=os.path.dirname(os.path.dirname(HERE)))', "default=project_root.find_project())"),
]

RULES_FOR = [
    OWNED,
    Departure("P4", "FORGE_RULES_TOKENS", "SOLITON_RULES_TOKENS", 2),
    Departure("P4", "(added by Forge from", "(added by Soliton from"),
    Departure("V12", '"audits/", "<PLUGIN>/scripts/", "node_modules/"', '"audits/", "node_modules/"'),
    Departure("V12", '(".claude/", "<PLUGIN>/scripts/", "specs/")', '(".claude/", "specs/")'),
    # A path of the plugin in a prompt is no file of the project; one with a space in it would be read from the space on.
    Departure("V12", 'when it has any, else every one."""\n', 'when it has any, else every one."""\n'
              + r"""    prompt = re.sub(re.escape(PLUGIN) + r"/[^\s`\"',;|)]*", " ", prompt)""" + "\n"),
    Departure("V12", '"audits/", "node_modules/")\n', '"audits/", "node_modules/")\nPLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))\n'),
    Departure("V12", """'python3 "%s" section' % os.path.join(root, "scripts", "forge", "rules-for.py")""",
              """'python3 "%s" section' % os.path.abspath(__file__)"""),
    Departure("V12", 'open(os.path.join(root, ".claude", "templates", "constitution.template.md"), encoding="utf-8")',
              'open(os.path.join(os.path.dirname(sibling("project_root").SCRIPTS), "templates", "constitution.project.md"), encoding="utf-8")'),
    Departure("P6", "default=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))",
              'default=sibling("project_root").find_project())'),
]

LIGHT_TASK = []

RUNNER_GUARD = [
    OWNED,
    Departure("P4", "FORGE_RUNNER_GUARD", "SOLITON_RUNNER_GUARD", 2),
    Departure("V4", "Forge's own agent `runner` makes the edit. A runner\nruns a whole Forge command and",
              "One of Soliton's own runners (`RUNNERS`) makes the edit. A runner runs a whole Soliton skill\nand"),
    Departure("P4", "- Forge's records and documents:", "- Soliton's records and documents:"),
    Departure("P4", "a record of Forge or a document", "a record of Soliton or a document"),
    Departure("V4", """\
A subagent of the type `runner` is judged only when
Forge's is the only agent of that name: a project's own is left alone. It stands in settings.json and
not in the agent's file: Claude Code skips the hooks of an agent file in a folder whose trust dialog nobody accepted.
""", """\
It is silent in a project without `.claude/soliton/`;
the project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or when that is unset from
the working directory. It belongs in `hooks.json` and not in the agent's file: Claude Code ignores the hooks of a plugin's agent.
"""),
    Departure("V4", """\
from light_task import missing_yes  # noqa: E402  (sibling module; path set above; imports only os)

RAW = b""
""", """\
from light_task import missing_yes  # noqa: E402  (sibling modules; path set above)
from soliton_config import project_config, project_folder  # noqa: E402

# Soliton's agents that run a whole skill; a plugin's agents carry its prefix, so no agent of the project has such a name.
RUNNERS = ("soliton:phase-runner", "soliton:phase-runner-opus", "soliton:phase-runner-haiku")
RAW = b""
"""),
    Departure("V4", """\
    # nearly every call: nothing more is imported for it
    if b'"runner"' not in RAW and not missing_yes(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()):
        sys.exit(0)
""", """\
    # nearly every call: nothing more is imported for it
    PROJECT = project_folder(os.environ, os.getcwd())
    if PROJECT is None or b'"soliton:phase-runner' not in RAW and not missing_yes(PROJECT):
        sys.exit(0)
"""),
    Departure("V4", "from forge_config import project_config  # noqa: E402\nfrom own_agent import own_agent  # noqa: E402\n\n", ""),
    Departure("V4", "from typing import NamedTuple, Optional  # noqa: E402\n\n", "from typing import NamedTuple, Optional  # noqa: E402\n\nimport project_root  # noqa: E402  (soliton_config sets its path)\n\n"),
    Departure("P5", '"(`<PLUGIN>/lib/_agent-assignment.md`; a document: `tech-writer`) with', '"(`%s/lib/_agent-assignment.md`; a document: `soliton:tech-writer`) with'),
    Departure("P5", '''"Do not write the file by a shell command.")
NOT_YET''', '''"Do not write the file by a shell command.") % os.path.dirname(project_root.SCRIPTS).replace("{", "{{").replace("}", "}}")
NOT_YET'''),
    Departure("V4", '''\
def is_forges(project: str) -> bool:
    """Whether Forge's `runner` is the only agent of that name here: the input does not say which one Claude Code took."""
    agents = os.path.join(project, ".claude", "agents")
    return os.path.isfile(os.path.join(agents, "runner.md")) and not own_agent(agents, "runner")


''', ""),
    Departure("V4", """\
    lacks = missing_yes(env.get("CLAUDE_PROJECT_DIR") or cwd)
    runner = data.get("agent_type") == "runner" and data.get("agent_id")
""", """\
    project = project_folder(env, cwd)
    if project is None:
        return ""
    lacks = missing_yes(project)
    runner = data.get("agent_type") in RUNNERS and data.get("agent_id")
"""),
    Departure("V4", """\
    project = os.path.realpath(env.get("CLAUDE_PROJECT_DIR") or cwd)
    path, config""", """\
    path, config"""),
    Departure("V4", "if not lacks and not (runner and is_forges(project)) or not is_source", "if not (lacks or runner) or not is_source"),
]

RULES_CHECK_FILE = (".claude/hooks/forge/rules-check.py", "hooks/rules-check.py")
RULES_CHECK = [
    cut(*RULES_CHECK_FILE, '\nRULES = ".claude/rules/forge.md"', "\n\ndef after_compaction("),
    OWNED,
    Departure("V9", """\
Forge's rules are in `.claude/rules/forge.md`, which Claude Code loads by itself. When the file is missing or empty, a
session runs without them and nothing else says so. This hook then warns the user (`systemMessage`) with the command that
restores the file, and tells Claude (`additionalContext`).

""", ""),
    Departure("V9", "The project is $CLAUDE_PROJECT_DIR, else the current directory. An error ends it", """\
The project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or when that is unset from
the current directory; without `.claude/soliton/` in it the hook is silent. So it is in a subagent that has compacted
itself (an `agent_id` in the input): the light task is the main session's. An error ends it"""),
    Departure("V9", "import re\nimport shlex\nimport subprocess\nimport sys\n", "import re\nimport sys\n"),
    Departure("V9", "import light_task  # noqa: E402  (sibling module; path set above)\n",
              "import light_task  # noqa: E402  (sibling modules; path set above)\n"
              "from soliton_config import project_folder  # noqa: E402\nimport project_root  # noqa: E402  (soliton_config sets its path)\n"),
    # As HK4: a session start in a subagent is its own compaction, and the page's next step is not its work.
    Departure("HK4", 'if payload.get("source") == "compact" else None', 'if payload.get("source") == "compact" and not payload.get("agent_id") else None'),
    Departure("P5", """steps.append(f"run `python3 "<PLUGIN>/scripts/light-step.py" rules specs/{name} <the""",
              """steps.append(f"run `python3 \\"{project_root.SCRIPTS}/light-step.py\\" rules specs/{name} <the"""),
    Departure("V9", """\
    project = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
""", """\
    project = project_folder(os.environ, os.getcwd())
"""),
    Departure("V9", """\
    told, out = [after_compaction(project, payload)], {}
    if lacks_rules(project):
        command = restore_command(project)
        out["systemMessage"] = (f"Forge's rules are not loaded: {RULES} is missing or empty. Restore it, then start a new "
                                f"session:\\n{command}")
        told.append(f"Forge's rules file {RULES} is missing or empty, so this session has no Forge rules. Before you start "
                    f"any work, tell the user so and give this command: {command}")
    if any(told):
        out["hookSpecificOutput"] = {"hookEventName": "SessionStart", "additionalContext": "\\n".join(filter(None, told))}
        print(json.dumps(out))
""", """\
    told = after_compaction(project, payload) if project else ""
    if told:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": told}}))
"""),
]

RULES_INJECT = [
    Departure("P4", "(Forge-owned hook", "(Soliton-owned hook"),
    Departure("P4", "FORGE_RULES_INJECT", "SOLITON_RULES_INJECT", 2),
    Departure("P4", "FORGE_RULES_STATE", "SOLITON_RULES_STATE"),
    Departure("P4", 'f"forge-rules-{user}"', 'f"soliton-rules-{user}"'),
    Departure("P4", "Forge could not add", "Soliton could not add"),
    Departure("V3", """\
Which agents: a project agent (by the `name` of any file under `.claude/agents/`) that may write (Edit or Write among
its tools) or whose name ends in `-reviewer`; never tech-writer, Forge's own `runner` or a built-in type. The project is the nearest
folder above the working directory that holds `constitution.md` and `.claude/`, else CLAUDE_PROJECT_DIR; the script
that reads it is always this installation's own.
""", """\
Which agents: those of Soliton's own that write or review code (`SOLITONS`), and a project agent (by the `name` of any file
under `.claude/agents/`) that may write (Edit or Write among its tools) or whose name ends in `-reviewer`; never
tech-writer or a built-in type. The project is the nearest folder above the working directory that holds
`constitution.md` and `.claude/soliton/`, else CLAUDE_PROJECT_DIR; the script that reads it is always the plugin's own.
"""),
    Departure("V3", 'NEVER = ("tech-writer",)\n', """\
# Soliton's own agents that get the rules, by their name without `soliton:` -> whether they review. The others get none:
# the runners' specialists change the code, the independent reviewers judge without the rules, the rest judges no code.
SOLITONS = {
    "engineer": False,
    "architect": True,
    "architect-lens": True,
    "api-designer": False,
    "qa-engineer": True,
    "code-reviewer": True,
    "security-reviewer": True,
    "performance-analyst": False,
    "design-auditor": False,
    "runtime-debugger": False,
    "spec-reviewer": True,
    "spec-reviewer-opus": True,
}
PREFIX = "soliton:"
NEVER = ("tech-writer",)
"""),
    Departure("V3", 'os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts", "forge", "rules-for.py")',
              'os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts", "rules-for.py")'),
    Departure("V3", '"""The folder with constitution.md and .claude/: up', '"""The folder with constitution.md and .claude/soliton/: up'),
    Departure("V3", 'os.path.isdir(os.path.join(c, ".claude"))), None)', 'os.path.isdir(os.path.join(c, ".claude", "soliton"))), None)'),
    Departure("V3", """\
def takes_rules(project, name):
    if not isinstance(name, str) or name in NEVER:
        return False
""", """\
def reviews(name):
    if name.startswith(PREFIX):
        return SOLITONS.get(name[len(PREFIX):], False)
    return name in LENSES or name.endswith("-reviewer")


def takes_rules(project, name):
    if not isinstance(name, str) or name in NEVER:
        return False
    if name.startswith(PREFIX):
        return name[len(PREFIX):] in SOLITONS
"""),
    Departure("V3", """\
            if name in LENSES or name.endswith("-reviewer"):
                return True
            if front.group(1).startswith("# Forge-owned"):  # Forge's `runner`: its specialists change the code
                return False
""", """\
            if reviews(name):
                return True
"""),
    Departure("V3", """\
    reviews = agent in LENSES or agent.endswith("-reviewer")
""", """\
    review = reviews(agent)
"""),
    Departure("V3", "gate = reviews and GATE", "gate = review and GATE"),
    Departure("V3", "if reviews else [])", "if review else [])"),
]


def hook_place(name):
    """Where the test of a hook stands and the hook it tests."""
    return [
        Departure("P2", "discover -s tests/hooks -v", "discover -s tests -t . -v"),
        Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))",
                  "REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))"),
        *([Departure("P2", f'os.path.join(REPO, ".claude", "hooks", "forge", "{name}")', f'os.path.join(REPO, "plugin", "hooks", "{name}")')]
          if name else []),
    ]


CHECK_TEST = ("tests/hooks/test_rules_check.py", "../tests/test_rules_check.py")
INJECT_TEST = ("tests/hooks/test_rules_inject.py", "../tests/test_rules_inject.py")
GUARD_TEST = ("tests/hooks/test_runner_guard.py", "../tests/test_runner_guard.py")
FRAGMENT = Departure("section 7", 'FRAGMENT = os.path.join(REPO, ".claude", "hooks", "forge", "settings-hooks.json")\n', "")

TEST_RULES_CHECK = hook_place(None) + [
    # The hook warns of no missing file, and `HooksJsonTest` holds the registration.
    cut(*CHECK_TEST, "    def test_silent_when_the_rules_are_there(", "    def light("),
    cut(*CHECK_TEST, "    def test_registered_for_every_session_start(", "\nif __name__ =="),
    cut(*CHECK_TEST, "    def write(", "    def run_hook("),
    Departure("V9", "import shlex\n", ""),
    Departure("P2", 'FOLDER = os.path.join(REPO, ".claude", "hooks", "forge")\nHOOK = os.path.join(FOLDER, "rules-check.py")',
              'HOOK = os.path.join(REPO, "plugin", "hooks", "rules-check.py")'),
    Departure("V9", """\
        self.rules = os.path.join(self.project, ".claude", "rules", "forge.md")
        os.makedirs(os.path.dirname(self.rules))
""", """\
        os.makedirs(os.path.join(self.project, ".claude", "soliton"))
"""),
    Departure("V9", '        self.write("# Forge Rules\\n")\n', ""),
    Departure("V9", """\
        os.remove(self.rules)
        both = self.light(page)
        self.assertIn("light-step.py rules specs/001-a", both)
        self.assertIn("missing or empty", both)
""", """\
        os.rmdir(os.path.join(self.project, ".claude", "soliton"))
        self.assertEqual(self.light(page), "", "no project of Soliton's")
"""),
    Departure("P5", 'self.assertIn("light-step.py rules specs/001-a", told)\n        self.assertLess(len(told), 900)',
              """self.assertIn(f'python3 "{REPO}/plugin/scripts/light-step.py" rules specs/001-a', told)
        self.assertLess(len(told), 900 + len(REPO))"""),
]

TEST_RULES_INJECT = hook_place("rules-inject.py") + [
    FRAGMENT,
    Departure("P2", 'SCRIPT = os.path.join(REPO, "scripts", "forge", "rules-for.py")\n', ""),
    Departure("V3", '        write(os.path.join(self.proj, "scripts", "forge", "rules-for.py"), open(SCRIPT).read())\n',
              '        write(os.path.join(self.proj, ".claude", "soliton", "agents", "frontend.local.md"), "x\\n")\n'),
    Departure("P4", '"FORGE_', '"SOLITON_', 6),
    Departure("P4", 'f"forge-rules-{os.getuid()}"', 'f"soliton-rules-{os.getuid()}"'),
    # `HooksJsonTest` holds the registration; which of Soliton's own agents: `PluginFormTest` of the port.
    without(*INJECT_TEST, "test_a_missing_hook_file_blocks_nothing"),
    without(*INJECT_TEST, "test_of_forges_own_agents_the_reviewer_gets_rules_and_the_runner_none"),
    cut(*INJECT_TEST, "    def test_registered_on_the_four_events(", "\nif __name__ =="),
]

TEST_RUNNER_GUARD = hook_place("runner-guard.py") + [
    FRAGMENT,
    Departure("section 7", "runner-guard.py and its registration in settings-hooks.json (stdlib", "runner-guard.py (stdlib"),
    script("code-state.py"),
    Departure("V4", 'AGENT = os.path.join(REPO, ".claude", "agents", "runner.md")\n', ""),
    # The project has Soliton's mark in place of Forge's agent.
    Departure("V4", """\
        self.agent(self.proj)

    def agent(self, project):
        os.makedirs(os.path.join(project, ".claude", "agents"), exist_ok=True)
        shutil.copy(AGENT, os.path.join(project, ".claude", "agents"))
""", """\
        self.mark(self.proj)

    def mark(self, project):
        os.makedirs(os.path.join(project, ".claude", "soliton"), exist_ok=True)
"""),
    Departure("V4", "        self.agent(inner)\n", "        self.mark(inner)\n"),
    Departure("V4", "        self.agent(plain)\n", "        self.mark(plain)\n"),
    Departure("V4", 'def run_hook(self, path, agent="runner",', 'def run_hook(self, path, agent="soliton:phase-runner",'),
    Departure("V4", '{"agent_type": "runner", "agent_id": "A",', '{"agent_type": "soliton:phase-runner", "agent_id": "A",'),
    Departure("V4", """'{"agent_type": "runner", '""", """'{"agent_type": "soliton:phase-runner", '"""),
    Departure("V4", "# claude --agent runner: the main session", "# claude --agent soliton:phase-runner: the main session"),
    Departure("P4", "test_forge_records_and_documents", "test_soliton_records_and_documents"),
    Departure("P4", ".git/forge/wip-001.md", ".git/soliton/wip-001.md"),
    Departure("P4", "FORGE_RUNNER_GUARD", "SOLITON_RUNNER_GUARD", 2),
    without(*GUARD_TEST, "test_a_projects_own_runner_is_never_refused"),
    Departure("V4", "only a runner's may load more than the interpreter does.", "only a runner's may load more than finding the project does."),
    Departure("V4", "(json|subprocess|re|forge_config|typing)$", "(subprocess|typing)$"),
    Departure("V4", 'os.makedirs(os.path.join(project, "specs", "001-a"))\n        return project',
              'os.makedirs(os.path.join(project, "specs", "001-a"))\n        self.mark(project)\n        return project'),
    Departure("V4", '        os.makedirs(os.path.join(project, ".claude"))\n', ""),
    Departure("V4", 'os.makedirs(os.path.join(tree, "specs", "001-a"))\n', 'os.makedirs(os.path.join(tree, "specs", "001-a"))\n        self.mark(tree)\n'),
    cut(*GUARD_TEST, "    # --- the registration ---", "\nif __name__ =="),
]

TEST_AGENTS_MD = [
    Departure("P2", "Run: python3 -m unittest discover -s tests/scripts/forge\n", "Run: python3 -m unittest discover -s tests -t .\n"),
    Departure("P2", 'os.path.join(os.path.dirname(__file__), "..", "..", "..")', 'os.path.join(os.path.dirname(__file__), "..")'),
    script("agents-md.py"),
    Departure("P4", "beside Forge's CLAUDE.md", "beside the project's CLAUDE.md"),
    Departure("P2", 'os.path.join(REPO, ".claude", "commands", "frg", "setup-wizard.md")', 'os.path.join(REPO, "plugin", "skills", "setup", "write.md")'),
    Departure("P5", '"python3 "<PLUGIN>/scripts/agents-md.py""', "'python3 \"<PLUGIN>/scripts/agents-md.py\"'", 2),
]

TEST_DELIVERED_SIZES = [
    PLACE[0], RUN, script("delivered-sizes.py"),
    Departure("V12", '"package-lock.json": 50, "<PLUGIN>/scripts/x.py": 50})', '"package-lock.json": 50})'),
]

RUN_FILE = "Run: python3 tests/scripts/forge/{}\n"


def run_file(name):
    return Departure("P2", RUN_FILE.format(name), f"Run: python3 -m unittest tests.{name[:-3]}\n")


TEST_LIGHT_CLOSE = [
    PLACE[0], run_file("test_light_close.py"),
    Departure("P2", 'WORK = "specs/001-a"\n', 'SCRIPTS = os.path.join(REPO, "plugin", "scripts")\nWORK = "specs/001-a"\n'),
    Departure("P4", "FORGE_LOG_DIR", "SOLITON_LOG_DIR", 7),
    # The scripts are not in the project.
    Departure("P6", '        shutil.copytree(os.path.join(REPO, "scripts", "forge"), os.path.join(self.root, "scripts", "forge"), '
              'ignore=shutil.ignore_patterns("__pycache__"))\n',
              '        os.makedirs(os.path.join(self.root, ".claude", "soliton"))\n'),
    Departure("P6", '"<PLUGIN>/scripts/code-state.py"', 'f"{SCRIPTS}/code-state.py"'),
    Departure("P6", '"<PLUGIN>/scripts/gate.sh"', 'f"{SCRIPTS}/gate.sh"', 3),
    Departure("P6", '"<PLUGIN>/scripts/wip-commits.py"', 'f"{SCRIPTS}/wip-commits.py"', 2),
    Departure("V13", "test_a_task_begun_with_an_older_forge", "test_a_task_without_the_line_and_the_code_of_its_runs"),
]

FIX_CLOSE_TEST = ("tests/scripts/forge/test_fix_close.py", "../tests/test_fix_close.py")
TEST_FIX_CLOSE = [
    run_file("test_fix_close.py"),
    Departure("P2", "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
              "from test_light_close import ENV, Fixture  # noqa: E402  (sibling module; path set above)\n",
              "from tests.test_light_close import ENV, SCRIPTS, Fixture\n"),
    Departure("P4", "FORGE_LOG_DIR", "SOLITON_LOG_DIR"),
    Departure("P6", '"<PLUGIN>/scripts/task-review.py"', 'f"{SCRIPTS}/task-review.py"'),
    Departure("P6", '"<PLUGIN>/scripts/wip-commits.py"', 'f"{SCRIPTS}/wip-commits.py"', 3),
    Departure("P6", '"<PLUGIN>/scripts/gate.sh"', 'f"{SCRIPTS}/gate.sh"', 2),
    # What is printed has the real path, in quotes (P5).
    Departure("P5", '"task-review.py record --verdict"', """f'python3 "{SCRIPTS}/task-review.py" record --verdict'"""),
    Departure("P5", '"task-review.py repair")', """f'python3 "{SCRIPTS}/task-review.py" repair')"""),
    Departure("P5", 'self.refused("claim --user"))', """self.refused(f'python3 "{SCRIPTS}/wip-commits.py" claim --user <the files>'))"""),
    Departure("V13", "test_a_fix_begun_with_an_older_forge", "test_a_fix_without_the_record_and_the_code_of_its_runs"),
]

VERIFY_CLOSE_TEST = ("tests/scripts/forge/test_verify_close.py", "../tests/test_verify_close.py")
TEST_VERIFY_CLOSE = [
    run_file("test_verify_close.py"),
    Departure("P2", "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
              "from test_light_close import ENV, WORK, Fixture  # noqa: E402  (sibling module; path set above)\n",
              "from tests.test_light_close import ENV, SCRIPTS, WORK, Fixture\n"),
    Departure("P4", "What Forge itself does", "What Soliton itself does"),
    Departure("P4", "test_documents_and_forges_records_stop_nothing", "test_documents_and_solitons_records_stop_nothing", 2),
    Departure("P4", "refs/forge/squash/", "refs/soliton/squash/"),
    Departure("P6", '"<PLUGIN>/scripts/code-state.py"', 'f"{SCRIPTS}/code-state.py"'),
    Departure("P6", '"<PLUGIN>/scripts/wip-commits.py"', 'f"{SCRIPTS}/wip-commits.py"'),
]

LIGHT_STEP_TEST = ("tests/scripts/forge/test_light_step.py", "../tests/test_light_step.py")
TEST_LIGHT_STEP = [
    PLACE[0], run_file("test_light_step.py"),
    Departure("P2", 'os.path.join(REPO, "scripts", "forge", "light-step.py"), *args,', 'os.path.join(self.plugin, "scripts", "light-step.py"), *args,', 2),
    Departure("P2", 'os.path.join(REPO, "scripts", "forge", "light-step.py")', 'os.path.join(REPO, "plugin", "scripts", "light-step.py")', 3),
    script("decomposition.py"),
    Departure("V12", """\
        self.write("<PLUGIN>/scripts/rules-for.py", "print('## 2 General')\\n")
        for name in ("_test-rules.md", "_implement-pipeline.md", "_plan-checks.md"):
            self.write(f".claude/commands/{name}", "x\\n")
""", """\
        self.copy_plugin()
        self.rules_script("print('## 2 General')\\n")
"""),
    Departure("V12", 'os.path.join(REPO, "plugin", "scripts", "light-step.py"), what,', 'os.path.join(self.plugin, "scripts", "light-step.py"), what,'),
    Departure("Z3", 'more: `python3 "<PLUGIN>/scripts/decomposition.py" ticket specs/001-a/ticket.md`"', 'more: `python3 \\"[^\\"]*/a plugin/scripts/decomposition.py\\" ticket specs/001-a/ticket.md`"'),
    Departure("Z3", 'on their yes `python3 <PLUGIN>/scripts/decomposition\\.py approve', 'on their yes `python3 \\"[^\\"]*/a plugin/scripts/decomposition\\.py\\" approve'),
    Departure("V12", '"docs/a.md", ".claude/x.md", "<PLUGIN>/scripts/x.py"):', '"docs/a.md", ".claude/x.md"):'),
    Departure("P4", '"FORGE_RULES_TOKENS"', '"SOLITON_RULES_TOKENS"', 2),
    # The step files and `rules-for.py` are the plugin's: a case that puts others in their place works on a copy of it.
    Departure("V12", """\
        self.code = self.root
        self.start(self.root)
""", """\
        self.code = self.root
        self.plugin = os.path.join(REPO, "plugin")
        self.start(self.root)

    def copy_plugin(self):
        self.plugin = os.path.join(os.path.realpath(tempfile.mkdtemp()), "a plugin")
        self.addCleanup(shutil.rmtree, os.path.dirname(self.plugin))
        for name in ("scripts", "lib"):
            shutil.copytree(os.path.join(REPO, "plugin", name), os.path.join(self.plugin, name), ignore=shutil.ignore_patterns("__pycache__"))
"""),
    Departure("V12", """\
        for name in ("_test-rules.md", "_implement-pipeline.md", "_plan-checks.md"):
            self.write(f".claude/commands/{name}", "x\\n")
""", ""),
    Departure("V12", """\
        for name in ("_test-rules.md", "_implement-pipeline.md", "_plan-checks.md"):
            self.write(f".claude/commands/{name}", f"FROM {name}\\n")
        self.write("<PLUGIN>/scripts/rules-for.py", "import sys""", """\
        self.copy_plugin()
        self.rules_script("import sys"""),
    Departure("V12", """\
        folder = os.path.join(self.root, "scripts", "forge")
        os.makedirs(folder)
        for name in os.listdir(os.path.join(REPO, "scripts", "forge")):
            if name.endswith(".py"):
                shutil.copy(os.path.join(REPO, "scripts", "forge", name), folder)
""", ""),
    Departure("V12", """\
        os.makedirs(os.path.join(self.root, ".claude", "commands"))
        for name in ("_test-rules.md", "_implement-pipeline.md", "_plan-checks.md", "_source-repo.md"):
            shutil.copy(os.path.join(REPO, ".claude", "commands", name), os.path.join(self.root, ".claude", "commands"))
        self.write("<PLUGIN>/scripts/rules-for.py", "import sys""", """\
        self.copy_plugin()
        self.rules_script("import sys"""),
    Departure("V12", """\
                   "if files == ['web/**/*.vue']:\\n    print('## 3 Left out of the larger list for size')\\n")
""", """\
                          "if files == ['web/**/*.vue']:\\n    print('## 3 Left out of the larger list for size')\\n")
"""),
    Departure("V12", """\
        with open(os.path.join(self.root, "scripts", "forge", "rules-for.py"), "a", encoding="utf-8") as handle:
            handle.write(long)
""", """\
        self.rules_script(long)
"""),
    Departure("V12", "    def test_the_rules_are_those_of_the_step_and_every_shared_part(", """\
    def rules_script(self, said):
        \"\"\"`rules-for.py` stays a module; run as a script it does this, one call after the other.\"\"\"
        path = os.path.join(self.plugin, "scripts", "rules-for.py")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        main = '\\n\\nif __name__ == "__main__":\\n'
        kept, _, old = text.partition(main)
        old = "" if "sys.exit(main())" in old else old
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(kept + main + old + "".join(f"    {line}\\n" for line in said.splitlines()))

    def test_the_rules_are_those_of_the_step_and_every_shared_part("""),
]

RULE_FORM_TEST = ("tests/scripts/forge/test_rule_form.py", "../tests/test_rule_form.py")
TEST_RULE_FORM = [
    PLACE[0], run_file("test_rule_form.py"),
    Departure("P2", 'sys.path.insert(0, os.path.join(REPO, "scripts", "forge"))', 'sys.path.insert(0, os.path.join(REPO, "plugin", "scripts"))'),
    Departure("P4", '"FORGE_RULES_TOKENS"', '"SOLITON_RULES_TOKENS"', 2),
    # The check reads the template in the plugin, so the project of a case gets no copy.
    Departure("V12", """\
        os.makedirs(os.path.join(self.root, ".claude", "templates"))
        shutil.copy(os.path.join(REPO, ".claude", "templates", "constitution.template.md"), os.path.join(self.root, ".claude", "templates"))
""", """\
        os.makedirs(os.path.join(self.root, ".claude"))
"""),
    Departure("P2", 'os.path.join(REPO, ".claude", "templates", "constitution.template.md")',
              'os.path.join(REPO, "plugin", "templates", "constitution.project.md")'),
    Departure("P2", 'os.path.join(REPO, "scripts", "forge", "rules-for.py")', 'os.path.join(REPO, "plugin", "scripts", "rules-for.py")', 2),
    Departure("P2", 'os.path.join(REPO, ".claude", "commands", "frg", "constitute.md")',
              'os.path.join(REPO, "plugin", "skills", "constitute", "SKILL.md")'),
]

TEST_RULES_FOR = [
    PLACE[0], script("rules-for.py"), script("rules-arrived.py"),
    Departure("P2", "discover -s tests/scripts/forge -p", "discover -s tests -t . -p"),
    Departure("V12", """'python3 "/p/scripts/forge/rules-for.py" section <number>'""", """f'python3 "{SCRIPT}" section <number>'"""),
    Departure("V12", "read <PLUGIN>/lib/_test-rules.md and <PLUGIN>/scripts/x.py", "read .claude/soliton/a.md and specs/001-a/x.py"),
    Departure("V12", "test_without_a_list_every_code_path_and_no_forge_file", "test_without_a_list_every_code_path_and_no_soliton_file"),
    Departure("V12", "checklist <PLUGIN>/checklists/a.md; run <PLUGIN>/scripts/y.py", "checklist .claude/soliton/checklists/a.md; run specs/y.py"),
    Departure("P4", "(added by Forge from", "(added by Soliton from"),
    Departure("P4", "What 1.82.0 printed", "What Forge 1.82.0 printed"),
]


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_agents_md(self):
        check("scripts/forge/agents-md.py", "scripts/agents-md.py", AGENTS_MD)

    def test_delivered_sizes(self):
        check("scripts/forge/delivered-sizes.py", "scripts/delivered-sizes.py", DELIVERED_SIZES)

    def test_light_step(self):
        check("scripts/forge/light-step.py", "scripts/light-step.py", LIGHT_STEP)

    def test_rule_text(self):
        check("scripts/forge/rule_text.py", "scripts/rule_text.py")

    def test_rules_arrived(self):
        check("scripts/forge/rules-arrived.py", "scripts/rules-arrived.py", RULES_ARRIVED)

    def test_rules_for(self):
        check("scripts/forge/rules-for.py", "scripts/rules-for.py", RULES_FOR)


class HooksTest(unittest.TestCase):
    maxDiff = None

    def test_light_task(self):
        check(".claude/hooks/forge/light_task.py", "hooks/light_task.py", LIGHT_TASK)

    def test_runner_guard(self):
        check(".claude/hooks/forge/runner-guard.py", "hooks/runner-guard.py", RUNNER_GUARD)

    def test_rules_check(self):
        check(*RULES_CHECK_FILE, RULES_CHECK)

    def test_rules_inject(self):
        check(".claude/hooks/forge/rules-inject.py", "hooks/rules-inject.py", RULES_INJECT)

    def test_the_files_are_executable_as_in_forge(self):
        for name in ("light_task", "runner-guard", "rules-check", "rules-inject"):
            with self.subTest(name):
                self.assertEqual(os.access(os.path.join(PLUGIN, "hooks", f"{name}.py"), os.X_OK),
                                 os.access(forge_file(f".claude/hooks/forge/{name}.py"), os.X_OK))


class TestsTest(unittest.TestCase):
    """The tests are ported too (P1)."""
    maxDiff = None

    def test_rules_check(self):
        check(*CHECK_TEST, TEST_RULES_CHECK)

    def test_rules_inject(self):
        check(*INJECT_TEST, TEST_RULES_INJECT)

    def test_runner_guard(self):
        check(*GUARD_TEST, TEST_RUNNER_GUARD)

    def test_agents_md(self):
        check("tests/scripts/forge/test_agents_md.py", "../tests/test_agents_md.py", TEST_AGENTS_MD)

    def test_delivered_sizes(self):
        check("tests/scripts/forge/test_delivered_sizes.py", "../tests/test_delivered_sizes.py", TEST_DELIVERED_SIZES)

    def test_fix_close(self):
        check(*FIX_CLOSE_TEST, TEST_FIX_CLOSE)

    def test_light_close(self):
        check("tests/scripts/forge/test_light_close.py", "../tests/test_light_close.py", TEST_LIGHT_CLOSE)

    def test_verify_close(self):
        check(*VERIFY_CLOSE_TEST, TEST_VERIFY_CLOSE)

    def test_light_step(self):
        check(*LIGHT_STEP_TEST, TEST_LIGHT_STEP)

    def test_rule_form(self):
        check(*RULE_FORM_TEST, TEST_RULE_FORM)

    def test_rules_for(self):
        check("tests/scripts/forge/test_rules_for.py", "../tests/test_rules_for.py", TEST_RULES_FOR)


class PluginFormTest(ProjectCase):
    """What the plugin form adds: Soliton's own agents and runners by their full names, silence without `.claude/soliton/`,
    the project of `project_root.py`, the plugin's step files, and real paths in what is printed."""
    PAGE = "# a\n**Status**: {}\n**Request**: clear \u2014 the ticket names the file\n**Way**: light\n**Base**: none\n\n## Files\n- src/a.ts (new) \u2014 x\n"

    def setUp(self):
        super().setUp()
        self.state = os.path.join(os.path.dirname(self.project), "state")
        self.write("constitution.md", "## 2. A\n\n### 2.1 X\n\n- RULE-LINE\n")

    def light(self, status="Open"):
        subprocess.run(["git", "-C", self.project, "symbolic-ref", "HEAD", "refs/heads/spec/001-a"], check=True)
        self.write("specs/001-a/light-plan.md", self.PAGE.format(status))

    def inject(self, mode, cwd=None, **payload):
        done = self.run_file("hooks/rules-inject.py", *mode.split(), cwd=cwd, SOLITON_RULES_STATE=self.state,
                             payload={"session_id": "s", "cwd": cwd or self.project, **payload})
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)["hookSpecificOutput"]["additionalContext"] if done.stdout else ""

    def rules_of(self, agent, prompt="Change src/a.ts", cwd=None):
        self.inject("record", cwd, tool_use_id=agent, tool_input={"subagent_type": agent, "prompt": prompt})
        return self.inject("part 1", cwd, agent_type=agent, agent_id=agent)

    def edit(self, path="src/a.ts", cwd=None, project=None, **more):
        cwd = cwd or self.project
        return self.run_file("hooks/runner-guard.py", cwd=cwd, **({"CLAUDE_PROJECT_DIR": project} if project else {}), payload={
            "tool_name": "Write", "tool_input": {"file_path": os.path.join(cwd, path)}, "cwd": cwd, **more})

    def test_which_of_solitons_agents_get_the_rules_is_forges_rule_on_their_files(self):
        hook = load("hooks", "rules-inject")
        folder = os.path.join(PLUGIN, "agents")
        for name in os.listdir(folder):
            self.write(f".claude/agents/{name}", read(os.path.join(folder, name)))
        names = {name[:-len(".md")] for name in os.listdir(folder)}
        # The first five are not judged by their tools; an independent reviewer judges by the request alone (V8).
        never = {"tech-writer-opus", "phase-runner", "phase-runner-opus", "phase-runner-haiku", "scout", "independent-reviewer",
                 "independent-reviewer-opus"}
        self.assertEqual({name for name in names - never if hook.takes_rules(self.project, name)}, names & set(hook.SOLITONS))
        self.assertEqual({name for name in hook.SOLITONS if name not in names and f"agents/{name}.md" not in THIS_PLAN}, set())
        for name in names:
            self.assertEqual(hook.takes_rules(self.project, f"soliton:{name}"), name in hook.SOLITONS, name)
        self.assertEqual({name for name in hook.SOLITONS if hook.reviews(f"soliton:{name}")},
                         {"architect", "architect-lens", "qa-engineer", "code-reviewer", "security-reviewer", "spec-reviewer", "spec-reviewer-opus"})

    def test_solitons_engineer_gets_the_rules_and_a_runner_none(self):
        self.assertEqual(self.rules_of("soliton:engineer"), "", "no project of Soliton's")
        self.mark()
        self.assertIn("RULE-LINE", self.rules_of("soliton:engineer"))
        for agent in ("soliton:phase-runner", "soliton:tech-writer", "soliton:independent-reviewer", "soliton:nobody", "engineer"):
            self.assertEqual(self.rules_of(agent), "", agent)

    def test_a_path_of_the_plugin_in_a_prompt_is_no_file_of_the_project(self):
        module = load("scripts", "rules-for")
        with mock.patch.object(module, "PLUGIN", "/home/a b/soliton"):
            prompt = 'Run `python3 "/home/a b/soliton/scripts/project-docs.py" index`, then read /home/a b/soliton/lib/x.py and src/a.ts'
            self.assertEqual(module.code_files(prompt, self.project), ["src/a.ts"])

    def test_a_lens_gets_the_rules_of_the_files_that_the_spec_folder_names(self):
        self.mark()
        self.write("constitution.md", "## 2. A\n\n### 2.1 X\n\nApplies to: `api/**`\n\n- API-LINE\n\n### 2.2 Y\n\nApplies to: `web/**`\n\n- WEB-LINE\n")
        self.write("specs/001-a/plan.md", "### File Impact\n\n| T1 | `api/a.ts` |\n")
        for agent in ("soliton:architect-lens", "soliton:qa-engineer", "soliton:spec-reviewer-opus"):
            said = self.rules_of(agent, "Independent gate reviewer. Gate: plan-gate. Feature: specs/001-a.\ne.g. `web/dates.ts:3`")
            self.assertEqual(("API-LINE" in said, "WEB-LINE" in said), (True, False), agent)

    def test_the_rules_reach_an_agent_that_starts_in_the_source_repository(self):
        self.mark()
        self.write(".claude/project-config.json", '{"SOURCE_ROOT": "client"}')
        client = os.path.join(self.project, "client")
        subprocess.run(["git", "init", "-q", client], check=True)
        self.assertIn("RULE-LINE", self.rules_of("soliton:engineer", cwd=client))

    def test_each_runner_is_refused_with_the_real_path_and_only_in_a_project_of_solitons(self):
        guard = load("hooks", "runner-guard")
        self.assertEqual(set(guard.RUNNERS), {f"soliton:{name[:-3]}" for name in os.listdir(os.path.join(PLUGIN, "agents"))
                                             if name.startswith("phase-runner")})
        for agent in guard.RUNNERS:
            self.assertEqual(self.edit(agent_id="a", agent_type=agent).returncode, 0, "no project of Soliton's")
        self.mark()
        for agent in guard.RUNNERS:
            done = self.edit(agent_id="a", agent_type=agent)
            self.assertEqual(done.returncode, 2, agent)
            self.assertIn(f"`{PLUGIN}/lib/_agent-assignment.md`", done.stderr)
            self.assertNotIn("<PLUGIN>", done.stderr)
        for agent in ("runner", "phase-runner", "soliton:engineer"):
            self.assertEqual(self.edit(agent_id="a", agent_type=agent).returncode, 0, agent)

    def test_the_guard_of_a_light_task_needs_the_mark_and_knows_the_wrapper(self):
        self.light()
        self.assertEqual(self.edit().returncode, 0)
        self.mark()
        self.assertEqual(self.edit().returncode, 2)
        self.write(".claude/project-config.json", '{"SOURCE_ROOT": "client"}')
        client = os.path.join(self.project, "client")
        subprocess.run(["git", "init", "-q", client], check=True)
        for project in (None, client, self.project):
            self.assertEqual(self.edit(cwd=client, project=project).returncode, 2, project)
        commit = {"tool_name": "Bash", "tool_input": {"command": "git commit -m x"}, "cwd": client}
        self.write("client/a.ts", "x\n")
        done = self.run_file("hooks/task-review-guard.py", cwd=client, payload=commit)
        self.assertEqual((done.returncode, "light-guard: commit refused, client/a.ts" in done.stderr), (2, True), done.stderr)
        self.assertEqual(self.run_file("hooks/task-review-guard.py", cwd=client, payload=commit, SOLITON_RUNNER_GUARD="0").returncode, 0)

    def test_after_a_compaction_only_the_main_session_is_told(self):
        self.mark()
        self.light("Approved by user (2026-01-01)")
        compact = {"hook_event_name": "SessionStart", "source": "compact"}
        self.assertIn(f'python3 \\"{PLUGIN}/scripts/light-step.py\\" rules specs/001-a',
                      self.run_file("hooks/rules-check.py", payload=compact, cwd=os.path.join(self.project, "src")).stdout)
        self.assertEqual(self.run_file("hooks/rules-check.py", payload={**compact, "agent_id": "a"}).stdout, "")

    def test_the_file_of_rules_holds_the_plugins_step_files_with_its_real_path(self):
        self.mark()
        self.light()
        self.write(".claude/project-config.json", '{"SOURCE_ROOT": "client"}')
        subprocess.run(["git", "init", "-q", os.path.join(self.project, "client")], check=True)
        done = self.run_file("scripts/light-step.py", "rules", "specs/001-a", cwd=os.path.join(self.project, "src"))
        self.assertEqual(done.returncode, 0, done.stderr)
        rules = read(os.path.join(self.project, ".claude", ".gate-logs", "001-a-rules.md"))
        self.assertIn("RULE-LINE", rules)
        self.assertIn(f"{PLUGIN}/scripts/", rules)
        self.assertNotIn("<PLUGIN>", rules)
        for title in ("## Implementer Rules", "## Existing types", "# In the source repository", "## Isolation"):
            self.assertIn(title, rules)
        self.assertIn(f"The other steps stand in `{PLUGIN}/lib/_source-repo.md`.", rules)

    def test_the_scripts_take_the_project_the_command_runs_in(self):
        self.mark()
        src = os.path.join(self.project, "src")
        self.write("CLAUDE.md", "# P\n")
        self.write("AGENTS.md", "Rule.\n")
        self.write(".claude/project-config.json", "{}\n")
        self.assertEqual(self.run_file("scripts/agents-md.py", cwd=src).stdout, "AGENTS.md -> CLAUDE.md: @AGENTS.md\n")
        self.assertIn("RULE-LINE", self.run_file("scripts/rules-for.py", "section", "2.1", cwd=src).stdout)
        transcript = self.write("t.jsonl", json.dumps({"type": "user", "message": {"content": "### 2.1 X\n- RULE-LINE"}}))
        self.assertEqual(self.run_file("scripts/rules-arrived.py", transcript, "--section", "2.1", cwd=src).returncode, 0)

    def test_the_check_of_the_form_reads_the_plugins_template(self):
        self.mark()
        said = self.run_file("scripts/rules-for.py", "check").stdout
        self.assertIn("2.2 File Organization", said, "a numbered section of the template that this constitution lacks")


if __name__ == "__main__":
    unittest.main()
