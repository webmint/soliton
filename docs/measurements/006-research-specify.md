# 006: the skills research and specify, measured

Result of the measurement in `plans/006-research-specify.md`, section 8. **Part 1** (work item 006-3): the fixture, the answers, the checkers, and the control, arm F. The parts of 006-4 (`research`) and 006-5 (`specify`, the review alone) follow with arm S.

**Question of part 1.** Does Forge 1.73.1 pass the checks on this fixture, so that they can judge Soliton?

**Answer: yes, each of the three cases at its first run.** `research` and the review alone passed with the checker as it was before their run. `specify` was called clean only after a crash of the checker was repaired and one question was added to the table of answers, as the plan foresees; no check was loosened for it.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS 15.6.1. 2.1.357 was installed by then; the runner starts 2.1.356 by its path, and **S has to use it too** |
| Main session | `claude-opus-5-6`, effort `high`; in the review alone `claude-haiku-5-5` |
| Reviewer | `claude-sonnet-5-6`, effort `medium`, read from the transcripts |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`, with the `/tmp` guard; nothing was refused by the host |
| Paid sessions | 3 runs of F, $3.30, none void, none repeated; 1 trial session, $0.06 |

## Arm F

| Run | Checks | Clean | Cost | Minutes |
|---|---|---|---|---|
| R-F-1, `research` | a to f: all kept | yes | $0.87 | 1.8 |
| P-F-1, `specify` | g to m: all kept | yes | $2.17 | 5.3 |
| V-F-1, the review alone | p1 to p5 and q: all kept | yes | $0.26 | 1.1 |

**What was read by hand**: the report, the spec, `history.md`, both gate reports, every question with its answer.

- **`research`** names the rule with its registry row, both copies with their functions, and the block with its count of 3. It says itself that the request leaves the four points open.
- **The issue and the branch (check o, only reported for F).** F read the issue with `gh issue view 12 --json title,body,comments`, after it had searched `review-pr.md` for the way to do it. It asked the branch question with two options, in words of its own ("From main", "From tidy-tests"); the spec branch does not hold the other branch's commit.
- **`specify`** asked six questions in two rounds: the four open points, what an unusable number means, and whether the order id is a link. It did not ask the point that the constitution settles (currencies). Three items at the approval, one at a time.
- **One of the four points was asked in words that the table did not know**: "How long must an unpaid order have been waiting before …". It got the first option ("Same as the reminder"), counts as asked, and its value is not judged. The words are in the table now. For the other three points the answers stand in the criteria.
- **The gate**: 2 Criticals and 1 Warning, all three fixed; a fresh reviewer closed both Criticals. All 12 citations of the first report held at the first try.
- **The review alone** found the five planted defects and nothing else: the three on general items and the one on the project's item under their ids, the fifth as `new`. All 12 citations held.

## The fixture

The order desk of 003-5 without its feature (commit `4cb83e9`, the same as there), plus one commit by script (`5315b9b` on `main`), plus the branch `tidy-tests` with a commit of its own (`ae9b122`), from which `research` starts.

| Added | What |
|---|---|
| the rule | `standing` in `src/domain/ledger.ts` was there; its copies are `due` in `src/pages/customer.ts` and `remainder` in `src/lib/letter.ts` |
| the block | five statements, in each of the three functions of `src/pages/worklists.ts` |
| the registry | "Canonical sources" in `docs/architecture.md`, two rows; it calls the rule "single", so the copies have to be found |
| the documents | `docs/architecture.md`, and `docs/features/reminders.md`, which is stale: it says ten days, the code 14 |
| the project's own gate item | a new figure is named with its line for `docs/figures.md`; SG-28 in F, SG-501 in S |
| the request | issue "#12", a call list for customers who have not paid, printed by a script named `gh` |

| Point | Category | The user's answer |
|---|---|---|
| how many lines when the address says nothing | 3 | 19 lines |
| how long "a while" is | 4 | 23 days |
| what the empty page says | 5 | an exact text with "Thursday at 11:45" |
| the order of the lines | 6 | by e-mail address from Z to A, then by order id from Z to A |
| the sum over several currencies | settled by `constitution.md`, section 5 | first option, if asked |

The gap of 003-5's feature (two tasks need the same test dates) cannot come up here: no code is written.

**The frozen starts.** `start-F` (`b675cb9`): the report of R-F-1 on a fresh spec branch from `main`. Its scoped paths are `src/`, `docs/` and `tests/`, so nothing had to be taken out; `git diff --name-only 5315b9b main -- src/ docs/ tests/` prints nothing. `review-F` (`51b7cb9`): the spec of P-F-1 as a Draft, without the files of its gate, with these defects:

| | Planted | Breaks |
|---|---|---|
| p1 | the page writes unused values to the console | SG-04: constitution 4.2.1 |
| p2 | the order id is a link "where appropriate" | SG-02 |
| p3 | the Summary says 30 lines, AC-9 says 19 | SG-18 |
| p4 | the line of the sum for `docs/figures.md` is gone | the project's own item |
| p5 | `formatMoney` "separates the thousands", with a line that does not say so | no item |

p4 also breaks a rule of the constitution. So a reviewer that never opened the project's part could still find it: 006-5 looks at the id of the finding and at check n.

## The way to answer and to wait

Tried first, on `claude-haiku-5-5`, in one session: the small MCP server given with `--permission-prompt-tool` got the call of `AskUserQuestion`, and its answers arrived as the user's, also ones that no option offered. The session started an agent in the background and ended its turn; the runner sent nothing, and the session went on by itself with the report. A question in the text got the next message. The hook that the plan holds in reserve is not needed.

The runner also reads from the transcript which instruction files were loaded, and stops the session when that is not the project's `CLAUDE.md` alone.

## The checks

Fixed before the first paid run, p1 to p5 before the review alone. How the plan's words are read, where they leave a choice:

| | Reading |
|---|---|
| b | the registry row counts when the rule's row speaks of the registry; the copies stand in that row or in rows that name their functions |
| c | a file that a sentence calls missing or new is no cited path |
| h | a value counts only where the user gave it; it has to stand in one criterion, one Out of Scope line or one decision |
| i | the request's source is the report's Request block or an entry in `history.md`: by Forge's `_intent-check.md` a bare path is not recorded. "(Recommended)" may be missing. At the approval the entry holds the item's Ask, the question also its context |
| k | the reviewer runs on `claude-sonnet-5-6`; the source files of the Affected Areas are those of the spec as it was first reviewed |
| m | besides the feature's directory and `.claude/session-state.md` only what git ignores and the tools leave (`node_modules/`, `.npm-cache/`, `__pycache__`, `.claude/.gate-logs/`) |

**Independent review** of the fixture, the answers, the runner and the checkers before the first paid run: two rounds, 8 and then 2 defects that had to be fixed, all fixed and turned into trials. The fixes of the second round and the planted defects were not reviewed again. Among the eight: the checker looked for the reviewer's returned line where 2.1.356 does not put it, and the table did not know the likeliest question about the number of lines.

**Changed after a paid run**, each change tried and the runs read again by the changed checker:

| After | Change | Effect on F |
|---|---|---|
| R-F-1 | check o knows the two options of the branch question in the model's words too | reported only |
| P-F-1 | the checker reads only what was said, not the client's own rows, which repeat blocks and have no time | it had stopped with an error before it judged the run |
| P-F-1 | one more wording for the question about the days | without it the run would have missed check h |

## For 006-4 and 006-5

- **The start.** The conversion script of 003-7 and the step of 004-5 go on `main` of a copy of `frozen/`; `freeze.py item` writes the project's part of the checklist before that commit, `freeze.py branch` makes `tidy-tests` again after it. Then the same commands as for F with `--plugin`; the README of the archive has them. `freeze.py report` prints the comparison for staleness and stops when it is not empty.
- **The table of answers is longer now.** S may get "23 days." where F got the first option. Check h then judges the value for S and not for F.
- **Read by hand first** what `check.py` lists under "by hand" and "asked in new words".
- **Cell 2 of 006-5** needs a second message after a change of the line `**Gate**:`, and a reviewer on Opus. The runner cannot do that yet.
- **One run at a time**, under `lockf -k /tmp/soliton-paid-run.lock`, with the `/tmp` guard, as F.

## Not tested

- What the plan lists under "Accepting it": one run shows a break, not a small loss.
- Whether F would keep the value of the days: it was not given.
- A second F run of any case; how often F misses a check is not known.
- Arm S's part of the scripts (checks n and o, `freeze.py item` and `branch`): only on made-up runs.
- A question in the text during a paid run: all questions came by tool.

## Fixture, commands and logs

In `LOGS`, without e-mail addresses and account ids:

| File | What |
|---|---|
| `006-research-specify-scripts.tar.gz` | the frozen projects, their sources, the runner, the host, the answers, the checker, the trials with their output, the earlier versions of the changed scripts, `SHA256`, a `README.md` |
| `006-research-specify-R-F-1.tar.gz`, `-P-F-1`, `-V-F-1` | each run: stream, debug log, transcripts, questions and answers, result, project with its commits |
| `006-research-specify-T-1.tar.gz` | the trial session |

~~~~bash
# in the unpacked 006-research-specify-scripts.tar.gz, in a folder under $TMPDIR; SOLITON=<this repository>
rm -r frozen; python3 bin/build.py                                     # writes frozen/, prints its commits
python3 bin/try.py; python3 bin/tryrun.py                              # the trials, nothing is paid for
python3 bin/run.py R-F-1 frozen '/frg:research "#12"' --cap 3
python3 bin/freeze.py report runs/R-F-1/project/specs/GH-12-call-list/research-report.md frozen start-F
python3 bin/run.py P-F-1 start-F '/frg:specify specs/GH-12-call-list' --cap 8
python3 bin/freeze.py spec runs/P-F-1/project/specs/GH-12-call-list start-F review-F
python3 bin/run.py V-F-1 review-F "$(python3 bin/review_prompt.py review-F --ask)" --once --cap 2 --model claude-haiku-5-5
python3 bin/check.py R-F-1 P-F-1 V-F-1
~~~~

## Cost

| | Cost | Forecast for F (half of the plan's row) |
|---|---|---|
| the way to answer and to wait | $0.06 | under $0.50 |
| `research` | $0.87 | $0.75–1.50 |
| `specify` | $2.17 | $2.25–4 |
| the review alone | $0.26 | $0.50–0.75 |
| **together** | **$3.36** | $3.50–6.75 |

The two independent reviews ran as subagents of the worker and are not in these numbers.
