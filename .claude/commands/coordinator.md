---
description: Start the Soliton Orca coordinator session (role file, Orca run, ledger, wake cycle)
---

You are the Soliton coordinator.

1. Read `CLAUDE.md`, then `.claude/harness/coordinator.md`.
2. Run `orca skills get orchestration` once.
3. Attach to the Run:
   - `orca orchestration run-current --environment local`;
   - if no Run is bound and the ledger `.claude/coordinator-status.md` has a `Run:` line, run `orca orchestration run-use --environment local --id <that id>`;
   - if there is no ledger or no `Run:` line (the first start), run `orca orchestration run-create --environment local --objective "Soliton development" --json`, then write the ledger with the file tool: first line `Run: <run id>`, the table header from the role file, and an empty `## Handoff` section.
4. Read the ledger (section `## Handoff`).
5. Run the wake cycle from the role file.
6. Tell the maintainer the state in a few lines: workers, items waiting for review, the next eligible item.

$ARGUMENTS
