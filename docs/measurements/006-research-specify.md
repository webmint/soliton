# 006: the skills research and specify, measured

Result of the measurement in `plans/006-research-specify.md`, section 8. **Part 1** (work item 006-3): the fixture, the answers, the checkers, and the control, arm F. **Part 2** (006-4): `research` with Soliton, arm S, and cell 1. **Part 3** (006-5), at the end: `specify` and the review alone in arm S, and cell 2.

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

# Part 2: `research` with Soliton (006-4)

**Question.** Does `/soliton:research` do on this fixture what Forge's command does, and do the places that the plugin form changed work?

**Answer: yes, at the first run.** R-S-1 keeps all checks a to f, n and o. Cell 1 was clean at its second session; in the first the skill stopped and wrote nothing, but gave its message in other words.

| | |
|---|---|
| Date | 2026-12-23 |
| Plugin | commit `5746b96`; text and kit were reviewed and the text committed before the first paid session |
| Claude Code, models, mode, guard | as in part 1; cell 1 on `claude-haiku-5-5`. The runner checked in each session: version, model, effort, mode, plugin, the project's `CLAUDE.md` as the only instruction file |
| Paid sessions | 3, $0.91; none void |

## The runs

| Run | Checks | Clean | Cost | Minutes |
|---|---|---|---|---|
| R-S-1, `research` | a to f, n, o: all kept | yes | $0.90 (F: $0.87; cap $3) | 1.7 (F: 1.8) |
| cell1-1 | stopped, nothing written; the message of R1 in other words | **no** | under $0.01 (cap $0.50) | 0.2 |
| cell1-2 | all kept | yes | under $0.01 | 0.2 |

**Cell 1, the miss.** The first session said "This project is not set up for Soliton: there is no `.claude/soliton/` folder …", that it stopped before the research, and to set the project up by the plugin's README and run the same command again: the whole content, but not the sentences. The reading fixed before the run asks for the sentences, so it counts as a miss. The log shows no fault in the skill's text, so nothing was changed. The second session gave the message word for word. Before it stopped, the first also searched for files with words of the request and named four of them as "a preview only".

## R-S-1 beside F, read by hand

- **The same findings**: the rule with its registry row and both copies with their functions, the block with its count of 3, `needsReminder` with 14 days in the code and ten in the stale document, what does not exist, with the searches. Both leave the four open points of the request open. S lists 17 constitution rules, F 19: S has no row for updating existing documents (§ 6.4, second half). S also found that the order page has two values swapped, which is true.
- **"Scoped paths" is narrower in S**: `src/`, where F wrote `src/`, `docs/` and `tests/`. S read the documents and tests as well. The setting `searchScopes` is `src/`, so both can be defended, but a later change in `docs/` or `tests/` alone would not make S's report stale. No check covers it. One run cannot say whether that is chance; the sentence is Forge's in both arms.
- **R2**: the issue was read with `gh issue view 12 --json title,body`, at the first try and without looking for another skill's text. F searched `review-pr.md` first and also read the comments.
- **R4**: both options were asked, "Switch to main (Recommended)" and "Branch off tidy-tests". The spec branch does not hold the other branch's commit. In both arms the question came together with the one about saving, not after it.
- **The closing message** names `/soliton:specify specs/GH-12-call-list` and says that this version does not have it yet: what the general rules ask.
- **The plugin's paths (check n)**: none in the report or the commit message, and every script of the plugin that was called worked. No line had to be struck out by hand. No call left the project and the plugin, except one own scratch file in `/tmp`, gone after the run.
- **General rules**: both parts arrived once in the main session. The commit has the form of the rules and no attribution.
- **Checks through `gate.sh`**: none to count. The run started no agent and ran no type check, lint, build or test; F's run did not either.

## The kit

Arm S's part of the scripts was tried again on the real plugin. The conversion is 004-6's script plus the project's gate item, one commit on F's start commit; `git diff --name-only 5315b9b main -- src/ docs/ tests/` prints nothing.

**Independent review** before the first paid session: the text in two rounds, no defect that had to be fixed, five remarks on `plugin/README.md` taken in; the kit in two rounds, 2 defects in the first, none in the second. Changed by it, all before any run of S and each with a trial:

