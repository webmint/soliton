# Changelog

## [Unreleased]

### Added
- The repository: a plugin skeleton (`plugin/`) and the marketplace that lists it.
- A read-only snapshot of Forge 1.73.1 (`reference/forge-1.73.1/`) with a checksum list.
- Development checks (`scripts/dev/check.sh`) and repository tests.
- Orca IDE setup: the `orca.yaml` setup hook, the coordinator and worker roles, and the `/coordinator` command.
- The brief (`docs/BRIEF.md`) and the plan conventions (`plans/README.md`).
- The fixture and checker that compare the plugin's engineer with Forge's, and the control runs (`docs/measurements/002-union.md`).
- The test rules (`plugin/lib/_test-rules.md`): six rules that say what a test must prove, ported from Forge 1.73.1. `soliton:engineer` follows them when it writes tests.
- The hook that mixes a project's layer into the plugin's engineer at launch (`plugin/hooks/mix-layer.py`). It acts only on `soliton:engineer`.
- The first agent, `soliton:engineer`, and the first layer preset, `frontend`: Forge 1.73.1's frontend engineer, divided into general rules and a project's part. A project that keeps `.claude/soliton/agents/frontend.local.md` gets a frontend engineer by launching the agent with `Layer: frontend`; with it the hook and the test rules above take effect.
- The rules of the port as a test helper (`tests/port_rules.py`): a file ported from Forge 1.73.1 may differ from it only by the common replacements and the departures its plan names. The repository tests now also check every plugin file for names of Forge and of the development setup, for models outside the one list, and for references that lead nowhere.
- The first skill, `/soliton:report-bug`: it files a bug in `bugs/` for later, as Forge 1.73.1's command does. The skills its closing message names, `/soliton:fix` and `/soliton:specify`, do not exist yet.
- The first scripts (`plugin/scripts/`), ported from Forge 1.73.1: `git_read.py`, `quality_profile.py` and `gate.sh`. Forge's scripts take the project they stand in; the new `project_root.py` finds it from the folder a command runs in, because these stand in the plugin. Nothing calls them yet.
- The step files of `implement`, the storage rules, the session rules and the checklists `task-review` and `test-lens` (`plugin/lib/`, `plugin/checklists/`), ported from Forge 1.73.1. Nothing reads them yet; the skill `implement` will.
- The other scripts of `implement`, ported from Forge 1.73.1: `ratchet.py`, `check-canonical-sources.py`, `count-tools.py`, `task-review.py`, `wip-commits.py`, `new-exports.py`, `comment_lint.py` and `wave-preflight.py`; and the files of three hooks, not registered yet: the task-review guard and the context guard from Forge, silent in a project without `.claude/soliton/`, and the new `allow-plugin-read.py`, which allows reading the plugin's own files in every repository. Nothing calls them yet.
- The checklists of the three gates, `spec-gate`, `plan-gate` and `breakdown-gate` (`plugin/checklists/`), ported from Forge 1.73.1, and the empty form of a project's own part of a checklist (`plugin/templates/checklist.local.md`): its own items from id 501, general items it takes out, and the switch of the gate. Nothing reads them yet; the skills `specify`, `plan` and `breakdown` will.
- Part 2 of the general rules, the workflow (`plugin/lib/_session-flow.md`), and the starting text of a project's own `CLAUDE.md` (`plugin/templates/CLAUDE.project.md`), both from Forge 1.73.1's `CLAUDE.md` template, and the hook that gives the general rules to every session and subagent of a project with `.claude/soliton/`, except the subagents Explore, Plan and `soliton:explorer`; a fork inherits them (`plugin/hooks/general-rules.py`). The hook is not registered yet, so nothing changes in a session.
- The step files of `research` and `specify` (`plugin/lib/`): the questions a spec asks, the approval one item at a time, the independent review before a hard gate, the check against the user's own request, and one intent across several repositories; ported from Forge 1.73.1. A project switches a gate off, or adds its own items, in its own part of the checklist. Nothing reads them yet; the two skills will.
- The scripts `project-docs.py` (which document under `docs/` covers what, which are broken or out of date) and `spec_refs.py` (the shared reading of citations), ported from Forge 1.73.1. Nothing calls them yet; the skill `fix` will.
