"""The rules of the port (plans/003-first-skills.md, section 5) as a helper for the tests; it is no test itself.

A ported file is Forge's file after the common replacements of P2 to P5 and the departures its plan lists. Nothing else
may differ, and `check` holds the port to that, byte for byte.

**A new ported file.** Give it a test in the test file of its item, with its departures beside it:

    from tests.port_rules import Departure, check

    IMPLEMENT = [Departure("I3", "`<AGENT>` the task's agent;", "`<AGENT>` the task's agent, launched as 3.1 says;")]

    class ImplementTest(unittest.TestCase):
        def test_the_skill_is_forges_command(self):
            check(".claude/commands/frg/implement.md", "skills/implement/SKILL.md", IMPLEMENT)

- The first path is relative to the Forge snapshot, the second to `plugin/` (a ported test: `../tests/<file>`). The
  snapshot is that of 1.85.0, or of 1.81.2 for a file in `STILL_BEFORE`: a test that reads a file of Forge itself asks
  `forge_file` for its path.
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
ports the target removes the line. What the plan in work brings itself stands in `THIS_PLAN` and may exist or not; the
last item of the plan empties it.
"""
import difflib
import os
import re
from typing import NamedTuple

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORGE = os.path.join(REPO, "reference", "forge-1.85.0")
# The version that plan 018 leaves.
FORGE_BEFORE = os.path.join(REPO, "reference", "forge-1.81.2")
PLUGIN = os.path.join(REPO, "plugin")

# P14: tier -> the one id of it that may stand under plugin/. A new version: change it here, run the tests, change every
# place they name.
MODELS = {
    "think": "claude-opus-5-6",
    "do": "claude-sonnet-5-6",
    "verify": "claude-sonnet-5-6",
    "light": "claude-haiku-5-5",
}

# P5: the line of a skill that reads a step file or runs a script, and the one of an agent
# that opens a checklist or another text of the plugin in which <PLUGIN> stands.
SKILL_LINE = ("`<PLUGIN>` in the step files, the checklists and the further parts of this skill is "
              "`${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of "
              "the project, a commit message or a report, write neither, only the file's name.")
AGENT_LINE = "`<PLUGIN>` in a file of this plugin is `${CLAUDE_PLUGIN_ROOT}`."

# GA1 to GA4 (plans/005-fix.md, section 7) and what later plans add to them: how an agent that runs checks calls them,
# named where it reads what to run.
GATE = '`"${CLAUDE_PLUGIN_ROOT}/scripts/gate.sh" <name> -- <command>`'

# P11: a target the ported files name -> the skill, or the block of the brief, that brings it, by its path in the plugin.
# Plans 014 and 015 emptied it: every command of Forge that the brief keeps is a skill.
# Sections of the general rules and of the project's CLAUDE.md: `general_sections` in tests/test_repo.py.
NOT_PORTED = {}

# P11: the targets that the plan in work brings itself -> the item. 003-7 and 017-5 emptied it.
THIS_PLAN = {
    "skills/light/SKILL.md": "018-2",
    "lib/_door.md": "018-2",
    "agents/spec-reviewer.md": "018-2",
    "agents/spec-reviewer-opus.md": "018-2",
    "skills/evaluate/SKILL.md": "018-3",
}

