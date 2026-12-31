# General rules, part 3: records, compaction and commits

## Artifact Storage

Features live in `specs/<KEY|NNN>-kebab-name/` (`<KEY|NNN>`: the ticket key, or a number when there is none; the light path: `light-plan.md`, `research-report.md`, `review.md`, `summary.md`; on both paths `ticket.md` for an unclear request; the full path: `research-report.md`, `spec.md`, `history.md` (Format 2 specs: the request and the user's answers), `plan.md`, optional `research.md`, `data-model.md`, `contracts.md`, `tasks/` with `README.md` and `NNN-short-title.md`, `reviews/`, `review.md`, `verification.md`, `summary.md`, `gates/`, `escapes.md`); docs in `docs/` (`overview.md`, `architecture.md`, `api/`, `guides/`, and one document per area where its code lies in the source tree, see `<PLUGIN>/lib/_project-docs.md`). Full conventions: `<PLUGIN>/lib/storage-rules.md`. **Wrapper mode**: all artifacts (`specs/`, `docs/`, `constitution.md`) live in the wrapper root, NOT inside the Source Root that `CLAUDE.md` names.

## Session Continuity

For the main session in manual mode; a subagent reads this file only when its command says so. At the start of a session, read `.claude/session-state.md` if it exists: a snapshot of the last completed task (the current feature, its progress, the last 3 decisions, the files of the last 3 tasks), at most ~40 lines and always overwritten whole. It lets the next `/soliton:implement` go on after a `/clear` or a compaction.

The commands keep it: `/soliton:implement` after each task, `/soliton:fix` at its end, `/soliton:finalize` closes it ("no active feature"), `/soliton:specify` clears it for the next feature. In autonomous mode nobody keeps it: the conductor resumes from its ledger, `.claude/delivery-status.md`. History lives in the task completion notes (`specs/`) and in `MEMORY.md`.

### After a Compaction

This applies while a Soliton skill is still running; a command that stopped and told the user how to resume waits for that command. A compaction replaces what you read with a summary. Before the next step:
- re-read the files that step tells you to read (its `_*.md` parts, checklists, `<PLUGIN>/lib/storage-rules.md`); a phase runner also re-reads `<PLUGIN>/lib/_autonomous-mode.md`;
- running `/soliton:implement` or `/soliton:fix`: re-read `.claude/wip.md` if it exists; a marker that names another command is not yours, leave it (`_recovery.md`);
- running `/soliton:implement` for several tasks: also `.claude/session-state.md`, whose **Run** line is the run's argument; running `/soliton:conduct`: its ledger, `.claude/delivery-status.md`;
- running `/soliton:light`: its "Going on";
- unless the skill's full text appears after the summary (one that ends by saying that it was truncated is not the full text), load it again with the Skill tool (`soliton:<name>`, with the same arguments; `conduct` and `evaluate` are not loaded by the Skill tool: read `<PLUGIN>/skills/<name>/SKILL.md`) and continue at the step you were at, not from its start.

### Context Guard

For the main session only: the `<PLUGIN>/hooks/context-guard.py` hook (PostToolBatch) measures its context and stays silent in subagents. When it is large, a `CONTEXT GUARD` message says what to do: write what stands only in the conversation into the files the work goes on from and work on, because Claude Code compacts by itself; or, in a project without a compaction window (`autoCompactWindow`) or with compaction switched off, wind down (187k tokens: finish the current task, start nothing new) and stop at the nearest safe point (212k). Without a message to stop, do not stop for the context, and do not ask the user for `/compact` or a new session. A light task is stopped only where compaction is switched off; without a window its message names a line for the user: pass it on once. A project's own `SOLITON_CONTEXT_*` values in the `env` block of `.claude/settings.json` win. `python3 "<PLUGIN>/hooks/context-guard.py" --report` prints the current size.

### Crash Recovery

When `/soliton:implement` or `/soliton:fix` is interrupted (power loss, terminal crash, network drop), `.claude/wip.md` stays. The same command, run again, finds it and offers: resume, roll back and retry, roll back and stop there, or keep the changes for manual handling. The other of the two commands stops and names the interrupted one. A `[checkpoint]` commit before the run and a `[WIP]` commit after each step keep the partial work; `/soliton:finalize` and `/soliton:light` squash a feature's, `/soliton:fix` its own. `/soliton:light` has no marker: its plan file says where it stands.

## Wrapper Mode

This section holds only when the project's `CLAUDE.md` names a Source Root other than `.`. When it is `.` or not given, skip the section, its rules included.

This workspace wraps a client-owned project. Claude artifacts live here; source code lives in the Source Root.

### Wrapper Rules
1. **Never create Claude artifacts inside the Source Root** — no `.claude/`, `specs/`, `docs/`, `constitution.md`, or `CLAUDE.md` files
2. **All source scanning** (by `/soliton:constitute`, `/soliton:onboard`, agents) targets the Source Root as the base path
3. **Git auto-commits** apply to both repos — wrapper gets workflow commits, source repo gets WIP commits per task that are squashed into one clean commit (format: `[TICKET-ID] - Description`) when `/soliton:finalize` runs
4. **File paths** in specs and tasks use workspace-relative paths (e.g., `<Source Root>/src/components/Button.tsx`)

## Commit Convention

### Format
Wrapper mode: these forms are for the workspace repository; the source repository's final commit follows "Wrapper Mode" above, without a type prefix.
- **Final commits**: Conventional Commits — `type(scope): description`
  - `feat(scope):` — new feature
  - `fix(scope):` — bug fix
  - `refactor(scope):` — behavior-preserving restructuring
  - `docs:` — documentation only
- **WIP commits**: `[WIP] Task N: title — step`, `[WIP] Fix: description — step`, `[WIP] <document>: feature` (squashed into the final commit)
- **Checkpoint commits**: `[checkpoint] Pre-task N: title`, `[checkpoint] Pre-fix: description` (squashed into the final commit)

### Rules
- Keep commit title under 72 characters
- No period at end of title
- Body is optional; use for non-obvious "why"
- One logical change per final commit (WIP commits get squashed)