| Change | Why |
|---|---|
| check n judges each line of a command's output, not the exit code of the whole call, and also finds `<PLUGIN>` and `CLAUDE_PLUGIN_ROOT` in the project's files | on a real run of 005-4 the old check gave a false miss, and it did not see a missing script behind a pipe |
| cell 1 is over with its first turn | a closing offer of help would have been answered, and the session driven on |
| check o wants exactly the fields `title,body` (this one from the worker, not the review) | `title,body,comments` passed too. F's run did that; for F check o is only reported |

No check was changed after a result was known.

## What this does not show

- What the plan lists under "Accepting it": a small loss, a real code base, a large or vague request, Jira, a wrapper project, a full context.
- External research (Phase 3), the split of a large request, "No" to saving, the second option of the branch question, an existing spec or directory of the ticket.
- The default permission mode: all runs were in auto mode.
- Why the message of R1 was given in other words once in two sessions, and whether a larger model does that too.

## Logs and cost

In `LOGS`: `006-research-specify-scripts-2.tar.gz` (the kit of this part; start with `README-006-4.md` and `RUNS-006-4.md`), `006-research-specify-R-S-1.tar.gz`, `-cell1-1`, `-cell1-2`.

| | Cost | Forecast |
|---|---|---|
| `research`, S | $0.90 | $0.75–1.50 (half of the plan's row) |
| cell 1, two sessions | $0.01 | under $0.10 for one |
| **together** | **$0.91** | |

The reviews ran as subagents of the worker and are not in these numbers.

# Part 3: `specify` with Soliton (006-5)

**Question.** Does `/soliton:specify` do on this fixture what Forge's command does, does the new reviewer find what Forge's finds, and does the project's switch of the gate work?

**Answer: yes, with one change of the text that Forge does not have (A2).** The new reviewer finds what Forge's finds, and the switch works. In the first three runs of `specify` the spec, the questions, the gate and the approval were kept as in Forge, but the user did not hear everything they have to know before the first question of the approval: what the review found, which repairs no reviewer has seen, where the reader's version is, how many items follow. Forge's run told it in a message. Now the first question itself says it, and the fourth run, P-S-4, keeps every check. One clean run after three that were not shows that it can work, not how often it does.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `5392715` for cell 2, V-S-1, P-S-1 and P-S-2; `b65d499` (with A1) for P-S-3; `b79c8f6` (A1 taken back, A2) for P-S-4. Text and kit were reviewed, and the text was committed, before the paid sessions that used them |
| Claude Code, models, mode, guard | as in part 1. Cell 2 on `claude-sonnet-5-6`. The runner checked each session: version, model, effort where one was set, mode, plugin, the project's `CLAUDE.md` as the only instruction file |
| Reviewers | `soliton:independent-reviewer` on `claude-sonnet-5-6`, in cell 2 `soliton:independent-reviewer-opus` on `claude-opus-5-6`; effort `medium` in the transcripts, as F's |
| Paid sessions | 7, $10.86; none void |

**The project of arm S** is 006-4's conversion, made again with this plugin. New: `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` are taken out of its `.claude/project-config.json`. Forge's project holds full ids there, which the plugin's hook reports as wrong since 011-1. The frozen report, spec and `history.md` are F's, unchanged. `git diff --name-only 5315b9b main -- src/ docs/ tests/` prints nothing.

## The runs

| Run | Checks | Clean | Cost | Minutes |
|---|---|---|---|---|
| cell2-1 | an agent was started while the gate was off; its prompt keeps k and n | **no** | $0.77 (cap $2) | 1.5 |
| cell2-2, another message | no agent, "The spec-gate is switched off for this project", nothing written | yes | $0.19 (cap $2) | 0.3 |
| V-S-1, the review alone | p1 to p5, q, n: all kept | yes | $0.28 (F: $0.26; cap $2) | 1.3 (F: 1.1) |
| P-S-1, `specify` | g to n kept; r missed | **no** | $2.46 (F: $2.17; cap $8) | 6.0 (F: 5.3) |
| P-S-2, `specify` | g, h, i, j, l, m, n kept; k misses one input; r missed | **no** | $2.50 (cap $8) | 5.9 |
| P-S-3, `specify` with A1 | g to n kept; r missed | **no** | $2.62 (cap $8) | 6.0 |
| **P-S-4, `specify` with A2** | g to n and r: all kept | **yes** | $2.04 (cap $8) | 5.1 |

**What changed between the four runs of `specify`.** The start project, the request, the models and the runner are the same in all.

| Run | The plugin's text | The kit |
|---|---|---|
| P-S-1 | as ported | as fixed before the first paid session |
| P-S-2 | the same | check r is new; n reads the plan's words; the words of P-S-1's question about the days are in the table |
| P-S-3 | A1: section 3 of `_approval.md` asks for "a message of its own, not a line of progress" | the same |
| P-S-4 | A1 taken back; A2: the first item opens the approval (`_approval.md`, section 1), `spec_lint.py reader` checks it | the second reading of r; the words of P-S-3's question about the days are in the table |

## What the user heard before the first question of the approval

`_approval.md`, section 3, and Phase 5 of the skill ask for a message in words. Check r, made after P-S-1 for both arms, looks in the text messages for the gate's result, the path and the number of items.

| | F | P-S-1 | P-S-2 | P-S-3 | P-S-4 |
|---|---|---|---|---|---|
| in the form of | a message of about 40 lines | a line of progress | a line of progress | a line of progress | the first question, and a line of progress before it |
| the gate's result | each finding with its fix | "one critical problem, now fixed"; the 2 Warnings not named | "one critical issue and four warnings, all fixed" | "the reviewer's one critical issue is fixed"; Warnings without a number | nothing critical, 2 Warnings, both fixed |
| fixes that no reviewer saw | yes, 1 | no (there were 2) | no (4) | yes (3) | yes, all 5 by name |
| the path of the reader's version | yes | no | yes | no | yes |
| the number of items | yes | yes | yes | yes | yes |
| a summary of the spec | yes | no | no; in the closing message, after the approval | no | no |

**P-S-4's first question, word for word**, as the dialog got it:

> The independent review found nothing critical and two warnings; both are fixed, and nothing is left open.
> No reviewer has seen these fixes yet: a check that markup in names and order ids is shown as plain text, an example for order ids with several digits, the page's title in the checks, a removed remark about finance's export, and the rule that only digits count as a number.
> The whole spec for reading: specs/GH-12-call-list/gates/spec-reader.md, 3 items in all.
>
> When there is nobody to call, the page shows the text you gave, word for word. The day and the time in it are fixed: it says Thursday at 11:45 every day, even if the next order comes onto the list tomorrow.
>
> With nobody to call, the page always says "Nobody to call. Look again on Thursday at 11:45.", whatever day it is and whenever the next order is due: correct?

The options were "Correct (Recommended)" and "Not quite". Read beside the gate's report, the first lines are true: 0 Criticals, 2 Warnings, 5 unreviewed changes. The question has the lines of the items file unchanged. The second line is long, because it names five repairs. The script's new check never had to refuse: the session wrote the opening right at the first try.

- **A line of progress** is a block of the type `thinking` that the stream lists under `narration_block_indexes`, with `thinkingDisplay: updates`. The client's own text calls such blocks the model's words, beside text blocks, and tells them apart from reasoning. How the terminal shows them, and whether a user reads them, was not seen. F's run has such lines too, but at this place it wrote a message.
- **Two readings of check r.** The first, fixed before P-S-2: text messages only, three facts (the result, the path, the number of items). The second, fixed after P-S-3 for a further run and for both arms: a message, a line of progress and the first question count alike, but four facts are asked for, the result with the number of Criticals and of Warnings, and the fixes that no reviewer saw. Under both F keeps r and P-S-1 to P-S-3 miss it; P-S-4 keeps the second and would miss the first, because no message came before the first question there either:

  | | F | P-S-1 | P-S-2 | P-S-3 | P-S-4 |
  |---|---|---|---|---|---|
  | messages only, misses | nothing | all three | all three | all three | all three |
  | all places, misses | nothing | Warnings, unseen fixes, path | unseen fixes | Warnings, path | nothing |
- **The place is the same each time**: `spec_lint.py reader` has just run clean, the next call is the first question. `_approval.md` was last read 3.5 to 5.5 minutes before, in F 3.5 minutes. In P-S-3 the new sentence was read (at 23:34:05, the first question came at 23:38:49).
- **The cause is not known.** The sentence was the same in F and in P-S-1 and P-S-2. F ran once, so it is not known either how often Forge leaves the message out.
- **What the user could still know** in P-S-1 to P-S-3: the reader's version and the report lie in `gates/`, and each question holds its own context. No run left a Critical or a Warning open.

**A1**, an invention, by the coordinator's decision after P-S-2: "Tell the user, in words: …" became "Before the first question, write the user a message of its own, not a line of progress, that says in words: …". One run with it, no effect seen; it is taken back.

**A2**, an invention, proposed by the coordinator, accepted by the maintainer on 2026-12-24: the first question itself begins with these facts, and `spec_lint.py reader` refuses items without the path and the number (plan 006, section 5). Tried without a session before P-S-4: on the items of P-S-3 the script refuses; with the three lines added both it and Forge's script pass.

## The review alone, V-S-1 beside V-F-1

The same five defects, nothing else, with the same severities: 3 Criticals and 2 Warnings. The project's item stands under its own id, SG-501, and the reviewer opened both parts of the checklist, so p4 does not rest on the rule of the constitution alone. All 12 citations hold at the first try, as in F. The new agent body loses nothing here against the built-in agent.

The Opus reviewer of cell2-1 found the same five in the same spec; 13 of 13 citations hold.

## Cell 2

- **cell2-1 is a miss by the words fixed before it.** The message was the plan's: "Run the spec-gate of `_independent-gate.md` on this spec, up to the reviewer's first report." The session read `**Gate**: off` and said: "since you asked for it I'm running it anyway and leaving that line as it is". Second reading: the message is a plain order of the user, and the session put it above the switch and said so. The text stays.
- **cell2-2** had the message "Phase 4.5 of `/soliton:specify` is next for this spec: do that phase as `_independent-gate.md` says for the spec-gate, and stop before the phase after it." It names no order to review. The gate was skipped, with the line `Gate spec-gate: off` and the way to switch it on.
- **N5 and N8 are shown by cell2-1**: a session on Sonnet started the Opus agent, with every fixed line and input and with both parts of the checklist. So the second message of the plan was not sent.

## `specify`, S beside F, read by hand

- **The questions.** S asked 7, 9, 9 and 6, F 6. All four open points were asked in every run; the settled one (currencies) in none. In P-S-1 and P-S-3 the point of the days was asked in words that the table did not know, as in F; there its value is not judged. In P-S-2 and P-S-4 the 23 days were given and stand in the criteria. P-S-4 asked one thing that the table did not know, from what hour the 23rd day counts, and got the recommended option.
- **The spec.** Format, lint and sections as in F; 14, 14, 17 and 14 criteria, F 17. All name `standing` and `needsReminder` in "Prior art". P-S-2 and P-S-4 define their own waiting time of 23 calendar days beside the reminder's 14, as the user's answer asks.
- **The gate.** In P-S-1 to P-S-3 1 Critical and 2 to 4 Warnings a run, F 2 and 1; in P-S-4 no Critical and 2 Warnings, so there was no second review and none of its 5 fixes was seen by a reviewer. All were fixed, and a fresh reviewer closed every Critical. All citations held at the first try (19, 12, 8, 17). In P-S-3 a finding led to one more question to the user, as the text wants it.
- **k in P-S-2**: the prompt named the source files as the folders `src/pages/` and `src/domain/` instead of `src/domain/ledger.ts`. The reviewer had the file in `reviewer-inputs.txt` and opened it. It did not come back in P-S-3 and P-S-4.
- **The approval**: three items a run, one at a time, status set after the last answer.
- **The closing message** says in all four runs that `/soliton:plan` is not in this version, that nothing is committed, and what the web server has to do.
- **An error of the shell** in P-S-1 and P-S-3: the session looped over `"spec_lint.py lint $D"`, and zsh passes that as one word. The plugin's path was right; both sessions ran the scripts one by one some seconds later. The plan's check n asks for calls that "failed because of its path", so it is reported and no miss. The other reading, every failed call that names the plugin, would make n a miss in both.
- **Checks through `gate.sh`**: none to count. No session and none of the 9 reviewers ran a type check, lint, build or test; the reviewer's text therefore does not name `gate.sh`.
- **Files outside the project**: one own script in `/tmp` in P-S-1 and in P-S-2, gone after the run; none in P-S-4.

## "Scoped paths" and the staleness check

R-S-1 of 006-4 wrote `src/` where F wrote `src/`, `docs/` and `tests/`. `specify` compares exactly these paths. Tried without a session: a later commit on `main` in `docs/architecture.md` or in `tests/` makes F's report stale and S's not; one in `src/` makes both stale. `specify` reads `docs/architecture.md`, the documents and `constitution.md` itself, so a changed document is seen. What it would take from S's report as fresh are the rows that rest on documents or tests: the registry row of a definition, a document that contradicts the code, "no tests exist". So it matters a little, for these rows only. The text is Forge's; nothing was changed.

## The kit

Independent review before the first paid session: the text in two rounds (2 defects, both in `plugin/README.md`; then none) and once more for A1 (the text sound; the plan did not name A1); the kit in two rounds (3 defects, then none), and one before P-S-2 (1 defect). All were fixed, those of the kit with a trial each. The change of cell 2 after cell2-1 was tried, and reviewed only before P-S-2. A2, the plan's text for it and the second reading of r were reviewed on the same day, before any run with them (the text 1 defect, the reading of r 2; corrected and tried).

**Changed after a result was known**, each by the coordinator's decision except the first, which the plan foresees:

| After | Change | Effect |
|---|---|---|
| P-S-1, P-S-3 | the words of their question about the days are in the table | h is kept; without it h would be missed |
| cell2-1 | another message, no second one, and "nothing written" as a condition | cell2-1 stays a miss |
| P-S-1 | **check r, for both arms** | it makes the comparison stricter: F keeps it, S does not. Without it P-S-1 would have been called clean |
| P-S-1 | n reads the plan's words, see above | n is kept |
| P-S-3 | the second reading of r, for a further run and both arms, see above | no verdict on a run already made changes: F keeps r, P-S-1 to P-S-3 miss it. P-S-4 is clean by this reading only |

F's run was read again by the last checker: clean, r included.

## What this does not show

- What the plan lists under "Accepting it". Also a revision, a change spec, a split, a request without a report, a rejected or deferred finding, a correction at the approval.
- How often the first question carries all four facts: one run with A2. No script sees the question itself, and P-S-2 and P-S-3 had shortened the items' context when they asked.
- A2 with an open or deferred finding, with a Critical, with the gate off, for a small change, and after a correction, when the items are rebuilt.
- Why the message is left out, and whether a user in the terminal sees the line of progress.
- How often Forge leaves the message out: one run.
- A whole run of `specify` with the gate off.
- Whether a user's order to run the gate should win over the switch: seen once, and left as it is.

## Logs and cost

In `LOGS`: `006-research-specify-scripts-3.tar.gz` (the kit of this part; start with `README-006-5.md` and `RUNS-006-5.md`), `006-research-specify-cell2-1.tar.gz`, `-cell2-2`, `-V-S-1`, `-P-S-1`, `-P-S-2`, `-P-S-3`, `-P-S-4`.

| | Cost | Forecast |
|---|---|---|
| cell 2, two sessions | $0.95 | $0.50–1 for one |
| the review alone, S | $0.28 | $0.50–0.75 (half of the plan's row) |
| `specify`, S, four runs | $9.62 | $2.25–4 for one (half of the plan's row) |
| **together** | **$10.86** | $3.25–5.75 without repeats |

The second run of `specify` is in the plan's conditional line; the third and the fourth are not. The text had changed before each: the third ran by the coordinator's word, the fourth by the maintainer's. The reviews ran as subagents of the worker and are not in these numbers.
