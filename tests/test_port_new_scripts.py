"""The two scripts that are new in Forge 1.81.0, and their tests, are Forge's after the rules of the port
(plans/003-first-skills.md, section 5): the departures of each file stand here (plans/017-forge-1.81.md, section 7).

Run: python3 -m unittest discover -s tests -t .
"""
import os
import subprocess
import unittest

from tests.port_rules import PLUGIN, Departure, check, forge_file
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import PLACE, RUN, own_cases, script

THIS_PROJECT = Departure("P6", "default: the project this script is in", "default: the project the command runs in")

# U6: a task's agent is one of the plugin's or the project's own, and it may have a layer.
AGENTS = '''def agent_of(text: str) -> Agent:
    """`soliton:engineer (Layer: backend)`: the agent and its layer."""
    layer = re.search(r"(?i)\\(\\s*Layer:([^()]*)\\)", text.replace("`", "").replace("**", ""))
    return Agent(plain(text), layer.group(1).strip() if layer else "")


def names(folder: str, ending: str) -> List[str]:
    """What stands before `ending` in the names of the files of a folder; [] when there is no such folder."""
    return sorted(name[:-len(ending)] for name in os.listdir(folder) if name.endswith(ending)) if os.path.isdir(folder) else []


def check_agents(report: Report, tasks: Dict[int, Task], project: str) -> None:
    """Whether each task's agent exists as the intro of `_agent-assignment.md` says."""
    own, plugins = names(os.path.join(project, ".claude", "agents"), ".md"), names(os.path.join(quality_profile.HARNESS, "agents"), ".md")
    layers = names(os.path.join(project, ".claude", "soliton", "agents"), ".local.md")
    takes = {"soliton:engineer": [name for name in layers if name not in ("code-review", "testing")],
             "soliton:qa-engineer": [name for name in layers if name == "testing"]}
    rules = os.path.join(project, "CLAUDE.md")
    listed = section(spec_lint._read_text(rules), "Available Agents") if os.path.isfile(rules) else ""
    for number, task in sorted(tasks.items()):
        agent, layer = agent_of(task.fields.get("agent", ""))
        short = agent[len("soliton:"):] if agent.startswith("soliton:") else None
        if not agent:
            report.fail("agents", f"{label(number)} names no agent")
        elif short is None and agent not in own:
            report.fail("agents", f"{label(number)} names the agent `{agent}`, which has no file in .claude/agents/")
        elif short is not None and short not in plugins:
            report.fail("agents", f"{label(number)} names the agent `{agent}`, which Soliton does not have")
        elif short in NO_TASKS:
            report.fail("agents", f"{label(number)} names the agent `{agent}`, which gets no task")
        elif short in ONLY_WHEN_LISTED and not listed.strip():
            report.unsure("agents", f"{label(number)} names the agent `{agent}`: CLAUDE.md has no list under \\"Available Agents\\"")
        elif short in ONLY_WHEN_LISTED and not re.search(rf"(?<![\\w:-]){agent}(?![\\w-])", listed):
            report.fail("agents", f"{label(number)} names the agent `{agent}`, which CLAUDE.md does not name under \\"Available Agents\\"")
        elif layer and agent not in takes:
            report.fail("agents", f"{label(number)} gives `{agent}` the layer `{layer}`, but only {' and '.join(f'`{name}`' for name in takes)} take one")
        elif layer and layer not in takes[agent]:
            report.fail("agents", f"{label(number)} gives `{agent}` the layer `{layer}`, which is no layer for it in .claude/soliton/agents/")
        elif not layer and takes.get(agent):
            report.fail("agents", f"{label(number)} gives `{agent}` no layer, and the project has {', '.join(f'`{name}`' for name in takes[agent])}")
'''
CHECK_BREAKDOWN = [
    THIS_PROJECT,
    Departure("U6", "  agents        every task's agent has a file in `.claude/agents/`\n", """\
  agents        every task's agent exists as the intro of `<PLUGIN>/lib/_agent-assignment.md` says: one of the plugin's, with its
                prefix (some only when `CLAUDE.md` names them), or one of the project's own, with a file in `.claude/agents/`;
                an engineer and a test engineer name a layer when the project has one for them, and only a layer that is there
"""),
    Departure("U6", "TASK_FILES = 3  #", """\
# Agents of the plugin that a project has only when its CLAUDE.md names them under "Available Agents".
ONLY_WHEN_LISTED = ("architect", "performance-analyst", "api-designer", "design-auditor")
# Those that get no task, by the same intro.
NO_TASKS = ("phase-runner", "phase-runner-opus", "phase-runner-haiku", "scout", "spec-reviewer", "spec-reviewer-opus")
TASK_FILES = 3  #"""),
    Departure("U6", "class Task(NamedTuple):\n", """\
class Agent(NamedTuple):
    name: str
    layer: str  # "": none

    def __str__(self) -> str:
        return f"{self.name} (Layer: {self.layer})" if self.layer else self.name


class Task(NamedTuple):
"""),
    Departure("U6", """\
        if "agent" in row and plain(row["agent"]) != plain(task.fields.get("agent", "")):
            report.fail("index", f"{label(number)}: agent `{plain(row['agent'])}` in the index, `{plain(task.fields.get('agent', ''))}` in the task file")
""", """\
        if "agent" in row and agent_of(row["agent"]) != agent_of(task.fields.get("agent", "")):
            report.fail("index", f"{label(number)}: agent `{agent_of(row['agent'])}` in the index, `{agent_of(task.fields.get('agent', ''))}` in the task file")
"""),
    Departure("U6", '''\
def check_agents(report: Report, tasks: Dict[int, Task], project: str) -> None:
    folder = os.path.join(project, ".claude", "agents")
    if not os.path.isdir(folder):
        report.unsure("agents", "there is no .claude/agents/ folder")
        return
    for number, task in sorted(tasks.items()):
        agent = plain(task.fields.get("agent", ""))
        if not agent:
            report.fail("agents", f"{label(number)} names no agent")
        elif not os.path.isfile(os.path.join(folder, f"{agent}.md")):
            report.fail("agents", f"{label(number)} names the agent `{agent}`, which has no file in .claude/agents/")
        else:
            with open(os.path.join(folder, f"{agent}.md"), encoding="utf-8", errors="replace") as handle:
                if handle.read().startswith("---\\n# Forge-owned"):
                    report.fail("agents", f"{label(number)} names the agent `{agent}`, which is Forge's own and changes no code")
''', AGENTS),
]

