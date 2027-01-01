"""The five step files of `specify` and `research` are Forge's, ported by the rules of plans/003-first-skills.md, section 5,
with the departures of plans/006-research-specify.md, section 5 (N1 to N9, T1, T2 and the places of P4), and of
plans/007-plan-breakdown.md, section 5 (N10 to N13), listed here. N11 also replaces the sentence after it, which the
project's choice of model (plans/011-agent-models.md) made untrue. U1 is of plans/017-forge-1.81.md, section 7. A2 is an invention of 006-5: in three runs the user was
told the result of the review only in a line of progress before the first question, and not completely; now the first
question says it itself.

Run: python3 -m unittest discover -s tests -t .
"""
import unittest

from tests.port_rules import Departure, check

OPENING = '''
**The first item also opens the approval**. Its `Context` begins with what they need before any answer, one short line each, in words, without list marks, and an empty line parts these lines from its own sentences. They open the message of section 3 as they stand here:

```
Context: <the gate result: how many Criticals and Warnings (a plan: all lenses together, a merged finding once) and what became of them; each one still open, by name>
<the fixes that no reviewer has seen, each in a few words; or that there are none>
<the path of the reader's version>, <the number of items in this file, as a digit>

<the item's own two or three sentences>
```

When no review ran, the first line says so and why (the project switched the gate off), and the second line is left out. Rebuilt items replace the old ones in the file, and the first of them begins so again, with the result of the latest gate run.
'''

