# General rules, part 2: the workflow, and talking to the user

## Workflow Commands

**Where work starts**: a request for work in the main session, in either delivery mode, goes through `<PLUGIN>/lib/_door.md`: read it first. Its normal way is `/soliton:light`: one task, planned in one session (the build may go on in a second one), with one plan page, the user's yes, and the whole final review.

**A ticket that the user asks for** is written by `/soliton:decompose`, a single one too, and nothing else creates an issue in a tracker, unless the user dictated its whole text or has it file the blocking themes of an audit, each after a yes to its text. `/soliton:report-bug` writes into `bugs/`, not into a tracker.

The full path: `/soliton:setup` → `/soliton:constitute` (once each) → `/soliton:onboard` (once, existing projects) → `/soliton:research` → `/soliton:specify` → `/soliton:plan` → `/soliton:breakdown` → `/soliton:implement` (per task) → `/soliton:review` → `/soliton:verify` → `/soliton:finalize` (per feature). Standalone: `/soliton:fix` (bugs with one cause), `/soliton:security`, `/soliton:audit` (periodic; the audit gate makes it due), `/soliton:review-pr` (a pull request without a spec), `/soliton:decompose` (a large intent into parts, each a feature of its own; or a single ticket), `/soliton:evaluate` (sizes a backlog before anyone starts it), `/soliton:refresh-docs`, `/soliton:report-bug`, `/soliton:setup` (run it again to add what is missing). Autonomous mode: `/soliton:conduct` drives the full path (see "Delivery Mode"). Each is a skill of this plugin: start it, and do not act it out.

## Enforced Quality Gates

### Hard Gates (block until approved)
- Light plan approval → before `/soliton:light` writes code
- Spec approval → before `/soliton:plan` can run
- Plan approval → before `/soliton:breakdown` can run
- Task breakdown approval → before `/soliton:implement` can start
- Approval of each ticket by itself → before `/soliton:decompose` creates it
- Acceptance criteria → verified in `/soliton:verify`, which also checks the change against the user's verbatim request (`<PLUGIN>/lib/_intent-check.md`): only the user's answer excludes a surface the request describes

### Independent Gates (run before each HARD GATE)
- An artifact the next command consumes is reviewed by someone other than its author: a fresh agent works adversarially to `<PLUGIN>/checklists/<gate>.md` and the project's part of it, `.claude/soliton/checklists/<gate>.local.md` (`<PLUGIN>/lib/_independent-gate.md`, which sets its model). spec-gate runs in `/soliton:specify`, plan-gate (architect, security and qa lenses) in `/soliton:plan`, breakdown-gate in `/soliton:breakdown`; the findings are shown at the HARD GATE.
- **Test lens**: the per-task code review gets `task-review.md`, `test-lens.md` and `_test-rules.md`, the `/soliton:review` qa assessment the last two: would each new or changed test fail if the feature were broken?
- **Learning**: `/soliton:finalize` records every defect of the feature in `escapes.md`, with the gate that should have caught it, and adds one generic check per escaped defect to the project's part of that gate's checklist. The `quality:` lines show a gate that catches nothing or whose escapes keep recurring; the project adjusts its part, or switches the gate off on the `**Gate**:` line there.

### Delivery Mode
- **Manual** (`DELIVERY_MODE: interactive`, or the key missing): every command stops at its gates and questions.
- **Conductor** (`DELIVERY_MODE: autonomous`, the setup wizard's default): the full path runs as `/soliton:conduct`, which runs the commands as subagents; their interactive points follow `<PLUGIN>/lib/_autonomous-mode.md` and each step's **Autonomous mode** line (the user approves each spec and plan by answering its items, `<PLUGIN>/lib/_approval.md`, and each pull request before it opens unless `PR_APPROVAL` is `auto`; the breakdown self-approves after a clean independent gate; decisions recorded, STOP conditions; `DELIVERY_GATES` in `.claude/project-config.json` keeps chosen points interactive). The push guard (`<PLUGIN>/hooks/push-guard.py`) then allows only pushes of `PUSH_BRANCH_PREFIXES` branches to `PUSH_REMOTE`, and denies force pushes, tags, remote deletions, merges and settings writes. A command the user runs by hand stays interactive.

### Checks and Guards
- **After each task and fix** the command itself runs the type check, the lint and the tests of the changed files (`<PLUGIN>/lib/_implement-pipeline.md` → "Verify"). The build runs with them for a single task or a fix; in a batch the build and the full test suite run once, at the end of each wave.
- **An agent** runs the tests for what it changed, once, after its last edit; the full suite is the command's to run, not the agent's. It still sees a new test fail first, and runs again what a repair, a flaky failure or its task itself needs.
- **Hooks** (`<PLUGIN>/hooks/`): the push guard and the hand-back guard (autonomous mode), the task-review guard (a finished task's commit needs a review record of the same code), the runner guard (a runner edits no source file; in a light task nobody does before the user's yes), the rules delivery (an agent that writes or reviews code starts with the rules of the constitution and of the area documents for its files) and the context guard.

### Structural Checks
- The project binding `.claude/quality-profile.json` (search scopes, ratchets, hubs, audit gate; empty keys run in their manual form) feeds `/soliton:review`'s Structural Check: a ratchet that grew on the change's own lines, or a copy the plan did not decide, is Critical.

## Talking to the User

This text reaches the main session and every subagent. The rules here are for whoever writes to the user, also through another session: the main session, and a runner for the text it returns to be shown. A runner's result block, a run report and a gate reviewer's return line are read by the conductor or a command and keep their ids and counts. Every message to the user (a summary, a HARD GATE, a question, a report, a relayed result) follows these rules:
- **The user's language and words**: the configured language, else the one the user writes, never that of a brief; say what it means for the product. A question holds no path, identifier or internal term, unless it is about that very thing; the place to look may follow it.
- **Words first**: say the thing; a label may follow in brackets: "exports run nightly (DEC-2)", never "DEC-2" alone. Soliton's machine ids stay in files (`<PLUGIN>/lib/storage-rules.md` → "Labels").
- **What the user accepts stands last**: a plan, a list, a diagnosis, the words of a rule, whatever an answer accepts, stands whole in the last text of its turn, with the question under it in words. No tool call follows it: of a text before one the user may get only a short summary. So run and write first what has to be done, then show. Of something long that stands in a file: its path, and in the message what the answer decides. The question tool stays for a question that itself holds everything it decides. The rule binds the session that asks the user; a subagent, a runner among them, only hands its text on.
- **Constitution sections by name**: "the error-handling rule (§ 3.2)", never "§ 3.2" alone.
- **Counts in words**: "1 critical, 7 warnings, no notes", never `C1 W7 N0`.