CODE_STATE = [
    THIS_PROJECT,
    Departure("P4", "Forge's own folders", "Soliton's own folders"),
    Departure("P4", "what Forge itself writes", "what Soliton itself writes"),
    Departure("P4", "that are Forge's records there", "that are Soliton's records there"),
    Departure("P4", "everything but Forge's records", "everything but Soliton's records"),
    # The plugin's scripts are not in the project.
    Departure("V12", "without documents (`docs/`,\n      `*.md`), Forge's scripts and the ratchets' baseline.",
              "without documents (`docs/`,\n      `*.md`) and the ratchets' baseline."),
    Departure("V12", "without documents, Forge's scripts and the ratchets' baseline", "without documents and the ratchets' baseline"),
    Departure("V12", '*(["docs", "scripts/forge"] if', '*(["docs"] if'),
]


# V16: a plugin has neither installer nor `update.sh`, so setup calls it.
CLAUDE_VERSION = [
    Departure("P4", "older than Forge supports", "older than Soliton supports"),
    Departure("V16", "Called by install.sh and update.sh.", "Called by /soliton:setup."),
    Departure("V16", 'README.md, "Requirements", states the same number', "the plugin's README.md states the same number"),
    # V18: Soliton's guard watches the agents itself, whatever Claude Code does.
    Departure("V18", "the oldest version Forge supports: in autonomous mode a runner may then hand back while an agent it started still works. Update it",
              "the oldest version Soliton supports. Update it"),
]
REVIEW_REQUEST = [
    Departure("P4", "(Forge-owned)", "(Soliton-owned)"),
    Departure("P4", "to which Forge writes each of them", "to which Soliton writes each of them"),
]


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_check_breakdown(self):
        check("scripts/forge/check-breakdown.py", "scripts/check-breakdown.py", CHECK_BREAKDOWN)

    def test_code_state(self):
        check("scripts/forge/code-state.py", "scripts/code-state.py", CODE_STATE)


    def test_claude_version(self):
        check("tools/claude-version.sh", "scripts/claude-version.sh", CLAUDE_VERSION)

    def test_review_request(self):
        check("scripts/forge/review-request.py", "scripts/review-request.py", REVIEW_REQUEST)

    def test_the_two_of_1_88_0_are_executable_as_in_forge(self):
        for source, ported in (("tools/claude-version.sh", "claude-version.sh"), ("scripts/forge/review-request.py", "review-request.py")):
            with self.subTest(ported):
                self.assertEqual(os.access(os.path.join(PLUGIN, "scripts", ported), os.X_OK), os.access(forge_file(source), os.X_OK))


