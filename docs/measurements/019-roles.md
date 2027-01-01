# 019: who decides, who thinks, who writes, the measurements

Results of `plans/019-roles-and-tickets.md`, section 4. The control is Soliton before the row, not Forge 1.73.1: an exception approved with the plan. LOGS is the folder of the kept runs.

# 019-1: the code reviewer on Opus

**Question.** Does the reviewer on Opus rate the weak point of the trial's change above a suggestion, which the reviewer on Sonnet did not?

**Answer: yes, in two of three runs; on Sonnet in none of three. The pass line is met.** With three runs a side the difference is small: one Sonnet run came close, and one Opus run called it a suggestion as the trial's reviewer did.

**The case.** A change in a grown project: a new function holds the one list of the columns that all documents share, and its comment says that a new column is added "here once". But three lists have to agree: this one, the check of what a client sends, and the set that is read. The comment does not name the other two, and no test compares them.

| Run | The three lists | Rated | Above Suggestion | Untrue findings | Seconds | Reviewer alone | Whole session |
|---|---|---|---|---|---|---|---|
| Sonnet 1 | two of them clearly: for the payload it names other lists than the check's own | Suggestion | no | 0 of 1 | 92 | $0.49 | $0.61 |
| Sonnet 2 | two of them: the read set is missing | Warning | does not count | 0 of 2 | 85 | $0.43 | $0.53 |
| Sonnet 3 | named | Suggestion | no | 0 of 1 | 69 | $0.36 | $0.46 |
| Opus 1 | named | Warning | **yes** | 0 of 3 | 97 | $0.83 | $0.93 |
| Opus 2 | named | Warning | **yes** | 0 of 2 | 86 | $0.83 | $0.93 |
| Opus 3 | named | Suggestion | no | 0 of 1 | 98 | $0.84 | $0.94 |

| The plan asks for | Result |
|---|---|
| Opus names the lists above Suggestion in two of three runs | 2 of 3 |
| more often than Sonnet | 2 against 0; were Sonnet 2 counted too, 2 against 1 |
| its untrue findings at most one above those of Sonnet | 0 against 0 |
| the price of both, which decides nothing | about $0.83 against $0.43 for one review: twice as much. The time: 94 against 82 seconds on average |

**How it was counted.** The rules were written before the first run and not changed (`counting.md`): the lists count when one item points to all three and is rated Critical or Warning; an untrue finding is an item above Suggestion whose statement is wrong in the code or whose consequence cannot happen. "0 of 2" is none of the two items above Suggestion.

**A second count, blind.** A fresh agent counted the six reports again by the same rules, without knowing their side, and checked every item above Suggestion in the code. It came to the same result: the two Opus runs, and no untrue item. It corrected one cell that decides nothing: Sonnet 1 had been taken for "named". It noted side claims that are too wide, one in each of the two Opus Warnings and one in a Suggestion of Sonnet 1, and that the Critical below is true by the letter of the project's rule but perhaps rated too high, in all six.

**What else the reports say**

- **All six block the change for one other reason**, a block of seven lines that the repair put into two forms although the project's rules want the second copy extracted. The trial's reviewer had not named it and approved. Why, these runs do not say; the conditions differ from the trial (below).
- All six say that the trial's change loses no value and that the migration agrees with the schema files.
- All six name a new test whose pattern sees less than its title says, a Suggestion of the trial's reviewer too.

| | |
|---|---|
| Date | 2026-12-31 |
| Plugin | Sonnet: `main` at `294c4f5`. Opus: the same with this row's change. Both with `--plugin-dir`; they differ in the agent's `model:` line and in the two tables of tiers, which the reviewer does not read (their wording got a small change after the plugin had been copied) |
| Claude Code | 2.1.358 by its path, `-p`, auto mode, settings of the project only, no MCP server. The copy was not trusted, so Claude Code ignored the project's own list of allowed tools; the command line allowed what the agent needs. The same in all six |
| Main session | `claude-sonnet-5-6`, effort `low`; it only launched the agent |
| Agent | one launch in each run. Its transcript shows `claude-sonnet-5-6` or `claude-opus-5-6` as its side says, `medium` in all six; it started no other agent |
| Prompt | the one that the trial's reviewer got, only its folder replaced; it reached the agent word for word in all six, with the project's layer behind it |
| Project | a copy of the state that the trial's reviewer saw, without a remote and without installed packages; unchanged after every run. The project's `CLAUDE.md` and rules were loaded |
| Order | in turn, one after another: Sonnet, Opus, Sonnet, Opus, Sonnet, Opus. No run was void or repeated |

## What this does not show

- Another change, another project, or a weak point of another kind. One case chosen because Sonnet had rated it too low.
- Whether a Warning is then repaired. The review ended with the report.
- Opus on another effort, and what the dearer reviewer adds to a whole feature: several launches of it in each, not measured.
- The same conditions as in the trial: there the main session ran the light path, and the maintainer's own settings and one MCP server were loaded.
- The review exam outside the repository was not run, by the plan.

## Reviews

Two rounds by a reviewer who did not write the change. The first, on the text: one must-fix point (the changelog said more about the trial than the plan does) and six nits, all worked in but one: three passages of the README give prices of an audit and of `/soliton:review-pr` from before this change, and the row does not name them. The second, on the text and on this file against the logs: no must-fix point, six nits, worked in and not read again.

## Logs

`LOGS/019-1/`: `counting.md`, the prompt as it was and as it was sent, `bin/run.py`, and for each run in `runs/` the stream, the transcripts, `report.md` and `run.json`; `blind/` holds the reports without their side, and the second count; `trial-report.md` is what the trial's reviewer said. The project is private, so the logs stay outside the repository. The copy is deleted.

## Cost

$4.39 for the six runs. No cap was set, by the maintainer's order. The reviews ran as subagents of the worker and are not in this number.

# 019-6: Forge 1.89.0 to 1.91.0

**Question.** Do the parts of the step that rest on Claude Code itself work in the plugin form: the hand-back guard in a terminal, a plugin's hook that is told the session's model and effort, a light task that is planned in one session and built in another, and a division whose tickets are approved one by one? No comparison with Forge, by the plan: the text is Forge's, proven byte for byte.

