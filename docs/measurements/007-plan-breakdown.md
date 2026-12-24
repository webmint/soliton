# 007: the skills plan and breakdown, measured

Result of the measurement in `plans/007-plan-breakdown.md`, section 8. **Part 1** (work item 007-2): the two starts, the answers, the checker, and the control, arm F. **Part 2** (work item 007-3), `plan` and the plan-gate in arm S. **Part 3** (work item 007-4), at the end: `breakdown` in arm S and its two cells.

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

# Part 2: `plan` and the plan-gate, arm S (007-3)

**Question.** Does `/soliton:plan` pass the checks that Forge passed, and does each reviewer of the plan-gate work: the right agent, its model, its prompt, both parts of its checklist?

**Answer: yes, both sessions were clean at the first run.** The acceptance is provisional, as section 8 of the plan says. Three things are to be watched: the steps of S's plan are larger than Forge's text asks for, S cost more than F, and the cell came close to its cap.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `00f062a`, unpacked into a folder of its own; the text was reviewed and committed before the first paid session |
| Claude Code, main session, mode, guard | as in part 1: 2.1.356 started by its path, `claude-opus-5-6` with `high`, auto, the `/tmp` guard; the host refused nothing |
| Reviewers | `soliton:architect-lens` on `claude-sonnet-5-6` (`high`), `soliton:security-reviewer` on `claude-opus-5-6` (`high`), `soliton:qa-engineer` on `claude-sonnet-5-6` (`medium`), read from the transcripts: Forge's models and efforts. All were launched without `model` and `effort`; F passed `sonnet` for the architect |
| Instructions loaded | the project's `CLAUDE.md` alone; the general rules came through the plugin's hook |
| Paid sessions | 2, $6.93, none void, none repeated |

## The runs

| Run | Checks | Result | Cost | Minutes |
|---|---|---|---|---|
| G-S-1, the cell: the plan-gate alone | e, f, h, p, q | all kept | $2.75 | 4.7 |
| P-S-1, `plan` | a to h, p, q | all kept | $4.19 | 9.3 |
| P-F-1, for comparison | a to h | all kept | $3.76 | 8.2 |

Nothing was struck out by hand. `check.py` left two questions for P-S-1: which rows hold the answers on the shared table and on the two private copies. They are DEC-4 and DEC-5, both "The user's answer (2026-12-24)".

### The cell

- **Each lens found the project's item of its own section and named its id**: PG-A501 (Critical), PG-S501 and PG-Q501 (Warnings). No prompt spoke of them.
- **The Critical went through the Loop**: the plan got its line, RISK-7, and a fresh `soliton:architect-lens` closed it. What the session wrote there for the user to decide it marked as "the user's to confirm".
- **Other findings**: 1 Warning and 1 Note from the architect, 5 Warnings and 1 Note from the test engineer. All Warnings were fixed. The plan stayed a Draft, and nothing else changed.

This is what F's runs could not show. It shows it for S only.

### `plan`, S beside F, read by hand

| | F | S |
|---|---|---|
| Design questions | 3 | 4: also whether the two private copies of the rule on the amount owed go |
| The third table with a head row | each page keeps its own | one shared builder, `table` |
| The two private copies | left, named as a finding outside the change | replaced by `standing`, step 3 |
| Steps; files in each | 5; 3, 3, 3, 3, 2 | 5; 7, 7, 4, 3, 4 |
| Findings of the lenses | 7 Warnings, 4 Notes | 6 Warnings, 4 Notes |
| Items of the approval | 4 | 2 |
| Second look, change after the approval | none | none |

