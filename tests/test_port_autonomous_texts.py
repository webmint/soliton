"""The step files _autonomous-mode, _review-after-pr and _review-pr-config are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/010-review-pr-conduct.md, section 5, and MT5 of
plans/011-agent-models.md, section 6, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure, check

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
              'one `effort` level above its own (`_implement-pipeline.md` → "Repair effort")'),
    Departure("REF", '`CLAUDE.md` → "Talking to the User"', '`_session-rules.md` → "Talking to the User"'),
]

REVIEW_AFTER_PR = [
    Departure("AP1", "**No Forge on the default branch**: after step 2 the tree lacks "
                     "`<PLUGIN>/skills/review-pr/SKILL.md` or `.claude/project-config.json`.",
              "**No Soliton on the default branch**: after step 2 the tree lacks `.claude/soliton/` or "
              "`.claude/project-config.json`."),
    Departure("P4", "/forge-review-pr-<repo>-<N>`", "/soliton-review-pr-<repo>-<N>`"),
    Departure("P4", "/forge/review-pr/<N>.md`", "/soliton/review-pr/<N>.md`"),
    Departure("P4", "FORGE_CONDUCTOR=0", "SOLITON_CONDUCTOR=0", 2),
    Departure("AP2", 'claude -p "/soliton:review-pr <N>" --permission-mode auto',
              'claude -p "/soliton:review-pr <N>" --plugin-dir "<PLUGIN>" --permission-mode auto'),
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


if __name__ == "__main__":
    unittest.main()
