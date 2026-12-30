"""The step files _autonomous-mode, _review-after-pr and _review-pr-config are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/010-review-pr-conduct.md, section 5, and MT5 of
plans/011-agent-models.md, section 6, and U7 of plans/017-forge-1.81.md, section 7, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, read

# The words of Claude Code 2.1.356 for a launch that it refused in a run of `review-pr` (docs/measurements/010-review-pr-conduct.md).
REFUSAL = ("The server-side auto mode classifier gave no verdict for Agent: another call in this response was changed after "
           "auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies.")
CHANGED_NEIGHBOUR = "another call in this response was changed after auto mode reviewed it"
AUTONOMOUS_MODE = [
    Departure("P4", "its prompt starts with `Forge conductor mode,`", "its prompt starts with `Soliton conductor mode,`"),
    Departure("P4", "invokes the Forge command its prompt names", "invokes the Soliton skill its prompt names"),
    Departure("P4", "No Forge command, never `/soliton:fix`.", "No Soliton skill, never `/soliton:fix`."),
    Departure("AM1", "When its checklist says `**Gate**: off` (or the file is missing), ",
              "When the project's part of its checklist says `**Gate**: off`, "),
    Departure("AM2", "as `subagent_type: Explore` with the Agent tool's `model` set to `MODEL_LIGHT` of "
                     "`.claude/project-config.json` (missing = `haiku`).",
              "as `soliton:explorer`, which runs on the light model."),
    Departure("AM3", "the specialist agent of the file's layer repairs",
              "the specialist agent of the file's layer (`_agent-assignment.md`; an agent with a layer gets its layer "
              "line first) repairs"),
    Departure("MT5", "one `effort` level above its definition (`medium` → `high` → `xhigh`; never `max`)",
              'one `effort` level above its own (`_code-review.md` → "Repair effort")'),
    Departure("REF", '`CLAUDE.md` → "Talking to the User"', '`_session-rules.md` → "Talking to the User"'),
    # In place of AM4: what holds with `claude -p` and in an interactive session.
    Departure("AM5", "launch every agent without `run_in_background`, so its report comes back as the tool result; parallel "
                     "agents are several Agent calls in one message.",
              "launch every agent without `run_in_background`; parallel agents are several Agent calls in one message. "
              "With `claude -p` the report comes back as the tool result. In an interactive session (a terminal, VS Code, "
              "the desktop app) every agent runs in the background all the same, and the reports come later, as messages: wait for all of them, as for a command below, before "
              "the step that needs them."),
    Departure("AM5", "refuses an agent launched in the background, and", "refuses an agent launched with `run_in_background`, and"),
    # Forced by the union: the hook that adds a layer changes a launch, and auto mode then refuses a neighbour of it.
    # Forge 1.81.0 has an exception of its own in the same place; the two are one sentence (plan 017, section 7).
    Departure("AM6", 'Exception: `_recovery.md` → "No Marker".',
              f'Two exceptions: `_recovery.md` → "No Marker"; and an agent launch refused because "{CHANGED_NEIGHBOUR}" '
              "is made once more, the same launch, alone in its response; refused again: `blocked`."),
    # Bridges of plans/018-forge-1.85.md, section 4.
    Departure("V10, until 018-4", "the main session acts as its conductor when the user asks for work (`<PLUGIN>/hooks/conductor-start.py`), and",
              "the main session is its conductor when work takes the full path (`_door.md`), and"),
    Departure("V10, until 018-4", "or its phase-boundary `--report` above ~250k tokens (",
              "or its `phase boundary` number between phases ("),
    Departure("V10, until 018-4", "2. `constitution.md`;", "2. `constitution.md` and `[confirmed]` rules;"),
    Departure("V10, until 018-4", '| `scope` | `<PLUGIN>/lib/storage-rules.md` → "Feature Size"; `/soliton:research` Phase 4 Size Check; `/soliton:specify` Phase 4 Size Check | A size signal fires:',
              '| `scope` | `<PLUGIN>/lib/storage-rules.md` → "Feature Size" (`/soliton:specify` Phase 4) | Too large:'),
    Departure("V10, until 018-4", '| STOP 1: `blocked`, recommend `/soliton:research` |',
              '| A far-reaching repair: the user is asked; larger: STOP 1 |'),
    Departure("V10, until 018-4", '| `/soliton:fix` 2.4 HARD GATE; `_fix-change.md` (a change spec) | Self-confirm on evidence; else STOP 6 |',
              '| `/soliton:fix` 2.4; `_fix-change.md` | Self-confirm on evidence (no rule); else STOP 6 |'),
    Departure("V10, until 018-4", 'alone in its response; refused again: `blocked`.\n',
              'alone in its response; refused again: `blocked`. By `runner-guard`: launch the specialist.\n'),
    Departure("V10, until 018-4", 'follow-ups: "<request>"; … (point `scope`; older defects) | none',
              'follow-ups: "<request>"; … (older defects) | none'),
    Departure("V10, until 018-4", '- `follow-ups` holds the other requests of a split and defects in older code',
              '- `follow-ups` holds defects in older code'),
    Departure("V10, until 018-4", '2. Resolve each conflict so that both sides',
              '2. Resolve each conflict (in source: the specialist) so that both sides'),
]

REVIEW_AFTER_PR = [
    # U7: the commands of the tree come from the plugin, so none there is too old for a local range.
    Departure("AP1, U7", "The tree lacks `<PLUGIN>/skills/review-pr/SKILL.md` or `.claude/project-config.json`, or, before the "
                         "push, its `_review-pr-config.md` has no \"A Local Range\" (`<start>` is older than this Forge "
                         "version): no review;",
              "The tree lacks `.claude/soliton/` or `.claude/project-config.json`: no review;"),
    Departure("V13", "because there that key switched it off before 1.83.0.", "because there that key alone used to switch it off."),
    Departure("P4", "/forge-review-pr-<repo>-<feature>`", "/soliton-review-pr-<repo>-<feature>`"),
    Departure("P4", "/forge/review-pr/<feature>.md`", "/soliton/review-pr/<feature>.md`"),
    Departure("P4", "a commit Forge did not make", "a commit Soliton did not make"),
    Departure("P4", "FORGE_CONDUCTOR=0", "SOLITON_CONDUCTOR=0", 2),
    Departure("AP2", 'claude -p "/soliton:review-pr <change>" --permission-mode auto',
              'claude -p "/soliton:review-pr <change>" --plugin-dir "<PLUGIN>" --permission-mode auto'),
    Departure("AP3", "Bash(python3 <PLUGIN>/scripts/*)", 'Bash(python3 \\"<PLUGIN>/scripts/*)'),
    Departure("AP4", "In an orchestrator's worker session the same steps run inside the worker; the findings question "
                     "reaches the user the way the worker's role file relays any Forge question.",
              "When this session works for another session, the same steps run in this one; the findings question "
              "reaches the user the way this session's own instructions pass on any question."),
]

REVIEW_PR_CONFIG = [
    Departure("PC1", '`cd .. && python3 "<PLUGIN>/scripts/ratchet.py" check` adds the ratchets)',
              '`cd .. && python3 "$CLAUDE_PLUGIN_ROOT/scripts/ratchet.py" check` adds the ratchets; the variable is set '
              "for this command)"),
    Departure("P4", "**Forge's records**", "**Soliton's records**"),
]

STEP_FILES = {
    "_autonomous-mode.md": AUTONOMOUS_MODE,
    "_review-after-pr.md": REVIEW_AFTER_PR,
    "_review-pr-config.md": REVIEW_PR_CONFIG,
}


class StepFilesTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}", f"lib/{name}", departures)

    def test_the_cost_of_the_review_session_is_looked_for_under_the_name_of_its_folder(self):
        """Forgotten in one of the two, the session is never counted, and no other test fails."""
        name = re.search(r'^REVIEW_DIR = "(.+)"$', read(os.path.join(PLUGIN, "scripts", "spec-cost.py")), re.M).group(1)
        self.assertIn(f"`<dir>` `${{TMPDIR:-/tmp}}/{name}<repo>-<feature>`", read(os.path.join(PLUGIN, "lib", "_review-after-pr.md")))

    def test_a_runner_launches_again_only_for_the_words_of_that_refusal(self):
        self.assertIn(CHANGED_NEIGHBOUR, REFUSAL)
        rule = [line for line in read(os.path.join(PLUGIN, "lib", "_autonomous-mode.md")).splitlines()
                if line.startswith("- **Permission denied**")]
        self.assertEqual(len(rule), 1)
        self.assertEqual([rule[0].count(CHANGED_NEIGHBOUR), rule[0].count("Two exceptions:")], [1, 1])
        self.assertTrue(rule[0].endswith("refused again: `blocked`. By `runner-guard`: launch the specialist."))


if __name__ == "__main__":
    unittest.main()
