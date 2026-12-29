# Soliton: development

Soliton is a spec-driven development harness shipped as a Claude Code plugin. This file governs developing it; it is not shipped (the plugin is `plugin/`). Start with `docs/BRIEF.md`.

## Layout

| Path | What |
|---|---|
| `plugin/` | The plugin: `.claude-plugin/plugin.json`, `skills/`, `agents/`, `layers/` (stack layer presets), `lib/` (shared step files read by path), `checklists/`, `templates/` (starting texts for a project's own files), `scripts/`, `hooks/` |
| `.claude-plugin/marketplace.json` | The marketplace that lists `plugin/` |
| `reference/forge-1.85.0/` | Read-only snapshot of Forge 1.85.0: the source to port from, from plan 018 on (`reference/README.md`) |
| `reference/forge-1.81.2/` | Read-only snapshot of Forge 1.81.2: the source of what plan 018 has not moved yet |
| `reference/forge-1.73.1/` | Read-only snapshot of Forge 1.73.1: the control for measurements |
| `plans/` | Numbered plans with work-item tables (`plans/README.md`) |
| `docs/` | `BRIEF.md`, `orca.md` |
| `scripts/dev/` | Development checks; `scripts/orca/` the Orca setup hook |
| `tests/` | Repository tests (`python3 scripts/dev/run_tests.py`) |
| `.claude/harness/` | Orca roles: `coordinator.md`, `worker.md` |

## Rules

- **Checks before every commit**: `bash scripts/dev/check.sh` exits 0 (plugin and marketplace validation, tests, the reference snapshots unchanged).
- **The reference is read-only.** Never edit, move or reformat anything under `reference/`. Port by copying into `plugin/` and changing the copy.
- **Changes go through a plan.** A change to plugin text or behaviour is a work item of a numbered plan in `plans/`. The maintainer, or a worker whose item is writing the plan, writes it, and it gets an independent review before the maintainer approves it (`plans/README.md`). Status lines and row states need no work item.
- **One behaviour change at a time, measured.** A behaviour change is compared with Forge 1.73.1 on the same recorded features before it is accepted. At most one `behaviour` item is in flight; `mechanical` items may run beside it (`plans/README.md`).
- **Consistency over invention.** Take Forge's measured text and form where they work; an invention is allowed only when needed and is named as one in the plan and the commit.
- **Instruction text gets an independent review** before it is committed: a reviewer that did not write it reads the change against the plan.
- **Files in English.** Talk with the maintainer in Ukrainian; every file, commit message and plan is English.
- **No real projects.** No client or project names, ticket keys, people or pull-request numbers in files, tests, commits or the changelog; use placeholders.
- **Plugin paths.** Plugin files refer to each other through `${CLAUDE_PLUGIN_ROOT}` in skills, agents and hook commands, and through `<PLUGIN>` in files that are read (plan 003, P5); project files keep project-relative paths. Never hard-code a cache path of an installed plugin.
- **`main` changes only through a pull request** (`docs/orca.md`, "Branches and merging"). Never `git push` to `main` directly: nothing local stops it.
- **Commits** by explicit path (`git add <paths>`), never `git add -A`: other sessions may work in other worktrees of this repository. End commit messages with the trailer the session's harness gives.
- **Budget**: check `claude-budget status` before starting a measurement run or an Orca worker.

## Running the plugin

- One session with the plugin loaded: `claude --plugin-dir ./plugin` (from a test project, give the absolute path).
- Validate: `claude plugin validate --strict plugin` and `claude plugin validate --strict .`.
- Measurement fixtures go in a folder of their own from `mktemp -d` under `$TMPDIR`, outside every worktree and outside the session scratchpad: Claude Code does not load the `CLAUDE.md` of a project that lies in the scratchpad. Every arm of a comparison runs in the same kind of place. Check in the first session that `CLAUDE.md` is loaded, and delete the folder after the run. The logs are kept in a folder outside every worktree that the maintainer names, never in a worktree.

## Orca

Development runs in Orca IDE: `docs/orca.md`. The coordinator reads `.claude/harness/coordinator.md`, a worker `.claude/harness/worker.md`.
