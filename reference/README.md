# Reference snapshots

`forge-1.73.1/` is AIDevTeamForge 1.73.1: the tracked files of tag `v1.73.1` (commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`), exported with `git archive` on 2026-12-23. The maintainer's untracked notes in that repository (plans, research) are not part of it.

`forge-1.81.2/` is AIDevTeamForge 1.81.2: the tracked files of tag `v1.81.2` (commit `6718c210479510f0d82f530ddda850852b63db67`), exported the same way on 2026-12-25. It took the place of a snapshot of 1.81.1, and that one of 1.81.0, all from the same day (rows 017-6 and 017-7 of `plans/017-forge-1.81.md`).

`forge-1.85.0/` is AIDevTeamForge 1.85.0: the tracked files of tag `v1.85.0` (commit `ae5851c641fac0521ed0a5987d90a8fecf3c13f1`), exported the same way on 2026-12-28.

All three are read-only.

- 1.85.0 is the source Soliton ports from (`plans/018-forge-1.85.md`). `tests/test_forge_versions.py` checks that nothing which changed since 1.81.2 is left out.
- 1.81.2 is the source of the files that still wait for their row of that plan: `STILL_BEFORE` in `tests/port_rules.py` lists them. Row 018-4 empties the list and deletes the snapshot.
- 1.73.1 is the control in before/after measurements.

`forge-1.73.1.sha256`, `forge-1.81.2.sha256` and `forge-1.85.0.sha256` list every file's checksum; `scripts/dev/check.sh` fails when a file changed, appeared or went missing. A newer Forge goes into a new folder with its own checksum list. An existing snapshot is never edited.

They hold no `CLAUDE.md` and no `.claude/skills/`. 1.85.0 has a `.claude/settings.json`, which Claude Code reads only in a session started in that folder. Claude Code discovers nested `.claude/skills/` folders, but there are none here. The snapshots do hold `.claude/commands/`, and nobody has checked whether Claude Code reads nested `.claude/commands/` folders when you work on files under them. If `/frg:*` commands show up in a Soliton session, they come from these folders: do not use them.

1.85.0 also holds `.claude/rules/forge.md`. Claude Code reads such a file into every session that opens files of its folder (seen on 2026-12-28), so `claudeMdExcludes` in this repository's `.claude/settings.json` leaves it out. Forge's rules there are the text to port, for projects with Forge; they do not govern the development of Soliton.
