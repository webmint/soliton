"""The scripts of the plugin, its two ported hooks, and their tests are Forge's after the rules of the port
(plans/003-first-skills.md, sections 5 and 7): the departures of each file stand here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, forge_file, port, read

QUALITY_PROFILE = [
    Departure("P4", "names it and Forge ignores it", "names it and Soliton ignores it"),
    Departure("P4", "misspelled Forge key", "misspelled Soliton key"),
    Departure("P4", "project's own and Forge ignores it", "project's own and Soliton ignores it"),
    Departure("P4", "The keys Forge reads", "The keys Soliton reads"),
    Departure("P4", "(Forge commands, agents,", "(Soliton skills, agents,"),
    Departure("P4", "a key Forge does not read", "a key Soliton does not read"),
    Departure("P4", "The Forge default audit gate", "The Soliton default audit gate"),
    Departure("P4", "not read by Forge:", "not read by Soliton:"),
    # An invention (plan 019); the script that reads the key has its departures in `tests/test_port_spec_scripts.py`.
    Departure("019-4", """\
never refuses.
AUDIT_GATE_OPTIONAL = {
    "blockingIssues": dict,
    "mode": str,
""", """\
never refuses.
# `countFrom` is the hash of a commit: the specs that it reaches are not counted (`/soliton:setup` proposes it in a
# project that has finished specs already).
AUDIT_GATE_OPTIONAL = {
    "blockingIssues": dict,
    "mode": str,
    "countFrom": str,
"""),
    Departure("019-4", """\
{', '.join(AUDIT_GATE_MODES)}")
""", """\
{', '.join(AUDIT_GATE_MODES)}")
        # A branch moves on with every merge, so nothing would ever count.
        start = gate.get("countFrom")
        if isinstance(start, str) and start and not re.fullmatch(r"[0-9a-fA-F]{7,64}", start):
            problems.append("auditGate.countFrom: must be the hash of a commit, not a branch or a tag")
"""),
    # A command of the project's binding names a script through the variable that ratchet.py sets.
    Departure("P6", "run in the wrapper root, so\n    `<PLUGIN>/scripts/...` resolves; a command that runs a product tool "
              "changes into the source root itself\n",
              "run in the wrapper root, with\n    `CLAUDE_PLUGIN_ROOT` set, so `$CLAUDE_PLUGIN_ROOT/scripts/...` resolves; "
              "a command that runs a\n    product tool changes into the source root itself\n"),
    # The project comes from the finder; the consumers are files of the plugin.
    Departure("P6", "import git_read  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402  (sibling module; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("P6", "# This file sits in <project>/scripts/forge/, so the project root is three levels up.\n"
              "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n",
              "# The project this command runs in, and the plugin's folder, which holds the harness files.\n"
              "REPO = project_root.find_project()\n"
              "HARNESS = os.path.dirname(project_root.SCRIPTS)\n"),
    Departure("P6", "# The harness scripts directory (relative to the repository root):",
              "# The harness scripts directory (relative to the plugin's folder):"),
    Departure("P6", "os.path.relpath(os.path.dirname(os.path.abspath(__file__)), REPO)",
              "os.path.relpath(project_root.SCRIPTS, HARNESS)"),
    Departure("P6", "the same paths on every project)", "paths in the plugin's folder)"),
    Departure("P6", '        "<PLUGIN>/', '        "', 84),
    Departure("P6", "def check_consumers(profile: dict, repo: str = REPO,",
              "def check_consumers(profile: dict, repo: str = HARNESS,"),
    Departure("P6", "check_consumers(profile, repo=repo)", "check_consumers(profile)"),
    # What is printed has the real path, what goes into the binding the bare name.
    Departure("P5", 'MISSING = f"no .claude/{BINDING_NAME}; run python3 "<PLUGIN>/scripts/quality_profile.py" init"',
              "MISSING = f'no .claude/{BINDING_NAME}; run python3 \"{project_root.SCRIPTS}/quality_profile.py\" init'"),
    Departure("P5", '"python3 "<PLUGIN>/scripts/quality_profile.py" validate"', '"quality_profile.py validate"'),
    # A checklist of the plugin in the binding (plan 009, section 7).
    Departure("EM2", "# enforcementMap: where the rule table is and where its `lint:` and `gate:` references must resolve.\n",
              "# enforcementMap: where the rule table is and where its `lint:` and `gate:` references must resolve. An entry of\n"
              "# `gateFiles` that begins with `$CLAUDE_PLUGIN_ROOT/` names files of the plugin (`gate_glob`).\n"),
    Departure("EM2", "\n\ndef _validate_enforcement_map(", """

PLUGIN_ENTRY = "$CLAUDE_PLUGIN_ROOT/"


def gate_glob(repo: str, entry: str) -> str:
    \"\"\"The glob of a `gateFiles` entry: the plugin's folder in place of `$CLAUDE_PLUGIN_ROOT`, else a path of the project.\"\"\"
    if entry.startswith(PLUGIN_ENTRY):
        return os.path.join(glob.escape(HARNESS), entry[len(PLUGIN_ENTRY):])
    return os.path.join(repo, entry)


def _validate_enforcement_map("""),
    Departure("EM2", """\
            elif not any(glob.glob(os.path.join(repo, p), recursive=True) for p in patterns):
                problems.append(f"enforcementMap.{key}: no pattern matches a file")
""", """\
            elif not any(glob.glob(gate_glob(repo, p) if key == "gateFiles" else os.path.join(repo, p), recursive=True)
                         for p in patterns):
                problems.append(f"enforcementMap.{key}: no pattern matches a file")
"""),
]

# The checklists have two parts, one in the plugin and one in the project (plan 009, section 7).
ENFORCEMENT_MAP = [
    Departure("EM1", """\
Every rule id the rules document declares""", """\
An entry of `gateFiles` that begins with `$CLAUDE_PLUGIN_ROOT/` names files of the plugin, every other one files of the
project. A checklist of the plugin is read together with the project's part of it,
`.claude/soliton/checklists/<name>.local.md`: its items (ids from 501) count too; an item that it marks `off:` does not
count, and with `**Gate**: off` in it nothing of that checklist does. Do not list the project's parts themselves: read
as files of the project, their `off:` lines would count as text.
Every rule id the rules document declares"""),
    Departure("EM1", '"gateFiles": ["<PLUGIN>/checklists/*.md", "<PLUGIN>/skills/review/SKILL.md"]}',
              '"gateFiles": ["$CLAUDE_PLUGIN_ROOT/checklists/*.md"]}'),
    Departure("EM1", """\
GATE_OFF = re.compile(r"(?mi)^\\*\\*Gate\\*\\*:\\s*off\\b")
""", """\
GATE_OFF = re.compile(r"(?mi)^\\*\\*Gate\\*\\*:\\s*off\\b")
# A line of a checklist that begins with an id: the id, its number, and whether the line takes the item out.
ITEM = re.compile(r"(?m)^- \\*\\*((?:(?:SG|BG|TR|TL)-|PG-[ASQ])(\\d+))\\*\\*(\\s+off:)?.*$")
FIRST_PROJECT_ID = 501


def read_gates(repo: str, entries: list[str]) -> str:
    \"\"\"Concatenate the text of the gate files, each checklist of the plugin joined with the project's part of it.

    An item that is off, by itself or with its gate, does not count, so its id goes from the other items' text too. Of
    the project's part only its own items count: the rest is the form's explanation and notes on general items.
    \"\"\"
    chunks: list[str] = []
    checklists: list[str] = []
    off: set[str] = set()
    for entry in entries:
        for path in sorted(glob.glob(quality_profile.gate_glob(repo, entry), recursive=True)):
            text = read_all(repo, [glob.escape(path)])
            folder, name = os.path.split(os.path.normpath(path))
            if folder != os.path.join(quality_profile.HARNESS, "checklists"):
                chunks.append(text)
                continue
            part = ""
            local = os.path.join(repo, ".claude", "soliton", "checklists", f"{os.path.splitext(name)[0]}.local.md")
            if os.path.isfile(local):
                with open(local, encoding="utf-8") as handle:
                    part = handle.read()
            own = [item for item in ITEM.finditer(part) if int(item.group(2)) >= FIRST_PROJECT_ID]
            items = [*ITEM.finditer(text), *own]
            if GATE_OFF.search(part):
                off.update(item.group(1) for item in items)
                continue
            taken_out = {item.group(1) for item in ITEM.finditer(part) if item.group(3)}
            off.update(item.group(1) for item in items if item.group(1) in taken_out)
            kept = ITEM.sub(lambda item: "" if item.group(1) in taken_out else item.group(), text)
            checklists += [kept, *(item.group() for item in own if item.group(1) not in taken_out)]
    joined = "\\n".join(checklists)
    if off:
        joined = re.sub(rf"(?<![\\w-])(?:{'|'.join(sorted(off))})(?!\\w)", "", joined)
    return "\\n".join([*chunks, joined])
"""),
    # V11 of plan 018: the shared parts are the plugin's step files, and the map names a skill as a file of the plugin.
    Departure("V11", "a command of `.claude/commands/frg/` counts with the shared parts beside it",
              "a skill of the plugin counts with the plugin's step files"),
    Departure("V11", """\
    if any(entry.startswith(".claude/commands/frg/") for entry in gates):
        gates = gates + ["<PLUGIN>/lib/_*.md"]
""", """\
    if any(entry.startswith(quality_profile.PLUGIN_ENTRY + "skills/") for entry in gates):
        gates = gates + [quality_profile.PLUGIN_ENTRY + "lib/_*.md"]
"""),
    Departure("EM1", 'read_all(repo, gates),', 'read_gates(repo, gates),'),
]

GATE = [
    Departure("P4", "FORGE_", "SOLITON_", 17),
    Departure("P4", "forge-gate-slots", "soliton-gate-slots", 4),
    Departure("P6", "<project> (the directory that holds <PLUGIN>/scripts/)", "<project> (the one project_root.py finds)"),
    Departure("P6", "# <project> is the directory that holds <PLUGIN>/scripts/, so logs",
              "# <project> is the one project_root.py finds, so logs"),
    Departure("P6", 'project_root="$(cd "$(dirname "$0")/../.." && pwd)"',
              'project_root="$(python3 "$(dirname "$0")/project_root.py")" || exit 2'),
    Departure("P5", 'echo "usage: "<PLUGIN>/scripts/gate.sh" <name>', 'echo "usage: \\"$(cd "$(dirname "$0")" && pwd)/gate.sh\\" <name>'),
    Departure("P6", 'python3 "$project_root/scripts/forge/code-state.py" snapshot',
              'python3 "$(dirname "$0")/code-state.py" --project "$project_root" snapshot'),
]

# ratchet.py runs commands of the project's binding, which name a script of the plugin through this variable.
RATCHET = [
    Departure("P6", "import quality_profile  # noqa: E402\n",
              "import project_root  # noqa: E402\nimport quality_profile  # noqa: E402\n"),
    Departure("P6", """Run one of the profile's commands from the repo root; return its non-empty stdout lines.""",
              """Run one of the profile's commands from the repo root, with the plugin's folder in `CLAUDE_PLUGIN_ROOT`; return
    its non-empty stdout lines."""),
    Departure("P6", 'errors="replace", timeout=COMMAND_TIMEOUT_SECONDS, check=False)',
              'errors="replace", timeout=COMMAND_TIMEOUT_SECONDS, check=False,\n'
              '                            env={**os.environ, "CLAUDE_PLUGIN_ROOT": os.path.dirname(project_root.SCRIPTS)})'),
    Departure("P5", 'print(f"{name}={count} (no baseline) MISSING: run `python3 "<PLUGIN>/scripts/ratchet.py" update {name}`")',
              "print(f'{name}={count} (no baseline) MISSING: run `python3 \"{project_root.SCRIPTS}/ratchet.py\" update {name}`')"),
    Departure("P5", 'print(f"{name}={count} (baseline {baseline}, delta {delta}) LOWER: commit it with '
              '`python3 "<PLUGIN>/scripts/ratchet.py" update {name}`")',
              "print(f'{name}={count} (baseline {baseline}, delta {delta}) LOWER: commit it with "
              "`python3 \"{project_root.SCRIPTS}/ratchet.py\" update {name}`')"),
]

# A plan that was approved under Forge keeps its record.
CANONICAL_SOURCES = [
    Departure("section 7", "(`(/soliton:plan HARD GATE,`, or `(/plan HARD GATE,` before 1.64.0)",
              "(`(/soliton:plan HARD GATE,`; under Forge `(/frg:plan HARD GATE,`, or `(/plan HARD GATE,` before Forge 1.64.0)"),
    Departure("section 7", "(?:soliton:)?plan HARD GATE,", "(?:frg:|soliton:)?plan HARD GATE,"),
]

# Its usage lines are there to be copied into the binding.
COUNT_TOOLS = [Departure("P6", "<PLUGIN>/scripts/", "$CLAUDE_PLUGIN_ROOT/scripts/", 14)]

TASK_REVIEW = [Departure("P6", "the marker of the project this script is in", "the marker of the project the command runs in")]

WIP_COMMITS = [
    Departure("P4", "nor Forge's own records", "nor Soliton's own records"),
    Departure("P4", "A subject as Forge writes it", "A subject as Soliton writes it"),
    Departure("P4", "FORGE_WORK", "SOLITON_WORK", 2),
    Departure("P4", "Forge's commits on the base branch", "Soliton's commits on the base branch"),
    Departure("P4", "one made before 1.67.0", "one made before Forge 1.67.0"),
    Departure("P4", "a marker written before 1.73.1", "a marker written before Forge 1.73.1"),
    Departure("P4", "that Forge itself writes", "that Soliton itself writes"),
    Departure("P4", "FORGE_RECORDS", "SOLITON_RECORDS", 2),
    Departure("P4", "refs/forge/squash/", "refs/soliton/squash/", 2),
    Departure("P4", "forge rollback ", "soliton rollback ", 2),
    Departure("P6", "(default: the one this script is in)", "(default: the one the command runs in)"),
    # A squash commit is written down (plan 017, section 7).
    Departure("P4", "`forge/squashed`", "`soliton/squashed`"),
    Departure("P4", '"forge", "squashed"', '"soliton", "squashed"'),
    Departure("P4", "By that Forge knows its own commits", "By that Soliton knows its own commits"),
    Departure("P4", "that Forge did not make for this feature", "that Soliton did not make for this feature", 3),
    Departure("P4", "and more that Forge made for it", "and more that Soliton made for it"),
    Departure("P4", "only what Forge writes itself", "only what Soliton writes itself"),
    Departure("P4", "change nothing but Forge's records", "change nothing but Soliton's records"),
    Departure("P4", "Documents, Forge's records, what a rebase", "Documents, Soliton's records, what a rebase"),
    # What the close of a fix lacks is printed with the real path, as `light-step.py` does.
    Departure("P5", "import git_read  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402  (sibling module; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("P5", '"`python3 "<PLUGIN>/scripts/wip-commits.py" claim --user <the files>`"',
              "f'`python3 \"{project_root.SCRIPTS}/wip-commits.py\" claim --user <the files>`'"),
    Departure("P5", """review = 'the code review (`_implement-pipeline.md`, "Code Review"), which ends with `python3 "<PLUGIN>/scripts/task-review.py" """,
              """review = f'the code review (`_implement-pipeline.md`, "Code Review"), which ends with `python3 "{project_root.SCRIPTS}/task-review.py" """),
    Departure("P5", """\
"second review (`_code-review.md`, \\"Warning\\"), once the checks have passed: `python3 "<PLUGIN>/scripts/task-review.py" repair`. "
""", """\
f'second review (`_code-review.md`, "Warning"), once the checks have passed: `python3 "{project_root.SCRIPTS}/task-review.py" repair`. '
"""),
    # VD: row 019-10 of plans/019-roles-and-tickets.md, an invention: no squash after a verify that did not pass.
    Departure("VD", 'that `verification.md` saw. Nothing without that file: only an APPROVED verify, which writes it, '
              'makes a spec Complete, and\n    `/soliton:finalize` stops at any other status. Nothing once the '
              'feature was squashed: what comes later ',
              'that `verification.md` saw. What its verdict says is not asked here: a later verify that does not '
              'pass leaves the spec Complete, so\n    `/soliton:finalize` reads the verdict itself, before it calls '
              'this. Nothing without that file. Nothing once the feature was\n    squashed: what comes later '),
]

# `--help` prints the description.
NEW_EXPORTS = [
    Departure("P5", "import quality_profile  # noqa: E402\n",
              "import project_root  # noqa: E402\nimport quality_profile  # noqa: E402\n"),
    Departure("P5", "argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)",
              'argparse.ArgumentParser(description=__doc__.replace("<PLUGIN>", os.path.dirname(project_root.SCRIPTS)),\n'
              "                                     formatter_class=argparse.RawDescriptionHelpFormatter)"),
]

COMMENT_LINT = [
    Departure("P4", "a Forge document", "a Soliton document", 2),
    Departure("P4", "# A Forge document", "# A Soliton document"),
    Departure("P4", "The first Forge document", "The first Soliton document"),
    Departure("P4", "FORGE_DOC", "SOLITON_DOC", 2),
    Departure("P4", "forge_id(", "soliton_id(", 3),
    Departure("P4", "forge_doc_citation(", "soliton_doc_citation(", 3),
]

WAVE_PREFLIGHT = [
    Departure("P4", '"forge/user-files"', '"soliton/user-files"'),
]

# What a hook needs to find the project and Soliton's mark in it, and the plugin's scripts.
FINDER = ('\nsys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))\n'
          "import project_root  # noqa: E402\n")

TASK_REVIEW_GUARD = [
    Departure("P4", "matcher Bash, Forge-owned", "matcher Bash, Soliton-owned"),
    Departure("P4", "FORGE_REVIEW_GUARD", "SOLITON_REVIEW_GUARD", 3),
    Departure("P4", "FORGE_RUNNER_GUARD", "SOLITON_RUNNER_GUARD", 2),
    Departure("section 7", "The marker is looked up in the git top level of the command's working directory, then in "
              "CLAUDE_PROJECT_DIR. When neither holds",
              "The marker is looked up in the project of the command's working directory (`project_root.py`), then in that of "
              "CLAUDE_PROJECT_DIR. A project without `.claude/soliton/` does not count; without one that counts, the hook "
              "allows. When none holds"),
    Departure("section 7", "import re\nimport subprocess\nimport sys\n",
              "import re\nimport shutil\nimport subprocess\nimport sys\n" + FINDER),
    Departure("section 7", """\
from forge_config import project_config  # noqa: E402  (sibling modules; path set above)
""", """\
from soliton_config import project_config, project_folder  # noqa: E402  (sibling modules; path set above)
"""),
    Departure("section 7", "\nVALUE = r", '\nSCRIPT = os.path.join(project_root.SCRIPTS, "task-review.py")\nVALUE = r'),
    Departure("section 7", """\
    project = os.path.realpath(env.get("CLAUDE_PROJECT_DIR") or cwd)
    lacks = missing_yes(project)
""", """\
    project = project_folder(env, cwd)
    lacks = missing_yes(project) if project else ""
"""),
    Departure("section 7", """\
    top = subprocess.run(["git", "-C", cwd, "rev-parse", "--show-toplevel"], capture_output=True, text=True, timeout=5)
    roots = [top.stdout.strip()] if top.returncode == 0 and top.stdout.strip() else []
    roots += [env["CLAUDE_PROJECT_DIR"]] if env.get("CLAUDE_PROJECT_DIR") else []
    roots = roots or [cwd]
""", """\
    starts = [cwd] + ([env["CLAUDE_PROJECT_DIR"]] if env.get("CLAUDE_PROJECT_DIR") else [])
    roots = [r for r in map(project_root.find_project, starts) if os.path.isdir(os.path.join(r, ".claude", "soliton"))]
    if not roots or not os.path.isfile(SCRIPT) or not shutil.which("git"):
        return 0, ""
"""),
    Departure("section 7", """\
        if any(os.path.isfile(os.path.join(r, "scripts", "forge", "task-review.py")) for r in roots):
            return 2, "task-review-guard: commit refused, no .claude/wip.md: the task's review cannot be checked"
        return 0, ""
""", """\
        return 2, "task-review-guard: commit refused, no .claude/wip.md: the task's review cannot be checked"
"""),
    Departure("section 7", """\
    script = os.path.join(project, "scripts", "forge", "task-review.py")
    if not os.path.isfile(script):
        return 0, ""
""", ""),
    Departure("section 7", '[sys.executable, script, "check"', '[sys.executable, SCRIPT, "check"'),
]

CONTEXT_GUARD = [
    Departure("P4", "PostToolBatch hook, Forge-owned", "PostToolBatch hook, Soliton-owned"),
    Departure("P4", "FORGE_", "SOLITON_", 8),
    Departure("P4", "near Forge's window", "near Soliton's window"),
    Departure("P4", "Forge finds no compaction window", "Soliton finds no compaction window", 2),
    Departure("section 7", "and Claude Code compacts a subagent by itself.\n",
              "and Claude Code compacts a subagent by itself.\n\nSilent in a project without `.claude/soliton/`. The project is the\n"
              "one of CLAUDE_PROJECT_DIR, else that of the call's working directory.\n"),
    Departure("section 7", "from light_task import open_page  # noqa: E402  (sibling module; path set above)\n",
              "from light_task import open_page  # noqa: E402  (sibling module; path set above)\n"
              'sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))\n'
              "import project_root  # noqa: E402\n"),
    Departure("section 7", """\
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
""", """\
    project_dir = os.environ.get("CLAUDE_PROJECT_DIR") or project_root.find_project()
"""),
    # `--report` runs through Bash, which has no CLAUDE_PROJECT_DIR: the settings are those of the project whose transcript it reads.
    Departure("section 7", 'project = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()\n',
              'project = os.environ.get("CLAUDE_PROJECT_DIR") or project_root.find_project()\n'),
    Departure("P4", "in an /soliton:implement ", "in a /soliton:implement "),
    Departure("P5", """\
            "step c, \\"Context health\\" in <PLUGIN>/lib/_multi-task-continuation.md."
            % (k, stop // 1000))
""", """\
            "step c, \\"Context health\\" in %s/lib/_multi-task-continuation.md."
            % (k, stop // 1000, os.path.dirname(project_root.SCRIPTS)))
"""),
    Departure("section 7", """\
    if payload.get("agent_id") or payload.get("hook_event_name") == "SessionStart":
        return
""", """\
    if payload.get("agent_id") or payload.get("hook_event_name") == "SessionStart":
        return
    project = project_root.find_project(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd"))
    if not os.path.isdir(os.path.join(project, ".claude", "soliton")):
        return
"""),
    Departure("section 7", '    project = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()\n', ""),
]

# In Forge a test stands in tests/scripts/forge/, four levels below the top, and the scripts in scripts/forge/.
PLACE = [
    Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))",
              "REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))"),
    Departure("P2", 'SCRIPTS = os.path.join(REPO, "scripts", "forge")', 'SCRIPTS = os.path.join(REPO, "plugin", "scripts")'),
]
RUN = Departure("P2", "discover -s tests/scripts/forge -v", "discover -s tests -t . -v")