STEP_FILES = {
    "_specify-checks": [
        Departure("V13", "its `**This part**:` field and `## Split` answer (before 1.82.0),",
                  "its `**This part**:` field and `## Split` answer (of an earlier split),"),
    ],
    "_approval": [
        Departure("U1", "a spec approved before 1.80.0 has none: its last commit before the revision",
                  "when it is not there, for a spec approved without that copy: its last commit before the revision"),
        Departure("U1", "a round begun under 1.79.0", "a later round without that copy"),
        Departure("V13", "(before 1.82.0: `recommended, not settled`)", "(in an older artifact: `recommended, not settled`)"),
        Departure("A2", "the numbers stay fixed until the items are rebuilt.\n",
                  "the numbers stay fixed until the items are rebuilt.\n" + OPENING),
        # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
        Departure("SH", 'questions**: the items are asked in the dialog (section 3). The last line ',
                  'questions**: the items are asked one by one (section 3). The last line '),
        Departure("SH", 'Tell the user, in words: the gate result (`_independent-gate.md` → "At the HARD GATE"), the '
                  "reader's version's path, the number of items and, for a spec, its business rules (`_writing.md` → "
                  '"Business Rules", **The yes**). Then ask the items **one at a time**: one `AskUserQuestion` call '
                  "per item, the next only after its answer, the item's `Context` and `Ask` as the question, its "
                  'options in order with the default first. A statement\'s options are "Correct" and "Not quite"; the '
                  'free-text option takes a correction. There is no "all defaults" ',
                  'Ask the items **one at a time**, the next only after the answer to the one before.\n\n**The first '
                  'item stands in the message that opens the round**, the last text of its turn (`_session-flow.md` → '
                  '"Talking to the User"). In words, and each thing once: the opening lines of the first item\'s '
                  "`Context` (the gate result, the reader's version's path, the number of items); what "
                  '`_independent-gate.md` → "At the HARD GATE" names beyond them; for a spec its business rules '
                  '(`_writing.md` → "Business Rules", **The yes**); what the calling skill adds; at its end the item\'s '
                  'own sentences, its `Ask` and its options, the default first. No tool call follows. A round that is '
                  'taken up again opens in the same way, with its first open item. The answer is one to this item '
                  'alone: a plain yes confirms a statement; to a question with options, ask which one. What it says '
                  'about anything else in the message is a change request (section 4).\n\n**Each later item**: one '
                  "`AskUserQuestion` call, the item's `Context` and `Ask` as the question, its options in order with "
                  'the default first; the free-text option takes a correction.\n\nA statement\'s options are "Correct" '
                  'and "Not quite". There is no "all defaults" '),
        Departure("SH", 'the items as section 3 says, and launches a fresh `spec-gate` ',
                  'the items as section 3 says (the business rules: what `python3 "<PLUGIN>/scripts/project-docs.py" '
                  'rules <dir>` prints; what the calling skill adds is left out), and launches a fresh `spec-gate` '),
    ],
    "_independent-gate": [
        Departure("N1", "The gate runs when `<PLUGIN>/checklists/<gate>.md` exists and its `**Gate**:` line does not "
                        "say `off`.",
                  "The gate runs unless the project's part of its checklist, "
                  "`.claude/soliton/checklists/<gate>.local.md`, says `**Gate**: off`. No such file means on."),
        Departure("N2", "- Otherwise skip it and write", "- When it is off, skip it and write"),
        Departure("N2", " A project switches a gate off on that line of its checklist.", ""),
        Departure("N3", "reads the gate's `**Gate**:` line at the gate step. When the gate is off or its checklist "
                        "is missing, it",
                  "reads the `**Gate**:` line of the project's part at the gate step. When the gate is off, it"),
        Departure("N4, V8", "| spec-gate | `spec-reviewer` |", '| spec-gate | the spec reviewer ("Model" below) |'),
        Departure("N4, V8", "| breakdown-gate | `spec-reviewer` |", '| breakdown-gate | the spec reviewer ("Model" below) |'),
        Departure("N5, V8", "run `spec-reviewer` and `general-purpose` on a different model from this session where possible "
                            "(the Agent tool's `model`: `sonnet` when this session runs Opus, `opus` when it runs Sonnet). "
                            "Two exceptions: the breakdown-gate reviewer always runs on `sonnet`;",
                  "the spec reviewer runs on a different model from this session where possible: launch "
                  "`soliton:spec-reviewer`, which runs on Sonnet, or `soliton:spec-reviewer-opus` when this session itself "
                  "runs Sonnet. Two exceptions: the breakdown-gate reviewer is always `soliton:spec-reviewer`;"),
        Departure("N10", "`architect` (Architect lens), `security-reviewer` (Security lens), `qa-engineer` (QA lens)",
                  "`soliton:architect-lens` (Architect lens), `soliton:security-reviewer` (Security lens), "
                  "`soliton:qa-engineer` (QA lens)"),
        Departure("N11", "the plan-gate Architect lens, whichever agent runs it, on `MODEL_ARCHITECT_LENS` of "
                         "`.claude/project-config.json` (missing = the `MODEL_DO` value). "
                         "Other specialist agents keep their own model.",
                  "the plan-gate Architect lens is `soliton:architect-lens`, the architect on Sonnet. Launch the three "
                  "lenses without `model` and `effort`: each has its own, and where the project chose others, the plugin "
                  "sets them."),
        Departure("N12", "- **Missing agent**: a reviewer not in `.claude/agents/`, not Forge's (`spec-reviewer.md` without "
                         "`# Forge-owned`) or unknown to this session runs as `general-purpose` with the same prompt, which "
                         "says so.\n", ""),
        Departure("N12", "[ Your report's first line: (general-purpose; no <agent> agent configured).]", ""),
        Departure("N13", '"CI-unrun tests" into the QA lens\'s.\n',
                  '"CI-unrun tests" into the QA lens\'s. When the project has the layer `testing`, `Layer: testing` is the '
                  "first line of the QA lens's prompt, before the lines below. Never write, quote or sum up the layer "
                  "yourself: the plugin adds it.\n"),
        Departure("N7", "and paste these lines verbatim:",
                  "and paste these lines verbatim except that `<PLUGIN>` becomes the real path:"),
        Departure("N8", 'through <PLUGIN>/checklists/<gate>.md[, its header and the "<Lens> lens" section only], and',
                  "through <PLUGIN>/checklists/<gate>.md and, when it exists, the project's part of it, "
                  '.claude/soliton/checklists/<gate>.local.md[, in each the header and the "<Lens> lens" section '
                  "only], and"),
    ],
    "_intent-check": [
        # V8: the gates have another reviewer now, so this file names its own.
        Departure("T1, V8", "launch one fresh `general-purpose` agent, on a different model from this session where "
                            'possible (as `_independent-gate.md` → "Model")',
                  "launch one fresh independent reviewer, on a different model from this session where possible "
                  "(`soliton:independent-reviewer`, which runs on Sonnet, or `soliton:independent-reviewer-opus` when this "
                  "session itself runs Sonnet)"),
        Departure("P4", "a spec written before 1.36.0", "a spec written before Forge 1.36.0"),
        Departure("P4", "--git-path forge", "--git-path soliton"),
        Departure("V13", "`size check` or (before 1.82.0) `small-change check`.",
                  "`size check` or, in an older record, `small-change check`."),
        Departure("V13", "- **A split** (before 1.82.0): the request", "- **An earlier split**: the request"),
        # 019-11: in a project in a subfolder Git names paths from the root of the repository.
        Departure("019-11", "git diff <base> -- .", "git diff --relative <base> -- ."),
    ],
    "_decompose-parts": [Departure("P4", "`decompose.md`", "`/soliton:decompose`", 2)],
    "_decompose-tracker": [
        # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
        Departure("SH", 'issue without a key). Then show where, and how many: the repository with its `visibility`, or the '
                  'project, the issue type of each level (Jira), the number of issues, the number of links with their '
                  'kind; each text was approved by itself, so not the texts again; each ticket that waits, and why. A '
                  '`PUBLIC` repository: say that everyone can read them. Without what a link needs, name what is '
                  'missing and say that the dependencies stay text only, recorded as not linked so that a later run on '
                  'the file creates them; the issues are still created. Ask (`AskUserQuestion`): **yes** or **no**.\n',
                  'issue without a key). Then the last text of the turn shows where, and how many: the repository with '
                  'its `visibility`, or the project, the issue type of each level (Jira), the number of issues, the '
                  'number of links with their kind; each text was approved by itself, so not the texts again; each '
                  'ticket that waits, and why. A `PUBLIC` repository: say that everyone can read them. Without what a '
                  'link needs, name what is missing and say that the dependencies stay text only, recorded as not '
                  'linked so that a later run on the file creates them; the issues are still created. It ends with the '
                  'question, in words: **yes** or **no**.\n'),
    ],
}


class PortSpecLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)


if __name__ == "__main__":
    unittest.main()