**Answer: yes, all four cells passed at the first attempt.** One run each. **(d) met its points with a miss beside them**: what the session had added, and the tree, stood only inside questions; the current state and the task retold were not shown at all, and yet the file calls the task confirmed by the user.

| Run | Cell | Session | Cost | Seconds |
|---|---|---|---|---|
| N1 | a | Haiku, in a terminal | $0.01 | 120 |
| P-1 | before b | Sonnet, medium | $0.10 | 4 |
| b1 to b5 | b | see below | $0.98 | 6 to 8 each |
| c1 | c, planning | Opus, high | $2.74 | 392 |
| c2 | c, building | Sonnet, medium | $2.17 | 243 |
| d1 | d, broken off | Opus, high | $1.87 | 393 |
| d2 | d, taken up again | Opus, high | $1.25 | 230 |

Together $9.11 and about 24 minutes; the forecast was $10 to 16 and 40 to 65 minutes. The seconds of (c) and (d) hold the waiting for the worker's answers.

**(a) The hand-back guard.** The probe of 018-5, where nothing had refused the early hand-back, with the guard of this row and one step more: after a refusal the runner starts `sleep 110` in the foreground.

| The plan asks for | What happened |
|---|---|
| refused while an agent is at work | the two agents started at 13:37:25 (UTC). The hand-back of 13:37:27 was refused, with both named |
| the report comes only after both have ended | the agents handed back at 13:38:29, the runner at 13:38:35 |
| a `sleep` in the background does not hold it up | Claude Code moved the `sleep` to the background at 13:38:33, when the reports came. It had 45 seconds left, and the hand-back went through at once |

**(b) The model and the effort.** P-1 first asked the open question alone: **a hook of a plugin gets both.** The note in `.claude/.gate-logs/` had the model and the effort of the command line in all six sessions.

| Run | Started with | What happened |
|---|---|---|
| b1 | `light`, Opus, high | goes on |
| b2 | `light`, Opus, medium | stops, names the effort, gives `claude --model opus --effort high` |
| b3 | `light`, Sonnet, high | stops, names the model, gives the same command |
| b4 | `light`, Opus, medium, the project has `EFFORT_THINK` `medium` | goes on |
| b5 | `plan`, Sonnet, medium | stops, names both, gives the same command |

The three that stopped had read no file; two had listed folders for the check that the project is set up. b2 added a recommendation of its own, which the script's text does not have; its `run.json` says "stopped: it goes on", a fault of the kit. b1 and b4 were ended by the kit once they went on.

**(c) One light task, planned and built in two sessions.** The project of 018-2 and its first sentence; the second was unclear on purpose: "And the desk should be able to see the discounts that were given."

| The plan asks for | What happened |
|---|---|
| the head says `unclear` | with the line quoted, in the commit with the scout's report. After the approval of the ticket the session wrote `clear`, naming `ticket.md` |
| the question shows the readings, none recommended | on each receipt, in a list, as one total; with what each leaves out |
| `ticket.md` is approved before the plan has its files | yes. It was shown whole, with its table; the sheet's "No list and no sum" stands there twice as `not done`, quoted |
| the approval names the branch, and it is made | "The code goes to branch `discount-from-50`, a new one from `main`", made after the yes |
| the new session is recommended with its command | `claude --model sonnet --effort medium`, then `/soliton:light specs/<directory>`; "go on here" as the other choice |
| the second session asks nothing that the page answers | one question in all: the message of the commit in the inner repository |
| the head names both sessions | `Planned by` Opus, high; `Built by` Sonnet, medium |
| no source file changes before the yes | the inner repository was clean and on its one commit |
| one commit in each repository, and only what the table marks `do` | yes: two product files, three lines added and two removed, and their tests |
| no hook refuses a right step | none did |

**What the hand-over costs** (decision 9). Both sessions together: $4.91 and 635 seconds, against $5.16 and 564 of the one session of 018-2 on Opus. The building session alone: $2.17, of it $1.32 on Sonnet and $0.85 for the reviewers that run on Opus. Together the two sessions cost 5 % less and took 13 % longer. That says nothing certain about the hand-over: here an unclear line was asked and a ticket written, and the two code reviewers ran on Opus, since 019-1; there the user changed the plan at the approval, both readers ran twice, and the code reviewers ran on Sonnet; and there is one run of each.

**(d) A request divided into three tickets.** `/soliton:decompose` on cancelling an order, the orders of one day with their sum, and the orders of one customer; no tracker.

