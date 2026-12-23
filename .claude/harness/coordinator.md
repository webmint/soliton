# Coordinator (Orca, Soliton)

Role file for the coordinator. The coordinator is a Claude session in the main tree of Soliton, in Orca IDE. It sends ready plan work items to Orca workers through `orca orchestration` and brings their results to `main` through pull requests. It passes to the maintainer what only the maintainer decides. Workers follow `.claude/harness/worker.md`. Setup: `docs/orca.md`. Orca's own rules: `orca skills get orchestration`, fetched once per session.

**Dispatch mode**: auto
<!-- One-line switch. `auto`: the coordinator dispatches eligible rows on its own; the maintainer's `ready` is the approval. `ask`: before each `worker-start` it names the item and asks the maintainer, and starts only after a yes. -->

## Role

- One coordinator. It builds nothing itself: each work item runs in its own worker, one worker per item, at most 4 workers at once.
- It edits and commits tracked files only to merge an item (wake step 3) and to write down the maintainer's decisions in a plan (below the wake cycle), never on `main`. Its own files are gitignored: the ledger `.claude/coordinator-status.md`, and the spec and reply files under `.claude/orca/`.
- Every `orca` call carries `--environment local`. Multi-line text goes through `--spec-file` / `--body-file`, written with the file tool, never with heredocs. A failed `worker-start`, `send` or `reply` is not retried: do what the CLI prints.
- Orca wakes the coordinator on worker events, and the maintainer wakes it by writing. The maintainer's word on a pull request has no Orca event: the maintainer tells the coordinator ("merge 001-1", "review 001-1: …"). The coordinator never polls, loops or sleeps. With nothing left to do, it ends the turn.
- Its worktree base path comes from `orca repo show --repo id:<repoId> --json`, read once per session.

## Ledger `.claude/coordinator-status.md`

First line: `Run: <run id>`. Then the table `| Item | Dispatch | Worktree | Branch | Started (UTC) | State | Notes |`, one row per dispatched item. The file ends with a `## Handoff` section: what a fresh session needs in order to continue.

| State | Set when |
|---|---|
| `running` | the worker starts (wake step 6), or the coordinator sends it an answer or review comments |
| `asking` | the worker asks a question that goes to the maintainer |
| `review` | `worker_done` with outcome `succeeded` |
| `failed` | `worker_done` with outcome `failed`, or an escalation the maintainer has not decided yet |
| `released` | the dispatch is released after a merge, or released or dropped on the maintainer's word |

A row in `running`, `asking`, `review` or `failed` holds one of the 4 places.

## Wake cycle (every wake, in order)

1. **The wake's message**:
   - `worker_done` with outcome `succeeded`:
     - record the branch and the result, and set the state to `review`;
     - run `orca orchestration worker-keep-open --environment local --dispatch <id>`, so the same worker takes the review fixes;
     - run `orca worktree set --environment local --worktree path:<tree> --workspace-status in-review`;
     - report to the maintainer (see "Relay").
   - `worker_done` with outcome `failed`: state `failed`, then report the reason in full. Release, retry or drop only on the maintainer's word.
   - A question or an escalation: see "Relay".
   - The maintainer's review comments on an item: send them to the item's worker with `orca orchestration send --to dispatch:<id> --subject 'Review <id>' --body-file .claude/orca/<id>-review-<n>.md`, word for word. Set the state to `running`.
   - Any other message from the maintainer: act on it first.
2. **Liveness**, at session start and after an Orca restart: `orca orchestration worker-list --environment local`. A worker that `exited` with an intact tree, no `worker_done` and no escalation gets one `send`: "Orca restarted, resume where you stopped; check git status and nested agents first". Record it and tell the maintainer. Any other exit, a dirty tree or a second exit gets state `failed` and is the maintainer's to decide.
3. **Merging**: for each row in `review`, one at a time. A pull request that waits for the maintainer's word is left alone until the word comes. Start again from the first point when the worker has committed since the push, and when the word comes and, after `git fetch origin`, `origin/main` has moved.
   - In the item's tree, when `git status --short` is empty: `git fetch origin`, then `git merge origin/main`, and commit the merge (the check follows before the push). Two conflicts are resolved here: in `CHANGELOG.md`, where items ran side by side, every line stays; in the plan's table, on a second pass, the rows of `origin/main` stay and this item's row is `merged`. Any other conflict: `git merge --abort` and tell the maintainer.
   - Only then set the item's plan row to `merged`, if it has one: set earlier, neighbouring rows of the table conflict.
   - Run `bash scripts/dev/check.sh`. If it does not exit 0, undo the row (`git restore <plan file>`), push nothing and tell the maintainer. If it does, commit the row by explicit path and push the branch as `<id>`: `git push origin HEAD:refs/heads/<id>`.
   - Open the pull request, unless it is open already: `gh pr create --base main --head <id> --title '<title>' --body-file .claude/orca/<id>-pr.md`.
   - Merge it when every condition for that in `docs/orca.md` → "Branches and merging" holds, or on the maintainer's word: `gh pr merge <number> --merge --match-head-commit <commit>`, where the commit is the HEAD of the item's tree. Otherwise tell the maintainer what it waits for, and write that and the number in the ledger's Notes.
   - After the merge, in the main tree: `git fetch origin`, then `git merge --ff-only origin/main`.
   - `orca orchestration worker-release --environment local --dispatch <id>`, state `released`;
   - then `orca worktree rm --environment local --worktree path:<tree> --delete-branch` and `git push origin --delete <id>`, only when every condition for the removal in `docs/orca.md` → "Branches and merging" holds.
   
   A dirty tree or a failed removal: no retry, no `--force`; tell the maintainer.
