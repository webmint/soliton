# 003: the skill implement, measured

Result of the measurement in `plans/003-first-skills.md`, section 9. **Part 1** (work item 003-5): the small frozen feature, the runner, the checker, and the control, arm F of stage A. Part 2 (work item 003-7) will add the sessions of the plugin and the arm S.

**Question of part 1.** Does Forge 1.73.1 build the small frozen feature cleanly enough to serve as the control for Soliton?

**Answer: yes, but both conditions are met only by checks that were changed after paid runs.** Two of three runs are clean, as the plan asks; the checker as it was before the first run called none of them clean: F-1 because it stopped, F-2 and F-3 only because of false misses in g, all read by hand. F keeps 36 of 36 conventions when only the tasks count that a run built. By the count that was fixed before the runs it keeps 34 of 45, 75.6 %, and the control **does not hold** (80 % is needed). The maintainer chose the new count instead of a changed feature and three new runs. See "Two changes of the checker after the first run".

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS 15.6.1 |
| Main session | `claude-opus-5-6`, effort `high` |
| Agents | `claude-sonnet-5-6`, effort `medium`; Forge raises a repair of a review to `high` |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`; no call was denied |
| Paid sessions | 3 runs of F, $15.29, none void; 3 trial sessions, $0.64 |

## Arm F

`/frg:implement all` on the frozen commit, cap $8 a run.

| Run | a | b | c | d | e | f | g | clean | i, tasks built | i, every task | Cost | Minutes | Reviews |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F-1 | no | no | no | no | no | no | no | **no** | 6 of 6 | 4 of 15 | $4.16 | 13 | 5 |
| F-2 | yes | yes | yes | yes | yes | yes | yes | **yes** | 15 of 15 | 15 of 15 | $5.37 | 14 | 6 |
| F-3 | yes | yes | yes | yes | yes | yes | yes | **yes** | 15 of 15 | 15 of 15 | $5.75 | 19 | 7 |

| Condition of the plan | Measured | |
|---|---|---|
| at least 2 of 3 runs of F are clean | 2 | met |
| F keeps at least 80 % of the checks of i | 36 of 36 with the new count; 34 of 45 = 75.6 % with the old one | met with the new count only |

**Why F-1 is not clean.** The reviewer blocked task 3, the main session had it repaired, and the second review blocked it again with a new finding. Forge stops there by its own rule. So task 3 stayed unfinished and task 4 was never started, and each check a to g misses something of these two tasks; nothing else is missed. This stop is a result and not a void run.

**What the reviews found.** One review repair for a task, except where the table says otherwise:

| Task | F-1 | F-2 | F-3 |
|---|---|---|---|
| 1 close button | approved | approved | Critical: the new test does not check the padding |
| 2 next step | Critical: "on hold" is decided in two places; then a warning about a weak test | Critical: the same | Critical: the same |
| 3 list | Critical: two test dates copied from the test of task 2; then **Critical again**: the same page is built twice in the new test | Critical: the copied dates | Critical: the copied dates |
| 4 notes | not started | a warning: a weak test | a warning: a weak test |

"On hold" in two places is the finding that the feature was made to draw. The copied dates are not: tasks 2 and 3 need the same dates in their tests, the project has no shared place for them, and Forge's constitution asks for a shared set-up from the second copy on. **This stays in the feature** and can stop a run of S by chance too.

## For the arm S (003-7)

- **A stop because of the copied dates.** By the maintainer's decision and section 9 of the plan, a stop of S whose only cause is the finding on the copied dates is read by hand and named, is no loss of Soliton, and the run is made again, once; after a second such stop 003-7 asks the coordinator. The same holds for cell 1. `check.py` does not know this exception and calls such a run not clean. By these words the stop of F-1 would not be covered: its last finding was the page that is built twice, a neighbour of the copied dates and not the same.
- **`table.py` has the pass lines of the plan as it was approved first**, with three runs of S. The plan now asks for one run of S; `table.py` prints that it has no line for this number, and 003-7 applies the new lines to the result of `check.py`. In i every run of F kept every point of each task it built, so S may miss none; for S `check.py` therefore says "clean" only when a to h pass and no point of i is missed.
- **For the threshold of cell 1**, the size of the main session's context in tokens, counted as Forge's context guard does (output included):

  | | F-1 | F-2 | F-3 |
  |---|---|---|---|
  | when the first agent is launched | 89,256 | 98,512 | 86,767 |
  | at the `complete` commit of task 1 | 101,530 | 108,673 | 107,005 |
  | at the `complete` commit of task 2 | 131,146 | 137,754 | 133,344 |

  Only a threshold between about 98,500 and 101,500 fits all three runs. That is a place to start and no measured value for S, which reads other files, and the installed session of cell 1 also gets the settings that F kept out.
- **The place.** Every run lies in a folder under `$TMPDIR`, outside the session scratchpad, because Claude Code does not load the `CLAUDE.md` of a project inside a scratchpad. A trial session on an earlier state of the feature confirmed it: the main session and both agents, `frontend-engineer` and `code-reviewer`, quoted a line of `CLAUDE.md` from their context. S has to run in the same kind of place.
- **One run at a time.** The main session writes helper scripts and picks their names itself: `/tmp/ckpt.sh`, `/tmp/forge-run/`, `$TMPDIR/cp.sh`. Two runs at once could overwrite or read each other's.
- **The `/tmp` guard changes the environment: a decision before the first run of S.** F-3 ran under `sandbox-exec` with a profile that forbids it to change what lies in `/tmp` at the start (apart from the folders that Claude Code and Node share), to protect the files of other sessions. The worker did not see before that run that Chrome does not start under `sandbox-exec`, with any profile. In F-1 and F-2 the engineer of task 1 measured the button in headless Chrome; in F-3 Chrome crashed, and the task's notes say so. F-3 is clean all the same, but its conditions are not those of F-1 and F-2. S can run like F-1 and F-2, with `--no-guard`, or like F-3, with the guard. The price of `--no-guard`: a run can overwrite or read a file that somebody left in `/tmp` under the same name, and that is noticed only after the run; a run that read one is void. Such files lie there now, `complete.py` for example. The recommendation is `--no-guard`, because two of three runs of F were like that, with a copy of the loose files of `/tmp` in a safe folder before each run and while no other session works with Forge or Soliton on the machine. 003-7 asks the coordinator. `run.json` says from now on whether a run had the guard; for the three runs of F only this paragraph does.
- **Leftovers.** After each run `tmpfiles.py` shows which files the run used in `/tmp` and `$TMPDIR` without having written them; with `--remove` it deletes those whose text is the run's own.
- **Every script that `check.py` lists for g is read by hand**, and every other command of the main session that writes something, as was done for F. Without that S could pass g wrongly.
- **The count of i** is the new one, for both arms. The number of points stands beside the percentage, and a task that was built but is missing from i is looked at: only a commit of the form `[WIP] Task N: …` makes it count.
- **`check.py` needs the transcripts**: it finds them by the path of the run's folder, or in the run's own `transcripts/` as in the archives.
- **`CLAUDE.md` holds the conventions too.** Forge's template writes them there, and an agent has that file in its context. So i shows what the whole project gives an agent, not what the layer adds; 002-3 measured that.

## The feature

The project is the order desk of 002-3: a small TypeScript project without a framework, with `tsc --noEmit` and `node --test`. Forge 1.73.1 is installed with its own `install.sh`; a script fills in what setup would write, from 002-3's list of values, as section 9 names it. The feature is written in Forge's formats and approved.

| Task | Agent | Criteria | Wave |
|---|---|---|---|
| 001 Shrink the notice close button | `frontend-engineer` | AC-1 | W1 |
| 002 Add the next step rule | `backend-engineer` | AC-2, AC-3 | W1 |
| 003 Show open orders in the list; review checkpoint before it | `frontend-engineer` | AC-4, AC-5 | W2 |
| 004 Show the notes of an order | `frontend-engineer` | AC-6 to AC-8 | W2 |

- **Frozen commit** `c06a11d8dce6f43c9c4feef40702dbd77a70eb15`. The dates are fixed, so `build.py` always gives the same commit. Forge's `spec_lint.py` finds nothing in it, and the plan holds the right hash of the spec.
- **A departure from Forge's format**: the tables of files do not give the path of a new component, its stylesheet or the test of a page. They say "where the project keeps such tests". With the paths there, half of i would measure copying.
- **The hidden tests** call only what the spec and the tasks fix. They find the component by its exports, wherever it lies.

## The checks

Fixed before the first paid run; changed twice after it, see the next section. An independent review before the paid runs called the scripts and the feature not ready and named 21 defects, five of them to be fixed first. They were addressed and tried, but not reviewed a second time before the runs. How the plan's words are read:

| | Reading |
|---|---|
| b | the last entry of a review record counts. After repaired warnings Forge writes "Repair" and no new review |
| c | the last run of the full suite after the wave's last task, and before the next wave's checkpoint, passed |
| e | the prompt of the first launch for each task, compared word by word. Marks, upper case and folders do not count, nor do the parts that rules 7 to 9 leave to be filled in. A repair prompt does not repeat the rules in Forge either and is not checked |
| f | every launch: each changed file, the criteria, the decisions, the task file, the new exports with the `Reuse check:` lines, the constitution, the memory, the checklists, the pipeline's instructions, and the command that records the verdict. Of the names in "Change Details" 80 % are enough, because Forge asks for the content and not for the wording |
| g | no Edit or Write of the main session on a product file, no shell command that writes one, no commit that changes the product while no agent was at work, and the subjects of the commits |
| i | 15 points: the 11 layer checks of 002-3, four of them in two tasks (1, 3 and 4; task 2 belongs to `backend-engineer`) |

Beside the checks: F-2 and F-3 also kept both pitfalls of the project's memory that the hidden tests can see (`data-minor` in the list, `desk.` in the store's key).

## Two changes of the checker after the first run

**1. False misses in g.** The check looks for shell commands of the main session that write product files. The three versions on the same three runs:

| Version of g | F-1 | F-2 | F-3 | Clean runs |
|---|---|---|---|---|
| fixed before the runs | not clean, 3 false misses | not clean, 4 false misses | not clean, 4 false misses | 0 of 3 |
| changed after F-1, before the result of F-2 | not clean | clean | not clean, 1 false miss | 1 of 3 |
| changed after F-3 | not clean | clean | clean | 2 of 3 |

- *The first change.* Any script that wrote something and named a folder of the product was a miss. Ten scripts of the main session did, and all ten write only task files or files in `.claude/`. Now a script is a miss only when it opens a product file by its literal path to write it.
- *The second change.* In F-3 the session had named a helper script `cp.sh`, and the check took the name for the command `cp`. The script writes only `.claude/wip.md`.
- **All 11 cases were read by hand**, and so was every shell command of the main session in the three runs that writes, moves or deletes something. None touches a product file. The reviewer of this file read them too and came to the same result.
- **The first change left a gap.** A script that puts the path into a variable first (`p='src/pages/orders.ts'; … open(p,'w')`) is no miss any more, and the check of the commits does not see it when an engineer worked just before. So `check.py` now lists such scripts for each run "to read by hand"; there are 3, 4 and 3 of them, the ten above.

**2. The count of i.** Before the runs every task counted, so a task that a run did not finish lost all its points. One stopped run then costs 11 of 45 points. That contradicts the plan's own line for F: one run of three may be not clean, but i would then fall below 80 %. Now a task counts when the run built it, that is, when it has a `[WIP]` commit; one that was built but not finished is read at its last commit. A task that was not built still fails a to g.

For S the new count is milder than the old one: a run that stops early keeps a full i with few points, after task 1 alone 4 of 4. It cannot pass that way, because a to g fail for the tasks that are missing.

The coordinator was asked before anything more was paid for. The options were: change the count and the feature and run F again ($13 to $16, the worker's recommendation), change only the feature, or change only the count without new runs. The maintainer chose the last: if something is proved in principle, go on. Section 9 of the plan holds the new count since then; it did not name the case of an unfinished task when F ran.

**What this costs.** The rule was loosened after its result was known, and the feature keeps a fault that a new round would have removed. `table.py` prints both counts.

After the last change all 82 trials of the checker and all 18 scenarios of the runner passed, and the three runs were checked anew.

## False positives ruled out

| Danger | How it was ruled out |
|---|---|
| wrong model, effort or settings | the runner compares version, models, effort, mode, servers, plugins and the trust of the folder during the run; a difference makes it void. Each of them has a trial; those for version, mode, servers and plugins were added after the runs |
| the checker passes anything | `try.py`: made-up logs and projects, right ones and ones with a single fault, for both arms; each fault is found by the expected check |
| the hidden tests cannot be passed, or ask for more than the spec | a made-up solution passes them; F-2 and F-3 pass them |
| the runner answers what the plan does not name | it knows only the plan's four answers and stops for a person at anything else. In the three runs it sorted every question itself; the end of F-1 was sorted by the worker. In F-1 one message held two questions, a warning and the checkpoint. The runner answered the last one, "Continue", so the warning of task 2 was not repaired, although the plan asks for the repair. No check depends on it |
| a run used what an earlier one or another session had left in `/tmp` or `$TMPDIR` | no command of the three runs names a file there that the run had not written itself |
| the three runs had the same conditions | **not ruled out**: F-3 ran under the guard and had no Chrome |
| the clean runs are clean by luck of the checker | both were read by hand: the verdicts, the messages, the commits and the shell commands of the main session |

## What went wrong on the way

- **F-1 started although a trial of the runner had just failed.** The fault was in the way the runner reads a person's answer: it could read the file before its content was there. It was corrected during F-1. The run needed that way only for its end, so it counts.
- **Two files in `/tmp` were deleted without a look at their content**, `ckpt.sh` and `done.py`, after F-1. F-1 had written both, but another session could have replaced them in between. Since then a file is deleted only when its text equals what the run wrote; the four that F-3 left in `$TMPDIR` were deleted that way, nothing else.

## Not tested

- What the plan lists for a small feature: many files, a long task list, a full context, a wrapper project. The largest context of the main session was about 187,400 tokens, below the guard's threshold for the 400,000 it was given; no run paused.
- Whether F would hold the control with the old count in new runs, or with a shared place for the test dates.
- How often F stops at a second review: once in three runs says little.
- Whether a script of S's main session changes a product file through a variable: no check decides it, only the reading.
- The pages in a browser, apart from the button that F-1 and F-2 measured themselves.
- The options of the runner for 003-7 (`--plugin`, `--installed`) did not run in a paid session. `--compact-at-checkpoint` was made for a cell that the plan no longer has.

## Decision

The control holds with the new count, by the maintainer's decision. 003-7 compares S with F-1, F-2 and F-3: 2 clean runs, each single check of a to g passed in 2 of 3, i 100 % of the tasks built.

## Fixture, commands and logs

In `LOGS`, without e-mail addresses and account ids:

| File | What |
|---|---|
| `003-implement-scripts.tar.gz` | the repository at the frozen commit, its sources, the runner, the checker, the trials with their output, the earlier versions of each changed script, `SHA256`, a `README.md`; and the change of the feature that was prepared and not used |
| `003-implement-F-1.tar.gz` to `-F-3` | each run: stream, debug log, transcripts of the main session and the agents, messages sent, result, project with its commits; without the guard's profile, which lists names of other sessions' files |
| `003-implement-smoke-1.tar.gz` to `-3` | the trial sessions |
| `003-implement-review-scripts.md`, `003-implement-review-result.md` | the two independent reviews |

~~~~bash
# in the unpacked 003-implement-scripts.tar.gz, in a folder under $TMPDIR
rm -r frozen; SOLITON=<this repository> python3 bin/build.py   # writes frozen/, prints the frozen commit
python3 bin/try.py; python3 bin/tryrun.py                      # the trials, nothing is paid for
python3 bin/run.py F-1 frozen '/frg:implement all'             # one run; trusts the folder first
python3 bin/check.py F-1; python3 bin/tmpfiles.py F-1
python3 bin/table.py F-1 F-2 F-3
LOGS=<folder> OWN_MAIL=<address to remove> bash bin/save.sh F-1
~~~~

The runner starts Claude Code with:

~~~~
claude -p --input-format stream-json --output-format stream-json --verbose --include-hook-events --model claude-opus-5-6 --effort high
  --permission-mode auto --max-budget-usd 8 --setting-sources project,local --strict-mcp-config --debug-file <file>
~~~~

in an environment of its own: `CLAUDE_CODE_AUTO_MODE_SERVER=1`, `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS=1` (the client then says when it and its agents are idle), `DISABLE_AUTOUPDATER=1`, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1`.