TEST_QUALITY_PROFILE = PLACE + [
    RUN,
    Departure("P4", "test_a_key_forge_does_not_know", "test_a_key_soliton_does_not_know"),
    Departure("P4", "not read by Forge: sourceRepo", "not read by Soliton: sourceRepo"),
    Departure("P4", "test_a_misspelled_forge_key", "test_a_misspelled_soliton_key"),
    Departure("P4", "a harness that Forge does not ship", "a harness that Soliton does not ship"),
    Departure("P5", '"python3 "<PLUGIN>/scripts/quality_profile.py" validate"', '"validate with: quality_profile.py validate"'),
    Departure("P6", "One test runs the check on this repository.", "One test runs the check on the plugin."),
    Departure("P6", "import quality_profile  # noqa: E402\n",
              "import project_root  # noqa: E402\nimport quality_profile  # noqa: E402\n\n"
              "from tests.port_rules import NOT_PORTED, THIS_PLAN  # noqa: E402\n"),
    Departure("P6", 'BINDING = "`.claude/quality-profile.json`"\n',
              'BINDING = "`.claude/quality-profile.json`"\nPLUGIN = os.path.join(REPO, "plugin")\n'),
    Departure("P6", '"""The module sits in <project>/scripts/forge/; the binding is <project>/.claude/quality-profile.json."""',
              '"""The module sits in the plugin; the binding is <project>/.claude/quality-profile.json."""'),
    Departure("P6", "    def test_the_project_root_is_three_levels_above_the_module(self) -> None:\n"
              "        self.assertEqual(os.path.realpath(quality_profile.REPO), os.path.realpath(REPO))\n",
              "    def test_the_project_is_the_one_the_finder_gives_and_the_harness_is_the_plugin(self) -> None:\n"
              "        self.assertEqual(quality_profile.REPO, project_root.find_project())\n"
              "        self.assertEqual(os.path.realpath(quality_profile.HARNESS), os.path.realpath(PLUGIN))\n"),
    Departure("P6", 'HARNESS_SCRIPTS, "scripts/forge")', 'HARNESS_SCRIPTS, "scripts")'),
    Departure("P6", "def test_this_repository_holds(", "def test_the_plugin_holds("),
    Departure("P6", 'for f in files if f.startswith(".claude/")}', 'for f in files if f.endswith(".md")}'),
    Departure("P6", "with open(os.path.join(REPO, rel)", "with open(os.path.join(PLUGIN, rel)"),
    Departure("P6", 'rel = "<PLUGIN>/lib/_plan-checks.md"\n', 'rel = "lib/_plan-checks.md"\n'),
    # What is on the list of P11 may be missing.
    Departure("P11", "\n\nclass RepoCase(", "\n\n"
              "def waits(target: str) -> bool:\n"
              '    """Whether a file of the plugin is not there yet and the list of what is to be ported says so."""\n'
              "    return (target in NOT_PORTED or target in THIS_PLAN) and not os.path.isfile(os.path.join(PLUGIN, target))\n"
              "\n\nclass RepoCase("),
    Departure("P11", "        # Missing consumer files are skipped (generated agents); the commands and the template are always shipped.\n",
              "        # Missing consumer files are skipped; a skill or step file is shipped, or on the list of what is to be ported.\n"),
    Departure("P11", "if not os.path.isfile(os.path.join(REPO, f)))",
              "if not os.path.isfile(os.path.join(PLUGIN, f)) and not waits(f))"),
    Departure("P11", "    def test_the_existing_types_rule_reads",
              '    @unittest.skipIf(waits("lib/_plan-checks.md"), "not ported yet")\n    def test_the_existing_types_rule_reads'),
    Departure("P11", '("check-decision-records.py",),\n    )\n',
              '("check-decision-records.py",),\n    )\n'
              '    CALLS = tuple(call for call in CALLS if not waits(f"scripts/{call[0]}"))\n'),
]

