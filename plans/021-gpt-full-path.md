# Plan 021: the full path by GPT

Plan 020 gives a GPT worker the light path and leaves the full path with Claude (its decision D5). The maintainer's order of 2027-01-02: "I think the full path is needed. Plan it too." This plan takes the full path out of D5; setup, constitution and project documents from scratch stay with Claude. It continues plan 020 and uses its words: a **part** is a driver with its instructions, written by `gpt-6.3-astra` in the skeleton outside this repository; a **row** moves one in. Written against `main` at `b9a9c74` (0.5.0) and the skeleton with part 1 in version 1.3.0, whose last run and exam were still to come.

## 1. Goal

A large task with a spec, a plan and many tasks can be done by GPT alone, or by both makers with each job given to the model that fits it. Every column below is a way of working that becomes possible, and is useful by itself, after the row named in its head:

| Job | C, after 021-1 | D, after 021-4 | E, after 021-6 | GPT alone, 021-7 |
|---|---|---|---|---|
| Forming the task, research | Claude | Claude | GPT (Astra) | Astra |
| Spec, its independent reader | Claude | Claude | Astra | Astra |
| Plan and breakdown, their readers | Claude | Claude | Astra | Astra |
| Approval of spec, plan and breakdown | a person | a person | a person | a person |
| Code, task by task | Sol | Sol | Claude | Sol |
| Reading of each task | Astra | Astra | Claude | Astra |
| Review of the whole, verify | Claude | Astra | Claude | Astra |
| Repairs after review and verify | Sol or Claude | Sol | Claude | Sol |
| Close, up to the pull request | Claude | GPT | Claude | GPT |

Nothing changes for a user who has only Claude Code, and no file that Claude reads changes.

### When the full path is needed at all

The maintainer should see this before approving, because it decides what each part buys. By Soliton's own scale (`plugin/lib/_door.md`, section 4) the light path takes a task that changes **up to 60 product files**, which is judged at the start by what the first reading of the code names: from 30 files named on, the task counts as very large. A very large task takes the full path when its foundation exists, and is divided when the foundation is missing. Whoever asks for the full path gets it at any size.

| | Several light tasks (`/soliton:decompose` by Claude, each ticket by plan 020) | The full path by GPT (this plan) |
|---|---|---|
| Enough when | each part can be used and checked by itself; each has its own pull request; a part fits into one or two windows of the subscription | – |
| Not enough when | – | nothing works before the end (one contract or stored form through all layers); a very large task that cannot be divided; somebody has to approve a spec as a document; one pull request is wanted |
| Price | a plan, a final review and a close for each part; nobody checks the whole against the first request | the parts of this plan, and a run over many windows |
| Costs to build | nothing beyond plan 020 | sections 5 and 12 |

So rows 021-1 and 021-2 bring the most for the least: the build is the part that grows with the number of tasks, and the breakdown cuts it into jobs that fit GPT. Rows 021-5 to 021-7 pay only if GPT shall also work where Claude is not there.

## 2. Source

None in Forge: an **invention**, as plan 020. The rules come from Soliton's texts of the full path (`plugin/skills/{research,specify,plan,breakdown,implement,review,verify,finalize}/SKILL.md` and the files in `plugin/lib/` they name), as tables. `conduct` gives the order of the phases and the rule that a runner gets one phase and files, never a talk; it is not ported, because it starts Claude's subagents.

The scripts are shared, as in plan 020. Seen on 2027-01-02 in a throw-away repository: `task-review.py record` takes a marker file at another path (`--wip`), so a driver can write a task's review record without `.claude/wip.md`, and `check-task-evidence.py` and `wip-commits.py status` accept a task built that way.

## 3. The boundaries

A job changes hands only between two rows of this table, with everything committed, a clean tree, no `.claude/wip.md` and no open question. What counts is the state left behind, not the exit code: a GPT run that gave up on the checks of a wave has recorded that and can be taken over; one that crashed is called again first. **Bold**: today's files do not carry enough.