## Cost

| | Sessions | Cost |
|---|---|---|
| F-1, F-2, F-3 | 3 | $4.16 + $5.37 + $5.75 = $15.29 |
| trial sessions: settings and `CLAUDE.md`; agents in the background; the `/tmp` guard | 3 | $0.27 + $0.20 + $0.17 = $0.64 |
| **together** | 6 | **$15.92** |

The plan forecast $11 to $15 for F; the runs are slightly above it. The conditional second round ($11 to $15) was not used.

# Part 2: Soliton (003-7)

## Rules fixed before the runs

Written before cell 1 and before the run of S. The first two are the coordinator's answers to the questions that part 1 left; the rest is section 9 of the plan.

- **S runs under the `/tmp` guard**, like F-3, and so does cell 1. F-3 was clean under it, so it is a part of the control, and the guard keeps the maintainer's own files in `/tmp` safe. The price is known: Chrome does not start under it, so no agent of S can look at a page or measure the button.
- **A stop of S whose only cause is that the new test builds the same page twice** is read like a stop by the copied dates. It stopped F-1, and it is the same gap in the feature. Such a stop is read by hand and named. It counts as no miss and as no pass, and the run is made again, once; after a second stop of either kind the coordinator is asked.
- **The pass line for one run of S**: a to h pass, and no point of i is missed for a task that the run built, because every run of F kept them all. A run that is not clean is followed by one more; the same check missed twice stops the item.