TEST_GATE = [
    Departure("P2", "bash tests/scripts/test_gate.sh", "bash tests/test_gate.sh"),
    Departure("P2", 'REPO="$(cd "$(dirname "$0")/../.." && pwd)"', 'REPO="$(cd "$(dirname "$0")/.." && pwd)"'),
    Departure("P4", "FORGE_", "SOLITON_", 45),
    # The script that reads the code is always there; the repository of this test has no commit.
    Departure("P6", "without the script that reads it, the code is unknown, with the reason", "in a repository without a commit the code is unknown, with the reason"),
    Departure("P6", 'grep -q "^9-.*code-state.py"', 'grep -q "^9-.*HEAD"'),
    Departure("P4", "forge-gate-slots", "soliton-gate-slots", 2),
    # The finder gives the real path; on macOS the temporary folder stands behind a link. Without the exit a failed
    # mktemp would leave the caller's folder in WORK, and the trap removes WORK.
    Departure("P6", 'WORK="$(mktemp -d)"\n', 'WORK="$(mktemp -d)" && WORK="$(cd "$WORK" && pwd -P)" || exit 1\n'),
    # The gate stands outside the project it works on.
    Departure("P6", 'mkdir -p scripts/forge && cp "$REPO/scripts/forge/gate.sh" <PLUGIN>/scripts/\n'
              'GATE="$WORK/scripts/forge/gate.sh"', 'GATE="$REPO/plugin/scripts/gate.sh"'),
    # No plan row: the case looks for its command among all processes of the machine, so two runs at once (two worktrees)
    # found each other's. Each run has a sleep time of its own.
    Departure("several worktrees", 'SOLITON_GATE_SLOT_DIR="$stale" SOLITON_GATE_HEAVY=1 SOLITON_GATE_QOS=none "$GATE" '
              'stopped -- bash -c "sleep 7341 & sleep 7342; wait"',
              'nap=$((7000 + $$))\nSOLITON_GATE_SLOT_DIR="$stale" SOLITON_GATE_HEAVY=1 SOLITON_GATE_QOS=none "$GATE" '
              'stopped -- bash -c "sleep $nap.1 & sleep $nap.2; wait"'),
    Departure("several worktrees", 'pgrep -f "sleep 734[12]"', 'pgrep -f "sleep $nap[.][12]"'),
]