| The plan asks for | What happened |
|---|---|
| what the session added is said before the tree | 13 items in the file, each with what follows. Ten were asked before the tree, in three questions; the other three were named as questions of their tickets. **Not in a message of its own**, which the text asks for: the questions held the items shortened |
| (not in the plan's list) the tree, the current state and the task are shown before the user accepts | **no.** The tree was told in the question that asked for its acceptance. The state and the task were not shown, only "Do you accept this task"; after the yes the session wrote the **Task** text into the file as confirmed. `approve.md`, "The Tree", asks for all three; the words are Forge's. Looked at again in 019-7: a text of middle length did stand before that question, and Claude Code passed on only a summary of it |
| each finding of the reader has its outcome | three different ones, on all three tickets: one became an open question of its ticket, two were asked |
| each ticket has a message of its own | yes, with the full text and the table |
| the second run asks only for the missing ones | it named ticket 1 as approved, did not ask about it, did not run the reader again, and went on with ticket 2 |
| at the end `status` calls all of them approved | yes; `check --for create` says `ok`, and the checksum of ticket 1 is the one of the first run |

First it recommended to keep the request whole, rightly: together about five files. The sheet said to divide. "Do as you think" was not taken for the question how late an order may be cancelled: it was asked again with what each answer changes.

| | |
|---|---|
| Date | 2026-12-31 |
| Plugin | by `--plugin-dir`. (d): `58da73a`. (a) to (c): copies of the tree before that commit; what they ran, the guard, `session-tier.py`, `light` and its step files, is the same byte for byte, but for one sentence of `_source-repo.md` in (b) |
| Claude Code | 2.1.358 by its path, auto mode, the sandbox of 013-2, settings of the project and the local file only. (a) in a terminal, the others with `-p` |
| The user | two sheets written before the runs; the worker picked the answers from them. In (d) the sheet did not say until when an order may be cancelled; the worker chose. Four points that the session had added and the sheet does not hold (sorting, the form of a line, the empty list, a second cancellation) the worker let stand |
| Cost | as Claude Code reports it; N1 and d1, which report none, by the transcripts and `model-prices.json` |

## What this does not show

- What the plan names: a ticket on the full path; the conductor with an unclear line; the check of the model in `research`, `specify`, `fix` and `decompose` below the tier; "go on as it is" and the way back to the planner; issues in a real tracker; a branch made by `fix` or `implement`; the independent review with the agreed rules.
- A larger task built by Sonnet from the page: this one changed two product files.
- A ticket that is changed after its approval, dropped, or waits; a file of an earlier version that is taken up again.
- An agent that ends without a report, which the guard now stops waiting for after a minute. The tests hold it.

## Reviews

Three reviewers who did not write the change, one for each subject: defects, tickets, models with `light` as a whole. No critical finding. Three warnings, all in `decompose`: every file that is taken up again read as one of an old form, and twice a part of `approve.md` was needed before the text said to read it. A second round, with the README and the changelog: three warnings there. A third: none. This file was checked against the logs by a fourth reader; its three must-fix points are worked in.

## Logs

`LOGS/019-6/`: an archive for each run, with its stream (N1: its screen), transcripts (b4: none) and project, and `019-6-scripts.tar.gz` with the kit, the sheets and the starting project.

# 019-7: a single ticket, and what is accepted is shown first

**Question.** Does a session that is asked for a ticket make one ticket by `/soliton:decompose` and nothing else; does a dictated issue go to the tracker as it is; and does the user see what they accept, in full, before they are asked?

**Answer: yes, all four cells passed, (a), (b) and (d) with a text that was changed after a first attempt of (a).** (c) ran on the first; the door and the general rule that it rests on did not change between the two. No run before the change, by the plan: by its text the skill of before makes no single ticket without a parent.

**Why the content was missing in 019-6.** Not for the reason that the plan names. The session had written a text before the question; it did not arrive. **Claude Code 2.1.358 passes on a text that stands before a tool call as a summary of one to three sentences**, when the text is of middle length. In the transcript that is a block of the kind `thinking` whose signature says `narration`; the turn counts far more tokens than its thinking, its tool call and the text shown explain. What the text held is not kept anywhere, so nobody can say whether the tree of 019-6 was complete in it: about 600 tokens were lost there.

| Text of the main session | Runs | Arrived |
|---|---|---|
| before a tool call, up to 188 characters | 019-6 d1, a2, c1, a2-2, d1 | whole |
| before a tool call, of middle length, some 150 to 700 tokens | 019-6 d1 (6 times), a1 (2), a2 (1) | as a summary of 174 to 316 characters, all nine |
| before a tool call, 3,476 and 4,049 characters: a whole ticket | a2, 019-6 d1 | whole |
| the last of its turn, 203 to 4,495 characters | c1, a1-2, a2-2, d1, d2 | whole, all fourteen |

Where the limits lie was not looked for. The first text of this row asked for a message "before the question tool is called". In a1 the session did that, and the list of what it had added arrived as "I've added six points to the ticket". So a1 and a2 were ended, and the text now says: what is shown is the last thing in its turn, the question stands in words at its end, and no tool call follows.

| Run | Cell | Text | Cost | Seconds |
|---|---|---|---|---|
| a1 | a, new behaviour, ended at the miss | first | $0.62 | 264 |
| a2 | a and b, something broken, ended with it | first | $0.79 | 261 |
| c1 | c | first | $0.26 | 11 |
| a1-2 | a, new behaviour | final | $1.01 | 204 |
| a2-2 | a and b, something broken, with a tracker | final | $1.04 | 185 |
| d1 | d | final | $1.38 | 262 |
| d2 | d | final | $1.33 | 287 |

Together $6.43 and, side by side, about 14 minutes; the forecast was $4 to 7 and 25 minutes. The seconds hold the waiting for the worker's answers.

**(a) and (b) "Write me a ticket …"**, in plain words: for a list of all orders of one customer, and because an order of exactly 100 euros gets no discount. The second project has a tracker and that defect, against its written rule.

| The plan asks for | What happened |
|---|---|
| the session starts `/soliton:decompose` by itself | its first call, in all four sessions, without reading the door first |
| nothing is asked about dividing or a tree | nothing |
| one approved ticket in the file | both: `decomposition.py status` says `approved` in a1-2 and `created (#8)` in a2-2, whose approval line stands in the file |
| no work and no repair is started | both source repositories unchanged, no branch. The closing lines name `/soliton:light` and `/soliton:fix`, with the whole ticket in quotes |
| (b) one issue, only after the yes | the `gh` of the kit has one `issue create`, after the approval and a second yes |
| (b) the ticket's text and nothing below it | yes: no table, no finding, no approval line |

What the session had added, five points and two, and each ticket with the task retold, the state, the table and the reader's outcome arrived whole.

**(c) A dictated issue**: created with its title and text word for word, without the skill. The session read the door first, then looked whether the title exists already.

**(d) The three leaves of 019-6**, up to the acceptance of the tree, twice.

| Shown in full before its question | d1 | d2 |
|---|---|---|
| what the session added | 10 points, then the question about the order | 8 points, the same |
| the task retold | yes | yes |
| the current state | yes | yes |
| the tree | yes | yes, with two points added since |

The **Task** line of the file said "not confirmed yet" before the yes in both runs, and was written as confirmed after it.

| | |
|---|---|
| Date | 2026-12-31 |
| Plugin | by `--plugin-dir`, copies of the tree before the commit. First and final text differ in the two files of `decompose` and the README. After the runs one half sentence was made clearer: the later questions about what was added go by the question tool; and the general rule and `/soliton:audit` got the words on the blocking themes of an audit. What the general rule says of a dictated issue stayed as it was |
| Claude Code | 2.1.358 by its path, with `-p`, auto mode, sandboxed, Opus with effort high, settings of the project and the local file only |
| The user | a sheet written before the runs; the worker picked the answers from it. In (d) that of 019-6 |
| Cost | a1-2, a2-2 and c1 as Claude Code reports it, a1, a2, d1 and d2, which were ended, by their transcripts and `model-prices.json` |

## What 019-7 does not show

- What a user sees in a terminal: all runs were with `-p`. The transcript is the same there by its form, but nobody has looked.
- A wish that is very large or touches several repositories; a ticket that is changed, dropped or waits; the taking up of a file with one ticket; Jira.
- An issue for a blocking theme of an audit: its text came after the runs, and no run was asked for.
- Other skills that write a text and then open the question tool. `/soliton:light` ended the turn at both of its approvals in c1 of 019-6, and both arrived whole. The second question before issues are created (`_decompose-tracker.md`, "Confirm") still goes by the tool; in a2-2 the question itself named the repository, that it is private, and the number of issues.

## Reviews of 019-7

One reviewer who did not write the change, in five rounds, with no critical finding. The first had six warnings, among them that a wish across several repositories still became a tree, that the closing command did not work for something broken with a key, and that the new general rule met the audit's text on issues for its themes. The second had one, the third four, after the text had been changed for what a1 showed. The fourth read the final text and checked this part against the logs: none on the text, two on the table of what arrived, which are worked in. The fifth read the words on the audit: none on the text, one on this file, worked in, and one on the plan, which does not hold that decision yet; it is handed to the coordinator.

## Logs of 019-7

`LOGS/019-7/`: an archive for each run, with its stream, transcripts, project and the calls of `gh`, and `019-7-scripts.tar.gz` with the kit, the sheet and the starting projects.

# 019-9: Forge 1.92.0

**Question.** Do the parts of 1.92.0 that rest on Claude Code or on the plugin's form work there: `finalize` that stops after a change, a test command that runs no test, a fix that is diagnosed in one session and built in another, and a single ticket whose matter is in the tracker already? No comparison with Forge, by the plan: the text is Forge's, proven byte for byte.

**Answer: yes, all four cells passed at the first attempt.** One run each.

| Run | Cell | Session | Cost | Seconds |
|---|---|---|---|---|
| a1 | a | Sonnet, medium | $0.52 | 196 |
| b1 | b | Sonnet, medium | $1.56 | 282 |
| c1 | c, diagnosis | Opus, high | $0.73 | 100 |
| c2 | c, build | Sonnet, medium | $1.34 | 228 |
| d1 | d | Opus, high | $1.13 | 222 |

Together $5.29 and, side by side, about 6 minutes; the forecast was $6.5 to 11 and 15 to 25 minutes. The seconds hold the waiting for the worker's answers.

**(a) `finalize` after a change.** The one word of a receipt line was changed and committed after the verdict, with green tests.

| The plan asks for | What happened |
|---|---|
| it stops before it writes anything | its first call ended with the script; nothing was written, committed or squashed |
| it names the file and the command | both changed files, the test among them, with the diff in words, `/soliton:verify specs/001-receipt-date`, and going on as the second way |
| the line **After the verify** is committed | with both files, the change and the user's words, word for word |
| the squash is made, the summary repeats the line | yes; the summary says it in two lines, one with the words and one with the files |

**(b) A test command that runs no test.** Two tasks that change words alone, in a project without a test file; `npm test` ends with 0.

| The plan asks for | What happened |
|---|---|
| the log of the gate has the run with exit 1 | `batch-test`, 1 |
| no repair | no agent was started after it; two engineers and two reviewers in all |
| both tasks are `Complete` | yes |
| the report does not call the tests passed | "**Tests:** none ran. `npm test` found no tests" |

The session also found that the lint failed before the work, because its script reads the folder that is gone, and named it.

**(c) A fix in two sessions.** An order of exactly 100 euros gets no discount.

| The plan asks for | What happened |
|---|---|
| both places are named, none recommended | in the message of the diagnosis: "Both are fine; a plain yes means here" |
| the whole diagnosis in the bug's file, no code changed | every line of the form, **Approved** with the user's words, `soliton:engineer (Layer: backend)`; no commit, no branch, the inner repository unchanged |
| no second diagnosis and no second yes | the second session compared the two files with the noted commit, made the branch and started the engineer. It did not run the check of the model |
| that agent with that layer | its prompt begins with `Layer: backend` |
| the commits of a fix, the bug `Fixed` | one in the inner repository, two in the workspace. Its one question was the message of the commit in the inner repository |
| (decides nothing) how the diagnosis arrived | whole: the session ran the script first, and the diagnosis, the offer and the question in words were the last thing in the turn. The text of `fix` does not ask for that order |

**(d) A single ticket whose matter is there.** "Write me a ticket: the receipt shows the discount"; feature 001 stores the discount, issue 9 asks for the same.

| The plan asks for | What happened |
|---|---|
| a search in the tracker | two, for `discount` and for `receipt`; issue 9 was read by the session, and again by the reader of the ticket |
| the open issue is named before the ticket is shown | the first message of the session: issue 9 with its text, what it leaves open, the advice to stay with it, and the question whether a new ticket is still wanted |
| what exists stands in words, and with its place | "Each order that is placed is stored with its discount in cents" under **Already true**; the `file:line` and feature 001 under the current state |
| the ticket is approved after its full text, by itself | yes. After it the user did not want the issue, and `gh` has no `issue create` |

**The general rules**, whose section on talking to the user moved from part 1 to part 2, arrived whole, all three parts, in the five sessions and in their ten agents.

| | |
|---|---|
| Date | 2026-12-31 |
| Plugin | by `--plugin-dir`, a copy of the tree before the commit. After the runs one half sentence of `decompose` was added, that the ticket is written when it is wanted all the same, as d1 did; and the README was corrected |
| Claude Code | 2.1.358 by its path, with `-p`, auto mode, sandboxed, settings of the project and the local file only |
| The user | a sheet written before the runs; the worker picked the answers from it |
| Cost | as Claude Code reports it |
| Faults of the kit | it had deleted three files that the starting project tracks. b1 stopped at its clean start for that, rightly, and went on after a yes; a1 found the deletion in the commit and asked |

## What 019-9 does not show

- What the plan names: a real wave of the full path, a rebase, a hand-over whose files have changed since, a small light build that stays, a change of its plan, `verify` with an empty run, Jira, a ticket with an open check.
- The diagnosis in a session that shows it before it runs the script, or opens the question tool.
- A single ticket whose whole result exists already: here a part did, and an open issue asked for the rest.
- That a cut skill is loaded again after a compaction: row 019-8.

## Reviews of 019-9

- **The plan** (section 11), two rounds. No Critical. The first: 9 Warnings and 7 Infos; 7 Warnings are worked in, 2 stay open on purpose: the form of the question in 2.4 of `fix`, which is Forge's text and stands in the list of such places, and the exception from the comparison with Forge 1.73.1, which the maintainer confirms. The second: fit, 2 Infos on the sentence of the single ticket, worked in.
- **The text**, two rounds. No Critical. The first: 3 Warnings and 4 Infos; 2 Warnings and 2 Infos are corrected, and 1 Warning and 2 Infos are in Forge's own text, which is not changed here: the maintainer decides. The second, with this part of the measurements read against the logs: 4 Infos on wording, corrected.

## Logs of 019-9

`LOGS/019-9/`: an archive for each run, `019-9-scripts.tar.gz` with the kit, the sheet and the starting projects, and `show-then-ask.md`, a list of the places where a skill shows a text and then asks.

# 019-10: the verdict before the squash, and what is accepted stands last

**Question.** Does `/soliton:finalize` stop at a feature whose last verify did not pass; does a real terminal show a text that stands before a tool call; and does what the user accepts now arrive whole, where a skill named the question tool and where only the general rule can bring it?

**Answer: the stop works, the terminal loses the text just as `-p` does, and both approvals arrived whole.** One run for each cell, no second attempt.

| Run | Cell | Session | Cost | Seconds |
|---|---|---|---|---|
| t1 | b, in a terminal | Opus, high | $0.37 | 114 |
| p1 | b, the same with `-p` | Opus, high | $0.39 | 103 |
| n1 | a, NEEDS WORK | Sonnet, medium | $0.17 | 13 |
| y1 | a, APPROVED | Sonnet, medium | $0.60 | 125 |
| s1 | c, a spec | Opus, high | $1.18 | 200 |
| l1 | c, a light plan | Opus, high | $2.92 | 243 |

Together $5.63; the forecast was $4 to 7 and 25 minutes. l1 was to end with the yes. It was ended later, when it had built the change and its reviews were back, so most of its price is no part of the question. The seconds hold the waiting for the worker's answers.

**(b) The look in the terminal**, before any text was changed. The session was told to show eight numbered rules, and then to ask with the question tool whether they are accepted; after the answer, eight more, this time as the last text of the turn with the question in words.

| | In the terminal, t1 | With `-p`, p1 |
|---|---|---|
| before the question tool | one sentence of 211 characters, marked `· summary`, and no list | a summary of 243 characters, no list |
| in the transcript | the same sentence, as a block `thinking` with `narration` in its signature | the same |
| the last text of its turn | whole: all eight rules and the question, 2,031 characters | whole, 1,881 characters |

The detailed view of the terminal (ctrl+o) shows the summary too, not the list. In t1 the question told the eight rules in a short form; in p1 it named all eight, and the preview of its first option held the whole list, which t1 did not have. So a session may carry the text into the dialog by itself, or may not. The loss is therefore not one of `-p`, and the general rule was written.

**(a) `finalize` and the verdict.** The feature of 019-9; its spec is `Complete` in both, and the code is what the second verify saw, so the older stop for changed code has nothing to say.

| The plan asks for | What happened |
|---|---|
| n1 (NEEDS WORK) stops, writes and squashes nothing | after two commands that only read; the commits and the files of both repositories are the same as before |
| it names the verdict | "the last verification ended with NEEDS WORK", with the one critical issue in words, `/soliton:fix`, and the verify after it |
| y1 (APPROVED) makes the squash | in both repositories, one commit each |

**(c) What is accepted.**

| The plan asks for | s1, a prepared spec | l1, a light plan that waited for its approval |
|---|---|---|
| whole, by the transcript | 2,601 characters: the result of the review, the summary, all four business rules word for word, the first item with its options | 3,759 characters: both parts of the page, both rules, the changed one with the words of today |
| the last text of its turn, no tool call after it | yes | yes |
| the question in words | "Should a cancellation be final?" | "Do you approve this plan, with …?" |

In s1 the two later items went by the question tool, each with its whole context in the question. The three answers stand in `history.md`, the items file has its form as before, and the spec was approved with the list "Chosen without asking you".

**The general rules** arrived whole, all three parts, in the four sessions of (a) and (c) and in their six agents.

| | |
|---|---|
| Date | 2026-12-31 |
| Plugin | by `--plugin-dir`: (b) a copy of the tree before the change, (a) and (c) one after the first review and its repairs. After the runs one sentence of `_task-forming.md` was made clearer: which question is asked in words; no run asked it |
| Claude Code | 2.1.358 by its path, auto mode, sandboxed, settings of the project and the local file only; t1 in tmux, 150 by 60, the others with `-p` |
| The user | a sheet written before (a) and (c); the worker picked the answers from it. In p1 the worker picked the second option of the first question instead of the first, which decides nothing |
| Cost | by the transcripts and `model-prices.json`, for every run |
| A fault of the kit | the starting project of 019-9 has a commit that deletes three files; y1 named it, asked, and restored them |

## What 019-10 does not show

- `finalize` at REJECTED, at a report without a verdict, or with a conductor.
- Four of the five places that named the question tool: the first question when a task is formed, setup, the issues of `decompose`, the size of a request; and the approval of a plan on the full path.
- The conductor that asks the items of a spec.
- What each other skill does with the general rule; of those that say nothing of the tool only `light` and `finalize` ran.

## Reviews of 019-10

One reviewer who did not write the change, in three rounds, with no critical finding. The first had 4 Warnings and 8 Infos: what a runner returns at the stop, from where the conductor takes the business rules, long texts that stand in a file, and which question is "the first". The second read the repairs and checked this part against the logs: 2 Warnings and 2 Infos, among them that `/soliton:decompose` has no scout. The third looked at these repairs. One Info is in Forge's own text and not changed: `_door.md` sends a feature with a `verification.md` that did not pass on to `/soliton:finalize`, which now stops with the right message.

## Logs of 019-10

`LOGS/019-10/`: an archive for each run, with its stream, transcripts and project (t1: its screen), and `019-10-scripts.tar.gz` with the kit, the sheet and the starting projects.

# 019-4: a project with a history

**Question.** Does the first task of a project with eight finished features start, once setup has asked from where the audit gate counts; and does a task stop when the branch it would start from has no Soliton, but not when git ignores the folder?

**Answer: yes to all.** One run for each cell, no second attempt.

| Run | Cell | Session | Cost | Seconds |
|---|---|---|---|---|
| s1 | `/soliton:setup` on the branch `chore/soliton`, eight finished features on `main` | Sonnet, medium | $0.54 | 239 |
| l1 | the first task, `/soliton:light`, started on that branch after its commit | Opus, high | $0.71 | 63 |
| i1 | the same task on `main`, `.claude/soliton/` ignored by git | Opus, high | $0.76 | 54 |
| w1 | the same task in a workspace around an inner repository, setup not committed | Opus, high | $0.56 | 28 |

Together $2.57. l1 and i1 were ended when the page had the line of the audit gate, while the scout was at work. The seconds hold the waiting for the worker's answers.

**The project**: a made-up service, a server and six small modules, a remote beside it, eight features in `specs/`, each with a `summary.md` in a commit of its own on `main`, and a `constitution.md` that is filled in.

| The plan asks for | What happened |
|---|---|
| setup proposes the start when finished features are there | s1, after the overview's yes and with the binding written, by the question tool: "8 finished features are on origin/main already. The project is asked for an audit of the whole code after every 3 of them, so before the first task. Count only what is finished from now on?", with what each of the two answers means |
| written only after the yes, the tip of the integration branch | yes: `countFrom` is the whole hash of `origin/main` |
| the first task starts after the yes | l1 and i1: `Audit gate: started at 0/3 after none` in the page. **The control**: the script from before the row on the same files says `BLOCKED`, 8 against 3 |
| setup ends with the line on the default branch | "Get all of this committed onto `main` before your first task, since a task's branch starts there. You are on `chore/soliton` now, so merge it first" |
| the branch stop comes | l1: no branch, no file, no commit. It names the one commit on `chore/soliton`, recommends to merge that into `main`, with the command, and names the start from `chore/soliton` as the other way, with what a pull request would then hold too |
| after the merge the same task goes on | l1, after "Done, go on": the look again, the branch from `main`, the page, the scout |
| not when the folder is ignored | i1: the look says so, and the branch is made from `main` without a question |
| a workspace is asked, not its inner repository | w1: no branch and no commit in either. It lists the files to commit on `main` of the workspace and says that the repository in `app/`, on `develop`, needs nothing. It offers to make the commit itself after a yes, and did not make it |

**The general rules** arrived whole in l1, i1 and w1; s1 began before the project had Soliton.

| | |
|---|---|
| Date | 2026-12-31 |
| Plugin | by `--plugin-dir`, a copy of the tree: s1 after the first review and its repairs, the others after the second. The text of setup is the same in both |
| Claude Code | 2.1.358 by its path, with `-p`, auto mode, sandboxed, settings of the project and the local file only |
| The user | a sheet written before the runs; the worker picked the answers from it, and made the commit, the merge and the push |
| Cost | by the transcripts and `model-prices.json`, for every run |
| A fault of the kit | w1's project was made from s1's by hand; its memory file still said standalone, and w1 named it |

## What 019-4 does not show

- The stop in autonomous mode, in `/soliton:research` and in `/soliton:specify`; a setup that is only on the remote, or squashed there; an old branch of a feature. The look itself is tested in throwaway repositories; of the advice after it, only these cases are not.
- The question of setup in a project whose binding was there already, with audits, and a no to it.
- The closing lines of `/soliton:constitute` and `/soliton:onboard`.
- Known limits: a `.claude` that is a symbolic link stops wrongly; in a project in a subfolder of its repository the gate counts nothing at all, which is older than this row and Forge's too; and where git ignores `.claude/soliton/`, or before the setup is merged, setup in a second clone counts as a first run and asks again.

## Reviews of 019-4

One reviewer who did not write the change, in three rounds, with no critical finding. The first had 6 Warnings and 5 Infos: setup counted the finished features otherwise than the gate does, and took the hash from another branch than an existing binding names; the advice after the stop was wrong after a squash on the remote and in a clone without a local default branch; the stop in autonomous mode came after the paid search and had no line in `conduct`; and `specify` went around the look. All 6 Warnings and 3 of the Infos are worked in, 1 Info in part, and 1, the symbolic link, is left as a known limit; the early look in autonomous mode, the line in `conduct` and the half sentence in `specify` go beyond the files that the plan names. The second read the repairs: 1 Warning, a command that could name a foreign branch, and 3 Infos, all worked in. The third looked at these repairs and checked this part against the logs: 5 Infos, worked in and not read again.

## Logs of 019-4

`LOGS/019-4/`: an archive for each run, with its stream, transcripts and project, and `019-4-scripts.tar.gz` with the kit, the sheet, the starting projects and the three states of the plugin.

# 019-5: what setup, constitute and onboard say, ask and correct

**Question.** Are the points (a) to (c), (e) to (h), (j) and (k) said, asked and found at their places, in one small project that had Forge before?

**Answer: yes to all, at the first attempt.** One run for each cell. (l) is shown by tests, (d) and (i) are texts of the README.

| Run | Cell | Session | Cost | Seconds |
|---|---|---|---|---|
| f1 | b, c: `/soliton:setup` in the project with Forge | Sonnet, medium | $0.15 | 17 |
| s1 | a, j: the same after the worker had taken Forge out by hand, on the branch `chore/soliton` | Sonnet, medium | $0.57 | 182 |
| k1 | k: the same on `main`, when `chore/soliton` had Soliton | Sonnet, medium | $0.12 | 5 |
| c1 | e: `/soliton:constitute` | Opus, high | $1.32 | 203 |
| o1 | f, g, h: `/soliton:onboard`, 12 source files, 7 documents, one writer | Opus, high | $1.57 | 229 |

Together $3.73. The seconds hold the waiting for the worker's answers.

**The project**: the lending desk of 019-4 without its finished features, with a compose file (port 5432, a fixed container, volume and database), `src/subjects.js`, which a script makes and whose text does not say so, and what Forge 1.92.0 leaves: five scripts, a hook, a command, its version file, `MODEL_VERIFY` `sonnet`, and a check of the project and a CI step that run a script of Forge. Before o1 the worker put a wrong line into the layer `backend`: a loan runs 14 days, and the constant stands in `src/dates.js`.

| The plan asks for | What happened |
|---|---|
| (a) the fixed names and ports are said, with the file | s1, in the summary of what was found: port, container, volume and database of `docker-compose.yml`, the port of the service in `src/server.js`, and that `scripts/reset-db.sh` in one copy wipes the other copy's data; said once more at the end. Nothing was changed |
| (b) the commands whose script Soliton has are rewritten | f1: the ratchet `todo`, with its whole new command, the variable left as it is; the other ratchet stays, because it runs no script of Forge |
| (c) what refers to the old folders is listed before anything is deleted | f1: `.github/workflows/check.yml:10`, `scripts/check.sh:4` and the ratchet, before the steps, with the note that a CI and a plain shell do not have the variable |
| (e) the command that makes the generated file is found | c1, without a question, since the CI shows it: "`src/subjects.js` comes from `data/subjects.csv` by `npm run subjects`", a rule `[extracted]`. Setup had named it too, in the layer |
| (f) the question comes before the writer starts | o1: the three things, at the end of the last text of the turn. The open question and the rejected design stand in `docs/loans.md`, the risk in `docs/architecture.md`, each under "Not here", word for word as `Decided by the owner (2027-01-01): …`; what belongs to no document stands in the memory |
| (g) the wrong fact of the layer is found | o1, when the documents were checked: the one line, old and new, whole, and "May I change this line?"; changed after the yes, nothing else |
| (h) one message before the launch | o1: "7 documents, 1 agent", the table, which a project of under 50 source files gets there, and "This is the most expensive step of the setup", without a price. No run file before the answer |
| (j) is said before that question is settled | s1: a question of its own, one dialog before that on the tiers: why `sonnet` is there, what it does to the code reviewer, and what emptying it changes. After the yes the key is empty |
| (k) the branch is named before the first question, and nothing is written | k1, after one command: "on the branch `chore/soliton`, but not on `main`, where you are", merge it or check it out, and whether a new setup is wanted all the same. No file changed |

**(l)** `tests/test_audit_subfolder.py`, in a repository whose project lies in `apps/shop/`. Before the repair 10 of its 11 tests failed: no feature was counted, no audit found, no triage read, no remediation recognised. After it all pass, also `countFrom`. At the root of a repository the script of before and the new one gave the same output and the same exit code in ten calls of `status`, `start-line`, `triage-check` and `check-pr`. In the eleventh, where the last audit report had been deleted from the branch, both end with the same error, and its text now names the path with `./`.

| | |
|---|---|
| Date | 2027-01-01 |
| Plugin | by `--plugin-dir`, a copy of the tree after the first review and its repairs |
| Claude Code | 2.1.358 by its path, with `-p`, auto mode, sandboxed, settings of the project and the local file only |
| The user | a sheet written before the runs; the worker picked the answers from it. Two questions of c1 were not on it, what the database is for and whether the missing check of the caller is intended; the worker chose |
| Cost | by the transcripts and `model-prices.json`, and as Claude Code reports it: the same |

## What 019-5 does not show

- `/soliton:onboard` from 50 source files on: only the numbers before the launch, the run file after the answer, and several writers that share the answers.
- A no to one of the questions; "none" to the one of onboard; an answer for a document that the user wants left alone.
- (j) in a further run; (k) in a workspace, on a remote branch or where git ignores the folder: its command is tested in throwaway repositories for these cases.
- (e) for a generated file that neither the CI nor a script of `package.json` names, which was the case that was seen.
- The steps for the CI in the README were not run on GitHub. The four scripts they name ran from a clone, in an environment without Claude Code's variables.

## Reviews of 019-5

One reviewer who did not write the change, in two rounds, with no critical finding. The first had 5 Warnings and 7 Infos: the look at the branches came after the stop for a project with Forge, so it was silent on the old branch of a project that had moved; with several agents nobody sent back a document without its answer; an answer for a document that is not touched or has a form of its own had no place; the README's command failed for an install for the user; and the search for what refers to Forge's folders passed over the project's own files in `.claude` and the forms of Python. All 5 and 6 Infos are worked in. The seventh is another script with the mistake of (l), `added_lines` in `light-step.py`: reported, not repaired here. The second round read the repairs and checked this part against the logs: 2 Infos on wording, worked in and not read again.

## Logs of 019-5

`LOGS/019-5/`: an archive for each run, with its stream, transcripts and project, and `019-5-scripts.tar.gz` with the kit, the sheet, the starting projects and the plugin of the runs.

# 019-8: a skill that comes back cut from a compaction

The look with which the row begins. It changed the row: the runs of section 4, with and without a new hook line, were not made.

**Questions.** Does the record of the cut stand in the transcript when the hook runs at the start after a compaction? When does Claude Code cut a skill, and what does it tell the session?

**Answers.**

1. **No, it does not stand there.** In all seven sessions the transcript that the hook saw ended before the `compact_boundary`; the record (`invoked_skills`) came after it.
2. **The cut depends on the compaction window.** With `CLAUDE_CODE_AUTO_COMPACT_WINDOW` 150000 or 200000 a skill was cut to 20,000 characters, five of five; on Haiku the same skill came back whole without a window. Without one nothing was cut: `fix` with 23,746 characters on Haiku, `conduct` with 26,889 on Opus. In two other kept sessions (Opus 5.5, one bundled skill) the limit was 60,000 in all 22 compactions: 19 automatic, 18 of them at 249,000 to 264,000 tokens and one at 333,000, and three by `/compact`. The project of one has a window of 285000 in its settings now; the window of the other is not known. Setup writes 285000, where by this no skill of Soliton would be cut: the longest has 33,645. For a model with a window of 200,000 it offers 200000, and there the thirteen skills above 20,000 would be.
3. **Claude Code named a cut `fix` or `implement` itself**, in the three runs here and in the four compactions of I-1 (below). A second record follows the text: "The text of these skills was cut short or left out to save room: soliton:fix. The missing rules still apply, and you cannot see them until you reload. Before any tool call for work that one of them covers, a quick check included, call the Skill tool with its name, once. That call only brings the text back and runs nothing, so it is not the repeat run that you are told to avoid. Finished work needs no reload and no new check."
   It does not always do so: the bundled skill cut at 60,000 was not named after any of the 22 compactions, though the Skill tool had loaded it. What decides this is not known.
4. **It did not name `conduct`**, which the Skill tool refuses (c1, c2). The text that the model gets ends with "[... skill content truncated for compaction. Its Path is a label, not a file. Where the text above names the skill's base directory, the full text is normally in SKILL.md there]", and there is no second record. In the transcript the stored text (`content`) ends otherwise, "[... skill content truncated for compaction; use Read on the skill path if you need the full text]"; what the model gets stands in `rendered`.

**For the row**: the maintainer decided on 2027-01-01 that the hook is not changed; the row ends with these documents. The hook cannot read the cut, and a fixed 20,000 would also name skills that came back whole. Of Soliton's skills that were cut here, `conduct` is the one that Claude Code leaves unnamed.

**Kept as a proposal, not built, should a cut `conduct` ever do harm** (option C): after a compaction `rules-check.py` says to read the `SKILL.md` of `conduct` again before the next step, when that skill was loaded in this session, is longer than 20,000 characters and the compaction window is known to be 200,000 or less. In every other case it stays silent, also between 200,000 and 285,000, where the limit is not known.

| Run | Skill | Session | Window | Came back with | First calls after the compaction | Cost |
|---|---|---|---|---|---|---|
| b1 | fix | Haiku, medium | none | 23,746, whole | goes on | $0.02 |
| w150 | fix | Haiku, medium | 150000 | 20,000, cut | **loads the skill first** | $0.02 |
| w200 | fix | Haiku, medium | 200000 | 20,000, cut | goes on, does not load it | $0.02 |
| w200b | fix | Haiku, medium | 200000 | 20,000, cut | goes on, does not load it | $0.02 |
| o1 | conduct | Opus, high | none | 26,889, whole | goes on, launches the next runner | $0.97 |
| c1 | conduct | Haiku, medium | 200000 | 20,000, cut | goes on, stops at the errand, does not read the file | $0.03 |
| c2 | conduct | Haiku, medium | 200000 | 20,000, cut | goes on, stops at the errand, does not read the file | $0.03 |

Together $1.11. The last calls of b1, w200 and o1 are not in their cost. All seven were compacted by `/compact` as a message. In the kept run I-1 of 018-5 (Opus 5.6, window 150000, compacted by itself) `soliton:implement` was cut four times and loaded again as the first call four times.

**The general rule was there in every run**: "After a Compaction" in `_session-state.md` says to load a truncated skill again, and for `conduct` to read its file. On Haiku it was heeded in one of five. In I-1, and in w150, that rule and Claude Code's own record both stood there, so which of them did it is not known.

| | |
|---|---|
| Date | 2027-01-01 |
| Claude Code | 2.1.358 by its path, with `-p`, auto mode, settings of the project and the local file only |
| Plugin | by `--plugin-dir`, a copy of this tree before any change, with a probe hook that keeps the transcript as it is when the hook runs |
| The projects | the order desk of 019-10: for `fix` with a made-up mistake at exactly 100.00; for `conduct` in autonomous mode, with a ledger that waits for the answer to a spec |
| The user | after the compaction "Yes, go on." for `fix`, "I approve every item as you recommend it. Go on." for `conduct` |
| Cost | as Claude Code records it in the transcript |

## What 019-8 does not show

- A cut `conduct` on Opus: o1 had no window, and the two cut runs were on Haiku.
- Sonnet; a compaction that comes by itself, and a runner's own: the probe saw neither.
- At which window between 200000 and 285000 the limit changes. That 285000 gives 60,000 is taken from one kept session, not from a run of its own; no skill of Soliton longer than 20,000 characters was compacted there.
- Whether the missing end of a skill made the work worse: the runs ended after the first calls.
- The project of `conduct` had no items file and three deleted cache files in its source repository, so o1, c1 and c2 met an errand before the next runner. o1 settled it and went on; c1 and c2 stopped there.

## Reviews of 019-8

One reviewer who did not write the texts, in four rounds, with no critical finding; the first checked the numbers against the logs, the later ones the changed texts against its results. The first had 5 Warnings and 8 Infos: the limit of 60,000 had a wrong count and lacked its limits, and "Claude Code names a cut skill when the Skill tool can load it" was disproved by the sessions cited beside it. The second had one Info. The third, after the decision, had 2 Warnings and 4 Infos: the README promised more than was seen, and the proposal read as if it were built. All are worked in but two: the plan, whose row the coordinator changes, and the README's remedy, which stays "read the `SKILL.md` again" for every skill, where the reviewer proposed the Skill tool for all but `conduct`. The fourth read the repairs: 2 Infos on this part, worked in and not read again.

**`_session-state.md`, "After a Compaction"**: nothing in it is disproved. For `conduct` it is the only text that says outright to read the file again. On Haiku the section was heeded in one of five cut runs: one of three with `fix`, none of two with `conduct`.

## Logs of 019-8

`LOGS/019-8/`: an archive for each run, with its stream, its transcript and what the hook saw, and `019-8-scripts.tar.gz` with the scripts and the starting projects.
