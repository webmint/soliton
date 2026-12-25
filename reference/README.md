# Reference snapshots

`forge-1.73.1/` is AIDevTeamForge 1.73.1: the tracked files of tag `v1.73.1` (commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`), exported with `git archive` on 2026-12-23. The maintainer's untracked notes in that repository (plans, research) are not part of it.

`forge-1.81.0/` is AIDevTeamForge 1.81.0: the tracked files of tag `v1.81.0` (commit `1905e02429ab099f97d82784d6b5701fc1bd0fec`), exported the same way on 2026-12-25.

Both are read-only.

- 1.81.0 is the source Soliton ports from (`plans/017-forge-1.81.md`). Until that plan is done, some files of the plugin still stand on 1.73.1: `STILL_BEFORE` in `tests/port_rules.py` lists them, each with the row that moves it.
- 1.73.1 is the control in before/after measurements.

`forge-1.73.1.sha256` and `forge-1.81.0.sha256` list every file's checksum; `scripts/dev/check.sh` fails when a file changed, appeared or went missing. A newer Forge goes into a new folder with its own checksum list. An existing snapshot is never edited.

They hold no `CLAUDE.md`, `.claude/skills/` or settings file. Claude Code discovers nested `.claude/skills/` folders, but there are none here. The snapshots do hold `.claude/commands/`, and nobody has checked whether Claude Code reads nested `.claude/commands/` folders when you work on files under them. If `/frg:*` commands show up in a Soliton session, they come from these folders: do not use them.