| Boundary | Files that carry it | What the taker must find | What is missing, and the answer |
|---|---|---|---|
| Task formed → spec | `research-report.md`, `ticket.md` if the request was unclear | `**Request (verbatim)**` with the request, questions, answers and `confirmed by the user`; `**Request**: clear`; Summary, Codebase Findings, Constitution Constraints, Open Points (the spec settles them one by one); `**Way**`; `**Investigated at**`, `**Scoped paths**` | **The contract of plan 020 names this report without its form.** The form goes into the contract (section 10, change 3) |
| Spec approved → plan | `spec.md` (`**Format**: 2`), `history.md`, `gates/` | `Approved` with the line `Approved by user (<date>): <n> answers in history.md`; every `Q-<n>` and `DEC-<n>` | **After a run by hand Claude leaves spec, plan and breakdown uncommitted; `/soliton:implement` commits them.** The GPT driver does the same: what lies open under this `specs/<directory>/`, and only that, it commits first as `[WIP] Docs: <directory>` |
| Plan approved → breakdown | `plan.md`, `data-model.md`, `contracts.md`, `research.md` | `Approved`; `**Spec hash**` equal to `spec_lint.py hash`; `## Build Order` | as above. A plan still `Draft` cannot change hands: `/soliton:plan` writes it anew |
| Breakdown approved → build | `tasks/README.md`, `tasks/NNN-*.md` | `Approved`; "Waves"; each task's Agent with its layer, which Claude's side refuses to start without | as above. The layer's file is part of what the builder gets; the light path has no such file |
| Between two tasks | the task file, its row in the index, `reviews/task-<NNN>.md`, one commit `[WIP] Task <N>: <title> — complete` | `Complete` in both places, filled Completion Notes, a last verdict other than BLOCK | **That the build and full tests of a wave are still due stands only in `.claude/session-state.md`, which Git ignores.** GPT as the taker runs all checks before its first task (B-07 asks for it already). Claude does not, and its texts stay as they are; so the GPT driver runs the build and all tests before every orderly stop between tasks, and nothing is due when Claude takes over, except what the next sentence names. **A check the caller named as not possible here** has no `Next` line to stand in: it goes into the task's Notes and the run report |
| The checks of a wave failed | the wave's tasks stand at `In Progress`, `Batch gate failed: <what>` in their Notes, committed | that the tasks are built and only the checks are repeated, after a repair | nothing, but both sides have to keep it: the GPT driver reads this state from Claude and writes the same when its own repairs are used up |
| In the middle of a task | Claude: `.claude/wip.md`, ignored by Git, and commits `[checkpoint] Pre-task <N>` and `[WIP] Task <N>: …` without `— complete`, while the task still says `Pending`. GPT: a dirty tree | – | No hand-over: the same side finishes the task or takes it back. **Neither the tree nor the task file shows that Claude stopped there**, so the GPT driver stops at the marker and also at commits of a task that has no `— complete` among them. GPT commits a task only once it is read and its checks passed, so its half task is a dirty tree, at which Claude's side stops |
| Build → review | all tasks `Complete`; the base is the merge base with the integration branch | the Completion Notes: files changed, Reuse checks, Suppressions, Not tested, Docs; in Notes each deviation with its reason, each Critical of the task's reader and its repair, each finding marked `ask` | nothing, when the Notes are complete: review and close read these things nowhere else |
| Review → repair → verify | `review.md` (**Fix now**, **Ask**), `reviews/accepted.md`, answers in `history.md` | ids still on **Fix now** are open | **The light path notes an outcome in the plan's Findings; the full path has no such place**: a repaired id leaves the **Fix now** line, an untrue one also gets its line in `accepted.md`; the commit is `[WIP] Fix: REV-<n> <what>` |
| Verify → close | `verification.md`, `spec.md`; `bugs/NNN-*.md` for NEEDS WORK | the verdict; the `**Verified**` line of `code-state.py mark`, which the squash compares; the spec `Complete` | nothing; criteria that were only read in the code are named there |
| Close → pull request | `summary.md`, `docs/`, one commit | as on the light path | nothing |

**Which job is next** stands in no file either: a light plan has `Next`, the full path has states in six places. Claude's commands know where to look; for GPT one small program in `plugin/codex/command/` reads the states and names the job (021-1, extended by each later row). It is the "order of work" that the model never sees.

## 4. What is hard, and how it is done