# The one line that a script prints when there is no binding, with the real path (P5).
MISSING = Departure("P5", """run python3 "<PLUGIN>/scripts/quality_profile.py" init\\n")""",
                    """run python3 \\"" + SCRIPTS + "/quality_profile.py\\" init\\n")""")


def script(name):
    """The departure of a test that names one script by its path."""
    return Departure("P2", f'os.path.join(REPO, "scripts", "forge", "{name}")', f'os.path.join(REPO, "plugin", "scripts", "{name}")')


TEST_CANONICAL_SOURCES = PLACE + [
    RUN,
    Departure("P5", """run python3 "<PLUGIN>/scripts/quality_profile.py" init"))""",
              """run python3 \\"" + SCRIPTS + "/quality_profile.py\\" init"))"""),
    # The case is about a plan approved under Forge; the one for this plugin's own record stands in test_plugin_form.py.
    Departure("section 7", "(/soliton:plan HARD GATE, 2026-12-17)", "(/frg:plan HARD GATE, 2026-12-17)"),
]

TEST_NEW_EXPORTS = PLACE + [RUN, MISSING]

TEST_ENFORCEMENT_MAP = PLACE + [
    RUN, MISSING,
    Departure("009-3", "import shutil\nimport sys\n", "import shutil\nimport subprocess\nimport sys\n"),
    # V11 of plan 018: the skill and its step file are the plugin's.
    Departure("V11", "test_a_named_forge_command_counts_with_the_parts_it_reads", "test_a_named_skill_counts_with_the_step_files_it_reads"),
    Departure("V11", """\
        \"\"\"Forge moves steps from a command into a part; the project's map names the command.\"\"\"
        self.write("<PLUGIN>/skills/look/SKILL.md", "Read _part.md")
        self.write("<PLUGIN>/lib/_part.md", "PHASE 4: Moved Check")
""", """\
        \"\"\"Soliton moves steps from a skill into a step file; the project's map names the skill.\"\"\"
        self.addCleanup(setattr, quality_profile, "HARNESS", quality_profile.HARNESS)
        quality_profile.HARNESS = os.path.join(self.repo, "a [plugin]")
        self.write("a [plugin]/skills/look/SKILL.md", "Read _part.md")
        self.write("a [plugin]/lib/_part.md", "PHASE 4: Moved Check")
"""),
    Departure("V11", '(["<PLUGIN>/skills/look/SKILL.md"], False)', '(["$CLAUDE_PLUGIN_ROOT/skills/look/SKILL.md"], False)'),
]

