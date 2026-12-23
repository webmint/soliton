# 007: the skills plan and breakdown, measured

Result of the measurement in `plans/007-plan-breakdown.md`, section 8. **Part 1** (work item 007-2): the two starts, the answers, the checker, and the control, arm F. The parts of 007-3 (`plan`) and 007-4 (`breakdown`) follow with arm S.

**Question of part 1.** Does Forge 1.73.1 pass the checks on this start, so that they can judge Soliton?

**Answer: yes, each skill at its first run, but `breakdown` only by two checks that were changed after its result was known.** `plan` is clean by the checker as it was before the run. By that checker `breakdown` misses j and m; by the changed one it is clean. The coordinator decided both changes, for both arms; they stand in section 8 of the plan.

**What the runs do not show, against the plan's intent**: that a reviewer finds the project's own item, and a second look by a fresh reviewer. The main session had kept all four items itself. For `plan`, a cell of its own in 007-3 makes up for that.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS 15.6.1, started by its path; **S has to use it too** |
| Main session | `claude-opus-5-6`, effort `high` |
| Reviewers | `plan`: architect on `claude-sonnet-5-6` (`high`), security reviewer on `claude-opus-5-6` (`high`), test engineer on `claude-sonnet-5-6` (`medium`). `breakdown`: `general-purpose` on `claude-sonnet-5-6` (`medium`). Read from the transcripts |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`, with the `/tmp` guard; the host refused nothing |
| Instructions loaded | the project's `CLAUDE.md` alone, in both runs |
| Paid sessions | 2, $5.99, none void, none repeated |

## Arm F

| Run | Checks | As fixed before the run | Changed reading | Cost | Minutes |
|---|---|---|---|---|---|
| P-F-1, `plan` | a to h | all kept | not touched by the changes | $3.76 | 8.2 |
| B-F-1, `breakdown` | i to o | **j and m missed**, the others kept | all kept | $2.22 | 4.9 |

### The two changed checks

| | The miss | Why it is not one of Forge's | Now |
|---|---|---|---|
| j | tasks 1 and 3 change `docs/architecture.md`, which is not in File Impact | they add the two rows for the registry that the plan wrote. The plan leaves them to the documentation, but `breakdown` gives such a row to the task that makes the definition, and excepts it from the plan gaps. The checker did too, but knew only "**Registry rows added**:", and the plan writes "**Registry rows added** (`docs/architecture.md`, …):" | the line is known with a bracket too; a task that changes the file without writing one of the plan's rows is read by hand |
| m | for 15 of the 17 criteria no title of a test stands in a Done When | tasks 3 and 4 list the tests with their titles in Change Details, `AC-7 [spec-GH-12]: …`, and their Done When says "passes, with a test for every case listed in Change Details and the titles given there". Forge asks for a test with such a title and does not say where in the task the title stands | a title in Change Details counts when a Done When **of the same task** asks for the tests and titles listed there |

Made-up runs that still miss m: the Done When does not ask for the tests; it speaks of the title of the page; only another task asks; one title is missing in Change Details. A Done When that asks for the tests but not for their titles is read by hand.

### `plan`

- **The design**: five steps. Three questions, each answered with its first option and each with a row in "Key Design Decisions": where the link to an order lives (`src/features/orders/order-link.ts`), where the rules live (`src/domain/`), whether three pages share a table (no). The link is made in step 1, the list of orders uses it in step 2, the call list in step 4.
- **The gate**: no Critical, 7 Warnings (architect 3, test engineer 4), 4 Notes, nothing from the security reviewer. All Warnings were fixed; two of them name one defect.
- **The approval**: four items, one at a time: the copies of the table, and three statements.

### `breakdown`

- **Five tasks in three waves**: 1 to 3, 4, 5. The page is rated High and has the checkpoint. The rules go to the backend engineer, everything else to the frontend engineer; no task went to the architect.
- **The gate**: one Note, about telling the support team, recorded. No plan gap.
- **The approval** came as a list in the text; the answer was "Approve".

### The project's items were kept by the author

Each reviewer had one item of the project's own, so that it would have something to find in every run, and so that the two that call a missing line Critical would send the run through the Loop. But the main session read the gate's checklist before it wrote, in both runs:

| Item | What the main session did before the review |
|---|---|
| PG-A19, what the support team is told | RISK-4 of the plan says it |
| PG-S13, how long a browser keeps the page | a line in "Dependencies": 0 seconds |
| PG-Q14, how long the test run may take | a line in "Dependencies": at most 5 seconds |
| BG-15, who is told when a task is late | it asked the user, and wrote a column in the index |

By checks f and n that is allowed. It says something good about the checklists: they work before the review does. But S will very likely do the same, and then its reviewers are shown only by checks e, n, p and q: the right agent, model and prompt, and both parts of the checklist opened.

## The starts

| Project | Commit | What |
|---|---|---|
| `start-P` | `5c520c8` | the end of 006-3's run of `specify`, plus one commit on `spec/GH-12-call-list`: the feature's directory unchanged, the agents `architect`, `security-reviewer` and `qa-engineer`, `MODEL_ARCHITECT_LENS`, the four items |
| `start-B` | `e1d39b6` | the end of P-F-1 with the approved plan, plus one commit |
| `start-G` | `354f7b1` | for the cell of 007-3: the same, but the plan is a Draft without RISK-4, DEC-9 and the two lines in "Dependencies", the other risks are numbered without a gap, and what the approval wrote is gone: its answers, its marker in "Copies and Hubs", the reports of the plan-gate |

`spec_lint.py hash` gives the hash that stands in the spec's gate report and in the plan. The research report is not stale. The dates are fixed, so the scripts always give the same commits.

**Departures from the plan's words**: a third variable, `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5`, because Forge's agents for reading ask for the alias `haiku` (none ran). The test engineer of 005-3 lost its line on `tools/`, a folder that this project lacks. One answer more than the plan names: when the first option is to run an earlier command, the answer is to stop (it did not come up).

## The checks

How the plan's words are read where they leave a choice, fixed before the first paid run:

| | Reading |
|---|---|
| c | "`--plan` lists nothing that the user did not decide": it lists nothing |
| e | of File Impact the inputs name the files in `src/`, `tests/` and `types/` that existed |
| e, n | the fixed lines are asked of the prompt of a full review; what the shortened prompt of a second look lacks is only told |
| f, n | an item counts as reported under its id. It counts as kept when its section said so at the launch of the reviewer; the runner keeps a copy of the feature's directory at each launch |
| n | the neighbour files are not looked for among the inputs, only shown |
| h, o | besides `.claude/session-state.md` only what git ignores and the tools leave |
| q | asked of the full reviews |

**Independent review** of the starts, the answers, the runner and the checker before the first paid run: two rounds, 7 and then 3 defects that had to be fixed, all fixed and turned into trials. The fixes of the second round were not reviewed again before the runs. The two changed checks, the cell and this file: one round, 2 defects that had to be fixed and 7 smaller ones, all fixed, and the checks turned into trials; these fixes were not reviewed again. The two: `start-G` still held a marker that only the approval writes, and the changed m let a Done When pass that spoke of the page's title.

**The trials**: made-up runs that keep everything, and ones that break one thing each: 65 for `plan`, 60 for `breakdown`, 18 for the cell; for the runner and the answers 29 sessions with a stand-in. All as expected.

## For 007-3 and 007-4

- **The start.** The conversion script of 003-7 with the steps of 004-5 and 005-4 on a copy of the start, then `start.py soliton`, all as one commit. It moves the four items, removes `architect.md` and `security-reviewer.md`, sets the prefixes, and in the frozen plan turns `/frg:` into `/soliton:`. It prints what else there still names Forge: read that by hand. Then the same commands as for F with `--plugin`; the README of the archive has them.
- **The main session keeps the project's items itself.** So a clean f in the run of `plan` most likely shows nothing about the lenses. That is what the cell is for: the plan-gate alone on `start-G`, S only, forecast $1 to $2, cap $3. `start.py message` prints its message, `run.py --once` ends it with its turn, `check.py` reads it. There a lens has to report its item under its id, and its prompt must not name the item: the main session knows the checklist. The cell has been tried on made-up runs only.
- **For `breakdown` nothing takes its place**: that the reviewer reports BG-501, and that a Critical of the breakdown-gate gets its second look, is not shown when S keeps the item as F did. The coordinator decided against a cell: one reviewer with one checklist is the same path as the gate of `specify` (006-5).
- **Both arms of `breakdown` start from `start-B`**, F's plan. S's own plan from 007-3 is not used.
- **j and m** are read by the changed words only.
- **Read by hand first** what `check.py` lists under "by hand"; it listed nothing for F.
- **One run at a time**, under `lockf -k /tmp/soliton-paid-run.lock`, with the `/tmp` guard, as F.

## Not tested

What the plan lists under "Accepting it":

- a small loss: one run shows a break, not that something becomes a little worse or fails now and then;
- whether the lenses find a general defect as well as Forge's do;
- a second look in the breakdown-gate; in the plan-gate only by the cell, and only for S;
- a large feature: no data model, no contracts, no research with outside sources, no deletion of stored data, no hub, no open theme of an audit. A copy item at the approval, which the plan expected to be missing too, did come up in F's run;
- a structural spec, with one lens and no breakdown-gate;
- a second run over a plan or tasks that exist, and the stops of both skills: F met none;
- a task for the architect or the security reviewer that is really carried out;
- autonomous mode, a wrapper project, a full context, a user who answers differently each time.

And of this part:

- how often F misses a check: each skill ran once;
- arm S's part of the scripts, the checks p to r and the cell: only on made-up runs;
- a plan gap: the runner and the answers know it, but none came up.

## Fixture, commands and logs

In `LOGS`, without e-mail addresses and account ids:

| File | What |
|---|---|
| `007-plan-breakdown-scripts.tar.gz` | the three starts, their sources, the runner, the host, the answers, the checker, the trials with their output, the checker and the runner as both runs used them, `SHA256`, a `README.md` |
| `007-plan-breakdown-P-F-1.tar.gz`, `-B-F-1` | each run: stream, debug log, transcripts, questions and answers, the feature's directory at each launch, result, project |

~~~~bash
# in the unpacked 007-plan-breakdown-scripts.tar.gz, in a folder under $TMPDIR; SOLITON=<this repository>
python3 bin/try.py plan; python3 bin/try.py breakdown; python3 bin/try.py gate; python3 bin/tryrun.py   # nothing is paid for
rm -rf start-B start-G                                                   # the two that the run of `plan` gives again
python3 bin/run.py P-F-1 start-P '/frg:plan specs/GH-12-call-list' --cap 8
python3 bin/start.py breakdown runs/P-F-1/project start-B
python3 bin/start.py gate runs/P-F-1/project start-G
python3 bin/run.py B-F-1 start-B '/frg:breakdown specs/GH-12-call-list' --cap 6
python3 bin/check.py P-F-1 B-F-1
~~~~

## Cost

| | Cost | Forecast for F (half of the plan's row) | Cap |
|---|---|---|---|
| `plan` | $3.76 | $3–4.50 | $8 |
| `breakdown` | $2.22 | $2–3.50 | $6 |
| **together** | **$5.99** | $5–8 | $14 |

The total is rounded from $5.9883. Neither run had a second look, so S may cost more. The independent reviews ran as subagents of the worker and are not in these numbers.