# Plan 018: Forge's files whose text in the plugin is still that of 1.81.2, and those new in 1.85.0 that the plugin does
# not have yet -> the row that brings them to 1.85.0. A row removes its lines; 018-4 empties the list and takes it out.
STILL_BEFORE = {
    **dict.fromkeys((
        ".claude/agents/runner.md",
        ".claude/agents/scout.md",
        ".claude/agents/spec-reviewer.md",
        ".claude/checklists/task-review.md",
        ".claude/checklists/test-lens.md",
        ".claude/commands/_agent-assignment.md",
        ".claude/commands/_code-review.md",
        ".claude/commands/_context-maintenance.md",
        ".claude/commands/_decompose-parts.md",
        ".claude/commands/_decompose-tracker.md",
        ".claude/commands/_door.md",
        ".claude/commands/_final-review.md",
        ".claude/commands/_fix-change.md",
        ".claude/commands/_fix-docs.md",
        ".claude/commands/_fix-findings.md",
        ".claude/commands/_implement-pipeline.md",
        ".claude/commands/_light-close.md",
        ".claude/commands/_light-plan.md",
        ".claude/commands/_multi-task-continuation.md",
        ".claude/commands/_project-docs.md",
        ".claude/commands/_recovery.md",
        ".claude/commands/_research-report.md",
        ".claude/commands/_review-after-pr.md",
        ".claude/commands/_review-pr-config.md",
        ".claude/commands/_review-report.md",
        ".claude/commands/_scout.md",
        ".claude/commands/_second-pass.md",
        ".claude/commands/_serious-defect.md",
        ".claude/commands/_source-repo.md",
        ".claude/commands/_task-forming.md",
        ".claude/commands/_test-rules.md",
        ".claude/commands/_writing.md",
        ".claude/commands/frg/decompose.md",
        ".claude/commands/frg/finalize.md",
        ".claude/commands/frg/fix.md",
        ".claude/commands/frg/implement.md",
        ".claude/commands/frg/light.md",
        ".claude/commands/frg/report-bug.md",
        ".claude/commands/frg/review-pr.md",
        ".claude/commands/frg/review.md",
        ".claude/commands/frg/verify.md",
        ".claude/hooks/forge/conductor-start.py",
        ".claude/hooks/forge/context-guard.py",
        ".claude/hooks/forge/settings-hooks.json",
        ".claude/rules/forge.md",
        ".claude/storage-rules.md",
        ".claude/templates/agents/code-reviewer.template.md",
        ".claude/templates/agents/qa-engineer.template.md",
        ".claude/templates/agents/security-reviewer.template.md",
        ".claude/templates/agents/tech-writer.template.md",
        "tests/hooks/test_conductor_start.py",
        "tests/hooks/test_context_guard.py",
    ), "018-2"),
    **dict.fromkeys((
        ".claude/commands/_docs-run.md",
        ".claude/commands/frg/audit.md",
        ".claude/commands/frg/constitute.md",
        ".claude/commands/frg/evaluate.md",
        ".claude/commands/frg/onboard.md",
        ".claude/commands/frg/refresh-docs.md",
        ".claude/commands/frg/security.md",
        ".claude/commands/frg/setup-wizard.md",
        ".claude/templates/CLAUDE.template.md",
        ".claude/templates/constitution.template.md",
        ".claude/templates/memory.template.md",
        ".claude/templates/settings.template.json",
        ".mcp.json",
        "scripts/chrome-devtools-mcp.sh",
        "scripts/forge/check-enforcement-map.py",
        "scripts/forge/quality_profile.py",
        "tests/scripts/forge/test_check_enforcement_map.py",
    ), "018-3"),
    **dict.fromkeys((
        ".claude/checklists/breakdown-gate.md",
        ".claude/checklists/plan-gate.md",
        ".claude/checklists/spec-gate.md",
        ".claude/commands/_approval.md",
        ".claude/commands/_autonomous-mode.md",
        ".claude/commands/_independent-gate.md",
        ".claude/commands/_intent-check.md",
        ".claude/commands/_plan-checks.md",
        ".claude/commands/_plan-templates.md",
        ".claude/commands/_specify-checks.md",
        ".claude/commands/frg/breakdown.md",
        ".claude/commands/frg/conduct.md",
        ".claude/commands/frg/plan.md",
        ".claude/commands/frg/research.md",
        ".claude/commands/frg/specify.md",
        "scripts/forge/check-breakdown.py",
        "scripts/forge/spec_lint.py",
        "tests/scripts/forge/test_check_breakdown.py",
        "tests/scripts/forge/test_spec_lint.py",
    ), "018-4"),
}

# P2 to P5 in their order. "\0" is the plugin's folder until the form of the file is known.
_NOT_IN_A_PATH = r"(?<![\w>/$.-])"
COMMON = [
    ("P4", r"\bfrg([:/])setup-wizard\b", r"frg\1setup"),  # the maintainer's name for it (plan 003, P4)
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


def forge_file(source):
    """The path of the Forge file `source` in the version that its port stands on."""
    return os.path.join(FORGE_BEFORE if source in STILL_BEFORE else FORGE, source)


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
    text = read(forge_file(source))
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