TEST_TASK_REVIEW = [
    PLACE[0], script("task-review.py"),
    Departure("P2", 'os.path.join(REPO, ".claude", "hooks", "forge", "task-review-guard.py")',
              'os.path.join(REPO, "plugin", "hooks", "task-review-guard.py")'),
    Departure("P4", "FORGE_REVIEW_GUARD", "SOLITON_REVIEW_GUARD", 2),
    # The guard runs the plugin's own script, and it acts in a project with Soliton's mark.
    Departure("section 7", '        os.makedirs(os.path.join(self.repo, "scripts", "forge"))\n'
              '        for name in ("task-review.py", "git_read.py", "quality_profile.py"):\n'
              '            shutil.copy(os.path.join(os.path.dirname(SCRIPT), name), os.path.join(self.repo, "scripts", "forge", name))\n',
              '        os.makedirs(os.path.join(self.repo, ".claude", "soliton"))\n'),
    Departure("section 7", '        os.remove(os.path.join(self.repo, "scripts", "forge", "task-review.py"))\n        os.remove(self.wip)\n'
              '        self.assertEqual(self.decide(COMPLETE), (0, ""))\n',
              '        os.remove(self.wip)\n        with mock.patch.object(guard, "SCRIPT", os.path.join(self.repo, "gone.py")):\n'
              '            self.assertEqual(self.decide(COMPLETE), (0, ""))\n'),
    Departure("section 7", "from contextlib import redirect_stderr, redirect_stdout\n",
              "from contextlib import redirect_stderr, redirect_stdout\nfrom unittest import mock\n"),
]

