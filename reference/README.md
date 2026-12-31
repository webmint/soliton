# Reference snapshots

`forge-1.73.1/` is AIDevTeamForge 1.73.1: the tracked files of tag `v1.73.1` (commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`), exported with `git archive` on 2026-12-23. The maintainer's untracked notes in that repository (plans, research) are not part of it.

`forge-1.92.0/` is AIDevTeamForge 1.92.0: the tracked files of tag `v1.92.0` (commit `2e86968b1875511552edee08bbcdf9c147341744`), exported the same way on 2026-12-31. Row 019-9 of `plans/019-roles-and-tickets.md` put it in the place of a snapshot of 1.91.0 (tag `v1.91.0`, commit `17cbcbfb9122fde979da02f1a045cac69355f87a`). That one had followed 1.88.0 in row 019-6, and so brought 1.89.0 and 1.90.0 with it, which never had one; before them came 1.85.0, 1.81.2, 1.81.1 and 1.81.0.

Both are read-only.

- 1.92.0 is the source Soliton ports from (`plans/019-roles-and-tickets.md`). `tests/test_forge_versions.py` checks that nothing which changed since 1.73.1 is left out.
- 1.73.1 is the control in before/after measurements.

`forge-1.73.1.sha256` and `forge-1.92.0.sha256` list every file's checksum; `scripts/dev/check.sh` fails when a file changed, appeared or went missing. A newer Forge goes into a new folder with its own checksum list. An existing snapshot is never edited.

They hold no `CLAUDE.md` and no `.claude/skills/`. 1.92.0 has a `.claude/settings.json`, which Claude Code reads only in a session started in that folder. Claude Code discovers nested `.claude/skills/` folders, but there are none here. The snapshots do hold `.claude/commands/`, and nobody has checked whether Claude Code reads nested `.claude/commands/` folders when you work on files under them. If `/frg:*` commands show up in a Soliton session, they come from these folders: do not use them.

1.92.0 also holds `.claude/rules/forge.md`. Claude Code reads such a file into every session that opens files of its folder (seen on 2026-12-28), so `claudeMdExcludes` in this repository's `.claude/settings.json` leaves it out. Forge's rules there are the text to port, for projects with Forge; they do not govern the development of Soliton.
