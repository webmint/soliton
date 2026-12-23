"""The five step files of `specify` and `research` are Forge's, ported by the rules of plans/003-first-skills.md, section 5,
with the departures of plans/006-research-specify.md, section 5 (N1 to N9, T1, T2 and the places of P4), listed here. A1 is
an invention of 006-5: in two runs the user was told the result of the review only in a line of progress before the first
question, and not completely, where Forge's run had written a message.

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure, check

STEP_FILES = {
    "_specify-checks": [],
    "_approval": [
        Departure("A1", "Tell the user, in words: the gate result",
                  "Before the first question, write the user a message of its own, not a line of progress, that says in "
                  "words: the gate result"),
    ],
    "_independent-gate": [
        Departure("N1", "The gate runs when `<PLUGIN>/checklists/<gate>.md` exists and its `**Gate**:` line does not "
                        "say `off`.",
                  "The gate runs unless the project's part of its checklist, "
                  "`.claude/soliton/checklists/<gate>.local.md`, says `**Gate**: off`. No such file means on."),
        Departure("N2", "- Otherwise skip it and write", "- When it is off, skip it and write"),
        Departure("N2", " The checklists are project-owned: a project switches a gate off on that line (deleting the "
                        "file does not work: `update.sh` restores missing checklists).", ""),
        Departure("N3", "reads the gate's `**Gate**:` line at the gate step. When the gate is off (or its checklist is "
                        "missing), it",
                  "reads the `**Gate**:` line of the project's part at the gate step. When the gate is off, it"),
        Departure("N4", "| spec-gate | `general-purpose` |",
                  '| spec-gate | the independent reviewer ("Model" below) |'),
        Departure("N4", "| breakdown-gate | `general-purpose` |",
                  '| breakdown-gate | the independent reviewer ("Model" below) |'),
        Departure("N5", "run `general-purpose` reviewers on a different model from this session where possible (the "
                        "Agent tool's `model`: `sonnet` when this session runs Opus, `opus` when it runs Sonnet). Two "
                        "exceptions: the breakdown-gate reviewer always runs on `sonnet`;",
                  "the independent reviewer runs on a different model from this session where possible: launch "
                  "`soliton:independent-reviewer`, which runs on Sonnet, or `soliton:independent-reviewer-opus` when "
                  "this session itself runs Sonnet. Two exceptions: the breakdown-gate reviewer is always "
                  "`soliton:independent-reviewer`;"),
        Departure("N6", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"'),
        Departure("N7", "paste these lines verbatim, never paraphrased",
                  "paste these lines verbatim except that `<PLUGIN>` becomes the real path, never paraphrased"),
        Departure("N8", 'through <PLUGIN>/checklists/<gate>.md[, its header and the "<Lens> lens" section only], and',
                  "through <PLUGIN>/checklists/<gate>.md and, when it exists, the project's part of it, "
                  '.claude/soliton/checklists/<gate>.local.md[, in each the header and the "<Lens> lens" section '
                  "only], and"),
        Departure("N9", '`CLAUDE.md` → "Talking to the User"', '`_session-rules.md` → "Talking to the User"'),
    ],
    "_intent-check": [
        Departure("T1", "launch one fresh `general-purpose` agent, on a different model from this session where "
                        'possible (as `_independent-gate.md` → "Model")',
                  "launch one fresh independent reviewer, on a different model from this session where possible (which "
                  'agent that is: `_independent-gate.md` → "Model")'),
        Departure("T2", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"'),
        Departure("P4", "a spec written before 1.36.0", "a spec written before Forge 1.36.0"),
        Departure("P4", "--git-path forge", "--git-path soliton"),
    ],
    "_decompose-parts": [Departure("P4", "`decompose.md`", "`/soliton:decompose`", 2)],
}


class PortSpecLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)


if __name__ == "__main__":
    unittest.main()
