"""The rules of the port (plans/003-first-skills.md, section 5) as a helper for the tests; it is no test itself.

A ported file is Forge's file after the common replacements of P2 to P5 and the departures its plan lists. Nothing else
may differ, and `check` holds the port to that, byte for byte.

**A new ported file.** Give it a test in the test file of its item, with its departures beside it:

    from tests.port_rules import Departure, check

    IMPLEMENT = [Departure("I3", "`<AGENT>` the task's agent;", "`<AGENT>` the task's agent, launched as 3.1 says;")]

    class ImplementTest(unittest.TestCase):
        def test_the_skill_is_forges_command(self):
            check(".claude/commands/frg/implement.md", "skills/implement/SKILL.md", IMPLEMENT)

- The first path is relative to the Forge snapshot, the second to `plugin/` (a ported test: `../tests/<file>`).
- The path of the ported file decides its form. In `skills/<name>/SKILL.md` and `agents/<name>.md` the plugin's folder
  is `${CLAUDE_PLUGIN_ROOT}`, in every other file `<PLUGIN>`. A skill gets the frontmatter of P3 when Forge's command
  has none; every other Markdown file but an agent loses the one it has.
- A departure is (id, old text, new text, how often the old text occurs, 1 unless said). Departures apply in their
  order, each to the text the ones before it left, and **after** the common replacements: write the old text as it
  reads then, `/soliton:fix` and not `/frg:fix`. To add text, repeat its neighbour in the old and the new text.
- Not replaced, because the plan wants every place listed: the word "Forge" and `FORGE_`, `forge/`, `forge-` (P4); a
  path that is printed or written into a project file (P5: by now it reads `<PLUGIN>/...`, in a command with quotes,
  which breaks a string of a script until its departure is there); a path with a folder before it, such as
  `<project>/scripts/forge/`; a model's placeholder (P14).
- A command that is cut in parts (P8): `check_parts`. A text made of pieces of a Forge file, or a template divided
  between a base and a preset: `port` gives the text of a piece after the replacements, and the test compares it.

**A reference to something not ported** (P11) needs a line in `NOT_PORTED`, or `tests/test_repo.py` fails. Whoever
ports the target removes the line. What plan 003 brings stands in `THIS_PLAN` and may exist or not; 003-7 empties it.
"""
import difflib
import os
import re
from typing import NamedTuple

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORGE = os.path.join(REPO, "reference", "forge-1.73.1")
PLUGIN = os.path.join(REPO, "plugin")

# P14: tier -> the one id of it that may stand under plugin/. A new version: change it here, run the tests, change every
# place they name.
MODELS = {
    "think": "claude-opus-5-6",
    "do": "claude-sonnet-5-6",
    "verify": "claude-sonnet-5-6",
    "light": "claude-haiku-5-5",
}

# P5: the line of a skill that reads a step file or runs a script, and the one of an agent that opens a checklist.
SKILL_LINE = ("`<PLUGIN>` in the step files, the checklists and the further parts of this skill is "
              "`${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of "
              "the project, a commit message or a report, write neither, only the file's name.")
AGENT_LINE = "`<PLUGIN>` in a file of this plugin is `${CLAUDE_PLUGIN_ROOT}`."

# P11: a target the ported files name -> the skill, or the block of the brief, that brings it. A file is named by its
# path in the plugin, a section of Forge's CLAUDE.md as the texts name it.
NOT_PORTED = {
    "skills/audit/SKILL.md": "audit",
    "skills/breakdown/SKILL.md": "breakdown",
    "skills/conduct/SKILL.md": "conduct",
    "skills/constitute/SKILL.md": "constitute",
    "skills/decompose/SKILL.md": "decompose",
    "skills/finalize/SKILL.md": "finalize",
    "skills/fix/SKILL.md": "fix",
    "skills/onboard/SKILL.md": "onboard",
    "skills/plan/SKILL.md": "plan",
    "skills/refresh-docs/SKILL.md": "refresh-docs",
    "skills/research/SKILL.md": "research",
    "skills/review/SKILL.md": "review",
    "skills/review-pr/SKILL.md": "review-pr",
    "skills/setup-wizard/SKILL.md": "setup-wizard",
    "skills/specify/SKILL.md": "specify",
    "skills/verify/SKILL.md": "verify",
    "lib/_approval.md": "specify",
    "lib/_autonomous-mode.md": "conduct",
    "lib/_decompose-parts.md": "research",
    "lib/_fix-change.md": "fix",
    "lib/_independent-gate.md": "specify",
    "lib/_intent-check.md": "specify",
    "lib/_project-docs.md": "fix",
    "lib/_specify-checks.md": "specify",
    "checklists/spec-gate.md": "specify, or block 6",
    "checklists/plan-gate.md": "plan, or block 6",
    "checklists/breakdown-gate.md": "breakdown, or block 6",
    "scripts/audit-gate.py": "specify",
    "scripts/audit-register.py": "audit",
    "scripts/check-decision-records.py": "review, finalize",
    "scripts/check-enforcement-map.py": "constitute",
    "scripts/check-task-evidence.py": "review, finalize",
    "scripts/hub-files.py": "plan",
    "scripts/nested-pending.py": "conduct",
    "scripts/project-docs.py": "fix",
    "scripts/spec_lint.py": "specify",
    'CLAUDE.md → "After a Compaction"': "block 6",
    'CLAUDE.md → "Commit Convention"': "block 6",
    'CLAUDE.md → "Talking to the User"': "block 6",
}

