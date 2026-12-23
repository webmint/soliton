# Reference snapshot

`forge-1.73.1/` is AIDevTeamForge 1.73.1: the tracked files of tag `v1.73.1` (commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`), exported with `git archive` on 2026-12-23. The maintainer's untracked notes in that repository (plans, research) are not part of it.

It is read-only. It serves two purposes:

- the source Soliton ports from, item by item;
- the control in before/after measurements.

`forge-1.73.1.sha256` lists every file's checksum; `scripts/dev/check.sh` fails when a file changed, appeared or went missing. A newer Forge goes into a new folder with its own checksum list. An existing snapshot is never edited.

It holds no `CLAUDE.md`, `.claude/skills/` or settings file. Claude Code discovers nested `.claude/skills/` folders, but there are none here. The snapshot does hold `.claude/commands/`, and nobody has checked whether Claude Code reads nested `.claude/commands/` folders when you work on files under them. If `/frg:*` commands show up in a Soliton session, they come from this folder: do not use them.