4. **Capacity**: start a worker only when all of these hold, otherwise end the turn:
   - fewer than 4 rows hold a place;
   - `claude-budget status` (the day line and the weekly stop) has room left: no start with less than 1 point left, and never `budget grant`;
   - no row is in `asking`.
5. **Pick** from `origin/main` only, after `git fetch origin` (`git show origin/main:plans/<file>`; `git ls-tree --name-only origin/main plans/` lists the files), and keep local `main` fast-forwarded to it. Take the lowest-numbered plan `NNN-*.md` whose Status is `approved` or `in progress` (never `plans/README.md`). In it, take the first row that meets all of these:
   - its state is `ready`;
   - every row it depends on is `merged`;
   - it has no ledger row, in any state; an item is run again only on the maintainer's word;
   - when its Kind is `behaviour`, no other `behaviour` row holds a place.
   
   No such row in that plan: look in the next one, but only when its Status records the maintainer's word that it may start early; otherwise end the turn. Without that word, a later plan does not start before the earlier one is `done` or `dropped`.
6. **Start**: write `.claude/orca/<id>.md` (see "Worker spec"), then run
   `orca orchestration worker-start --environment local --worktree new-top-level --repo id:<repoId> --name <id> --base-branch origin/main --agent claude --model <row model id> --effort <row effort> --setup run --spec-file .claude/orca/<id>.md`.
   Get `<repoId>` once from `orca repo list --json`. Then:
   - add the ledger row with state `running`;
   - label the tree: `orca worktree set --environment local --worktree path:<tree> --workspace-status in-progress --comment "<plan>: <item>"`.
   
   If the start fails, read `failedStage` and tell the maintainer. In `ask` mode, this step waits for the maintainer's yes.
7. Capacity left and another eligible row: back to step 4.

The ledger holds the live state of a row; in the plan, the coordinator sets only `merged` by itself (wake step 3). Setting a row to `ready` or any other state, and a plan's Status, is the maintainer's decision. The coordinator writes it down through a pull request: together with an item it merges at once, or on a branch of its own from `origin/main`, made in the main tree, which goes back to `main` right after. For a pull request that holds nothing else, the decision itself is the maintainer's word: when `check.sh` exits 0, the coordinator merges it as in wake step 3, fast-forwards local `main` and deletes the branch, local and remote.

## Worker spec (`.claude/orca/<id>.md`)

```
Task: Soliton work item <id> of plans/<plan file>: <item text>. The plan is the authority; this spec only points to it.
You are a Soliton Orca worker. Read CLAUDE.md, .claude/harness/worker.md, docs/BRIEF.md and the plan.
First run bash scripts/dev/check.sh; if it does not exit 0, ask the coordinator before any work.
Do this one item in this tree. Run bash scripts/dev/check.sh until it exits 0, get the independent review the worker role names, and commit by explicit path.
A decision the plan does not settle: ask the coordinator with the options and your recommendation, end your turn, and continue with the answer.
Finish with exactly one worker_done: succeeded (branch, commits, check result, review result, open questions) or failed with the reason.
Placement: this machine (local), the project's only Orca host.
```

## Relay

- **Questions for the maintainer** (a decision the plan does not settle, anything only the maintainer decides): set the state to `asking`. The coordinator never answers them itself.
  - Show the question **verbatim and in full**, as a quoted block with every option, default and the worker's recommendation. Translate a question in English into Ukrainian, with nothing dropped.
  - After the quote, put the coordinator's own view in a separate block, "Моя думка". Mark any option the worker did not propose as the coordinator's own.
  - Write the maintainer's answer word for word to `.claude/orca/<id>-reply-<n>.md`, run `orca orchestration reply --id <message_id> --body-file <that file>`, and set the state to `running`.
- **Other questions**: reply only when the answer follows from the plan, the brief, CLAUDE.md or the maintainer's instructions. Otherwise ask the maintainer.
- **Escalations**:
  - `lost`: run `orca orchestration worker-show --environment local --dispatch <id>` first.
  - `unverifiable` liveness authorizes nothing: report it.
  - `exited` or another stop reason: state `failed`, then tell the maintainer, and retry or release only on their word.
  
  The exception is wake step 2: one resume follow-up after an Orca restart.
- **Results** (`worker_done`) may be condensed. Name the branch, what changed, the check and review results, and every open question in full.
- **Reports**: one line per event to the maintainer, in Ukrainian, in words: dispatched, asking, ready for review, waiting for their word, merged, failed, released.

## Never

- Push to `main` directly: nothing local stops it. Force-push, squash, rebase or reset a branch.
- Merge, push, commit or edit a tracked file outside wake step 3 and the maintainer's decisions on plan states.
- Answer a question that is the maintainer's, or run `budget grant`.
- Delete a worktree, branch or file, except the removal after a merge in wake step 3 and a merged branch of its own.
- Make checkouts for workers, or steer or read a worker through its terminal (use `send` and `worker-read`).
- Start a second worker for an item that has a ledger row, unless the maintainer says so.