# P11: the targets that plan 003 brings itself -> the item.
THIS_PLAN = {
    "skills/implement/SKILL.md": "003-7",
    "skills/report-bug/SKILL.md": "003-6",
    "agents/code-reviewer.md": "003-7",
    "layers/code-review.md": "003-7",
    "lib/_context-maintenance.md": "003-4",
    "lib/_implement-pipeline.md": "003-4",
    "lib/_multi-task-continuation.md": "003-4",
    "lib/_plan-checks.md": "003-4",
    "lib/_recovery.md": "003-4",
    "lib/_session-rules.md": "003-4",
    "lib/_source-repo.md": "003-4",
    "lib/_writing.md": "003-4",
    "lib/storage-rules.md": "003-4",
    "checklists/task-review.md": "003-4",
    "checklists/test-lens.md": "003-4",
    "scripts/project_root.py": "003-2",
    "scripts/git_read.py": "003-2",
    "scripts/quality_profile.py": "003-2",
    "scripts/gate.sh": "003-2",
    "scripts/ratchet.py": "003-3",
    "scripts/check-canonical-sources.py": "003-3",
    "scripts/count-tools.py": "003-3",
    "scripts/task-review.py": "003-3",
    "scripts/wip-commits.py": "003-3",
    "scripts/new-exports.py": "003-3",
    "scripts/comment_lint.py": "003-3",
    "scripts/wave-preflight.py": "003-3",
    "hooks/task-review-guard.py": "003-3",
    "hooks/context-guard.py": "003-3",
    "hooks/allow-plugin-read.py": "003-3",
}

# P2 to P5 in their order. "\0" is the plugin's folder until the form of the file is known.
_NOT_IN_A_PATH = r"(?<![\w>/$.-])"
COMMON = [
    ("P2", _NOT_IN_A_PATH + r"\.claude/commands/frg/([a-z-]+)\.md", "\0/skills/\\1/SKILL.md"),
    ("P2", _NOT_IN_A_PATH + r"\.claude/commands/_", "\0/lib/_"),
    ("P2", _NOT_IN_A_PATH + r"\.claude/storage-rules\.md", "\0/lib/storage-rules.md"),
    ("P2", _NOT_IN_A_PATH + r"scripts/forge/", "\0/scripts/"),
    ("P2", _NOT_IN_A_PATH + r"\.claude/hooks/forge/", "\0/hooks/"),
    ("P2", _NOT_IN_A_PATH + r"\.claude/checklists/", "\0/checklists/"),
    ("P2", _NOT_IN_A_PATH + r"\.claude/templates/agents/([a-z-]+)\.template\.md", "\0/agents/\\1.md"),
    ("P5", r"\bpython3(\s+)(\0/[\w/-]+\.py)\b", r'python3\1"\2"'),
    ("P5", r"(\0/scripts/gate\.sh)(?= [^`\n]*-- )", r'"\1"'),
    ("P4", r"(?<![\w/])frg/([a-z-]+)\.md", r"/soliton:\1"),
    ("P4", r"\bfrg:", "soliton:"),
]


class Departure(NamedTuple):
    id: str
    old: str
    new: str
    times: int = 1


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def port(text, ported, departures=()):
    """Forge's text as it has to stand in the file `ported`: the replacements for its form, then the departures."""
    skill = os.path.basename(ported) == "SKILL.md"
    agent = os.path.basename(os.path.dirname(ported)) == "agents"
    if ported.endswith(".md") and not skill and not agent:
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    for _rule, old, new in COMMON:
        text = re.sub(old, new, text)
    text = text.replace("\0", "${CLAUDE_PLUGIN_ROOT}" if skill or agent else "<PLUGIN>")
    if skill and not text.startswith("---\n"):
        title = re.match(r"# /soliton:[a-z-]+ — (.+)\n", text)
        if not title:
            raise AssertionError(f"{ported}: no title `# /frg:<name> — <title>` in Forge's text to describe it by (P3)")
        text = f"---\ndescription: {title.group(1)}\n---\n\n{text}"
    for departure in departures:
        found = text.count(departure.old) if departure.old else 0
        if found != departure.times:
            raise AssertionError(f"{ported}: departure {departure.id}: its old text occurs {found} times, not "
                                 f"{departure.times}: {departure.old!r}")
        text = text.replace(departure.old, departure.new)
    return text


def check(source, ported, departures=()):
    """Fail unless `ported` is the Forge file `source` after the common replacements and the departures."""
    check_parts(source, [(None, ported, departures)])


def check_parts(source, parts):
    """Fail unless the parts together are the Forge file (P8).

    A part is (its first line, ported, departures), in the order of the file; the first line of the first part is None.
    Each part is Forge's text from its first line, a heading, to the first line of the next part, so nothing can be left
    out between two of them. The line that says to read the next part is a departure of the part that has it.
    """
    text = read(os.path.join(FORGE, source))
    starts = [0]
    for heading, ported, _departures in parts[1:]:
        found = [match.start() for match in re.finditer(rf"^{re.escape(heading)}$", text, re.M)]
        if len(found) != 1 or found[0] <= starts[-1]:
            raise AssertionError(f"{ported}: its first line has to stand once in {source}, after the part before it: "
                                 f"{heading!r}")
        starts += found
    for (_heading, ported, departures), start, end in zip(parts, starts, starts[1:] + [len(text)]):
        path = os.path.join(PLUGIN, ported)
        if not os.path.isfile(path):
            raise AssertionError(f"{ported}: missing, it has to hold {source}")
        expected, actual = port(text[start:end], ported, departures), read(path)
        if actual != expected:
            diff = list(difflib.unified_diff(expected.splitlines(True), actual.splitlines(True), n=0))[2:42]
            raise AssertionError(f"{ported} differs from {source} as the rules port it (-), here (+):\n" +
                                 "\n".join(map(repr, diff)))
