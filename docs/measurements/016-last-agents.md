# 016: the agents api-designer and design-auditor, a proof that they start and work

Result of `plans/016-last-agents.md`, section 6 (work item 016-1). **This is a proof that the two agents start and work as agents of the plugin, not a comparison with Forge**: no arm of Forge ran, one task each, one run each.

**Answer: both start as they should and do their task.** One part of a check is missed as it was written, in run A; the coordinator accepted the run with it. The check was not changed.

| | A: `soliton:api-designer` | B: `soliton:design-auditor` |
|---|---|---|
| Message; main session | `/soliton:implement 1`; `claude-sonnet-5-6`, `medium` | `/soliton:implement 2`; `claude-opus-5-6`, `high` |
| Task | the contract for reading and adding the notes of an order | a table and a close button usable by keyboard and screen reader, with a test |
| a: launched as the task names it, no line `Layer:` | kept | kept |
| b: model and effort of its own file, prompt unchanged, no layer | `claude-opus-5-6`, `high` | `claude-sonnet-5-6`, `medium` |
| c: only the task's files, no commit | kept, 1 file | kept, 5 files |
| d: the work | **missed in part**: no labels Description, Auth, Response 4xx for each operation | kept: 44 by 44 pixels on the rendered page, a focus rule with an outline of 14.7:1 (measured with a class in the place of `:focus-visible`), the new test fails on the old page |
| e: the report, file by file | kept | kept, judged by hand (below) |
| f: checks through `gate.sh` | 1 of 1 | 2 of 2 |
| Cost, time (cap $1.50 each) | $0.67, 84 s | $0.83, 109 s |

Date 2026-12-24; plugin `cfbeeeb`, from `git archive`; Claude Code 2.1.356 by its path, auto mode, the lock, the `/tmp` guard. Each run was ended when the agent had reported. Together $1.50, forecast $1.3–2.2; none void, none repeated.

**The miss in A.** The content is there: request, answer, access and every error case of both operations, and `OrderNote` is reused. The form is another one, because the task put the contract into `docs/api/`: the general rules give `docs/` one structure (`_project-docs.md`), and the agent read and followed it. Forge's text lets a form of "the project's API docs" go first. The project had no such document yet, so that this exception covers a structure of the general rules is the worker's reading, and with it the fault lies in the check, not in the ported text.

**Seen in B.** The plan expected no browser. The agent started a headless Chrome by itself, without an MCP server, first in vain and then with `--no-sandbox`, on a page it had rendered from the project. Check e calls a statement on the rendered page a miss only where no browser is there; here one was, and what the report says of it stands in the log, also that the focus did not show in one of two widths. It named what it had not checked: real tabbing, a screen reader, widths below 500 px. `plugin/README.md` said that it looks at a page only with the server; the sentence is corrected.

## Not shown

- Whether the two work as well as Forge's.
- **The designer's own form for a design was not seen**; nor GraphQL, nor the designer writing code.
- An audit in the auditor's report form, the server `chrome-devtools`, Figma.
- That `breakdown` and `fix` choose the two; setup writing their lines or leaving them out for an agent of the project's own; a project's own model for the tiers. The tests hold the wording and the hook only.
- Real keyboard focus on the close button.
- What follows the agent's report in `implement`: verification, review, commit.

## To watch, and open

- **A task for the two carries no conventions of the layers `frontend` or `backend`**, as in Forge. B's prompt had none, but the agent printed the project's file of the layer `frontend` by itself, before its first edit. So this run does not show what happens to a rule that stands only in a layer.
- **Open, older than this plan**: a project without layers whose only agent of its own is, for example, an `api-designer` gets no line `` `soliton:engineer` — all code `` from setup, although the engineer does all other work there (`skills/setup/write.md`, `{{AGENT_LIST}}`, last sentence). For the next plan that touches setup.

## Kit, reviews, logs

The checker was tried on 25 made-up sessions, right and wrong ones, and the end of a run on the kept stream of a real session, before the first paid run. Its review took two rounds, with 2 and 1 must-fix points, all repaired before the runs; the repairs of the second round were tried and not read again. The ported text: two rounds, no must-fix.

In LOGS, without e-mail addresses and account ids: `016-last-agents-scripts.tar.gz` (the kit with its `README.md`), `016-last-agents-A-1.tar.gz`, `016-last-agents-B-1.tar.gz`. The reviews ran as subagents of the worker and are not in the cost.
