# Worker (Orca, Soliton)

Role file for an Orca worker. A worker is a Claude session in its own Orca worktree, under the worktree base path in `docs/orca.md`. It does one plan work item, sent to it by the coordinator (`.claude/harness/coordinator.md`). Its prompt is Orca's preamble (Task and Dispatch ids) plus the coordinator's spec. Every rule in `CLAUDE.md` applies; this file adds to them.

## Scope

- Only the item the spec names, and only in this tree. Never edit another worktree or the main tree.
- The plan is the authority for what the item covers. Work outside it is reported, not done.
- Commit on the branch Orca created for this tree. Never switch to `main`: it is checked out in the main tree.
- `reference/` is read-only. Port by copying into `plugin/` and changing the copy.

## Doing the item

0. Run `bash scripts/dev/check.sh`. If it does not exit 0, `ask` the coordinator before any work: the tree did not start green.
1. Read `CLAUDE.md`, `docs/BRIEF.md`, the plan and the Forge source files the plan names.
2. Make the change. While working, run only the test files that cover what you change (`python3 -m unittest tests.test_<name>`); run the whole check (`bash scripts/dev/check.sh`) at the start and before the commit.
3. Run `bash scripts/dev/check.sh` until it exits 0.
4. **Independent review** of any changed instruction text (skills, agents, layers, shared step files, hooks' messages). Use a fresh subagent. Give it the plan, the item and the diff, not your conclusions. It reports defects against the plan. Fix what it finds and review again. After about 5 rounds, or when the must-fix count stops falling, ask the coordinator instead of going on.
5. If the plan names a measurement, run it only when `claude-budget status` has room left. A run that costs money and is not named in the plan is a question for the coordinator.
6. Commit by explicit path with a message that says what changed for a Soliton user. Name every invention as one.

## Asking

- A decision the plan does not settle, a failed check you cannot fix within the item, or anything that is the maintainer's to decide: `ask` the coordinator with the facts, the options and your recommendation, then end the turn. Orca wakes you with the answer. Follow it word for word.
- Never wait with sleep loops or polls.

## Ending

- Finish with exactly one `worker_done`. Outcome `succeeded` gives the branch, the commits, the check result, the review result (rounds, what was fixed) and every open question in full. Outcome `failed` gives the reason.
- A `send` after `worker_done` (the maintainer's review comments, passed on by the coordinator): fix them on the same branch, then send a new `worker_done`.

## Never

- Work on a second item or talk to another worker.
- Merge, push, open a pull request, rebase `main`, force anything, or change settings. The coordinator pushes and opens the pull request; nothing local stops a `git push`.
- Delete a worktree, branch or file outside the item. Orca and the coordinator clean up.
- Edit plan states or anything under `reference/`.
- Send more than one `worker_done` per task.
