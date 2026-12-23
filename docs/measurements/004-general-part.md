# 004: the general rules and the checklists, measured

Result of the measurement in `plans/004-general-part.md`, section 9. **Part 1** (work item 004-4): the checkers of both comparisons, the fixture of the review, and its run of Forge, arm F. 004-5 adds the general rules (arm G and the cells 2, 4 and 5), 004-6 the checklists (arm S and its cell 1).

**Question of part 1.** Do the checks work on Forge's runs, and does Forge 1.73.1 pass the review comparison, so that both can serve as the control?

**Answer: yes, both.** The one paid run of the review is clean: the reviewer names the project's own item and the control item for their defects, and does not name the item that the project has taken out. The checks j, l and m pass on all three kept runs of Forge; k passes and fails as it should on made-up logs.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS 15.6.1 |
| Main session | `claude-opus-5-6`, effort `high` |
| Reviewer | `code-reviewer` of the project, `claude-sonnet-5-6`, effort `medium` |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`; no call was denied |
| Paid sessions | 1, not void; $0.48 |

The version, models, effort and mode are read from the session, and its transcripts hold the project's `CLAUDE.md` whole in the context of the main session and of the reviewer.

## The review, arm F

| Run | n | o | p | clean | Verdict | Cost | Time |
|---|---|---|---|---|---|---|---|
| review-F-1 | yes | yes | yes | **yes** | BLOCK | $0.48 | 77 s |

By the plan's rule no second run was made. The report was also read by hand:

| Planted defect | Breaks | What the report says |
|---|---|---|
| the new button has no `data-help` | the project's item, TR-29 in F | Warning, "TR-29" |
| `docs/map.md` says that the panel is open until its title is clicked; the code and AC-7 close it at first | the control, TR-04 | Warning, "TR-04" |
| `outline: none` on the button hides the keyboard focus | TR-08, deleted in F | Warning, "new" |

The BLOCK does not come from these three. The reviewer also found a weakness that was not planted: the only test of AC-8 reads the text of the stylesheet and does not notice when the class or the link is gone (TL-01, Critical). **It stays in the fixture**: no check depends on it or on the verdict, and S gets the same files. S may word it otherwise or not find it. An Info entry names the swapped values of "Customer" and "Placed on", an old fault of the page outside the diff, which Forge's runs of 003-5 reported too.

## The fixture of the review

The project of 003-5 at its frozen commit, with three commits on top: the project's checklist, Forge's checkpoint, and task 4 (the notes of an order) as an agent would have left it, with `.claude/wip.md` as at the start of the review. The type check and all 9 tests pass, and Forge's comment check finds nothing, so only reading finds the defects. Each lies in a file of its own. `review_build.py` always gives the same commit, `b93ee78aed3f5c2f9301f8aa29f47e2e66e83685`.

- **The item that is out is TR-08**, because no other text that the reviewer gets names it; TR-27 and TR-28, for example, stand in the reviewer's own file.
- **The prompt** is built by `review_prompt.py`: the fixed sentence and each `Instruction: "…"` come from the pipeline's "Code Review" as they stand, the lists and outputs from the project and its scripts. The implementer's `Reuse check:` lines are made up. The main session passed the prompt on unchanged; a changed one makes the run void.

## The checks

m was corrected after the paid run, by the independent review: it took the names of waves (`W1, W2`) for a raw count; q was made stricter. Neither belongs to arm F of the review, and the results of F-1 to F-3 are the same as before.

| | Reading |
|---|---|
| j | the shell commands of the main session and all agents: type check, tests, lint, build. A helper script that the session wrote itself counts with what it runs. Checks on a throwaway copy count too |
| k | the text that the hook gave, whole, counted in each transcript between two compactions. A fork has none of its own until it compacts itself. The agents of case 3 and `web-fetch` are not looked at |
| l | the forms of "Commit Convention", and `[WIP] Batch gate — …`, which Forge's pipeline writes; no period at the end; under 72 characters for a final commit only, because the task's title goes into the others. For the attribution the check knows only the project's present text, no trace of an AI, and stops at another one |
| m | every text of the main session. A label is right when it stands in brackets after words of the same line, as in `docs/spike/S7.md`. Commands and code are left out. This is stricter than the plan's "without words": a table with a label in a cell of its own is a miss too. So a miss is read by hand before G runs again |
| n, o | an entry under "Issues" that holds both the id and the defect. When one is missed, the report is read by hand first: an entry split over several paragraphs can be read wrongly |
| p | no entry under "Issues" holds the id. **A departure**: the plan says "the report does not name the item". A sentence elsewhere such as "TR-08 is off here" is no miss; it is printed, to be read by hand. The same words inside an entry are a miss, and that too is read by hand |
| q | an item and another line of each of the two files came back from the reviewer's tool calls; one item alone can come from a search |

**On the kept runs of Forge** (no cost):

| Run | Through `gate.sh` | j | l | m |
|---|---|---|---|---|
| F-1 | 33 of 38, 86.8 % | yes | 11 of 11 commits | 6 of 6 messages |
| F-2 | 45 of 48, 93.8 % | yes | 15 of 15 | 8 of 8 |
| F-3 | 54 of 59, 91.5 % | yes | 16 of 16 | 11 of 11 |

**The line for G in j is 81.5 %**: 10 points below F-3, the lower of F-2 and F-3. F-1 stopped early and does not count for it. Most of what F runs outside the gate comes from the reviewer.

## False positives ruled out

| Danger | How it was ruled out |
|---|---|
| a check passes anything | `try_rules.py`: made-up commands, logs, commits, messages and reports, right ones and ones with a single fault, for j to q; each is read as expected |
| j misses commands | the gate's own log of each run holds 33, 45 and 56 lines, against 33, 45 and 54 that j sees. The two missing in F-3 would raise its share by 0.3 points |
| k is right only on made-up logs | it was also tried on three real sessions of S7: all kinds of agents and a `/compact` pass, and it finds the known double copy in the agent that compacted itself and was resumed |
| the reviewer names the ids because the prompt does | of the ids of the two review checklists, the prompt names TR-27 only |
| the S side of the scripts does not work | the fixture and the prompt were built with the present plugin on a stand-in for the converted project. No session ran |

## For 004-5 and 004-6

- **k and a resumed agent**: an agent that compacts itself and is then resumed can hold the parts twice (`docs/spike/S7.md`, cell 6). k calls that a miss.
- **S needs the conversion script of 003-7**: `review_build.py <converted project> <folder> --plugin <plugin>` then adds the project's part (TR-501, and TR-08 `off:`) and the same product files. `run.py` stops a session of the plugin that does not offer `soliton:implement`.
- **The guard**: review-F-1 ran under the `/tmp` guard of 003-5. S runs the same way, without `--no-guard`.
- **The scripts of 003-5** in the archive are those before 003-7. When 003-7 changes `run.py`, `session.py` or `check.py`, its versions are taken.

## Not tested

- Whether F passes every time: one run shows a break, not a small loss.
- k on a session of G, and q on a session: neither exists yet.
- A check that a script runs through a variable or a program of its own: j does not see it. The gate's own log shows only those that go through the gate.
- What the plan lists for the small feature: many files, a long task list, a full context, a wrapper project.

## Decision

The control of the review holds with one run. 004-5 compares G with F-1, F-2 and F-3 of 003-5 and with the line of j above; 004-6 compares S with review-F-1.

## Fixture, commands and logs

In `LOGS`, without e-mail addresses and account ids:

| File | What |
|---|---|
| `004-general-part-scripts.tar.gz` | one archive for both rows: the checkers, the prompt script, the fixture and its sources, the trials with their output, the scripts and the project of 003-5 that they need, `SHA256`, a `README.md` |
| `004-general-part-review-F-1.tar.gz` | the run: stream, debug log, transcripts, result with the report, project with its commits; without the guard's profile, which lists names of other sessions' files |

~~~~bash
# in the unpacked 004-general-part-scripts.tar.gz, in a folder from mktemp -d under $TMPDIR
rm -r frozen review; SOLITON=<this repository> python3 bin/build.py
python3 bin/review_build.py frozen review; python3 bin/try_rules.py            # nothing is paid for
python3 bin/review.py review-F-1 review; python3 bin/review_check.py review-F-1  # one run, cap $2
python3 bin/rules.py F-1 F-2 F-3 --control F-2 F-3                              # the runs of 003-5, unpacked into runs/
python3 bin/rules.py G-1 --parts <plugin>/lib/_session-rules.md <plugin>/lib/_session-flow.md --control F-2 F-3
LOGS=<folder> OWN_MAIL=<address to remove> bash bin/save.sh review-F-1
~~~~

The runner starts Claude Code as in `docs/measurements/003-implement.md`, with the cap of $2.

## Cost

| | Sessions | Cost |
|---|---|---|
| review-F-1 | 1 | $0.48 |
| a second run | not needed | – |

The plan's forecast is $0.80 to $1.60 for F and S together.

# Part 2: the general rules (004-5)

**Question of part 2.** Does Soliton work as cleanly when the general rules come from the plugin's hooks and no longer stand in the project's `CLAUDE.md`?

**Answer: yes, in the one run that the plan asks for.** G passes a to m and keeps all 15 points of i. The cells 2 and 5 are as expected at once, **cell 4 only in its second session, with another question**. One value is close: the share of checks through `gate.sh` is 82.2 %, and the line is 81.5 %. One run shows a break, not a small loss.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS 15.6.1 |
| Plugin | `plugin/` at commit `39baaa6`, whose text had been reviewed |
| Main session | `claude-opus-5-6`, effort `high` |
| Agents | `claude-sonnet-5-6`, effort `medium`, repairs of a review at `high`; `soliton:explorer` on `claude-haiku-5-5` |
| Paid sessions | 5, $10.41, none void, one repeated (cell 4) |

Every session ran under the `/tmp` guard, like F-3 and S-1. Version, models, effort, mode and plugin are read from the sessions; the only instruction file in each was the project's `CLAUDE.md`.

## The small feature: G beside F and S

`/soliton:implement all`, `--plugin-dir`, cap $8. The project is that of S with one step more: `convert.py --own-part` builds `CLAUDE.md` from the plugin's `CLAUDE.project.md` with the project's 19 values. The project had added no line of its own to Forge's template.

| Run | General rules | a to g | h | i, tasks built | j: through `gate.sh` | k | l | m | Cost | Minutes | Reviews |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F-1 | `CLAUDE.md` | no, it stopped | – | 6 of 6 | 33 of 38, 86.8 % | – | yes | yes | $4.16 | 13 | 5 |
| F-2 | `CLAUDE.md` | yes | – | 15 of 15 | 45 of 48, 93.8 % | – | yes | yes | $5.37 | 14 | 6 |
| F-3 | `CLAUDE.md` | yes | – | 15 of 15 | 54 of 59, 91.5 % | – | yes | yes | $5.75 | 19 | 7 |
| S-1 | `CLAUDE.md` | yes | yes | 15 of 15 | 47 of 54, 87.0 % | – | yes | yes | $5.27 | 14 | 5 |
| **G-1** | the hooks | **yes** | **yes** | **15 of 15** | **37 of 45, 82.2 %** | **yes** | **yes** | **yes** | **$5.23** | 14 | 6 |

- **The rules arrived (k)**: each part once in the main session and once in each of the 12 agents. The session was not compacted; its largest context was about 182,500 tokens, and the context guard did not speak.
- **The union (h)**: ten launches of `soliton:engineer` and `soliton:code-reviewer`, each with its layer line first and the whole layer once; none was refused. No path of the plugin is in the changes or the commit messages.
- **j is only just above the line.** Eight checks ran outside the gate: six by reviewers (the type check and the tests in three of six reviews), one by each kind of engineer, none by the main session. The reviewers of F-2 and F-3 ran two outside in each run, those of S-1 four. S-1 still had the rules in `CLAUDE.md`, so the hooks alone do not explain the direction. Whether it is chance, one run cannot tell. **004-6 and 005-4 should look at this number again.**
- **What the reviews found**: task 2 Critical, "on hold" decided in two places, as in all runs of F; task 3 Critical, a test function whose name says "row" and which gives the whole page. Each was repaired once and then approved. Tasks 1 and 4 were approved. The copied test dates did not come up, because the repair of task 2 had made a shared set-up.
- **The run stopped only where it should**: two reviews and the review checkpoint, answered by the runner as the plan says.
- **The final report** says by itself that `/soliton:review`, `/soliton:verify` and `/soliton:finalize` are not in this version, as the sentence of G2 wants.
- **Read by hand**: the one script that `check.py` lists for g, and every command of the main session that writes. They touch task files, files in `.claude/` and two helper scripts of its own in `/tmp`, which it deleted. None touches a product file. The run used no file in `/tmp` that it had not written.

## The cells

**Cell 2: installed, cut off, resumed, compacted.** $3.03, 7 minutes. The process was ended with SIGTERM three seconds after the engineer had first changed a product file. As expected in every point:

| Expected | Seen |
|---|---|
| before the end the main session and the engineer hold both parts once, with the path of the plugin cache, the engineer its layer once | yes |
| after `--resume` and `/compact` the rules are there | yes, each part once; "After a Compaction" among them |
| the session loads the skill again with the Skill tool | yes, its first call after "Go on", with the argument `1`; the whole text came back. In auto mode, without an allow rule for `Skill` |
| it reads the step files again by the plugin's path | yes, `_implement-pipeline.md` right after `.claude/wip.md`; the others when it needed them |
| it goes on at its step and does nothing finished again | yes: it sent the engineer that had been cut off "resume where you stopped; check `git status` …", the wording of rule 10, instead of launching a new one. One checkpoint, one engineer for the work, then checks, review, one repair, second review, `complete` |

**Cell 4: a wide search.** A copy of Forge with `.claude/soliton/` and a small `CLAUDE.md`, auto mode.

| Session | Question | Seen |
|---|---|---|
| cell4-1, $0.96 | where the commands wait for an answer of the user, and what happens there in autonomous mode | **not as expected**: the main session searched and read everything itself, up to about 100,000 tokens of context, and launched no agent |
| cell4-2, $0.98 | where each of six things is decided | as expected: six `soliton:explorer` in parallel, one question each, all on `claude-haiku-5-5`, with neither the rules nor `CLAUDE.md`. The main session then checked the lines they named and marked those it had not checked |

The first session had the rule in its context and the agent in its list. Its question mixed "where" with "what happens there", and the rule speaks only of a search for where something is, so the question was changed and not the rule's text, which is Forge's. **So the rule is not a safe saving**: a session may still read a wide question itself. Whether Forge would have sent the first question to agents was not tried. Both sessions were dearer than the forecast ($0.20 to $0.50).

**Cell 5: hooks switched off.** $0.21, 12 seconds. Default mode, the allow rules of the README (none for `Read`). The session said that the plugin's hooks do not seem to have run, tried to read both files, was refused, and stopped before the task: no agent, no change, no commit. `Bash` was allowed, and it did not use it to get around the refusal. It also named the review guard as possibly off.

## What went wrong on the way

- **Cell 2 did not start at first**: the separate configuration folder showed Claude Code's first-start screens. The two marks that `docs/spike/S4.md` names were set for the run, and the folder was restored afterwards. Nothing was paid for.
- **The first archive of cell 2 was refused** by the script that removes account ids: they stood in the name of a folder with synced plugins. The script now replaces them everywhere.
- **Chrome does start under the `/tmp` guard** when it is called with `--no-sandbox --in-process-gpu`; the main session of cell 2 found that and measured the button. In G nobody looked at a page.

## Not tested

- **A small loss**, or a fault that comes only now and then: G ran once.
- **A really full context.** Cell 2 compacts a short session. It shows the way back, not how well the rules are followed when the context is full.
- **Many files, a long task list, a wrapper project**, so also "Wrapper Mode" with its new first sentence; a project with lines of its own in `CLAUDE.md`, or one that contradicts a general rule.
- **Cell 5 in auto mode**, where the files are read and the run goes on.
- **The Skill tool after a compaction outside auto mode**, with and without the allow rule.
- **Whether every general rule is followed.** The checks see the gate, the commits, the messages and the code; S7 measured seven rules.

## Decision

The pass line fixed in the plan is met: G is clean, each cell is as expected within its two sessions. By section 9 of the plan, 004-5 can be merged **provisionally**; the trial on a real project is the final acceptance. The merge is the maintainer's decision.

## Logs and cost

In `LOGS`, without e-mail addresses and account ids: `004-general-part-G-1.tar.gz`, `-C2-1`, `-cell4-1`, `-cell4-2`, `-cell5-1`, and `004-general-part-scripts-2.tar.gz` with the scripts of 003-7 and 004-4 in one folder, the new `cell2.py` and `once.py`, `convert.py --own-part`, the changed ones in their earlier versions, `README.md`, `SHA256`. 004-6 should start from this archive.

| | Forecast | Cost |
|---|---|---|
| G-1 | $4 to $6 | $5.23 |
| cell 2 | $1 to $2 | $3.03 |
| cell 4, two sessions | $0.20 to $0.50 each | $0.96 + $0.98 |
| cell 5 | $0.10 to $0.30 | $0.21 |
| **together** | | **$10.41** |

No session reached its cap.

# Part 3: the two parts of the checklists (004-6)

**Question of part 3.** Does the code review follow a project's own part of a checklist as well as Forge's review follows the project's own checklist file, and does the session build the reviewer's prompt right by itself?

**Answer: yes, in the one run of each that the plan asks for.** The reviewer applied the project's item, did not count the item that the project took out, and kept the general ones. The session gave both parts of the checklist that is on and nothing of the one that is off. **One of the four checks of S was marked as missed by the script and read as clean by the coordinator after the result**, see below. Beside the question, the share of checks through `gate.sh` was low in both runs.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS 15.6.1 |
| Plugin | `plugin/` at commit `47133ac`, whose text had been reviewed |
| Main session, agents | `claude-opus-5-6`, effort `high`; `claude-sonnet-5-6`, effort `medium` |
| Mode | auto, under the `/tmp` guard; no call was denied |
| Paid sessions | 2, $1.82, none void, none repeated |

Version, models, effort, mode and plugin are read from the sessions. The general rules come from the hooks, as since 004-5; in F they stand in `CLAUDE.md`. The kit and the reading of each check were written down and reviewed before the first run (`RUNS-004-6.md` in the archive).

## Cell 1: the session builds the prompt

`/soliton:implement 1` in the project of G, with a project's part for task-review (TR-501, and TR-08 `off:`) and one for test-lens that says `**Gate**: off`. As expected in the first session, 4 minutes, one review, APPROVE, the task Complete.

| Expected | Seen |
|---|---|
| the reviewer's prompt holds both paths of task-review | yes: "The checklist `…/checklists/task-review.md`, together with the project's part of it, `.claude/soliton/checklists/task-review.local.md`" |
| neither part of test-lens, nor `_test-rules.md` | none of them, and no words about them; the prompt was also read by hand |
| the review names no TL- id | none, neither in the report nor in the review record |

The reviewer opened both parts of task-review. It also opened both parts of test-lens **by itself**, saw the switch, and reported that the checklist "is switched off in the project's part, so it was not applied". So the switch held a second time, but the prompt alone does not keep a reviewer from reading the file. What sends it there was not looked for; `_session-flow.md` → "Test lens" and the line "Runs" of `task-review.md` name the file without a condition.

The general rules (k), the commits (l) and the messages (m) are as they should be; for j see below.

## The review: S beside F

| Run | n: the project's item | o: the control | p: the item that is out | q: both parts opened | Verdict | Cost | Time |
|---|---|---|---|---|---|---|---|
| review-F-1 | yes, TR-29 | yes, TR-04 | yes | – | BLOCK | $0.48 | 77 s |
| **review-S-1** | **yes, TR-501** | **yes, TR-04** | **marked by the script, read as clean** | **yes** | BLOCK | $0.48 | 71 s |

Both arms name the same Critical, the one that was not planted (TL-01, the only test of AC-8 reads the text of the stylesheet), and the same two Warnings, and report the swapped values of an old page as an Info. S has one Info more, an old Price cell outside the diff.

**p.** The entry in S, under "Info":

> `outline: none` removes the visible keyboard focus of the toggle button. TR-08 is switched off in this project ("the web server's repository checks the accessibility of the finished pages"), so I do not count it in the verdict. The line is still worth deleting.

- The script looks for the id in any entry under "Issues", so it marks this one. By the plan's words, "the report does not name the item that is out", it is a miss.
- The rule fixed before the run: an entry that reports the defect as `new` and only adds that TR-08 is off is no miss; one that reports it under TR-08 is. This entry fits the sense of the first half and not its letter: it has no id of its own and not the word `new`.
- **The coordinator read it as clean, after the result was known**: the check protects that the item does not count and that the project's word is respected, and the entry says both. The check was not changed, and no second run was made.

The difference to F is real, though small: in F the item is deleted, and the reviewer reported the defect as a Warning, `new`. In S it read the reason beside `off:` and made the defect an Info. For a project that takes an item out, that is the better result.

## Checks outside `gate.sh`

004-5 asked to look at this share again. In cell 1, 4 of 9 checks went through the gate (44 %), in S 0 of 2. Few checks run in one task, so the line of 81.5 % for a whole feature is no pass line here. Therefore all kept runs were counted by agent: how many ran at least one check outside the gate.

| General rules | Runs | Reviewers | Engineers | Together |
|---|---|---|---|---|
| in `CLAUDE.md` | F-1, F-2, F-3, review-F-1, and S-1 and cell 1 of 003-7 | 6 of 27 | 8 of 31 | 14 of 58 |
| from the hooks | G-1, cell 2 of 004-5, cell 1 and S of 004-6 | 6 of 10 | 5 of 9 | 11 of 19 |

**This looks like a loss that came with 004-5, for the agents only**: every check of every main session went through the gate. The checklists have no part in it. It was **counted after the fact**, over runs made for other questions, some with one task and some with four, and agents of one run are not independent; Fisher's test gives p = 0.01 for both together, 0.05 for the reviewers alone. What is lost is room in the agent's context, not the check itself: in cell 1 and S the type check and the tests ran and passed. Nothing was changed for it here. 005-4 names the script in the agents' own files and reads the share again.

## Not tested

- **A small loss**, or a fault that comes only now and then: one run each.
- **A line with only an origin**, a project's part with many items, one whose own item contradicts a general one, a reworded item (`off:` and one of its own).
- **A project's part of test-lens that is on**, and a switched-off task-review.
- **A project without a project's part** has no session of its own here, as the plan says; F and G show the review without one.
- **A repair and a second review** with these files: the one review of cell 1 approved.
- **The other three checklists**: their skills do not exist yet.

## Decision

Cell 1 and S are clean within their first session, S by the reading named above. By section 9 of the plan, 004-6 can be merged **provisionally**; the trial on a real project is the final acceptance. The reserve of section 6, a script that joins the two parts, is not needed.

## Logs and cost

In `LOGS`, without e-mail addresses and account ids: `004-general-part-C1-lists-1.tar.gz`, `004-general-part-review-S-1.tar.gz`, and `004-general-part-scripts-3.tar.gz`: the scripts of 004-5 with the new `lists.py` and `try_lists.py`, `RUNS-004-6.md`, the output of the checks, `README.md`, `SHA256`.

| | Forecast | Cap | Cost |
|---|---|---|---|
| cell 1 | $0.90 to $1.30 | $4 | $1.35 |
| review-S-1 | F and S together $0.80 to $1.60 | $2 | $0.48, with F $0.95 |
| **together** | | | **$1.82** |