TEST_WIP_COMMITS = [
    PLACE[0], RUN, script("wip-commits.py"),
    Departure("P4", "refs/forge", "refs/soliton", 12),
    Departure("P4", "forge rollback ", "soliton rollback "),
    Departure("P2", 'os.path.join(REPO, "scripts", "forge", "task-review.py")', 'os.path.join(REPO, "plugin", "scripts", "task-review.py")'),
]

TEST_COMMENT_LINT = [
    PLACE[0], RUN, script("comment_lint.py"),
    Departure("P4", "test_forge_document_with", "test_soliton_document_with"),
    Departure("P4", "cites a Forge document", "cites a Soliton document"),
]

TEST_WAVE_PREFLIGHT = PLACE + [
    Departure("P2", "discover -s tests/scripts/forge -p 'test_wave_preflight.py' -v",
              "discover -s tests -t . -p 'test_wave_preflight.py' -v"),
]

TEST_CONTEXT_GUARD = [
    Departure("P2", "discover -s tests/hooks -v", "discover -s tests -t . -v"),
    Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))",
              "REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))"),
    Departure("P2", 'os.path.join(REPO, ".claude", "hooks", "forge", "context-guard.py")',
              'os.path.join(REPO, "plugin", "hooks", "context-guard.py")'),
    Departure("P4", "FORGE_", "SOLITON_", 28),
    Departure("P4", "Forge finds no compaction window", "Soliton finds no compaction window"),
    # The hook acts in a project with Soliton's mark.
    Departure("section 7", "class ContextGuardTest(unittest.TestCase):\n",
              "class ContextGuardTest(unittest.TestCase):\n"
              "    def setUp(self):\n"
              "        self.project = tempfile.mkdtemp()\n"
              "        self.addCleanup(shutil.rmtree, self.project)\n"
              '        os.makedirs(os.path.join(self.project, ".claude", "soliton"))\n\n'),
    Departure("P2", 'os.path.join(os.path.dirname(HOOK), "settings-hooks.json")', 'os.path.join(os.path.dirname(HOOK), "hooks.json")'),
    Departure("section 7", '        os.makedirs(os.path.join(empty, ".claude"))\n', '        os.makedirs(os.path.join(empty, ".claude", "soliton"))\n'),
    Departure("section 7", "        proc = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True)\n",
              "        proc = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True,\n"
              "                              env=dict(os.environ, CLAUDE_PROJECT_DIR=self.project))\n", 2),
    Departure("section 7", "        self.addCleanup(shutil.rmtree, root)\n",
              "        self.addCleanup(shutil.rmtree, root)\n"
              '        os.makedirs(os.path.join(root, ".claude", "soliton"))\n'),
    Departure("section 7", """\
        self.assertIn("for this project only", told(450_000))
        os.makedirs(os.path.join(root, ".claude"))
""", """\
        self.assertIn("for this project only", told(450_000))
"""),
    Departure("section 7", "        self.addCleanup(shutil.rmtree, home)\n        os.makedirs(os.path.join(root, \".claude\"))\n",
              "        self.addCleanup(shutil.rmtree, home)\n"),
    Departure("003-8", """\
CLEAN = dict(SOLITON_CONTEXT_WINDOW=None, SOLITON_CONTEXT_WARN=None, SOLITON_CONTEXT_STOP=None)
""", """\
CLEAN = dict(SOLITON_CONTEXT_WINDOW=None, SOLITON_CONTEXT_WARN=None, SOLITON_CONTEXT_STOP=None)
# Two of the rows that a compaction writes.
BOUNDARY = {"type": "system", "subtype": "compact_boundary", "isSidechain": False, "content": "Conversation compacted"}
SUMMARY = {"type": "user", "isCompactSummary": True, "message": {"content": "This session is being continued"}}
"""),
]

