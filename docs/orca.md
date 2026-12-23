# Orca workspace

Soliton is developed in Orca IDE. A coordinator session sends each eligible plan work item to an Orca worker. Each worker gets its own git worktree, does that one item there and reports back. The coordinator brings the result to `main` through a pull request; what needs the maintainer's word is under "Branches and merging". Orca belongs to the development of Soliton only: the plugin does not need it.

The pattern follows the Orca setup the maintainer runs on another project (2026-11-25 to 2026-11-28). Its stack slots, archive hook and scheduled wake are left out. Soliton starts no local services, so there is nothing to stop when a tree is removed. It has no CI, and the coordinator merges the pull requests itself, so no GitHub event needs watching.

## Files

- `orca.yaml` holds the `scripts.setup` hook.
- `scripts/orca/setup.sh` checks that `python3`, `claude`, `git`, `orca` and `claude-budget` are on the PATH, then runs `scripts/dev/check.sh`. It changes nothing.
- `.claude/harness/coordinator.md` and `.claude/harness/worker.md` are the role files.
- `.claude/commands/coordinator.md` (`/coordinator`) starts a coordinator session.
- There is no `.worktreeinclude`: a worker tree needs no gitignored file. `.claude/settings.local.json` is user-specific.

## One-time setup

0. **The initial tree** is on `main` of the remote, with `reference/` included. Orca creates worker trees from `origin/main`, and the setup check needs the snapshot.
1. Add the repository: `orca repo add --path /Users/<you>/Projects/private/soliton --json`.
2. Base ref. New worktrees start from `origin/main`: `orca repo set-base-ref --repo id:<repoId> --ref origin/main --json`. `orca repo show --repo id:<repoId> --json` shows it as `worktreeBaseRef`.
3. Worktree location: Settings → the project → "Worktree location" (Ukrainian UI: «Розташування worktree») = `/Users/<you>/Projects/private/soliton-worktrees`. Give an **absolute** path, because Orca does not expand `~` there (observed 2026-11-25). Orca adds a `<repo name>/` folder under it. The coordinator reads the path from `orca repo show --json`.
4. Hooks: Settings → the project → section "Worktree hooks" (Ukrainian UI: «Хуки worktree») → "When to run setup" (Ukrainian UI: «Коли запускати налаштування») → turn on **wait for setup before starting the agent** (Ukrainian UI: «Чекати завершення налаштування перед запуском агента»); searching the settings for "wait" (Ukrainian UI: «чекати») finds it. In the same section, "orca.yaml scripts" (Ukrainian UI: «Скрипти orca.yaml») → approve: without the approval, setup does not run. The new-workspace card has the same switch ("wait before agent"; Ukrainian UI: «Чекати перед агентом»), and it is saved for the project. In start-immediately mode (the default) setup runs beside the agent, so a red tree would not stop it. The CLI has no flag for this setting. The coordinator starts workers with `--setup run`, but that does not replace the approval: on 2026-12-23 every such start returned that the `orca.yaml` setup was skipped because it was not approved, with the wait switched on. Until the approval is given, the worker's own first run of `check.sh` is the only check of its tree.
5. Start the coordinator: open a Claude session in the main tree inside Orca and run `/coordinator`. On the first start it creates the Run and the ledger `.claude/coordinator-status.md` (gitignored). A Run can only be created from a terminal inside Orca.

Done on 2026-12-23 through the CLI: step 0 (commit `872c0bb`), step 1 (repo id `ae568e2b-773b-4b33-bad5-cf859f9818e9`), step 2 (first with local `main`; `origin/main` since the remote exists), step 3 (`orca project setup-update --setup <repo id> --worktree-base-path …`). Later the same day: step 5, and of step 4 the switch to wait for setup (`orca repo show` gives `wait-for-setup`). Still to do: the approval of the `orca.yaml` scripts in the app (step 4).

## Branches and merging

- The remote is https://github.com/webmint/soliton (`origin`), public. A ruleset on `main` lets changes in only through a pull request, with no force push, no deletion and no bypass, also not for the maintainer. Never `git push` to `main` directly: nothing local stops it.
- Only the maintainer has write access. The coordinator and the workers act through the maintainer's account, so who merges rests on the rules here, not on GitHub.
- The coordinator starts each worker from `origin/main` with `--name <item id>`. The worker commits on the branch Orca created for its tree, and the coordinator records that branch in its ledger. The worker neither pushes nor opens a pull request.
- The coordinator pushes the branch and opens the pull request (the steps: `.claude/harness/coordinator.md`, wake step 3). It merges the pull request itself, with a merge commit and not a squash, when all of these hold:
  - `scripts/dev/check.sh` exits 0;
  - the independent review left no must-fix, where the worker role requires one;
  - no question for the maintainer about the pull request's item is open;
  - it brings no plan to approve, and its item is not of Kind `behaviour`: these two always wait for the maintainer's word.
- Everything else waits for the maintainer's word too. The maintainer tells the coordinator ("merge <id>"), because nothing on GitHub wakes it. Review comments go the same way: "review <id>: …".
- After a merge, the coordinator removes the worker's tree and the remote branch, and only when all of these hold:
  - the branch is merged into `origin/main`;
  - the dispatch is released;
  - the path is inside the worktree base path;
  - `git -C <tree> status --short` is empty.
- Measurement logs and fixtures never stay in a worker tree. Fixtures go in a folder of their own from `mktemp -d` under `$TMPDIR`, outside every worktree and outside the session scratchpad (`CLAUDE.md`, "Running the plugin"); logs go in a folder outside every worktree that the maintainer names.

## By hand

- Workers and their state: `orca orchestration worker-list --environment local`.
- Worktrees: `orca worktree ps --environment local --json`.
- Check a tree without Orca: `bash scripts/dev/check.sh`.
