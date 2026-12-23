# Orca workspace

Soliton is developed in Orca IDE. A coordinator session sends each eligible plan work item to an Orca worker. Each worker gets its own git worktree, does that one item there and reports back. The maintainer merges.

The pattern follows the Orca setup the maintainer runs on another project (2026-11-25 to 2026-11-28). Its stack slots, archive hook and scheduled wake are left out. Soliton starts no local services, so there is nothing to stop when a tree is removed. It has no remote and no CI, so no GitHub event needs watching.

## Files

- `orca.yaml` holds the `scripts.setup` hook.
- `scripts/orca/setup.sh` checks that `python3`, `claude`, `git`, `orca` and `claude-budget` are on the PATH, then runs `scripts/dev/check.sh`. It changes nothing.
- `.claude/harness/coordinator.md` and `.claude/harness/worker.md` are the role files.
- `.claude/commands/coordinator.md` (`/coordinator`) starts a coordinator session.
- There is no `.worktreeinclude`: a worker tree needs no gitignored file. `.claude/settings.local.json` is user-specific.

## One-time setup

0. **Commit the initial tree** on `main`, with `reference/` included. Orca creates worker trees from committed `main`, and the setup check needs the snapshot.
1. Add the repository: `orca repo add --path /Users/<you>/Projects/private/soliton --json`.
2. Base ref. There is no remote yet, so new worktrees start from local `main`: `orca repo set-base-ref --repo id:<repoId> --ref main --json`. This is unverified: `orca repo search-refs --repo id:<repoId> --query main` shows whether Orca offers a local ref. Once a remote exists, switch to `origin/main`.
3. Worktree location: Settings → the project → "Worktree location" (Ukrainian UI: «Розташування worktree») = `/Users/<you>/Projects/private/soliton-worktrees`. Give an **absolute** path, because Orca does not expand `~` there (observed 2026-11-25). Orca adds a `<repo name>/` folder under it. The coordinator reads the path from `orca repo show --json`.
4. Hooks: Settings → the project → section "Worktree hooks" (Ukrainian UI: «Хуки worktree») → "When to run setup" (Ukrainian UI: «Коли запускати налаштування») → turn on **wait for setup before starting the agent** (Ukrainian UI: «Чекати завершення налаштування перед запуском агента»); searching the settings for "wait" (Ukrainian UI: «чекати») finds it. In the same section, "orca.yaml scripts" (Ukrainian UI: «Скрипти orca.yaml») → approve, so setup runs without a prompt. The new-workspace card has the same switch ("wait before agent"; Ukrainian UI: «Чекати перед агентом»), and it is saved for the project. In start-immediately mode (the default) setup runs beside the agent, so a red tree would not stop it. The CLI has no flag for this setting. The worker also runs `check.sh` first. The coordinator starts workers with `--setup run`, so the `orca.yaml` commands run without a separate approval.
5. Start the coordinator: open a Claude session in the main tree inside Orca and run `/coordinator`. On the first start it creates the Run and the ledger `.claude/coordinator-status.md` (gitignored). A Run can only be created from a terminal inside Orca.

Done on 2026-12-23 through the CLI: step 0 (commit `872c0bb`), step 1 (repo id `ae568e2b-773b-4b33-bad5-cf859f9818e9`), step 2 (Orca lists local `refs/heads/main`; base ref set to `main`), step 3 (`orca project setup-update --setup <repo id> --worktree-base-path …`). Still to do: step 4 in the app, then step 5.

## Branches and merging

- The coordinator starts each worker with `--name <item id>`. The worker commits on the branch Orca created for its tree, and the coordinator records that branch in its ledger.
- Only the maintainer merges. From the main tree, run `git merge --no-ff <branch>`, then set the plan row to `merged` and commit the plan. Then tell the coordinator ("merged <id>"), because a merge wakes nothing. Review comments go the same way: "review <id>: …".
- After a merge, the coordinator removes the worker's tree, and only when all of these hold:
  - the branch is merged into `main`;
  - the dispatch is released;
  - the path is inside the worktree base path;
  - `git -C <tree> status --short` is empty.
- Measurement logs and fixtures never stay in a worker tree. Fixtures go in the session scratchpad, logs in a folder outside every worktree that the maintainer names.

## By hand

- Workers and their state: `orca orchestration worker-list --environment local`.
- Worktrees: `orca worktree ps --environment local --json`.
- Check a tree without Orca: `bash scripts/dev/check.sh`.