- **Many tasks, one after another.** In the order of the index, wave by wave. Soliton's breakdown writes each task for the code that all earlier tasks leave, so two tasks of one branch never run side by side, and GPT keeps that. Side by side run tickets, each in its worktree, and, where the limit allows, readers that change nothing.
- **Context.** No job gets the feature. A builder gets its task file, the criteria and decisions that it cites, word for word, the Completion Notes of the tasks it depends on, its layer and the rules for its files. A review of a large change is cut: every changed file belongs to exactly one portion, and a last job reads the joints between them. The driver measures each input before the start; one that is too large ends the run with the name of the task, it is never shortened in silence.
- **Borders of a task.** `light-step.py check` reads only a light plan, and a task may leave out its tests. So the driver holds the border itself: the task's Files, tests beside them, and what an extraction needs, with the reason in the Notes.
- **The limit.** Before each job the driver reads it, as 020-2 does, and ends with 75 between two jobs. A task is begun only when what the last tasks took on average, reading and one repair included, still fits below the limit (for the first task: a fifth of a window), so that a run normally stops between tasks. A large task needs several windows (section 12); who calls again is the caller's business: no part waits.
- **Questions.** They travel through `questions.md` in rounds, as in plan 020; only the place of the answers differs. Those that form the task go into the Request block of the report. Those to spec and plan go into `history.md`, as `### Q-<n> <question> (<source>, <date>)` and `A: <answer>`; the source is not free, since `check-canonical-sources.py` looks for `/soliton:plan HARD GATE` and the intent check leaves exactly these entries out of the request. The yes to a breakdown stands only in `tasks/README.md` (`Approved by user (<date>)`): in `history.md` it would pass for a part of the request. A new feature stops at least four times: the task, the spec, the plan, the breakdown; further stops are open decisions, a new dependency for tests, a serious defect nobody decided (**Ask**), a place of the request that the change leaves out (the intent check). The breakdown's **review checkpoints** are no stop: as under Claude's conductor the run goes on, and the run report names each.
- **Gates with an independent reader.** The one who reads a spec, a plan, a breakdown or a task is always a new job that gets files and never the author's account; where the caller names a second pair of model and effort for reading, it gets the gates. Its report has the form that Claude's side and the close read (`gates/`). The program counts the findings and decides whether the gate is passed; an open Critical becomes a question to the person.
- **States are results.** `Complete` of a task, the verdict of verify and `Complete` of the spec are computed from checks and readers' answers, never taken from a model's sentence.
- **Without network and browser.** A GPT job has neither. A feature that needs a library or service the project does not know gets its research from Claude or a text that the caller hands over; the GPT part stops and says so. Criteria that need the running application are `MANUAL` or read in the code, and the summary names them.

## 5. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 021-1 | Build of an approved breakdown: tasks in waves, a reader for each, going on after a stop, hand-over after every task; the repairs after a review (B-69 to B-74), unless plan 020 has them by then; `work` knows a directory of the full path. **Mixture C works** | behaviour | 020-4, exam | claude-opus-5-6 / high | draft |
| 021-2 | The first large feature by **mixture C**, measured; the maintainer decides whether and how far the plan goes on | mechanical | 021-1 | claude-opus-5-6 / high | draft |
| 021-3 | Review of a large change, and verify | behaviour | 021-2, exam | claude-opus-5-6 / medium | draft |
| 021-4 | The close of a feature. **Mixture D works** | behaviour | 021-3, 020-6, exam | claude-opus-5-6 / medium | draft |
| 021-5 | The spec: from the formed task, with questions, independent reader and approval | behaviour | 021-2, 020-5, exam | claude-opus-5-6 / medium | draft |
| 021-6 | Plan and breakdown. **Mixture E works** | behaviour | 021-5, exam | claude-opus-5-6 / medium | draft |
| 021-7 | `work` over all jobs, and one large feature by **GPT alone** | behaviour | 021-4, 021-6 | claude-opus-5-6 / high | draft |

