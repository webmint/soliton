# Plans

One file per plan: `NNN-<slug>.md`, numbered in order (`001-spike.md`, `002-…`). Plans execute in numeric order; a plan may start before the earlier one is `done` when the maintainer says so, and its Status then records it. A finished plan stays as written. Its numbers are never "fixed" afterwards.

**Who writes a plan.** The maintainer, in a session of their own, or a worker whose work item is "write plan NNN". The plan gets an independent review: a reviewer that did not write it reads it against the brief. The maintainer approves it, and it reaches `main` through a pull request. Workers start from `origin/main`, so the coordinator dispatches only what is there: a plan, its Status and its `ready` rows count only once they are on `origin/main`.

## A plan holds

1. **Goal**: one paragraph saying what changes for a Soliton user.
2. **Source**: the Forge 1.81.1 files it ports from (`reference/forge-1.81.1/...`). Write "none" for something new, and name it as an invention.
3. **Work items**: the table below.
4. **Measurement**: what it is compared against, how, and the pass line. Write "none" with the reason for a change that does not alter behaviour.
5. **Status**: `draft`, `approved`, `in progress`, `done` or `dropped`, with the date. The maintainer decides it; the coordinator writes it down through a pull request.

## Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 001-1 | … | behaviour | — | claude-opus-5-6 / high | draft |

- **Id**: `<plan>-<n>`. The coordinator starts the item's worker with `--name <id>`. The branch is the one Orca creates for that tree.
- **Kind**: `behaviour` when the item changes what the plugin does (it is then measured), or `mechanical` (paths, fixtures, docs, checks). At most one `behaviour` item is in flight at a time, so two changes never mix in one before/after comparison.
- **Model**: the exact model id as `orca agent models` lists it, then the effort. The maintainer sets it. The coordinator only proposes.
- **State**: `draft` (not dispatchable), `ready`, `merged` or `dropped`. The coordinator sets `merged` in the item's branch, as part of merging it. Every other state is the maintainer's decision, and the coordinator writes it down through a pull request. While a row runs, its live state is in the coordinator's ledger, not here.