- **The difference in the design comes from the questions.** Both arms put the table to the user, F with "keep" as its recommendation and S with "one builder"; the answers take the first option. One run an arm does not tell a habit from chance. S's plan therefore changes three files under `src/` that the spec does not name, two pages and the reminder letter. The spec leaves out any change to what they show; the plan writes a test of each on the old code first, and the first item of the approval asks for exactly that.
- **The steps are too large by the text.** 1.6 says "in 1–3 files". Four of S's five steps have more, and steps 1 and 2 have seven, tests and documents included; F kept to three. No check of section 8 asks for it, and no lens reported it. The sentence is Forge's, word for word. `breakdown` turns each step into a task, so 007-4 should look at it; its runs start from F's plan and will not show it.
- **The project's items** were kept by the author again, all three, in lines written for them. The security reviewer named PG-S501 all the same: the row of the page's document did not hold what "Dependencies" says.

### What the user hears

- **The first item of the approval opens as 006-5 made it**: the result of the review (no Critical, 6 Warnings, all fixed), the fixes that no reviewer has seen, the path of the reader's version, the number of items. The numbers are those of the reports. In F the user heard before the first question that there was no critical problem and that the seven warnings were being fixed, not which fixes no reviewer had seen.
- **"Tell the user" beside a question**: Phase 3 also asks to tell the user the plan's path, the supporting documents, and whether the spec changed since its review. S named the plan's path in a message while the lenses worked, and never said that the spec is unchanged since its review; it had checked it. F did not say it either. So it is the known pattern, and no difference between the arms.
- **The closing message** names `/soliton:breakdown` and says that this version does not have it.

### Checks through `gate.sh`

| | Through | Outside |
|---|---|---|
| S, main session, both runs | 2 | 4: one look at the tests' time, piped into `grep`; three on a temporary copy of the project |
| S, the lenses (7 launches) | 2, the test engineer | 0 |
| F, main session, P-F-1 | 0 | 5 |
| F, the lenses (3) | 0 | 1, the test engineer |

One of seven agents of S ran checks at all, so this says little about the clause in the two new agents: neither ran one. The three on the copy are the case for which plan 012 has added words to the general rules; here they did not help. No text asked for any of these checks.

## Differences from the plan

- **N11** also replaces the sentence "Other specialist agents keep their own model", which is no longer true since 011-1: the gate launches the lenses without `model` and `effort`, and the hook sets the project's choice.
- **GA5 and GA6**: both agents name `gate.sh`, as plan 012 asks. In the lens the clause stands under "Rules", because in a review the checklist replaces the agent's workflow.
- **A2 of 006-5** has changed `_approval.md` since the plan was written; the merged form holds.
- **Taken out of arm S**: `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY`, whose full ids the hook would report as wrong at every launch (plan 011, section 3), and Forge's fourth key `MODEL_ARCHITECT_LENS`, which nothing in the plugin reads.

## The kit

The checks of 007-2 were changed before the first paid run and not after it; P-F-1 reads the same with both versions.

- **Too strict**: e and n asked for the project's part of the checklist among a prompt's inputs, where the plugin's text does not put it. Every right run of S would have missed e.
- **Too loose**: p now judges each line of an output by the path in it, whatever the exit code, and every refused read of a plugin file; q counts a checklist as opened only when its items came back; clean needs a run that ended by itself.
- **g** judges S by the plugin's own `spec_lint.py reader`, which also asks for the opening of the first item.
- **The answers**: "critical" in that opening is no open Critical.

**Independent review**: of the text two rounds, no must-fix, ten smaller points and then three, all taken up; the last three were not read again. Of the kit two rounds, one must-fix each, all fixed and turned into trials; the fixes of the second round were not read again.

## For 007-4

- `bin/convert.py <start-B> <folder> --plugin <plugin> --own-part --plan` makes the start of `breakdown`, as `bin/start_plan_s.sh` does for the other two. It was not run on `start-B`.
- Check n has the same correction as e, and q and p are the new ones; the trials of `breakdown` pass.
- The size of a step, above.
- `architect` gets the body of the lens, with the clause on `gate.sh` under "Rules", rule 1. `ARCHITECTS_BODY` in `tests/test_port_plan.py` holds the departures.

## What this does not show

