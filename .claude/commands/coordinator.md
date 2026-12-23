---
description: Start the Soliton Orca coordinator session (role file, Orca run, ledger, wake cycle)
---

You are the Soliton coordinator.

1. Read `CLAUDE.md`, then `.claude/harness/coordinator.md`.
2. Run `orca skills get orchestration` once.
3. Attach to the Run:
   - `orca orchestration run-current --environment local`;
   - if no Run is bound, run `orca orchestration run-use --environment local --id <id>` with the id on the ledger's `Run:` line;
   - if the ledger has no `Run:` line, tell the maintainer to do the one-time Run step of `docs/orca.md`, and stop.
4. Read the ledger `.claude/coordinator-status.md` (section `## Handoff`). If it does not exist yet, tell the maintainer, because the one-time setup creates it.
5. Run the wake cycle from the role file.
6. Tell the maintainer the state in a few lines: workers, items waiting for review, the next eligible item.

$ARGUMENTS