- **The start.** No GPT work of this plan before 2027-01-13: until the 12th the Codex subscription is Plus, from the 13th the one for 100 dollars (the maintainer). And not before the maintainer has seen the first real ticket of plan 020 (020-3). 021-1 also needs 020-4: a task is read by the same lists as a finished change (TR and TL of the skeleton's table 2), and without 020-4 that reader would be built twice. 021-5 waits for 020-5, which forms the task and brings the rounds of questions, 021-4 for 020-6.
- **The order.** Review with verify, and the close, are two rows, and so are the spec, and plan with breakdown: taken together each pair would be larger than anything Astra has delivered. The first real feature stands right after the first part, not at the end, so that a "no" comes cheaply.
- Rows of both plans with the kind `behaviour` run one at a time. 021-3/-4 and 021-5/-6 do not need each other; the maintainer may turn them round after 021-2.
- As in plan 020: the table is written and compared with our texts before the delivery is ordered, the maintainer starts Codex in the skeleton, the coordinator holds the exam, a row moves the delivery, and nobody repairs one here.

### What is taken over, what is new

| Row | From plan 020 | New |
|---|---|---|
| 021-1 | part 1: jobs, sandbox, failing-first proof, checks through `gate.sh`, limit, report; its rules for repairs, written and not built yet; the reader of 020-4, over one task | the task file as unit, Expects and Produces, the layer, Completion Notes, review record, waves and their gate; the program that names the next job |
| 021-3 | the review and its report; the repairs of 021-1 | portions and joints; the verify: criteria one by one, the intent check by a reader who sees only request and diff, the joints between tasks, the verdict, bug files |
| 021-4 | summary, documents, one commit, pull request | the verdict and task evidence asked first, the defects' origin (`escapes.md`) and what the project's checklists learn, ratchet baselines |
| 021-5 | the formed task, its questions and report; rounds of questions | spec and `history.md`, the 27 items of its gate, reader's version and approval items |
| 021-6 | the plan part's reading of code, facts, tests; the gate and approval of 021-5 | reuse map, build order, runtime, the 47 items of three lenses; the tasks with contracts and waves, the 14 items of their gate |
| 021-7 | `work` of 020-6 | nothing but the joining |

021-1 is a **new version of the part `build/`** that takes a light plan or a breakdown, not a second folder: about three quarters of its rules are those of table 1. In the same way 021-3 and 021-4 bring new versions of the review and the close. For each of the three the exam of the light path is held again, so that it cannot break unseen.

### What each row writes

| Row | Files |
|---|---|
| 021-1 | `plugin/codex/build/`, `plugin/codex/command/`, `plugin/codex/README.md`, `tests/`, `docs/orca.md` (the heading of 020-2), `docs/measurements/021-gpt-full-path.md`, `plugin/README.md`, `CHANGELOG.md` |
| 021-2 | `docs/measurements/021-gpt-full-path.md` |
| 021-3, -4, -5, -6 | the folder of the part (`review/` and the new `verify/`; the close; the new `spec/`; the new `plan-feature/` and `breakdown/`), `plugin/codex/command/` (the next job), its line in `plugin/codex/README.md`, `tests/`, the measurement file, `CHANGELOG.md` |
| 021-7 | `plugin/codex/command/`, `docs/orca.md`, the measurement file, `plugin/README.md`, `CHANGELOG.md` |

021-3 and 021-6 take two deliveries each, one after the other, each with its exam.

## 6. Tables and contracts to write

Astra never sees Soliton's or Forge's texts. What it gets has to be written first, by the coordinator or a Claude session it starts for that, and compared with our texts by somebody who did not write it: a rule that is missing is lost without a trace. For scale: today table 1 has 81 rules (27 kB), table 2 has 66 rules and 54 list items (34 kB), the six contracts have 42 kB. The sizes below are estimates from the lengths of our texts.

| Before | Table | Contract | New scripts in the skeleton |
|---|---|---|---|
| 021-1 | build of a breakdown: about 35 rules beside table 1 | the feature folder, its states and hand-overs (section 3); task file, index, Completion Notes, review record; outcomes and commits of repairs; about 17 kB | `check-breakdown.py`, `task-review.py`, `check-task-evidence.py`, `spec_lint.py` |
| 021-3 | large changes: about 10 rules for table 2; verify: about 40 | `verification.md`, bug file; about 6 kB | – |
| 021-4 | about 15 rules for the table of the close | `escapes.md`, the project's checklists; about 3 kB | those of 020-6 |
| 021-5 | spec: about 55 rules, and the 27 items of the gate | research report, `spec.md`, `history.md`, gate report, approval items, reader's version; about 20 kB | `verify_citations.py`, `spec_paths.py`, `decomposition.py` |
| 021-6 | plan: about 60 rules and 47 items; breakdown: about 35 and 14 | `plan.md`, `data-model.md`, `contracts.md`; about 12 kB | – |

Together about 250 rules, 88 items and 60 kB of contracts: roughly one and a half times what the skeleton holds today. About two thirds of it is for 021-5 and 021-6.

### How GPT is commanded

By the maintainer's experience (2027-01-02) GPT likes to shorten, holds strongly to its own opinion, and takes instructions written for Claude badly. So, for the author and for the jobs of a run alike:

- **Numbered rules, no prose**: each with the failure it prevents and how to check it, as tables 1 and 2 have it. Each order says apart **what is fixed** (rules, forms, exit codes, names) and **what the author chooses** (wording, the cut into jobs, the code).
- **A delivery is compared with its table number by number**, by a reader who did not write it, in the driver and the instructions themselves. `RULES.md` only says where to look; the author's summary proves nothing. A number without its place is a fault and goes back as a number.
- **A disagreement is said, not silently done.** The author writes it into the hand-over and builds the rule as it stands. In a run every answer form has a field for it: the driver makes a question of it, or a line in the task's Notes, and stops where the agreement would give way.
- **Whoever skips something is caught by counting.** The program gives out a numbered list, the answer needs one entry for each number, with a place in the files that exists; a missing entry repeats the job, then ends the run. "Nothing found" stays a valid entry.

Where the full path is most exposed to shortening, and what catches it:

| Where | What goes missing | Caught by |
|---|---|---|
| Spec | a sentence of the request, an answer, the empty and failing cases | the program: each numbered sentence of the request and each `Q-<n>` is named by a criterion, a decision or Out of Scope; `spec_lint.py`; then the gate's reader, with a result for each of the 27 items |
| Plan | a criterion without a step, a search for existing code that was not made | the program: each `AC-<n>` under Serves, each file in a step; `check-canonical-sources.py --plan`; the three lenses |
| Breakdown | names and values that the plan has and the task leaves out, steps drawn together | `check-breakdown.py` for criteria, order and waves; the program: each step of the Build Order and each row of the Reuse Map is in a task; the gate's reader for the content, since a builder sees only the task |
| Code of a task | a case of a criterion, a Done When | the failing-first proof of part 1; the task's reader, with a result for each Done When, each Produces and each cited decision |
| Review | it stops after the first findings, the last files are only skimmed | the program: every changed file is in one portion, every file and every item of the list has a result; the exam looks for it too |
| Verify | a criterion called met without proof | the program: one row for each criterion, with a test or a place in the code that it looks up; a row without one is not PASS |

## 7. Measurement

By the rules of plan 020, section 4: a hidden exam for each part, three runs with one version, no cap on the price. To keep it small, **one made-up project with one feature serves all exams**; each starts from that feature in the state before its job. What is planted in it is kept outside this repository, as the sketch asks (section 10). Plan 020's pass lines hold for what is taken over.

| Row | Pass, in each of the three runs | Seen once |
|---|---|---|
| 021-1 | the hidden tests pass; `check-task-evidence.py` is silent; a breakdown that does not fit the code stops the run with the reason | a run stopped in the middle of a task goes on by the same call; Claude builds a wave between two of GPT's; Claude goes on with review, verify and close without a repair by hand; findings of a review are repaired |
| 021-3 | plan 020's line for the review; a criterion that is not met, or a place of the request that is left out, never ends in APPROVED | Claude's review and verify on the same change, beside |
| 021-4 | `check-task-evidence.py` and `wip-commits.py` accept the feature; one commit; the documents say what the code does | – |
| 021-5 | `spec_lint.py` finds nothing that blocks; each open point is asked, nothing that the request settles; no sentence of the request is lost; without an answer nothing is `Approved` | `/soliton:plan` goes on from the spec |
| 021-6 | `check-breakdown.py` has no FAIL; every criterion has a task with its proof; no name or value that a task needs is missing in it | Claude builds the breakdown and the hidden tests pass |
| 021-7 | – | `work` from the request to the pull request |

**Real features**: two, each used twice.
- **First feature, mixture C** (021-2): a breakdown that Claude wrote and a person approved. Sol builds it whole; Claude's code model builds **its first wave** from the same commit. The same tests on both, a blind reading of that wave. Kept outside this repository for 021-4: a clone in the state after the last task, and Claude's `review.md` and `verification.md`. Pass: no more than one point below, and the feature reaches its pull request.
- **The same feature, mixture D** (021-4): GPT reviews, verifies and closes the feature in the clone kept by 021-2, on a branch of the same name. Beside it stands what Claude made of it in 021-2. Pass: it reaches one commit without a repair by hand, and misses no Critical that Claude found and the maintainer confirmed. Findings that only one of the two had are counted.
- **Second feature, mixture E** (021-6): spec, plan and breakdown by Astra, and for the same request a spec and a plan by Opus; blind readers compare them. Claude's code model builds the first wave from Astra's breakdown. Pass: no more than one point below, and the wave passes its checks.
- **The same feature, GPT alone** (021-7): `work` builds all of it from Astra's approved breakdown and goes on to the pull request, over as many windows as it takes, without a repair of the harness by hand. Blind readers judge the code by the scale of plan 020. Claude builds no twin.

No comparison with Forge 1.73.1 (section 11, question 4).

**What the tests guard**, beyond the six points of plan 020, section 5: a complete made-up feature, as the contracts describe it, passes the shared scripts of section 6, so contract and plugin cannot drift apart unseen; the program that names the next job has a test for every state of section 3; no code path writes `Approved` without a person's answer to that round.

## 8. Decisions

| | Decision |
|---|---|
| F1 | D1 to D10 of plan 020 hold here too, except that D5 loses the words "and the full path" |
| F2 | A person approves every spec, every plan and every breakdown. No GPT part sets `Approved`. Claude's conductor approves a breakdown itself; GPT does not |
| F3 | Every finished task is a hand-over point, the middle of a task never. The sketch (section 4) had only the end of a wave; the checks before every orderly stop make the difference |
| F4 | One reader for each task, as Soliton has it. `check-task-evidence.py` stops the close without it. In the trial of the sketch four readings of single tasks found nothing new, so 021-2 counts what they find and cost. If it is not worth it, one reader for a whole wave can write the record of each of its tasks: the script asks only for the record and its verdict. Then F3 holds only for the end of a wave |
| F5 | The files and their forms are Soliton's, unchanged. What they do not carry (section 3) is settled by rules for the GPT side, not by new lines in files that Claude reads |
| F6 | Only specs of the type `feature` are written by GPT. A breakdown of a `structural` one it may build |

## 9. What is left out

| | Does the full path by GPT need it? |
|---|---|
| Setup, constitution | yes, but done once for a project, by Claude; without them the command refuses |
| Project documents from scratch | no; the close brings existing ones up to date and creates one for an area that has none |
| `decompose` | no; it is the other way for a large task (section 1) and stays with Claude. A request that has to be divided ends with that message |
| `audit` | no; in a project with an audit gate the driver runs the shared script and stops when the gate is closed |
| `report-bug`, `fix` for a single bug | no; 020-7 is the bug. What verify finds is repaired as findings |
| `review-pr` | no; the independent review after the pull request stays with Claude or a person |
| `conduct` | no; `work` is one feature, and whoever calls it holds the list |
| Web research for a new library or service | yes, in some features: then from Claude or from the caller (section 4) |
| Checks in a browser | partly: a person or Claude does them |
| Projects with a second repository inside | not needed for the path itself, but such projects stay out, as in plan 020. It touches every boundary of section 3 and would be a plan of its own |

## 10. Changes proposed to plan 020

Plan 020 is not edited here. Its order of rows can stay; five things in its next orders would spare a rewrite:

1. **With the order of 020-4: what every part needs goes into one shared folder** (`plugin/codex/common/`): starting a job, the sandbox, the limit, questions, report, calls of the checks. Today they lie in part 1's folder, and eight more deliveries would each bring their own copy. 020-4 creates the folder; `build/` stays untouched and changes over when it is next replaced (change 2), so until then there are two copies and not nine. Test 1 of its section 5 then allows the part's folder and that one.
2. **Plan 020 names where the repairs after a review come from** (rules B-69 to B-74 of table 1). The table lets the first version of `build/` leave them out, the driver of version 1.3.0 has no such way in, and no row names them, though GPT alone (020-6) needs them. They belong to `build/`, not to the review. *Proposed: they come with 021-1, which replaces `build/` anyway, and 020-6 depends on it.* If 021-1 comes after plan 020 (section 11, question 1), plan 020 needs a delivery of `build/` more, before 020-6.
3. **020-5 is two jobs, each to be called by itself**: forming the task, which ends with the research report in its full form and the choice of the way, and the plan. Then a task that turns out very large goes on to the spec, and 021-5 does not form it again.
4. **The tables of 020-4 and 020-6 say "the agreement" and where it stands** (on the light path the light plan; on the full path spec, plan, tasks and `history.md`), and the reader of 020-4 can be called for a part of a change. Written so from the start, the full path adds rows and changes none.
5. **Before the table of 020-5 the skeleton is brought up to the plugin of that day.** Its contracts and scripts are those of 0.3.0; since then a light plan needs the line `**Request**` and an unclear request a `ticket.md`, and four of the copied scripts have changed (`light-step.py`, `gate.sh`, `quality_profile.py`, `check-enforcement-map.py`).

## 11. For the maintainer to decide

1. **When does 021-1 come?** (a) right after 020-4, before the other rows of plan 020 (*recommended*: the mixture "Claude plans, GPT builds" then works for large tasks too, its first use tells whether the rest is worth it, and `build/` is replaced once and not twice); (b) after all of plan 020: small tickets by GPT alone come sooner, large ones later.
2. **How far is approved now?** (a) all rows, with a real stop after 021-2 (*recommended*); (b) only 021-1 and 021-2, the rest as a plan of its own.
3. **The comparison in 021-2**: (a) Claude builds the first wave as well (*recommended*); (b) the whole feature: a surer judgement at several times the price; (c) no comparison, only the result is judged.
4. **Without Forge 1.73.1**, as plan 020? *Recommended: yes*: Claude's side does not change and Forge has no such part.
5. **The changes to plan 020** of section 10: all five (*recommended*), or which?

## 12. Forecast

All figures are rough, by a factor of two to three. A **window** is a five-hour window of the subscription that plan 020 measured on (Plus), and a week holds about seven. The subscription from 2027-01-13 is larger by a factor that is not known here; the numbers shrink by it, and the first run of 021-1 shows it.

**One large feature, about 30 tasks.** A build of three small steps took a tenth of a window. A task in a real project is taken as one to three such steps:

| Job | Windows |
|---|---|
| Task, spec, plan, breakdown, with their readers | 4 to 6 |
| Code of 30 tasks | 1 to 3 |
| Reading of 30 tasks, with repairs (taken as the code; not measured) | 1 to 3 |
| Review of the whole, repairs, verify, close | 3 to 5 |
| **GPT alone** | **9 to 17**: between one and two and a half weeks of the limit of Plus |
| **Mixture C** | **2 to 6** |

So GPT alone on a large feature would hardly be possible on Plus; mixture C would. The building itself, one task after another at four to ten minutes each with its reading, is two to five hours of running time, spread over the windows.

**To build and measure the plan**:

| Row | GPT, windows | Claude, runs of the measurement |
|---|---|---|
| 021-1 | 3 to 5 | $10 to 15 |
| 021-2 | 2 to 6 | $12 to 35 |
| 021-3 | 4 to 5 | $5 to 10 |
| 021-4, with the real feature | 5 to 8 | $3 to 8 |
| 021-5 | 3 to 4 | $8 to 12 |
| 021-6, with the real feature | 7 to 10 | $25 to 50 |
| 021-7 | 7 to 13 | $5 to 15 |
| **Together** | **31 to 51** | **$68 to 145** |

So building and measuring all of it takes four and a half to seven weeks of Plus's limit, less by the unknown factor.

The dollars come from the kept runs on small projects (`docs/measurements/`: research and spec $3.50, plan $4.20, breakdown $2.20, a small build $5.30, review, verify and close $5.40). Not in them: the sessions that write tables, hold exams and move deliveries, for which no figure was ever kept (a guess: $15 to 40 a row), and the windows that Astra needs to write a part.

## 13. Status

`draft`, 2027-01-02. Read twice by an independent reviewer (first 1 Critical, 11 Warning, 7 Info; then 0, 4, 5, "fit to approve" once the four are repaired). All are worked in; the last repairs have not been read again. Every row stays `draft` until its delivery has passed the exam; 021-2 until 021-1 is merged.
