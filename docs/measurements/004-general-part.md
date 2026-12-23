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
