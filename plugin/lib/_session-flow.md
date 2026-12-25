# General rules, part 2: the workflow

## Workflow Commands

Flow: `/soliton:setup` → `/soliton:constitute` (once each) → `/soliton:onboard` (once, existing projects) → `/soliton:research` → `/soliton:specify` → `/soliton:plan` → `/soliton:breakdown` → `/soliton:implement` (per task) → `/soliton:review` → `/soliton:verify` → `/soliton:finalize` (per feature). A small change: `/soliton:specify` offers a change spec, then `/soliton:fix specs/<dir>` → `/soliton:review` → `/soliton:verify` → `/soliton:finalize`. Standalone: `/soliton:fix` (small bugs and small changes, 1–5 files), `/soliton:security`, `/soliton:audit` (periodic; the audit gate makes it due), `/soliton:review-pr` (a pull request without a spec), `/soliton:decompose` (a large intent into tracker tickets, each ready for `/soliton:research`), `/soliton:refresh-docs`, `/soliton:report-bug`, `/soliton:setup` (run it again to add what is missing). Autonomous mode: `/soliton:conduct` drives the flow (see "Delivery Mode"). Each is a skill of this plugin. When one of them is needed, say so, and do not act it out.

## Available Agents

**Agent Selection** is automatic in `/soliton:implement` based on the task's assigned agent. In manual mode you can also launch agents directly with the Agent tool.

## Enforced Quality Gates

### Hard Gates (block until approved)
- Spec approval → before `/soliton:plan` can run
- Plan approval → before `/soliton:breakdown` can run
- Task breakdown approval → before `/soliton:implement` can start
- Acceptance criteria → verified in `/soliton:verify`, which also checks the change against the user's verbatim request (`<PLUGIN>/lib/_intent-check.md`): only the user's answer excludes a surface the request describes

### Independent Gates (run before each HARD GATE)
- An artifact the next command consumes is reviewed by someone other than its author: a fresh agent works adversarially to `<PLUGIN>/checklists/<gate>.md` and the project's part of it, `.claude/soliton/checklists/<gate>.local.md` (`<PLUGIN>/lib/_independent-gate.md`, which sets its model). spec-gate runs in `/soliton:specify`, plan-gate (architect, security and qa lenses) in `/soliton:plan`, breakdown-gate in `/soliton:breakdown`; the findings are shown at the HARD GATE.
- **Test lens**: the per-task code review gets `task-review.md`, `test-lens.md` and `_test-rules.md`, the `/soliton:review` qa assessment `test-lens.md`: would each new or changed test fail if the feature were broken?
- **Learning**: `/soliton:finalize` records every defect of the feature in `escapes.md`, with the gate that should have caught it, and adds one generic check per escaped defect to the project's part of that gate's checklist. The `quality:` lines show a gate that catches nothing or whose escapes keep recurring; the project adjusts its part, or switches the gate off on the `**Gate**:` line there.