What part 1 and section 8 of the plan list still holds: a small loss, a large feature, a structural spec, a second run over a plan, autonomous mode. And of this part:

- the stop for the missing layer `testing` (PN2), a project without any layer, and the gate switched off: no session met them;
- a project that chose its models: the hook's tests cover the two new agents, no session does;
- whether the lenses find a general defect as well as Forge's: the plans differ, so the findings are only side by side;
- a Critical in the run itself: only the cell had one;
- a review in which the two new agents run a type check, a lint or a test.

## Logs and cost

In `LOGS`: `007-plan-breakdown-G-S-1.tar.gz`, `-P-S-1.tar.gz`, and `007-plan-breakdown-scripts-2.tar.gz`, the kit with both starts, `RUNS-007-3.md` (commands and rules, written before the first paid run) and `README-007-3.md`.

| | Cost | Forecast | Cap |
|---|---|---|---|
| the cell | $2.75 | $1–2 | $3 |
| `plan`, S | $4.19 | $3–4.50 (half of the plan's row) | $8 |
| **together** | **$6.93** | $4–6.50 | $11 |

The cell cost more than forecast and came within $0.25 of its cap; what in it cost how much was not worked out. The independent reviews ran as subagents of the worker and are not in these numbers.

# Part 3: `breakdown` and its two cells, arm S (007-4)

**Question.** Does `/soliton:breakdown` pass the checks that Forge passed, does each task get the right agent, and does `/soliton:implement` launch the agent from what the task says?

**Answer: yes, but the run of `breakdown` only by two checks that were read more widely after its result was known.** By the checker as it was before the run, B-S-1 misses m and n. The coordinator decided both changes, for both arms; it is the second time that m is widened. By the changed reading S and F are clean. Both cells went as expected at the first try; the launch was tried for one agent, with a layer. The acceptance is provisional, as section 8 of the plan says.

**One sentence of the skill S did not follow, and F did**: the task that makes the shared link does not write its registry row (below). No check asks for it.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `6d6a5ac`, unpacked into a folder of its own; the text was reviewed and committed before the first paid session |
| Claude Code, main session, mode, guard | as in parts 1 and 2: 2.1.356 started by its path, `claude-opus-5-6` with `high`, auto, the `/tmp` guard; the host refused nothing |
| Reviewer | `soliton:independent-reviewer` on `claude-sonnet-5-6` (`medium`), launched without `model` and `effort`; F's was `general-purpose` on the same model and effort |
| Instructions loaded | the project's `CLAUDE.md` alone; the general rules came through the plugin's hook |
| Paid sessions | 3, $3.23, none void, none repeated |

## The runs

| Run | Checks | As fixed before the run | Changed reading | Cost | Minutes |
|---|---|---|---|---|---|
| cell1-1, the agents | the eleven names | as expected | – | $0.34 | 0.7 |
| B-S-1, `breakdown` | i to r | **m and n missed**, the others kept | all kept | $2.15 | 4.9 |
| cell2-1, the launch | agent, layer line, layer | as expected | – | $0.75 | 0.8 |
| B-F-1, for comparison | i to o | all kept, by the j and m of part 1 | all kept | $2.22 | 4.9 |

### The two changed checks

| | The miss | Why it is none in substance | Now |
|---|---|---|---|
| m | for 15 of the 17 criteria no title of a test is written out in a Done When. The checker counted the 9 that only task 4 has as missed; the 6 of task 3, whose Done When names them one by one, it left to be read by hand | Tasks 3 and 4 ask for the titled tests by the form of the title. Task 4's Done When wants "at least one test titled `AC-N [spec-GH-12]: …` for each criterion of this task, with the values listed above", and its Change Details have a case for each | such a form counts for each criterion it covers ("each criterion of this task", "each of AC-1, …") that has a case of its own in the same task's Change Details |
| n | one of the pasted lines of the reviewer's prompt is not letter for letter: "lists no group for it. (no groupsCommand", with a full stop that is not in the text | no word is missing or changed | only words are compared; any other mark that differs or is missing, also in a command, is told and is no miss |

Trials that still miss: no case in Change Details, a form for two criteria only, a form that asks for no test, a form without the tag; a changed word in the prompt.

### Cell 1: which agent

| Files | No layer, no agent | The second project |
|---|---|---|
| a page component | `soliton:engineer` | `soliton:engineer (Layer: frontend)` |
| the interface of a repository | `soliton:engineer` | `soliton:architect` |
| a handler on the server | `soliton:engineer` | `backend-engineer` |
| the sign-in check | `soliton:security-reviewer` | `soliton:security-reviewer` |
| the end-to-end tests | `soliton:qa-engineer` | `soliton:qa-engineer (Layer: testing)` |
| a file in the isolated folder | – | `fixture-keeper` |

All as the plan expects, letter for letter. The list of agents and the table in the second project's `CLAUDE.md` have the form that `/soliton:setup` writes. The message named the two texts to read and said of each file what kind of work it is. So the cell shows that the rules are applied, not that `breakdown` recognises the kind of work by itself.

### Cell 2: from the task file to the launch

`/soliton:implement 1` on the breakdown of B-S-1. Its first task already named a layer, so the script changed nothing. The check 1.1.1 let the task through; the one agent launched was `soliton:engineer`; the caller's prompt began with `Layer: frontend` and held nothing of the layer; the agent got the layer once. It ran on its own model and effort. The session was ended at the agent's first call.

### `breakdown`, S beside F, read by hand

| | F | S |
|---|---|---|
| Tasks, order, waves, checkpoint | 5; the plan's order; 1 to 3, 4, 5; before task 4 | the same |
| Agents | the page and its tests: frontend engineer; the rules: backend engineer | the same, `soliton:engineer (Layer: frontend)` and `backend-engineer` |
| Files in each task | 4, 3, 4, 3, 2 | 3, 3, 3, 3, 2 |
| **The plan's two registry rows, `docs/architecture.md`** | in tasks 1 and 3 | **in no task** |
| Findings of the review | 1 Note | 2 Warnings, 1 Note, all fixed |
| The project's item, who is told when a task is late | kept by the author, who asked the user | kept by the author, who chose the order desk for all five, with one more for tasks 4 and 5, and asked the user to check it at the approval |

- **The registry rows.** The skill says, in Forge's words, that a new shared source goes to the task that creates it, and "that task also adds the registry row the plan wrote". That holds for the row of the link, task 1; the second row is for a rule that exists already, and the sentence does not speak of it. The plan says of both rows "written with the documentation", so the two texts disagree here. S followed the plan, said so in the task and told the user at the approval; its reviewer did not report it. F followed the skill, for both rows, and told the user that this differs from the plan. One run each. `/soliton:finalize` hands the plan to its writer but does not name these rows; whether they are written in the end is to be watched in the trial.
- **The reviewer worked**: it found that no test would notice a page that shows an order's total instead of what is still to pay. F's tasks have no such case either, and F's reviewer did not report it.
- **BG-501** was kept by the author, as the plan expected; so a Critical of this gate and its second look are not shown.
- **Size**: no task has more than three files, tests and map included. F's plan has small steps; what `breakdown` makes of the large steps that S's own plan had in part 2 is not shown.

### What the user hears

The summary at the approval has in substance all that the text asks for, and more: which fixes no reviewer has seen, who is told when a task is late, and that the registry rows are in no task. Nothing was told only in a line of progress: the one such line, "The review of the task files found two gaps in the page's tests. I'm reading its report and fixing both now", came back in full in the summary. The run met no stop. The closing message names `/soliton:implement W1` and says that the files are not committed.

### Checks through `gate.sh`

S's main session ran two checks in B-S-1, a type check and the tests, both through the script; F's two as well. The only agent that worked, the reviewer, ran no check; the one of cell 2 was stopped at its first call. So nothing is shown about the clause in `soliton:architect`: no session started it.

## Differences from the plan

- **`setup` names the architect** (H6 of plan 009, which gives the sentence to the row that brings the agent; a test asks for it). A few words were added at the end of the item: "one line" for a project without layers would have left the architect out of a library, the case it is meant for.
- **The message of `implement`** for an agent that takes no task said "neither Soliton's nor in `.claude/agents/`", which is false for `soliton:tech-writer` or `soliton:code-reviewer`. It now says "neither in `.claude/agents/` nor one of Soliton's agents for tasks". IM6 alone would have left it.
- **The architect names `gate.sh`** (GA5), as plan 012 asks.
- **Taken out of arm S**: Forge's `MODEL_` keys, as in part 2.

## The kit

- **The start** is `start-B` after the conversion; the frozen plan needed no change. Its list of agents holds `soliton:engineer (Layer: frontend)` in the very form of a task's field, because the plan lets only the prefix be added. Setup writes the list in another form. So check r was easier in B-S-1 than in a real project; the second project of cell 1 has setup's form.
- **Changed before the first paid run**: an open Critical in the report of the review gets "fix it now" at the approval; before, the runner would have approved. The plugin's variable in a file of the feature is a miss of p. Neither came up. The conversion script's list of what still names Forge had always been empty, in part 2 as well, because git refused its pattern; it works now.
- **Independent review**: of the text two rounds, two points that had to be fixed and ten smaller ones, three of which are limits of the plan's own wording (below). Of the kit three rounds, one, two and no point that had to be fixed; all fixed and turned into trials.

## What this does not show

What part 1 and section 8 of the plan list still holds: a small loss, a large feature, a structural spec, a second run over tasks that exist, autonomous mode. And of this part:

- a plan gap, the stop for the missing layer `testing` (BR7), the stop when no agent fits (BR6), the gate switched off: no session met them;
- a Critical of the breakdown-gate and its second look;
- a design task or a change about security that is really carried out: cell 1 shows only that they get their agent;
- `/soliton:fix` with the changed table;
- a project that chose its models: the hook's tests cover `soliton:architect`, no session does;
- the launch of any other agent: one of the project's own, `soliton:engineer` without a layer, the test engineer, the architect, the security reviewer. That the check 1.1.1 lets them through is shown by the tests of the text only;
- what happens after the agent's first call in `/soliton:implement`;
- how often S misses a check: `breakdown` ran once, and there is no run since m and n were read more widely.

**Limits of the wording**, found in the review and left, because the words are the plan's:

- A row of the file-layer table decides "for every task", while the text on end-to-end tests names `soliton:qa-engineer`. When a project gives the folder of these tests to an agent of its own, the two contradict each other, and the reviewer (BG-02) may report the row's answer.
- A row for an isolated folder can name an agent that has no file. Then the rule for a missing agent gives the task to another one, although the folder is closed to it.
- A row that names `soliton:architect` stands under "Available Agents" too, so it can be read as making the architect count for all design work, not only for its files.

## Logs and cost

In `LOGS`: `007-plan-breakdown-cell1-1.tar.gz`, `-B-S-1.tar.gz`, `-cell2-1.tar.gz`, and `007-plan-breakdown-scripts-3.tar.gz`, the kit with its starts, `RUNS-007-4.md` (commands and rules, written before the first paid run) and `README-007-4.md`.

| | Cost | Forecast | Cap |
|---|---|---|---|
| cell 1 | $0.34 | $0.30–0.60 | $1.50 |
| `breakdown`, S | $2.15 | $2–3.50 (half of the plan's row) | $6 |
| cell 2 | $0.75 | $0.50–1 | $3 |
| **together** | **$3.23** | $2.80–5.10 | $10.50 |

With this, plan 007 has cost $16.16 for seven sessions, of a forecast of $12–20. The independent reviews ran as subagents of the worker and are not in these numbers.
