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
**The first item also opens the approval**: the dialog may be all the user sees. Its `Context` begins with what they need before any answer, one short line each, in words, without list marks, and an empty line parts these lines from its own sentences. The question shows them as they stand here:

```
Context: <the gate result: how many Criticals and Warnings (a plan: all lenses together, a merged finding once) and what became of them; each one still open, by name>
<the fixes that no reviewer has seen, each in a few words; or that there are none>
<the path of the reader's version>, <the number of items in this file, as a digit>

<the item's own two or three sentences>
```

When no review ran, the first line says so and why (the project switched the gate off; the spec of a small change gets none), and the second line is left out. Rebuilt items replace the old ones in the file, and the first of them begins so again, with the result of the latest gate run.
'''

STEP_FILES = {
    "_specify-checks": [
        # Bridges of plans/018-forge-1.85.md, section 4, here and in `_intent-check`.
        # The door would send the change spec of a task that came from the light path to `plan`, which sends it back.
        Departure("V10, until 018-4", "Skip it when the directory already has a `spec.md`, or when",
                  "Skip it when the directory already has a `spec.md`, when a `light-plan.md` there says `Full path` (the user "
                  "has chosen the way), or when"),
        Departure("V10, until 018-4", '"A change spec, built by `/soliton:fix` (recommended)"',
                  '"A change spec, built by `/soliton:light` (recommended)"'),
    ],
    "_approval": [
        Departure("U1", "a spec approved before 1.80.0 has none: its last commit before the revision",
                  "when it is not there, for a spec approved without that copy: its last commit before the revision"),
        Departure("U1", "a round begun under 1.79.0", "a later round without that copy"),
        Departure("A2", "the numbers stay fixed until the items are rebuilt.\n",
                  "the numbers stay fixed until the items are rebuilt.\n" + OPENING),
    ],
    "_independent-gate": [
        Departure("N1", "The gate runs when `<PLUGIN>/checklists/<gate>.md` exists and its `**Gate**:` line does not "
                        "say `off`.",
                  "The gate runs unless the project's part of its checklist, "
                  "`.claude/soliton/checklists/<gate>.local.md`, says `**Gate**: off`. No such file means on."),
        Departure("N2", "- Otherwise skip it and write", "- When it is off, skip it and write"),
        Departure("N2", " A project switches a gate off on that line of its checklist (`update.sh` restores a deleted "
                        "one).", ""),
        Departure("N3", "reads the gate's `**Gate**:` line at the gate step. When the gate is off, its checklist is "
                        "missing or the spec is a change spec, it",
                  "reads the `**Gate**:` line of the project's part at the gate step. When the gate is off or the spec is "
                  "a change spec, it"),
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
        Departure("N10", "`architect` (Architect lens), `security-reviewer` (Security lens), `qa-engineer` (QA lens)",
                  "`soliton:architect-lens` (Architect lens), `soliton:security-reviewer` (Security lens), "
                  "`soliton:qa-engineer` (QA lens)"),
        Departure("N11", "the plan-gate Architect lens, whichever agent runs it, gets the Agent tool's `model` from "
                         "`MODEL_ARCHITECT_LENS` from `.claude/project-config.json` (missing = the `MODEL_DO` value). "
                         "Other specialist agents keep their own model.",
                  "the plan-gate Architect lens is `soliton:architect-lens`, the architect on Sonnet. Launch the three "
                  "lenses without `model` and `effort`: each has its own, and where the project chose others, the plugin "
                  "sets them."),
        Departure("N12", "- **Missing agent**: a plan-gate lens whose agent is not in `.claude/agents/` runs as "
                         "`general-purpose` with the same lens, and its prompt says so.\n", ""),
        Departure("N12", "[ Your report's first line: (general-purpose; no <agent> agent configured).]", ""),
        Departure("N13", '"CI-unrun tests" into the QA lens\'s.\n',
                  '"CI-unrun tests" into the QA lens\'s. When the project has the layer `testing`, `Layer: testing` is the '
                  "first line of the QA lens's prompt, before the lines below. Never write, quote or sum up the layer "
                  "yourself: the plugin adds it.\n"),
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
        Departure("V10, until 018-4", "- **A split**: the request is never rewritten.",
                  "- **An earlier split**: the request is never rewritten."),
        Departure("V10, until 018-4", '\n"The request record" means that place. It holds, each as a quoted or fenced block:',
                  '- **The light path** (`/soliton:light`): `## Ticket`, `## Task` and `## Answers` of its `light-plan.md`; an answer to a later question goes under Answers.\n\n"The request record" means that place. For a spec it holds, each as a quoted or fenced block:'),
    ],
    "_decompose-parts": [Departure("P4", "`decompose.md`", "`/soliton:decompose`", 2)],
    "_decompose-tracker": [],
}


class PortSpecLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)


if __name__ == "__main__":
    unittest.main()