### Delivery Mode
- **Manual** (`DELIVERY_MODE: interactive`, or the key missing): every command stops at its gates and questions.
- **Conductor** (`DELIVERY_MODE: autonomous`, the setup wizard's default): a request for work in the main session runs `/soliton:conduct` (a start hook, `<PLUGIN>/hooks/conductor-start.py`, says so); it runs the commands as subagents; their interactive points follow `<PLUGIN>/lib/_autonomous-mode.md` and each step's **Autonomous mode** line (the user approves each spec and plan by answering its items, `<PLUGIN>/lib/_approval.md`, and each pull request before it opens unless `PR_APPROVAL` is `auto`; the breakdown self-approves after a clean independent gate; decisions recorded, STOP conditions; `DELIVERY_GATES` in `.claude/project-config.json` keeps chosen points interactive). The push guard (`<PLUGIN>/hooks/push-guard.py`) then allows only pushes of `PUSH_BRANCH_PREFIXES` branches to `PUSH_REMOTE`, and denies force pushes, tags, remote deletions, merges and settings writes. A command the user runs by hand stays interactive.

### Checks and Guards
- **After each task and fix** the command itself runs the type check, the lint and the tests of the changed files (`<PLUGIN>/lib/_implement-pipeline.md` → "Verify"). The build runs with them for a single task or a fix; in a batch the build and the full test suite run once, at the end of each wave.
- **An agent** runs the tests for what it changed, once, after its last edit; the full suite is the command's to run, not the agent's. It still sees a new test fail first, and runs again what a repair, a flaky failure or its task itself needs.
- **Hooks** (`<PLUGIN>/hooks/`): the push guard and the hand-back guard (autonomous mode), the task-review guard (a finished task's commit needs a review record of the same code) and the context guard.

### Structural Checks
- The project binding `.claude/quality-profile.json` (search scopes, ratchets, hubs, audit gate; empty keys run in their manual form) feeds `/soliton:review`'s Structural Check: a grown ratchet or a copy the plan did not decide is Critical.

## Artifact Storage

Features live in `specs/<KEY|NNN>-kebab-name/` (`<KEY|NNN>`: the ticket key, or a number when there is none; `research-report.md`, `spec.md`, `history.md` (Format 2 specs: the request and the user's answers), `plan.md`, optional `research.md`, `data-model.md`, `contracts.md`, `tasks/` with `README.md` and `NNN-short-title.md`, `reviews/`, `review.md`, `verification.md`, `summary.md`, `gates/`, `escapes.md`); docs in `docs/` (`overview.md`, `architecture.md`, `api/`, `guides/`, and one document per area where its code lies in the source tree, see `<PLUGIN>/lib/_project-docs.md`). Full conventions: `<PLUGIN>/lib/storage-rules.md`. **Wrapper mode**: all artifacts (`specs/`, `docs/`, `constitution.md`) live in the wrapper root, NOT inside the Source Root.

## Session Continuity

For the main session in manual mode; a subagent reads this file only when its command says so. At the start of a session, read `.claude/session-state.md` if it exists: a snapshot of the last completed task (the current feature, its progress, the last 3 decisions, the files of the last 3 tasks), at most ~40 lines and always overwritten whole. It lets the next `/soliton:implement` go on after a `/clear` or a compaction.

The commands keep it: `/soliton:implement` after each task, `/soliton:fix` at its end, `/soliton:finalize` closes it ("no active feature"), `/soliton:specify` clears it for the next feature. In autonomous mode nobody keeps it: the conductor resumes from its ledger, `.claude/delivery-status.md`. History lives in the task completion notes (`specs/`) and in `MEMORY.md`.

### After a Compaction

This applies while a Soliton skill is still running; a command that stopped and told the user how to resume waits for that command. A compaction replaces what you read with a summary. Before the next step:
- re-read the files that step tells you to read (its `_*.md` parts, checklists, `<PLUGIN>/lib/storage-rules.md`); a phase runner also re-reads `<PLUGIN>/lib/_autonomous-mode.md`;
- running `/soliton:implement` or `/soliton:fix`: re-read `.claude/wip.md` if it exists; a marker that names another command is not yours, leave it (`_recovery.md`);
- unless the skill's full text appears after the summary, load it again with the Skill tool (`soliton:<name>`, with the same arguments; `conduct` and `decompose` are not loaded by the Skill tool: read `<PLUGIN>/skills/<name>/SKILL.md`) and continue at the step you were at, not from its start.

### Context Guard

For the main session only: the `<PLUGIN>/hooks/context-guard.py` hook (PostToolUse) measures its context and stays silent in subagents. At `SOLITON_CONTEXT_WARN` tokens (not set: 75 % of the window) it asks you to wind down (finish the current task, start nothing new); at `SOLITON_CONTEXT_STOP` (not set: 85 %) it asks you to stop at the nearest safe point and have the user run `/compact` (the conductor: `/clear`, then resume from its ledger). The window is `SOLITON_CONTEXT_WINDOW`, by default 200k tokens. All three are set in the `env` block of `.claude/settings.json`. `python3 "<PLUGIN>/hooks/context-guard.py" --report` prints the current size.

### Crash Recovery

When `/soliton:implement` or `/soliton:fix` is interrupted (power loss, terminal crash, network drop), `.claude/wip.md` stays. The same command, run again, finds it and offers: resume, roll back and retry, roll back and stop there, or keep the changes for manual handling. The other of the two commands stops and names the interrupted one. A `[checkpoint]` commit before the run and a `[WIP]` commit after each step keep the partial work; `/soliton:finalize` squashes a feature's and a change spec's, `/soliton:fix` its own.
