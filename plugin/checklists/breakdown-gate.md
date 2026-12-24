# Checklist: breakdown-gate

**Gate**: on. A project switches this gate off with `**Gate**: off` in its own part, `.claude/soliton/checklists/breakdown-gate.local.md`.
**Runs**: in `/soliton:breakdown`, after the task files are written and before its HARD GATE · **Reviewer**: as `_independent-gate.md` → "Reviewers" and "Model" say; a fresh context.
**Inputs**: `specs/<KEY|NNN>-*/tasks/README.md` and every task file; `plan.md`; `contracts.md`, `data-model.md` and `history.md` if present; `spec.md`; `CLAUDE.md`; `constitution.md` if present; `<PLUGIN>/lib/_agent-assignment.md`; the neighbour files a task points at.

**How to use**:
- **The project's part**: read `.claude/soliton/checklists/breakdown-gate.local.md` as well, when it exists. Its items count like the ones below. An item below that it marks `off:` does not apply; a line there with the id of an item below and only an origin changes nothing.
- Check every item against the artifact and its sources; report each failed item by id with evidence quoted from both sides.
- Severity is Critical, Warning or Note. Critical when an AC has no task, a dependency or wave order would break a build, or a task contradicts a contract. A task that omits or contradicts an AC's literal wording or a contract behaviour is at least a Warning and is fixed, never deferred (`_independent-gate.md` → "Loop").
- Defects outside the list are reported too, as `new`.

**Origin**: `seed` = shipped with Soliton; `field` = generalized from defects that escaped earlier gates in field use; `escape <KEY|NNN>/E<n>` = added by this project's /soliton:finalize learning step; `audit <date>/<theme>` = added by /soliton:audit. New items go into the project's part and take the next free id there, from 501 on (`plan-gate`: in their lens); ids are never reused. An escape that an existing item already covers adds its origin to that item instead of a new item; for an item of this file that is a line in the project's part.

## Items

- **BG-01** Every AC maps to at least one task whose Done when proves it; no AC is missing from every task's Spec criteria, and no lettered part of an AC from every task that names it. — seed
- **BG-02** Every AC with observable behaviour is covered by a test whose title starts with its AC id and spec tag, in the task that changes its code (an AC the plan's Serves proves by hand or by a command: by the command in a Done When, or "the user checks at `/soliton:verify`" in the Description); a feature with UI has an end-to-end test task (`soliton:qa-engineer`) unless the project has no end-to-end runner. — seed
- **BG-03** Dependencies are acyclic and complete: a task depends on every task that produces what its Expects needs, and every Expects is either true in the codebase now or produced upstream. The order follows the plan's Build Order. — seed
- **BG-04** Waves group up to 4 consecutive tasks in dependency order; a new wave starts at a dependency fan-in, after a large task, after 4 tasks or before a review checkpoint. Tasks in one wave do not edit the same file unless one depends on the other. — seed
- **BG-05** Names, signatures, error codes and file paths in the task files match `plan.md` and `contracts.md` exactly. — seed
- **BG-06** Agent assignment follows `<PLUGIN>/lib/_agent-assignment.md` (its missing-agent and mechanical-task rules included) and the file-layer table of `CLAUDE.md`, when it has one; every task's agent exists as the intro of `_agent-assignment.md` says; `soliton:engineer` names a layer in brackets when the project has one for an engineer, `soliton:qa-engineer` names `testing` when the project has that layer, and no other agent names one; each test sits in the task that changes the code it tests, the end-to-end test task excepted. — seed
- **BG-07** Every plan item (decision, file, contract) lands in a task, and nothing in the tasks lies outside the plan (the tests of a step's code, the registry rows the plan wrote and a boundary test's dev dependency excepted). — seed
- **BG-08** When one task composes parts that other tasks build, its Done when covers the composed result with its optional inputs, not only each part alone. — seed
- **BG-09** Every control, anchor and action that the spec names has an owning task, found by searching the task files for each name, not only by reading the AC table. — field
- **BG-10** Every reuse decision in the plan (reuse, extend or new) lands in the task that writes the consumer or creates the new definition. A task that creates an exported symbol that neither the Reuse Map nor its step's Produces lists (a test helper's excepted) is Critical. — seed
- **BG-11** A task's Done When meets the restatement rule pasted into this prompt; a failure there is reported under this id. — field
- **BG-12** A task that points the implementer at a neighbour's block meets the copy rule pasted into this prompt; a failure there is reported under this id. — field
- **BG-13** Every reuse, extend or new decision of a task's `Reuse` field meets `_plan-checks.md` → "Reuse wording" (pasted into this prompt); a failure there is reported under this id, once with BG-12 for the same block. — field
- **BG-14** A task that deletes stored data carries `user approved: Q-N — <the answer>` in its Change Details, and `history.md` holds that answer to that deletion; a task without it is Critical. — seed