# The cases of test_source_root.py that wait for a script (P11) -> the scripts they run.
SOURCE_ROOT_WAITS = {}


def without(source, ported, case):
    """The departure that leaves a test method of the Forge file `source` out of the file `ported`."""
    text = port(read(forge_file(source)), ported)
    method = re.search(rf"\n    def {case}\(.*?\n(?=\n+(?:    def |class |if __name__))", text, re.S)
    return Departure("P11", method.group(), "")


def own_cases(ported, mark):
    """The departure that adds the plugin's own classes at the end of a ported test, after the comment `mark`. None may
    take the name of a class before it, because it would replace that one."""
    end = '\n\nif __name__ == "__main__":'
    before, comment, own = read(os.path.join(PLUGIN, ported)).partition(f"\n\n# {mark}\n")
    if not comment:
        raise AssertionError(f"{ported}: the comment {mark!r} before the plugin's own cases is gone")
    own = own.partition(end)[0]
    names = [re.findall(r"^(?:class|def) (\w+)", part, re.M) for part in (before, own)]
    if set(names[0]) & set(names[1]):
        raise AssertionError(f"{ported}: a name is there twice: {set(names[0]) & set(names[1])}")
    return Departure(mark, end, comment + own + end)


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_git_read(self):
        check("scripts/forge/git_read.py", "scripts/git_read.py")

    def test_quality_profile(self):
        check("scripts/forge/quality_profile.py", "scripts/quality_profile.py", QUALITY_PROFILE)

    def test_gate(self):
        check("scripts/forge/gate.sh", "scripts/gate.sh", GATE)

    def test_ratchet(self):
        check("scripts/forge/ratchet.py", "scripts/ratchet.py", RATCHET)

    def test_check_canonical_sources(self):
        check("scripts/forge/check-canonical-sources.py", "scripts/check-canonical-sources.py", CANONICAL_SOURCES)

    def test_count_tools(self):
        check("scripts/forge/count-tools.py", "scripts/count-tools.py", COUNT_TOOLS)

    def test_task_review(self):
        check("scripts/forge/task-review.py", "scripts/task-review.py", TASK_REVIEW)

    def test_wip_commits(self):
        check("scripts/forge/wip-commits.py", "scripts/wip-commits.py", WIP_COMMITS)

    def test_new_exports(self):
        check("scripts/forge/new-exports.py", "scripts/new-exports.py", NEW_EXPORTS)

    def test_comment_lint(self):
        check("scripts/forge/comment_lint.py", "scripts/comment_lint.py", COMMENT_LINT)

    def test_wave_preflight(self):
        check("scripts/forge/wave-preflight.py", "scripts/wave-preflight.py", WAVE_PREFLIGHT)

    def test_check_enforcement_map(self):
        check("scripts/forge/check-enforcement-map.py", "scripts/check-enforcement-map.py", ENFORCEMENT_MAP)

    def test_a_script_that_forge_ships_executable_is_executable(self):
        for name in os.listdir(os.path.join(PLUGIN, "scripts")):
            forge = forge_file(f"scripts/forge/{name}")
            if os.path.isfile(forge):
                with self.subTest(name):
                    self.assertEqual(os.access(os.path.join(PLUGIN, "scripts", name), os.X_OK), os.access(forge, os.X_OK))


