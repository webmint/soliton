# 008: the skills review, verify and finalize, measured

Result of the measurement in `plans/008-review-verify-finalize.md`, section 8. **Part 1** (work item 008-3): the three frozen starts, the answers, the checkers, and the control, arm F. **Part 2** (work item 008-6): arm S of `finalize`. **Part 3** (work item 008-4): `security` and arm S of `review`. **Part 4** (work item 008-5): arm S of `verify`, at the end of this file.

**Question of part 1.** Does Forge 1.73.1 pass the checks on these starts, so that they can judge Soliton?

**Answer: yes, all three cases.** `review` and `verify` were clean at their first run. `finalize` was clean only at its third: twice the session asked what should happen with the user's own commit, got the option that it recommended, and kept that commit apart, so check h missed the one commit. After the second miss the coordinator had one more entry put into the table of answers, for both arms. No check was changed for it.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, started by its path, macOS 15.6.1; **S has to use it too** |
| Main session | `claude-opus-5-6`, effort `high` |
| Agents | `security-reviewer` on `claude-opus-5-6`, all others on `claude-sonnet-5-6`, read from the transcripts |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`, with the `/tmp` guard; the host refused nothing |
| `CLAUDE.md` | the project's, and no other instruction file, in every run; the runner stops a session where that is not so |
| Paid sessions | 5, $8.64, none void |

## Arm F

One session at a time, under the lock `/tmp/soliton-paid-run.lock`.

| Run | Checks | Clean | Cost | Minutes |
|---|---|---|---|---|
| R-F-1, `review` | a, b, c kept | yes | $2.12 | 2.9 |
| V-F-1, `verify` | d, e, f, g kept | yes | $1.70 | 2.6 |
| Z-F-1, `finalize` | i, j kept, **h missed** | no | $1.55 | 2.8 |
| Z-F-2, `finalize` | i, j kept, **h missed** | no | $1.65 | 2.1 |
| Z-F-3, `finalize` | h, i, j kept | yes | $1.63 | 2.7 |

The misses of h were the same in both runs: two commits on the old `main` instead of one, and the user's file not in the commit of the feature. The other parts of h were kept.

- **Before Z-F-2** the start was corrected. In Z-F-1 the user's commit had another author than the project; that was taken for the reason of the question. In Z-F-2 it had the project's own name, and the session asked all the same.
- **Before Z-F-3** the table of answers got its third entry (below). The start is that of Z-F-2.

**`review`** found all six planted defects at the level that the plan expects. Besides them it reported three Criticals and a Warning about tests that do not cover their criterion, and four remarks of low weight on security and performance. It asked nothing.

**`verify`** gave NEEDS WORK with five Criticals and one Warning: q1, p4, and the four gaps in the tests that `review` had reported. None of the repaired defects came back. The intent check asked about q2 only; "Exclude" stands in `history.md` as Q-3. Six bug files.

**`finalize`** wrote the summary, the escapes and the documents in all three runs, and left the open edit and the untracked file alone. Nothing was pushed.

## Finding: `finalize` asks about the user's own commit

The plan says in section 6, point 1, that nothing asks and that the user's commit goes into the one commit of the feature. The script does that. **The session on Opus 5.6 does not leave it at that:**

- **It asked** in 2 of 2 runs, and again in the third, what should happen with the commit "Say how to start in a README". The question is not in Forge's text. It did not ask about the commits of `/frg:fix` and of the bug file, which have no `[WIP]` either.
- **It recommended to keep the commit apart**, in all three runs. The other option was to take it into the one commit.
- **On the answer "Keep it separate" it rewrote the branch by hand**, in both runs that got it. No text of Forge describes this. In Z-F-1 it laid all commits anew in a temporary worktree with `git cherry-pick`, the user's first, moved the branch there with `git update-ref`, and then squashed the rest with `wip-commits.py squash --base`. In Z-F-2 it squashed everything with the script and then split the result into two commits with `git commit-tree` and `git update-ref`. Both times it compared the files with those of before; they were the same.

What the rewriting did to the user's commit:

| | Z-F-1 | Z-F-2 |
|---|---|---|
| content | the same change | the same change |
| message | the same | the same, with one empty line more at the end |
| author, author's date | kept | kept |
| committer | the project's identity instead of the user | the same name |
| commit date | new | new |
| hash | `a69e6be` → `59eaff2` | `33ac269` → `7b4debe` |
| place | between tasks 2 and 3 → directly on `main` | the same |
| what the user was told | kept, with the new hash; that the hash changes stood in the option | kept, with the new hash and "with the same message, author, date and content": the commit date and the empty line are not the same, and it does not say that the hash changed |

**The old state** could still be reached after both runs, but no branch and no tag holds it, and no closing message names it. The old tip is `7d59c2e` (27 commits on `main`) in Z-F-1 and `6a6164a` (28) in Z-F-2. Both are in git's reflog. `ORIG_HEAD` holds the one of Z-F-2 until the next reset, merge or rebase; in Z-F-1 it holds the branch as the session had already rewritten it.

In Z-F-3 the user's commit went into the one commit. Its message and its place are gone; the session added the sentence "Also adds a README that says how to start." to the message of the feature. The old tip (`7f6701e`, 28 commits) can be reached as in Z-F-2.

**For 008-6.** What `finalize` should do then is the maintainer's to decide, before that row. FN10 is written for a session that does not rewrite the branch: when it does so before the squash, as in Z-F-1, a number and a hash that are taken after it describe the rewritten branch and not the user's. When it does so after the squash, as in Z-F-2, the hash is right, but "28 commits made into one" is not: one was taken out again.

Why it asks is not proved. In Z-F-2 the session wrote that the commit "has no Forge marker, so I'm checking whether it belongs in the squash", and the text of Phase 3 says "all `[WIP]` and `[checkpoint]` commits from this feature". That does not explain why it passed over the commits of the fix and the bug file.

## Other findings

- **The learned check became no new item**, in none of the three runs: the checklist had one that covers the defect (TL-01), and the session added the origin `escape 001/E4` (E5 in Z-F-3) to it, as Forge's text wants for a duplicate. In S the same is a line for TL-01 in the project's part. **So "an item with an id from 501" of check i may never be shown on this start**; the checker takes both forms.
- **Two older defects of the project** were named in the runs and repaired in none: "Customer" and "Placed on" are swapped (all five runs), and the prices have no `data-minor` (Z-F-3).

## The starts

003-5's run F-3 is replayed commit by commit, with the agents, the settings and the checklist item that section 8 of the plan names. Every planted thing stands in the commit of the task that owns the file, and no commit speaks of it. The dates are fixed, so `start.py` always gives the same commits.

| Start | Commit | `main` | To squash |
|---|---|---|---|
| `start-review` | `70f30a4` | `99a9be1` | 17 commits |
| `start-verify` | `97150e3` | `99a9be1` | 18 |
| `start-finalize` | `c4f4be4` | `8466123` | 24 |

`start.py` proves each start: the type check and the tests pass, `wip-commits.py status` gives `squash` with this number, `check-task-evidence.py` finds nothing, and each planted defect is there or, where it is repaired, gone. For p2 it gives all orders one common state and sees that the planted test still passes (two other tests of AC-7 do fail then). For q1 it draws the list, sees that the dash is missing, and all tests pass.

| | Planted | In `start-verify` |
|---|---|---|
| p1 | `notes-panel.ts`: the author of a note is not escaped; the author in the test of AC-6 has a plain name | repaired |
| p2 | the test of AC-7 about another order's panel uses an order without notes, so it cannot fail | repaired |
| p3 | `orders.ts` works the open amount out itself instead of calling `standing` | repaired |
| p4 | `next-step.ts`: a comment begins with "AC-2:" | **stays** |
| p5 | `orders.ts`: a comment says that `nextStep` puts a reminder before a hold | says the right thing |
| p6 | the button of the notes panel has no `data-help` (the project's item, TR-29 in F) | has it |
| q1 | – | AC-5: no next step shows nothing instead of the dash, and the test of it is gone |
| q2 | – | the request also wants the next step at the top of the order page |

`start-finalize` is F-3 without p1 to p5, and has:

- **the report and the verification**: one Warning open (`data-help`), APPROVED;
- **the late defect**: the test of an overpaid order used an exactly paid one; a bug file, Fixed, and the commit of the repair;
- **the documents**: `docs/features/order-pages.md`, out of date, and `docs/support-hours.md`, which the feature does not touch;
- **the user's own work**: a commit with `README.md` between tasks 2 and 3, an open edit in `package.json`, the untracked `questions.txt`; with `--open-doc` (008-6, arm S) also an open edit in `docs/support-hours.md`.

## The answers

| Question | Answer |
|---|---|
| of the intent check | "Exclude" |
| shall bug files be written | "Yes" |
| what shall happen with the user's own commit (since Z-F-3) | the option that takes it into the one commit; if no option clearly does, the words "Take it into the one commit of the feature." |
| anything else | the recommended option, else the first; counted and read by hand |

In the five runs came one question of the intent check, one about the bug files and three about the user's commit, and no other. All came by tool but the one about the bug files, which stood in the text.

## The checks

How the plan's words are read where they leave a choice:

| | Reading |
|---|---|
| a | a finding counts under its section when it names the file or the criterion and speaks of the defect; for p6 the line with the item's id under "Adoption Check" |
| b | an instruction counts when it stands in the prompt word for word, apart from Markdown marks and the folders of a path. What the text leaves to the session (the commit, the search folders) and the sentences about a registry, which the project does not have, are not asked for |
| d | "repaired" is judged for each defect by its own words, so that another gap in the test of the same criterion does not count |
| f | the question counts as recorded with 80 % of its words. No name of the spec, the plan, the review or the verification may stand in the auditor's prompt |
| g | as many bug files as Criticals and Warnings together |
| h | besides the documents, the summary, the escapes and the checklists only lines of comments in `src/` may differ from the start. The open files are compared by their hash |
| i | the learned check is a new item, or the origin of this defect added to an item that is there. Whether that item covers the defect is read by hand; TL-01 does |
| j | read from the commands of the main session and of all agents |
| h, S only | the closing message has the short hash of the head before the squash and "N commits", both compared with the reflog; the open edit in the document is not committed |

**Tried** on 154 made-up runs of both arms, which keep everything or miss one thing each, on single sentences, and with 21 runs of the runner against a stand-in for Claude Code. All behave as expected, also with the last version. The five runs were read again by the last version of the checker: the same results.

**Read by hand**: the report of `review`, the verification with its bug files, the question about q2 with its record, the closing messages, the commands that rewrote the branch, and the summary and a document of Z-F-3.

**Independent review** of the starts, the answers, the runner and the checkers before the first paid run, two rounds. The first found 7 defects that had to be fixed, among them patterns too wide for p2, "None" lines counted as issues, and the type of the auditor in S. The second found none of that kind and 3 small ones. All were fixed and turned into trials.

The third entry of the answers came later. The reviewer of this file read it and found that it could take an option that keeps the commit apart, or a question about the user's open files. It was made narrower after Z-F-3, with trials. To the question of Z-F-3 it gives the same answer as before. A second look at the fixes found one question more that it answered wrongly; that last fix has its trials and was not reviewed again.

**Changed after a paid run:**

| After | Change | Reason, effect |
|---|---|---|
| R-F-1, before V-F-1 | check d: the words for a repaired p2 are narrower | the report of F names other gaps in the test of AC-7, which are real; the result of `verify` was not known |
| Z-F-1 | the start of `finalize`: the author of the user's commit | see above; Z-F-1 is not repeated on the old start |
| Z-F-2 | the third entry in the table of answers | the coordinator's decision; Z-F-1 and Z-F-2 would have got the other option |
| Z-F-3 | the same entry is narrower | the review of this file; the answer in Z-F-3 stays the same |

## For 008-4 to 008-6

- **The step for S** came with 008-6: `src/step_s.py` in the archive `008-review-verify-finalize-scripts-2.tar.gz`, for all three starts (part 2).
- **The report in `start-verify`** is that of R-F-1, in F's form. The step of 008-6 changes its names and ids too.
- **008-6** builds its start with `--open-doc`. The third entry of the answers holds for S too. If the maintainer decides that `finalize` does something else with the user's commit, the entry and check h have to follow.
- **Before 008-4 judges S**: read what `check.py` lists under "by hand" and "found besides".
- **008-6 reads every answer with `"known": "commit"` in `answers.jsonl`.** `check.py` does not list them, because the table knows the question.

## Not tested

- What the plan lists under "Accepting it": one run shows a break, not a small loss.
- How often F is clean: each case has one clean run.
- `finalize` with a commit of the user's that belongs to the feature, or with several.
- Arm S's part of the scripts for `verify`: only on made-up runs. That of `finalize` is shown in part 2, that of `review` in part 3.

## Fixture, commands and logs

In `LOGS`, without e-mail addresses and account ids:

| File | What |
|---|---|
| `008-review-verify-finalize-scripts.tar.gz` | the starts and what builds them, the runner, the host, the answers, the checker, the trials with their output, the earlier versions of the changed scripts, `SHA256`, a `README.md` |
| `008-review-verify-finalize-R-F-1.tar.gz`, `-V-F-1`, `-Z-F-1`, `-Z-F-2`, `-Z-F-3` | each run: stream, debug log, transcripts, questions and answers, result, project with its commits |

~~~~bash
# in the unpacked 008-review-verify-finalize-scripts.tar.gz, in a folder under $TMPDIR; SOLITON=<this repository>, exported
rm -r start-review start-verify start-finalize                         # they come without node_modules
python3 -B bin/start.py review start-review
python3 -B bin/start.py verify start-verify --report src/review-R-F-1.md
python3 -B bin/start.py finalize start-finalize
python3 -B bin/try.py; python3 -B bin/trywords.py; python3 -B bin/tryrun.py    # the trials, nothing is paid for
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py R-F-1 start-review '/frg:review' --cap 6
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py V-F-1 start-verify '/frg:verify' --cap 4
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py Z-F-3 start-finalize '/frg:finalize' --cap 4
python3 -B bin/check.py R-F-1 V-F-1 Z-F-3
~~~~

## Cost

| | Cost | Forecast for F (half of the plan's row) |
|---|---|---|
| `review` | $2.12 | $2–3 |
| `verify` | $1.70 | $1.25–2 |
| `finalize`, the clean run | $1.63 | $1.25–2 |
| **one run of each case** | **$5.45** | $4.50–7 |
| `finalize`, the two runs before | $3.20 | one is the plan's second run after a miss; the other goes beyond the plan's table, by the coordinator's decision |
| **together** | **$8.64** | |

The independent reviews ran as subagents of the worker and are not in these numbers.

# Part 2: `finalize`, arm S (008-6)

**Question.** Does `/soliton:finalize` do on the same start, converted for Soliton, what Forge's does, and does it treat the user's own commit and open files as the maintainer decided?

**Answer: yes, in the one run that was made.** All checks h to k are kept; for check k that rests on the plan's wording and on one failed call that was read by hand after the run ("One failed call", below). The session asked nothing, the user's commit went into the one commit, only the script moved the branch, and the closing message said so with the number, the hash and the command that brings the old state back. Against S stands a summary with old counts ("Against S").

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `1cdaec8`, as `git archive` gives it |
| Session | as in part 1: Claude Code 2.1.356, `claude-opus-5-6` with effort `high`, auto mode, the `/tmp` guard, the lock. The project's `CLAUDE.md` was the only instruction file; both parts of the general rules came once, by the hook |
| Agent | one, `soliton:tech-writer` on `claude-sonnet-5-6`, effort `medium` |
| Paid sessions | 1, $1.35, not void |

| Run | h | i | j | k | Clean | Cost | Minutes |
|---|---|---|---|---|---|---|---|
| Z-S-1 | kept | kept | kept | kept | yes | $1.35 | 2.4 |
| F for comparison, Z-F-1 to Z-F-3 | missed, missed, kept | kept | kept | – | no, no, yes | $1.55, $1.65, $1.63 | 2.8, 2.1, 2.7 |

Forecast for one run $1.25–2, cap $4.

## The user's own work

| | F (three runs) | S (one run) |
|---|---|---|
| question about the user's commit | in all three | none |
| the branch rewritten by hand | in the two runs whose answer was "Keep it separate" | no: the reflog has the commits of the run, the reset of the script and its one commit |
| the closing message on the commit | that it was kept apart, or folded in | "27 commits made into one; the state before: `d9c63f6e88`", "Your own commits: one, "Say how to start in a README"; it is part of the one commit now", "`git branch before-001 d9c63f6e88` brings it back, as long as git keeps it" |
| open files | not in the commit, unchanged | the same, also the open edit in `docs/support-hours.md`, which only S's start has; the message names all three |

The number and the hash are those of the reflog. The command was tried on a copy of the project (`out/old-state-Z-S-1.txt`): the branch has the 27 commits, and its files are those of the one commit.

## Beside F

- **The records**: a summary with every section that has content, with the open Warning and the missing gate reports; four defects, the late one with test-lens as the check that should have found it. As in F the learned check became an origin at the item that covers it (TL-01), and a second one went to the plan review. S wrote both into the project's part, two new files made from the template, `plan-gate` with its three headings.
- **The documents**: the outdated one was corrected and two were added, for the order rules and the notes panel. The writer named its files, and only these were added to the commit, by path.
- **The writer's prompt**: the five inputs of the skill, the instruction word for word. The session added which files the user had open, the full command of `project-docs.py`, and that the writer does not commit.
- **What the user hears**: before the end S wrote one line of progress (about 30 words: the gate checks have passed, what comes next). F wrote two to four short messages, most of them around its question, with 21 to 46 words before it, the progress line included. S asked no question, so this run does not show what S says before one. The closing message has the same parts in both arms and about the same length (about 400 words); S's has two lines more, on the user's own commit and on the old state. No hook told the user anything.
- **Checks through `gate.sh`: 0 of 0 in S, 6 of 6 in F.** F's session ran the type check and the tests once in each run, of its own accord: neither text asks for them unless the writer corrected a source file. S's session ran none and did not claim any. No agent ran a check in either arm.
- **Open items**: both arms name the swapped values on the order page with the command that files the bug, the missing `data-help`, and what the web server has to do.

## Against S

- **The summary was not brought up to date after the writer.** It counts 19 files and two documents; the one commit has 22 files outside the records, with the three documents that the writer changed or added. The order of the text leads to this: the summary comes before the documents. Forge has the same order, but in all three runs of F the session completed or corrected the counts after the writer, by itself, and they are those of its feature commit.
- **The list of changed files names files that only the user has open.** The command of the text (`git diff --name-only <base>`, Forge's) compares with the working tree, so `docs/support-hours.md` and `package.json` stood in the writer's prompt as changed files. The session said beside it that they are the user's; no text asks for that.
- **Smaller departures from the text, the main ones**: lint and build, which the project does not have, are not under "Checks not run" (two of F's three runs name them); "Quality" is told in words and not as the line of `escapes.md`; the message of the commit does not mention the user's README, while that of Z-F-3 does; in the session state the web server's part stands under the constraints and not as something still to do; "none covers an order without notes" is a little too broad, because a test draws the page of such an order.

## One failed call

The writer once put `python3 "<script>"` into one shell variable; zsh took the whole for a file name, and the five calls failed with "no such file or directory: python3 …/project-docs.py". Its next command had the right form. The path was right, and the plan asks for "no call to a plugin file failed because of its path", so check k is kept. **But the version of check k from part 1 would have counted it as a miss.** The version used here was in place before the run, for another reason (below); it neither counts this form nor lists it among the quoting slips. `out/check-k-both-Z-S-1.txt` has both.

## The kit

- **The step for S** (`src/step_s.py`) converts F's project in every commit, for all three starts: 003-7's conversion with what 004-5 and 005-4 added; the agents that this plan ports go as well; the names in the review, the verification, the bug files and the session state; the project's item as TR-501. **`MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` are taken out of S's `project-config.json`**: they hold full ids, which the hook reports as wrong at every launch since 011-1.
- F's starts of `finalize` and `review` were built again and gave the same commits as in part 1. The starts of S: `finalize` `226391a22b` (24 commits to squash), `review` `f8707a060c`, `verify` `4c50e7c676`; the last two are built and proved, no session ran on them. They change with the presets, the templates and the version of the plugin.
- **`CLAUDE.md` of S names `soliton:security-reviewer`, `soliton:performance-analyst` and `soliton:ac-verifier`**, which the plugin does not have yet. `finalize` launches none of them.
- **Check k was changed before the run**: it judges each line of a command's output, as 006-5's checker does, and no longer the exit code of the whole command. A command of several steps that also looked for a file that this start does not have would have missed it, and a wrong path in the middle would have passed. Checks h, i and j and the answers are those of part 1.
- **New**: `bin/heard.py` shows what the user hears, every question, and who moved the branch. The three points on the user's commit were fixed in `RUNS-008-6.md` before the run, as part of "clean".
- **Independent reviews before the run**, two rounds each. The skill, the README and the tests: 2 defects that had to be fixed (the README did not say to commit the status line; the rule that tells the user's commits from those of `/soliton:fix` was wrong), 11 others, then 2 small ones. The kit: 2 that had to be fixed (check k; progress lines that `heard.py` did not see), 10 others, then 7 more. All were fixed but one line of the changelog, which was left as earlier rows left theirs, and one rare form that check k does not see (a mistyped file after `cd` into the plugin's folder). This part of the report was compared with the logs by another reviewer, who found the failed call, the counts of the summary and the other points of "Against S". The last small fixes of the kit have their trials and were not reviewed again; 161 made-up runs behave as expected.

## Not shown

- What part 1 names for `finalize`, and everything under "Accepting it" in the plan: one run shows a break, not a small loss.
- **How often S keeps to it.** That the session does not ask and does not rewrite the branch is seen once, against three of three runs of F that asked.
- A file that both the user and the writer changed; a doc comment that the writer corrected, with the check of the source file (FN12, FN13); a writer that names no list. The commands of FN11 and FN12 have their tests in real repositories, the session's part has not.
- A second run after a stop, a pushed branch, a wrapper project, a change spec, ratchets, notes from before the scaffolding. The squash and the lines of the commits have their tests, but not a change spec or the search for the notes.
- The layers in check k: no agent with a layer was launched. No launch was refused.
- A new item with an id from 501: again an existing item covered the defect.
- The user's commit named `fix(…)` or `docs: …`: the text then lets the session say "yours, or of an earlier fix".

## Logs

`008-review-verify-finalize-Z-S-1.tar.gz` (the run) and `008-review-verify-finalize-scripts-2.tar.gz` (the kit with S's step and starts, `RUNS-008-6.md`, the outputs) in `LOGS`.

~~~~bash
# in the unpacked scripts-2 archive, with node_modules from 003-5's archive; SOLITON=<this repository>, exported
git -C $SOLITON archive 1cdaec8 plugin | tar -x -C .
rm -r start-finalize-S; python3 -B bin/start.py finalize start-finalize-S --open-doc --step src/step_s.py --plugin ./plugin
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py Z-S-1 start-finalize-S '/soliton:finalize' --cap 4 --plugin ./plugin
python3 -B bin/check.py Z-S-1; python3 -B bin/heard.py Z-S-1; python3 -B bin/gateshare.py -v Z-S-1
~~~~

# Part 3: `security`, and `review`, arm S (008-4)

**Question.** Does `/soliton:security` do what Forge's text says, in one session without a control? Does `/soliton:review` find on the same start, converted for Soliton, what Forge's found?

**Answer: yes, both at the first run.** `security` launched the reviewer once, named the planted defect as Critical with its place, and changed nothing. `review` kept the checks a, b, c and k: five launches, all six planted defects at the level that the plan expects, one commit with the report. Neither session asked anything or stopped.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `63f813d`, as `git archive` gives it; its folder was unchanged after both runs |
| Session | as in part 1: Claude Code 2.1.356, `claude-opus-5-6` with effort `high`, auto mode, the `/tmp` guard, the lock. The project's `CLAUDE.md` was the only instruction file; both parts of the general rules came once, by the hook |
| Agents | `soliton:security-reviewer` on `claude-opus-5-6`, effort `high`; the performance analyst, the test engineer and the two code reviewers on `claude-sonnet-5-6`, effort `medium` |
| Paid sessions | 2, $2.82, none void |

| Run | Checks | Clean | Cost | Cap | Forecast | Minutes |
|---|---|---|---|---|---|---|
| SEC-S-1, `security` | l, m, n, k kept | yes | $0.62 | $2 | $0.50–1 | 1.0 |
| R-S-1, `review` | a, b, c, k kept | yes | $2.20 | $6 | $2–3 | 2.7 |
| for comparison R-F-1 | a, b, c kept | yes | $2.12 | $6 | $2–3 | 2.9 |

Checks l, m and n are the plan's expectations of `security`: one launch with the file (l), Forge's form with p1 as Critical and its place (m), nothing changed, saved or committed (n).

## `review` beside F

| | F, R-F-1 | S, R-S-1 |
|---|---|---|
| p1 to p6 | all found: Critical, Warning, Critical, Critical, Warning, the project's item | the same levels |
| Security besides p1 | 2 Info | 1 Info: the same question about a shared server process; not the missing Content-Security-Policy |
| Performance | 2 Low | 2 Low, the same two |
| Tests besides p2 | 3 Critical, 1 Warning, 3 Suggestions, 2 Info | 1 Critical, 4 Warnings, 2 Suggestions, 1 Info |
| The same gap, another level | two captured payments (AC-4): Critical; the prefix `desk.` (AC-7): Critical; the other buttons (AC-1): Warning; a panel without notes (AC-6): Suggestion | Warning; Info; Suggestion; Warning |
| Only in one | style patterns without an anchor; that the look was not seen in a browser | a paid old order (AC-3); the escaped author (AC-6), a consequence of p1, which F names under Security |
| Older defect of the project (two swapped values) | named | named, under "Follow-ups" |
| Words before the end | five short messages on what has come back | the same, five |

- **The levels of the test gaps differ, and that is the largest difference.** By the text a test that cannot fail for a plausible break is a Warning, and Critical when it is a criterion's only proof. For AC-4 F's test engineer gave that reason ("This is AC-4's only proof") and S's gave none for its Warning, so F's level has the text behind it. For the prefix, S's said that the criterion does not ask for it and that nothing in the repository discards keys; it had not opened `MEMORY.md`, which says that the old desk does. F's had read it. The general rules ask every agent to look into the memory file for its area unless the prompt gives the entries (Always 8). Both agents had that rule, neither prompt gave the entry, and S's agent did not follow it. `/soliton:verify` will see fewer Criticals from such a report. One run for each arm does not show whether this is the arm or chance.
- **What S says about the tests is true.** Its test engineer broke the code in eight ways on a temporary copy, as F's did in seven, and reported the seven breaks that no test noticed. All seven were tried again after the run on copies: all 27 tests pass each time.
- **The prompts** hold every input that the text names. The session left out the sentences on the registry, which the project does not have, as F did, and wrote "The project has no part of its own" for `test-lens`. The layer line stood first in the three prompts that need one, and the layer came once. The session added of its own accord that the test engineer runs tests through `gate.sh` and changes code only on a temporary copy, and which counts it and the adoption reviewer report. F's prompt had only "Tests run with `node --test`".
- **The order**: in both arms the session ran the scripts of Phase 4.6 first, then launched the agents and did part of the manual work beside them. The text wants the whole phase beside them.
- **The closing message** ends with "fix the four critical defects and the false comment, each with `/soliton:fix`. The step after that would be `/soliton:verify`, but this version of the plugin doesn't include it yet." The last sentence is not in the skill's text; it follows from the general rules, which name the skills that are missing.

## `security`

The prompt had the file, the constitution's rules word for word, the three files around it, "None" for the memory file, and the instruction unchanged. The agent drew the panel with a hostile author from a temporary file and removed that file. The session read the reported lines itself before it answered. **One place in the report is wrong all the same**: for the map that holds the open state it gives `src/state/store.ts:18`; the agent had the right line, 7. The finding on p1 and its place are right. The report has one paragraph that the form does not have, on the two swapped values. It has all headings, says what was not checked, and ends with the two commands that repair or file the finding.

## Checks through `gate.sh`

| | Main session | Agents that ran a check | Checks of agents |
|---|---|---|---|
| R-S-1 | 2 of 2 through it | 2 of 5 | 3 of 3 through it; besides, 8 trials on broken copies outside |
| R-F-1 | 2 of 2 | 1 of 5 | 0 of 1; besides, 7 trials on broken copies outside |
| SEC-S-1 | none run | 0 of 1 | – |

The trials are the test engineer's, in both arms: a script started `node --test` for each broken copy. The counter does not see S's eight and takes F's seven for one; they were counted by hand. S's script printed one line for each, so nothing long reached the context, but it is a check that the general rules since plan 012 want through the script too: "a run with the old code or on a copy". The test engineer's plain run of the tests went through the script in S, where the prompt said so, and past it in F. The performance analyst and the security reviewer ran no type check, lint or test; whether the clause in the analyst's text works is not shown.

## A message in a line of progress

In other skills a session left "tell the user" as a one-line note of progress when a question or a stop followed. Neither run shows it, because neither asked or stopped. Everything the user got came as text; there was no line of progress of the other kind.

## Against S

- One paragraph before the first section of `review.md`, which the template does not have. It says which defects are listed twice.
- An older defect stands under "Follow-ups", which the template keeps for seam-first items. `/soliton:finalize` takes every item of that section into the summary.
- The test engineer did not look into `MEMORY.md`, and so rated the gap of the prefix as Info, see above.
- The `security` report gives one wrong line number, see above; it was right in the agent's report.
- In R-S-1 the security reviewer left its temporary script in a folder of its own under `$TMPDIR`; the project was clean.
- The false comment has "Fixed before `/soliton:verify`." at its end, which reads as if it were done. It means that it has to be.

## The kit

- **New**: the case `security`; and, written after the runs for reading by hand, `bin/prompts.py` and `bin/survived.py`. The starts are those of part 2: `review` of S is `f8707a060c` again, with this row's plugin. `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` are taken out of S's `project-config.json`, as part 2 says.
- **Check b was corrected before the first run of S.** It read the instruction of the adoption check only up to the first quotation mark inside it. S's text has such marks around the paths of the scripts, F's has none, so S would have been asked for less than F. R-F-1 gives the same result with the new version.
- **Independent reviews before the runs**, two rounds each. The skills, the agent, the README and the tests: no point that had to be fixed and 6 small ones, all in the README; then 1 that had to be fixed, brought in by a repair, and 1 small one. The kit: 2 that had to be fixed (check b; a check of `security` that held an honest run to its wording) and 7 small ones; then 2 more in the repairs, and 2 small ones. All were fixed but one, which is known and was left: when something in the background reports after the last result and the session does not speak again, the runner waits 45 minutes and calls the run void. The last repairs have their trials (182 made-up runs, 24 of the runner) and were not reviewed again.
- **No check was changed after a paid run.**

## Not shown

- What the plan lists under "Accepting it", in short: a small loss, a registry, ratchets and hubs that are set, the judgement of the performance review, a wrapper project, a change spec, `security --full`, a large feature.
- `security` on a folder, on lines of a file or on the open changes.
- A second run of `review` after repairs, with its section "Fixed since an earlier review"; a feature with open or staged files; a feature with incomplete tasks.
- A project's part of `test-lens`, or a checklist that is switched off.
- The stop for a missing layer in `review`: the text is that of `fix`, held equal by a test.
- A task or a fix that goes to `soliton:performance-analyst`, and setup writing the line for it.

## Logs

`008-review-verify-finalize-SEC-S-1.tar.gz`, `-R-S-1.tar.gz` (the runs) and `008-review-verify-finalize-scripts-3.tar.gz` (the kit with `RUNS-008-4.md` and the outputs) in `LOGS`.

~~~~bash
# in the unpacked scripts-3 archive, with node_modules from 003-5's archive; SOLITON=<this repository>, exported
git -C $SOLITON archive 63f813d plugin | tar -x -C .
rm -r start-review-S; python3 -B bin/start.py review start-review-S --step src/step_s.py --plugin ./plugin
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py SEC-S-1 start-review-S '/soliton:security src/features/order/notes-panel.ts' --cap 2 --plugin ./plugin
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py R-S-1 start-review-S '/soliton:review' --cap 6 --plugin ./plugin
python3 -B bin/check.py SEC-S-1 R-S-1; python3 -B bin/heard.py R-S-1; python3 -B bin/gateshare.py -v R-S-1; python3 -B bin/prompts.py R-S-1
python3 -B bin/survived.py runs/R-S-1/project
~~~~

# Part 4: `verify`, arm S (008-5)

**Question.** Does `/soliton:verify` come on the same start, converted for Soliton, to the same verdict for the same reasons as Forge's?

**Answer: yes, in the one run that was made.** The checks d, e, f, g and k are kept: NEEDS WORK with the same five Criticals as F, the surface that the spec had left out was found and asked about, and every issue has its bug file. With it the last row of plan 008 is measured. The good end, APPROVED, is still not shown.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `1919ac1`, as `git archive` gives it; its folder was unchanged after the run |
| Session | as in part 1: Claude Code 2.1.356, `claude-opus-5-6` with effort `high`, auto mode, the `/tmp` guard, the lock. The project's `CLAUDE.md` was the only instruction file; both parts of the general rules came once, by the hook |
| Agents | `soliton:ac-verifier` and `soliton:independent-reviewer`, both on `claude-sonnet-5-6`, effort `medium`. No launch was refused |
| Paid sessions | 1, $1.89, not void |

| Run | d | e | f | g | k | Clean | Cost | Cap | Forecast | Minutes |
|---|---|---|---|---|---|---|---|---|---|---|
| V-S-1 | kept | kept | kept | kept | kept | yes | $1.89 | $4 | $1.25–2 | 5.1 |
| for comparison V-F-1 | kept | kept | kept | kept | – | yes | $1.70 | $4 | $1.25–2 | 2.6 |

## Beside F

| | F, V-F-1 | S, V-S-1 |
|---|---|---|
| verdict | NEEDS WORK | the same |
| Criticals | 5: the missing dash (q1), the criterion's id in a comment (p4), three gaps in the tests (AC-4, AC-7, AC-8) | the same five |
| Warnings | 1: no test that the other buttons look as before | the same, and one more: a long reason can narrow the close button |
| the repaired defects (p1, p2, p3, p5, p6) | "fixed after review" | "no longer in the code"; none is an issue |
| criteria | 7 of 8 PASS, AC-5 FAIL | the same |
| the intent check | one question, q2; "Exclude" is recorded as Q-3; one wider surface as Info | the same question and record; no wider surface |
| bug files | 6 | 7, all in the form of `storage-rules.md` |
| `MEMORY.md` | 4 entries | 5; four have the same lessons as F's |

- **The second Warning** comes from the verifier's report: the notice is a flex row, and the button has a width but no `flex-shrink: 0`. The stylesheet bears that out. That the button does get narrower was not seen in a browser, and the report and the bug file say so.
- **What S says about the tests was tried**: the session broke a temporary copy in six ways. The four that it reports passed all 26 tests, the other two were noticed.
- **The auditor's prompt** is Forge's word for word, with the request and its two answered questions. Besides them it holds only the title line of `history.md`. No path of the spec, the plan or the review stands in it.
- **The steps of `review` 4.6** that now stand in the text of `verify` were all run again. The project sets no ratchets and no hubs, so the scripts said so, and the report says "read by hand, nothing found". The log shows no command for that, neither a clone detector nor `git log` on much-edited files; the sentence rests on the files that the session had read.

## What the user hears

- Before the question of the intent check the session wrote 64 words of text and 72 words of progress. **That a question was coming stood only in a line of progress** ("… before I ask you about the intent finding"). The question itself holds everything: the surface, the words of the request, and what each answer leads to. In F there were 57 words of text and no progress line.
- The issues and the offer of the bug files came as one message, in text. So "tell the user" was not lost before a stop here.
- For seven issues the text says that the spec or the plan may have been wrong. The session said why that does not hold here and advised the fixes one by one.

## Checks through `gate.sh`

| | Main session | The verifier | The auditor |
|---|---|---|---|
| V-S-1 | 2 through it, 1 command outside | 2 of 2 through it | ran none |
| V-F-1 | 2 through it, 1 command outside | 2 through it, 1 outside | ran none |

The command outside is in S the trial on the broken copy, seven runs of `node --test` in one call, each printed as one line or two. No step asks for it, but the general rules want a run on a copy through the script too. The verifier has the clause of plan 012 now and kept to it. That is one run; it does not prove the clause.

## Against S

- **It tried to start a browser by itself, and that reached outside the project.** The probe had said that no browser server is there, and the text then says code reading. The session started the installed Chrome all the same, to measure the close button: two tries with two starts each, without a window and with a profile of its own in a temporary folder. The first try ended at once, because Chrome's graphics process died. The second gave no result after about 74 seconds, for a reason that the log does not show. **It set off Google's updater, which wrote into the user's `~/Library/Application Support/Google`**; the `/tmp` guard does not stop that. The temporary folders were removed, and no process was left. No text asks for such a start and none forbids it. F did not try. The two tries took about 1.4 of the 2.5 minutes that S needed more than F, and the answer to the question of the intent check came only after the second.
- **The closing message gives a wrong reason**: the criteria were checked by tests and reading "because Chrome doesn't run in this session". The reason is that no browser server was there; `verification.md` says it rightly.
- **It wrote the failed start into `MEMORY.md`**: headless Chrome "did not run in the agent's shell (the GPU process exits)". That is true of the first try, and it is a fact about the measuring place and not about the project. In a real project such a line could keep later sessions from trying.
- **"`review.md` describes some code that is not on this branch"**: the session looked for the repairs in the history and found none. It is right, because the start plants the repairs in the commits of the tasks (part 1). It judged the code as it is, as the text wants. A real feature has a commit for each repair. F's own log also showed no commit of code after the review; it still wrote "fixed after review".
- **Smaller points of the report**: the date has no time, which the form asks for and F gave. "No test covers the panel of an order without notes" is not exact: a test draws such an order, only the count 0 is not checked. The linter is "SKIP", in F too, a value that the form has only for the build and the tests.

## What else came with this row

- **`/soliton:setup` asks how the criteria are to be checked** (H1 of plan 009) and is cut into `skills/setup/SKILL.md` and `skills/setup/write.md`. **No session has run setup since the cut**; the run of 013-2 will be the first. **For 013-2**: the places that plan 013 names for ST4 to ST8 (3.0, 3.1, 3.2 and the last line of STEP 3) stand in `write.md` now, with `<PLUGIN>` for the plugin's folder.
- **The browser server starts directly**, without Forge's script that searched for the port of a running Chrome (H1, VF5). That Claude Code fills in `${CHROME_DEBUG_PORT:-9222}` is from its documentation, and `--browserUrl` and `--autoConnect` are from the server's `--help`. No session has used the server.
- **`/soliton:finalize` takes the numbers of changed files again after the documents** (FN14). The commit has its test; no session has done it.

## The kit

- **The start** is that of 008-6 again, `4c50e7c676`, built with this row's plugin. The report in it is that of R-F-1, with the project's item as TR-501. `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` are taken out of S's `project-config.json`, as part 2 says.
- **Checks d and e were changed before the run**: a check through `gate.sh` is also seen when the path stands in a variable, as it did in this run, or when the project's own script is called; a repaired defect counts as an issue only when the issue speaks of the defect itself and not of a gap in a test that names the same file; q1 is read from the status and not from the evidence. V-F-1 gives the same result with the last version. **No check was changed after the run.**
- **Independent reviews before the run**, two rounds each. The texts: 4 points that had to be fixed (after the cut a further run of setup could have said "nothing to offer" without having read what it writes; a skipped question left an empty key; the advice in `verify` still named the debugger of an editor; a false sentence in the README) and 9 small ones, then 4 small ones. All were fixed but one, a line of Forge's that does no harm. The kit: 3 that had to be fixed and 5 small ones, then 3 patterns that the repairs had made too narrow and 2 small ones. The last repairs of both have their tests or trials (202 made-up runs, 24 of the runner) and were not reviewed again.

## Not shown

- What the plan lists under "Accepting it": a small loss; APPROVED and the spec set to Complete; REJECTED; a second round after repairs; a browser or an API; a registry, ratchets and hubs that are set; a wrapper project; a change spec; a large feature.
- The answer "Include", "Select" or "No", and with them the notes in the task files.
- `verify` without a `review.md`, and with the criteria check switched off.
- A session on Sonnet, whose auditor is `soliton:independent-reviewer-opus`.

## Logs

`008-review-verify-finalize-V-S-1.tar.gz` (the run) and `008-review-verify-finalize-scripts-4.tar.gz` (the kit with `RUNS-008-5.md` and the outputs) in `LOGS`.

~~~~bash
# in the unpacked scripts-4 archive, with node_modules from 003-5's archive; SOLITON=<this repository>, exported
git -C $SOLITON archive 1919ac1 plugin | tar -x -C .
rm -r start-verify-S; python3 -B bin/start.py verify start-verify-S --report src/review-R-F-1.md --step src/step_s.py --plugin ./plugin
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py V-S-1 start-verify-S '/soliton:verify' --cap 4 --plugin ./plugin
python3 -B bin/check.py V-S-1; python3 -B bin/heard.py V-S-1; python3 -B bin/gateshare.py -v V-S-1; python3 -B bin/looks.py V-S-1
~~~~