class TestsTest(unittest.TestCase):
    maxDiff = None

    def test_check_breakdown(self):
        ported = "../tests/test_check_breakdown.py"
        check("tests/scripts/forge/test_check_breakdown.py", ported, [
            PLACE[0], RUN, script("check-breakdown.py"),
            # The plugin's agents have no file in the project that a mark could stand in: the own cases below hold it.
            Departure("U6", """\
    def test_an_agent_forge_owns_gets_no_task(self):
        self.write(".claude/agents/runner.md", "---\\n# Forge-owned: x\\nname: runner\\n---\\n")
        self.tasks({**self.sound(), 2: dict(criteria="AC-2", files=("src/b.ts",), agent="runner")})
        self.assert_only(1, "FAIL agents task 002 names the agent `runner`, which is Forge's own and changes no code")

""", ""),
            own_cases(ported, "The agents of the plugin and their layers (U6)")])

    def test_code_state(self):
        check("tests/scripts/forge/test_code_state.py", "../tests/test_code_state.py", [
            PLACE[0], RUN, script("code-state.py")._replace(times=2)])


    def test_claude_version(self):
        check("tests/tools/test_claude_version.py", "../tests/test_claude_version.py", [
            Departure("V16", "tools/claude-version.sh with", "plugin/scripts/claude-version.sh with"),
            Departure("P2", 'os.path.join(os.path.dirname(__file__), "..", "..")', 'os.path.join(os.path.dirname(__file__), "..")'),
            Departure("P2", 'os.path.join(REPO, "tools", "claude-version.sh")', 'os.path.join(REPO, "plugin", "scripts", "claude-version.sh")'),
            Departure("P2", 'read("tools", "claude-version.sh")', 'read("plugin", "scripts", "claude-version.sh")'),
            Departure("V16", """\
        self.assertIn("Claude Code %s or newer" % minimum, read("README.md"))
        self.assertIn("Claude Code %s or newer" % minimum, read("docs", "install-update-files.md"))
""", """\
        self.assertIn("Claude Code %s or newer" % minimum, read("plugin", "README.md"))
""")])

    def test_review_request(self):
        check("tests/scripts/forge/test_review_request.py", "../tests/test_review_request.py", [
            Departure("P2", "<PLUGIN>/scripts/review-request.py: the", "plugin/scripts/review-request.py: the"),
            Departure("P2", "python3 tests/scripts/forge/test_review_request.py", "python3 tests/test_review_request.py"),
            PLACE[0], script("review-request.py"), script("decomposition.py"),
            Departure("P2", 'os.path.join(REPO, ".claude", "commands", "_light-plan.md")', 'os.path.join(REPO, "plugin", "lib", "_light-plan.md")')])


class PluginFormTest(ProjectCase):
    """The project is the one the command runs in (P6)."""

    def test_check_breakdown_from_a_subfolder(self):
        self.write("specs/001-a/spec.md", "# A\n\n## Acceptance Criteria\n\n- [ ] **AC-1**: one\n")
        self.write("specs/001-a/tasks/README.md", "# Tasks\n\n## Task Index\n\n| # | Agent |\n|---|---|\n| 001 | soliton:engineer |\n"
                   "\n## Waves\n\n| Wave | Tasks |\n|---|---|\n| W1 | 001 |\n")
        self.write("specs/001-a/tasks/001-one.md", "# Task 001\n\n**Agent**: soliton:engineer\n**Depends on**: None\n**Spec criteria**: AC-1\n"
                   "**Review checkpoint**: No\n\n## Files\n\n| File |\n|---|\n| src/a.py |\n")
        done = self.run_file("scripts/check-breakdown.py", "specs/001-a", cwd=os.path.join(self.project, "src"))
        self.assertEqual((done.returncode, done.stdout, done.stderr), (
            0, "ok index criteria dependencies waves agents\nbreakdown-check: 0 failed, 0 cannot tell\n", ""))

    def test_code_state_from_a_subfolder(self):
        self.write("src/a.py", "x = 1\n")
        for args in (["add", "-A"], ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false",
                                     "commit", "-q", "-m", "one"]):
            subprocess.run(["git", "-C", self.project, *args], check=True, capture_output=True)
        src = os.path.join(self.project, "src")
        marked = self.run_file("scripts/code-state.py", "mark", "--base", "HEAD", cwd=src)
        self.assertEqual((marked.returncode, marked.stderr), (0, ""))
        report = self.write("specs/001-a/review.md", f"**Reviewed**: {marked.stdout}")
        self.assertTrue(self.run_file("scripts/code-state.py", "since", report, cwd=src).stdout.startswith("same: "))


if __name__ == "__main__":
    unittest.main()