class HooksTest(unittest.TestCase):
    maxDiff = None

    def test_task_review_guard(self):
        check(".claude/hooks/forge/task-review-guard.py", "hooks/task-review-guard.py", TASK_REVIEW_GUARD)

    def test_context_guard(self):
        check(".claude/hooks/forge/context-guard.py", "hooks/context-guard.py", CONTEXT_GUARD)


class TestsTest(unittest.TestCase):
    """The tests of the scripts are ported too (P1)."""

    def test_git_read(self):
        check("tests/scripts/forge/test_git_read.py", "../tests/test_git_read.py", PLACE)

    def test_quality_profile(self):
        check("tests/scripts/forge/test_quality_profile.py", "../tests/test_quality_profile.py",
              TEST_QUALITY_PROFILE + [own_cases("../tests/test_quality_profile.py", "A checklist of the plugin (009-3)")])

    def test_ratchet(self):
        check("tests/scripts/forge/test_ratchet.py", "../tests/test_ratchet.py", PLACE + [RUN])

    def test_check_canonical_sources(self):
        check("tests/scripts/forge/test_check_canonical_sources.py", "../tests/test_check_canonical_sources.py",
              TEST_CANONICAL_SOURCES)

    def test_count_tools(self):
        check("tests/scripts/forge/test_count_tools.py", "../tests/test_count_tools.py", PLACE + [RUN])

    def test_task_review(self):
        check("tests/scripts/forge/test_task_review.py", "../tests/test_task_review.py", TEST_TASK_REVIEW)

    def test_wip_commits(self):
        check("tests/scripts/forge/test_wip_commits.py", "../tests/test_wip_commits.py", TEST_WIP_COMMITS)

    def test_new_exports(self):
        check("tests/scripts/forge/test_new_exports.py", "../tests/test_new_exports.py", TEST_NEW_EXPORTS)

    def test_comment_lint(self):
        check("tests/scripts/forge/test_comment_lint.py", "../tests/test_comment_lint.py", TEST_COMMENT_LINT)

    def test_comment_lint_languages(self):
        check("tests/scripts/forge/test_comment_lint_languages.py", "../tests/test_comment_lint_languages.py",
              [PLACE[0], RUN, script("comment_lint.py")])

    def test_wave_preflight(self):
        check("tests/scripts/forge/test_wave_preflight.py", "../tests/test_wave_preflight.py", TEST_WAVE_PREFLIGHT)

    def test_check_enforcement_map(self):
        ported = "../tests/test_check_enforcement_map.py"
        check("tests/scripts/forge/test_check_enforcement_map.py", ported,
              TEST_ENFORCEMENT_MAP + [own_cases(ported, "The two parts of a checklist (009-3)")])

    def test_context_guard(self):
        # The cases of 003-8 are Soliton's own and stand at the end of the class. They are taken as they are, but none may
        # take the name of a ported case, because it would replace that one.
        end = '\n\nif __name__ == "__main__":'
        ported, mark, own = read(os.path.join(PLUGIN, "../tests/test_context_guard.py")).partition(
            "\n    # After a compaction (003-8)\n")
        self.assertTrue(mark, "the comment before the cases of 003-8 is gone")
        own = own.partition(end)[0]
        names = [re.findall(r"^    def (\w+)", part, re.M) for part in (ported, own)]
        self.assertEqual(set(names[0]) & set(names[1]), set())
        check("tests/hooks/test_context_guard.py", "../tests/test_context_guard.py",
              TEST_CONTEXT_GUARD + [Departure("003-8", end, mark + own + end)])

    def test_gate(self):
        check("tests/scripts/test_gate.sh", "../tests/test_gate.sh", TEST_GATE)

    def test_source_root(self):
        source, ported = "tests/scripts/forge/test_source_root.py", "../tests/test_source_root.py"
        waiting = [without(source, ported, case) for case in SOURCE_ROOT_WAITS]
        check(source, ported, PLACE + [RUN] + waiting)

    def test_no_case_waits_for_scripts_that_are_there(self):
        there = [case for case, scripts in SOURCE_ROOT_WAITS.items()
                 if all(os.path.isfile(os.path.join(PLUGIN, "scripts", name)) for name in scripts)]
        self.assertEqual(there, [], "its scripts are ported by now: take the case over from Forge and remove the entry")


if __name__ == "__main__":
    unittest.main()
