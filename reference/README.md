# Reference snapshots

`forge-1.73.1/` is AIDevTeamForge 1.73.1: the tracked files of tag `v1.73.1` (commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`), exported with `git archive` on 2026-12-23. The maintainer's untracked notes in that repository (plans, research) are not part of it.

`forge-1.81.2/` is AIDevTeamForge 1.81.2: the tracked files of tag `v1.81.2` (commit `6718c210479510f0d82f530ddda850852b63db67`), exported the same way on 2026-12-25. It took the place of a snapshot of 1.81.1, and that one of 1.81.0, all from the same day (rows 017-6 and 017-7 of `plans/017-forge-1.81.md`).

Both are read-only.

- 1.81.2 is the source of the plugin: every ported text stands on it (`plans/017-forge-1.81.md`), and `tests/test_forge_versions.py` checks that nothing which changed since 1.73.1 was left out.
- 1.73.1 is the control in before/after measurements.

`forge-1.73.1.sha256` and `forge-1.81.2.sha256` list every file's checksum; `scripts/dev/check.sh` fails when a file changed, appeared or went missing. A newer Forge goes into a new folder with its own checksum list. An existing snapshot is never edited.

They hold no `CLAUDE.md`, `.claude/skills/` or settings file. Claude Code discovers nested `.claude/skills/` folders, but there are none here. The snapshots do hold `.claude/commands/`, and nobody has checked whether Claude Code reads nested `.claude/commands/` folders when you work on files under them. If `/frg:*` commands show up in a Soliton session, they come from these folders: do not use them.
