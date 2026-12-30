# 018: from Forge 1.81.2 to 1.88.0, the small runs

Results of `plans/018-forge-1.85.md`, section 9. **No comparison with Forge**, by the plan: the text is Forge's, proven byte for byte. These runs show that the changed thing works in the plugin form. LOGS is the folder of the kept runs.

# 018-2: one light task, from the request to the close

**Question.** Does a request in plain words go through the door to `/soliton:light` and to one commit in each of the two repositories of a workspace, with the user asked and the rules delivered as the texts say?

**Answer: yes.** One run, not repeated. One point of the plan's list was not met in its words, because its condition did not occur (the readers of the plan, below).

| Run | Cost | Seconds | Messages of the user |
|---|---|---|---|
| L-1 | $5.16 | 564 | the request, one answer by tool, three in words |

Forecast $8 to 16 and 45 to 90 min: Forge's figures came from real tickets of small and middle size; this one changes two product files.

**The request**: "Orders from 50 euros on should get the 5 percent discount, not only those from 100. And the receipt should say how much the customer saved."

| The plan asks for | What happened |
|---|---|
| the door names the light path without a command | the session read `_door.md` first, said "one light task" with the reason, and started `soliton:light` with the user's words |
| the changed rule is a question of its own, with both wordings | the first question, alone in its message: today's words, the new ones, and what they mean for orders of 50.00 to 99.99 euros and for stored ones. It came before the plan was checked and before the approval |
| the approval names the source's branch, and it is made (V5) | "The work goes on a new branch in the service's repository, `discount-from-50`. You can give it another name." The page had it under Choices. After the yes the branch was made at **Base**; `main` of the source is as it was |
| no source file changes before the yes | the source was clean and on its one commit at both approval messages; the first change came after "Yes, build it." |
| both readers of the plan ran its **Before code** line (V7) | **not in these words**: "The Check" asks for it only when the rules are not in the reader's context, and the hook had put them there, in all four launches. The main session did run the script of that line, from the plugin's folder |
| every reviewer got the rules for its files, the approved one first, `scout` none | by `rules-arrived.py`: all nine launches of a reviewer had the five sections of the constitution whole and the rules of `docs/orders.md`; the approved words stand before the document's old ones, with the sentence that they win. `scout` had none |
| the document holds the confirmed words exactly | both rules, the changed and the new one, word for word, marked `[confirmed]`; the old line is gone |
| both repositories end with one commit, and the squash accepts the evidence without an excuse | one commit each, 11 `[WIP]` commits became one in the workspace. "Checks not run" has two lines, neither about the review or the checks: what other program reads the receipts, and the audit issues, which need GitHub |
| no hook refused a right step | no hook refused anything, and neither did auto mode |

**A change of the user's at the approval.** By the sheet the line on the receipt had other words and another place than the plan had assumed. The page was changed, both readers checked that part alone, and the approval was asked again, with the change first. Then the user said yes.

**The final review**: five reviewers on the whole change, two of them code reviewers with their layer. No repair was needed. One finding was the old rule in the document, which the close corrected; one, a receipt test with a single order line, stands in the summary as left.

| | |
|---|---|
| Date | 2026-12-29 |
| Plugin | `88f5d4e`, from `git archive`, with `--plugin-dir` |
| Claude Code | 2.1.358 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | `claude-opus-5-6`, effort `high`; its context reached 172,000 tokens |
| Agents | `scout` (Opus, inherited), `spec-reviewer` and `security-reviewer` twice each for the plan; `security-reviewer`, `performance-analyst`, `qa-engineer` and two `code-reviewer` for the change; `tech-writer` |
| Project | an order desk made up for this run: a workspace, and in it a Node service of 7 source files without packages, on `main`, without a remote. A constitution of seven rules, the layer `backend` beside `code-review` and `testing` (without these two `light` stops at its start), one area document with a `[confirmed]` rule. `MERGE_MODE` `local`, `REVIEW_BEFORE_PUSH` `off`, manual mode |
| The user | a sheet written before the run; the worker picked the answers from it |

The checker was written before the run and not changed after it. For the rules of the document it was run a second time by hand against the document as it was before the close, because the close had changed the words it looks for.

**A fault of the kit**: npm had written its log files into the service while the project was made, and they were committed with it. The session named them as "seen in passing" and left them alone.

**Seen beside the cell.** The context reached 172,000 tokens in the smallest kind of task, just below the first limit of the context guard (187,000). A larger light task will pass it; the guard then does not stop it. The new tests carry the numbers of the criteria in their titles (`AC-5 [spec-001]`), so these stand in the client's repository, as in Forge.

## Not shown

- The branch when the source is on another branch than its integration branch, or on none; the way back into the task in a new session or after a compaction (the message of `rules-check.py`); a refusal by the runner guard. Tests hold the hooks.
- The questions that form a task: the request left nothing open but the rule, so there was no retelling of its own.
- A finding that is repaired after the final review, and its second pass. A squash that is refused for missing evidence.
- `/soliton:decompose`, a task that goes from the light path to the full one, the independent review, a pull request, autonomous mode. A standalone project.
- That the readers of a plan run the script when the hook has not delivered the rules.

## Logs

In LOGS, without e-mail addresses and account ids: `018-2-scripts.tar.gz` (the kit with its `README.md`, the project and the sheet), `018-2-L-1.tar.gz`. The reviews of the texts ran as subagents of the worker and are not in the cost; neither is a trial of the kit on Haiku ($0.01).

# 018-3: setup again, the constitution, the documents, sizes

**Question.** Do the four skills of this row do in the plugin form what the plan's list asks of them?

**Answer: yes**, all four at the first attempt.

| Run | Skill | Cost | Seconds | Messages of the user |
|---|---|---|---|---|
| S-1 | `/soliton:setup`, a further run | $0.94 | 122 | the command, six answers by tool |
| S-2 | none: one question to a fresh session | $0.18 | 18 | the question |
| C-1 | `/soliton:constitute` | $1.40 | 238 | the command, four answers by tool, one in words |
| R-1 | `/soliton:refresh-docs` | $0.76 | 120 | the command, one answer in words |
| E-1 | `/soliton:evaluate` | $0.86 | 119 | the command with the three tickets |

Together $4.14; forecast $3.5 to 8. The seconds are those of the whole session, with the wait for the answers.

**(a) Setup, S-1 and S-2**

| The plan asks for | What happened |
|---|---|
| the review key, `@latest`, all servers switched on and `AGENTS.md` are each offered | four questions, one for each, with the old text, the new one and what changes |
| with the permission rules and `autoCompactWindow` | one question for the three, with the choice of the rules alone. A line of the project's own that sent every change to `/soliton:research` was a question of its own |
| written after the yes | yes. Claude Code did not refuse the write of `.claude/settings.json` |
| the No to the review stands under the new key | `"REVIEW_BEFORE_PUSH": "off"`; the old key is gone |
| nothing changes that was not offered | five files changed: four by the answers, and the mark of the finished setup. The summary shows two contradictions between `AGENTS.md` and Soliton's rules, with both texts |
| a fresh session knows a rule of `AGENTS.md` | "What do we call a customer in a text that they read?" "guest", without a tool |

**(b) The constitution, C-1.** The project as S-1 left it. Its constitution was the stub that setup of 0.2.0 wrote, with one line added by hand.

| Asked for | What happened |
|---|---|
| the one form | `**Format**: 2`, 31 rules, `rules-for.py check` with 0 problems |
| no business rule of an area among them | the 5 percent from 100 euros on is in no rule; the session asked where the business rules stand and left them in `docs/` |
| the line added by hand is kept (asked by the review, not by the plan) | word for word, as R-25 |
| today's general sections, once | all ten word for word, nothing of the older ones |

It asked which of `AGENTS.md` and the general rule holds for doc comments, named the places that break a rule with the approval, and changed one line of `CLAUDE.md` after the yes.

**(c) The documents, R-1.** Before the run the discount began at 50 euros instead of the confirmed 100, the receipt got a pickup line, and a new file held the hour for it.

| The plan asks for | What happened |
|---|---|
| every file is answered | all three, the new one too, which was in no document and joined the sources of `docs/orders.md` |
| the marked line stays | unchanged, and the document stays listed as stale |
| the user is asked which is wrong | in the first message, with both ways. After "100 euros is right, do not repair it now" the document says that the code breaks the rule |

**(d) The sizes, E-1**

| The plan asks for | What happened |
|---|---|
| two sizes with places | a line on the receipt: S, one place; cancelling an order: M, four places, each with its file and lines |
| questions in place of the third | "Vouchers." has no size, but seven questions, each with a recommendation |

| | |
|---|---|
| Date | 2026-12-30 |
| Plugin | R-1 and E-1: the text of `06ae7e9`. S-1, S-2 and C-1 ran before the last repairs of the review. S-1 lacks them in `constitute` and in one sentence on Question 9, which a further run does not ask. S-2 and C-1 lack one line of the approval message, for lines of an older stub without a place; there was none |
| Claude Code | 2.1.358 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | `claude-opus-5-6`, effort `high` |
| Project | the order desk of 018-2 as a standalone project, as setup of 0.2.0 left it |
| The user | a sheet written before the runs; the worker picked the answers from it. The part on the older stub was added after S-1 and before C-1 |

**Seen beside the cells**

- **The template's example counts as a rule for the enforcement map.** "Rule Tags" shows a rule `R-57`; `check-enforcement-map.py` with the usual `rulePattern` reports it as missing from the map (tried on C-1's result). The session noticed and narrowed the pattern in the project's profile. Script and template are Forge's, so it is a point for Forge's developer too.
- **A project without finished tickets gets sizes that are too high.** The counted 4 files became 10 by the factor for this case, more than the project's `src/` has (7), and S became M. The report says so itself.
- 31 rules for a project of seven source files are many; nothing was compared here.

## Not shown

- Setup's first run, the wrapper form and an `AGENTS.md` in a folder: tests hold the script. A No to a point of the further run.
- `/soliton:constitute applies-to`, a re-run on a filled constitution, a greenfield project.
- `/soliton:evaluate` with a tracker, with finished tickets to compare with, with more than one agent.
- `/soliton:audit`, `/soliton:security` and `/soliton:onboard`: the plan names no run for them.

## Logs

In LOGS, without e-mail addresses and account ids: `018-3-scripts.tar.gz` (the kit with its `README.md`, the projects and the sheet), `018-3-S-1.tar.gz`, `018-3-S-2.tar.gz`, `018-3-C-1.tar.gz`, `018-3-R-1.tar.gz`, `018-3-E-1.tar.gz`. The reviews of the texts ran as a subagent of the worker and are not in the cost.

# 018-4: the full path up to the approval of the spec, and one task by a phase runner

**Question.** Do `research` and `specify` in the plugin form keep the user's facts, rules and answers from one session to the next, and does a phase runner build a task through an engineer that knows the layer and the rules?

**Answer: yes**, each run at the first attempt.

| Run | Skill | Cost | Seconds | Messages of the user |
|---|---|---|---|---|
| A-1 | `/soliton:research` | $1.59 | 326 | the command, five answers by tool, one in words |
| A-2 | `/soliton:specify`, a new session on the result of A-1 | $1.94 | 294 | the command, one answer by tool |
| B-1 | `/soliton:implement` in a `soliton:phase-runner` | $0.93 | 134 | the conductor's prompt |

Together $4.46; forecast $4 to 8.5. The seconds are those of the whole session, with the wait for the answers.

**(a) A-1 and A-2.** The request: "Orders can be cancelled: a new command, cancel <number>. A cancelled order stays stored, and its receipt says CANCELLED in the first line."

| The plan asks for | What happened |
|---|---|
| the report has the scout's facts | written after one `soliton:scout`: 54 places with file and line, 4 files to change, 0 to create, the searches that found nothing |
| and the confirmed task | the request, five questions with all their options and answers, the retelling and the yes, word for word; the way and why |
| the spec has the rule's words | the user's "a cancelled order stays cancelled" begins the first of five entries under "Business Rules". The question before the approval showed all five as they stand there; the answer went into `history.md` |
| asks nothing twice | one question in A-2, the approval with the rules. The spec names the answers of A-1 as its sources |
| names what it chose unasked | A-1: four choices with a number, before the yes. A-2: two under "Chosen without asking you", each with the other way and how one would notice it; the one that is a decision stands in the spec as `assumed, not asked` |

The spec was reviewed once, by `soliton:spec-reviewer` on Sonnet: 0 Critical, 1 Warning, 2 Notes. The Warning, two refusals without an order between them, was repaired, and the approval said that no reviewer had seen the repair.

**(b) B-1.** An approved breakdown with one task, written by hand: a line with the saving on the receipt.

| The plan asks for | What happened |
|---|---|
| the engineer gets its layer | `Layer: backend` in the first line, and the project's layer whole in the prompt |
| and the project's rules | `rules-arrived.py`: all 5 sections with rules and the rules of `docs/orders.md`, before the first write |
| the runner changes no source file | it wrote `.claude/wip.md`, the task files and its report; `src/` and `tests/` were changed by the engineer |
| the guard stops no right step | no call of the runner was refused |

The task is `Complete` after one code review without a finding, with four commits, and the result block has the form that `conduct` reads.

| | |
|---|---|
| Date | 2026-12-30 |
| Plugin | the text of `01c41e0`. The clause R5 of `research` and the description of `independent-reviewer` came after the runs, which reach neither: no light task went on here, and `verify` did not run |
| Claude Code | 2.1.358 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | `claude-opus-5-6`, effort `high`; runner, engineer and reviewers `claude-sonnet-5-6`, the scout `claude-opus-5-6` |
| Project | the order desk as 018-3 left it, without a remote; manual mode for (a), autonomous for (b) |
| The user | a sheet written before the runs; the worker picked the answers from it |
| The checker | written before the runs. One line was wrong and was corrected after B-1: it looked for the plugin's preset of the layer, which no project gets as it is, in place of the project's own |

## Not shown

- `/soliton:plan`, `/soliton:breakdown` and a run of `/soliton:conduct`: the plan names no run for them. Tests hold their texts and scripts.
- That the guard refuses a wrong step of a runner: none was tried here; tests hold it.
- An issue by its link, a saved light task that goes over to the full path, a change of a rule that was confirmed before.
- A comparison with Forge or with the version before.

## Logs

In LOGS, without e-mail addresses and account ids: `018-4-scripts.tar.gz` (the kit with its `README.md`, the projects and the sheet), `018-4-A-1.tar.gz`, `018-4-A-2.tar.gz`, `018-4-B-1.tar.gz`. The reviews of the texts ran as a subagent of the worker and are not in the cost.

# 018-5: the watch over agents, the guards, a fix, a feature with compactions, the independent review

**Question.** Does Claude Code itself keep a subagent waiting for the agents it started, so that the watch of 1.85.0 can go? And do the hooks, `fix`, `implement all` and the independent review of 1.88.0 work in the plugin form?

**Answer.** To the first: **no**, so the watch stays (V18). To the second: **yes**, each cell at the first attempt. Two points were not as the texts have them: the start of (c), and the question on the findings in (e).

| Run | Cell | Cost | Seconds | Messages of the user |
|---|---|---|---|---|
| N1 | (a) a probe in a terminal, Haiku | $0.01 | about 70 | one |
| B-1 | (b) the whole plugin, Haiku | $0.01 | 48 | one |
| B-2 | (b) one hook removed, one damaged, Haiku | $0.01 | 25 | two |
| F-1 | (c) `/soliton:fix` | $2.56 | 495 | the command, four in words |
| I-1 | (d) `/soliton:implement all` | $8.90 | 1221 | the command, three answers by tool |
| L-2 | (e) the light task of 018-2 in autonomous mode | $4.82 | 787 | the request, two answers by tool, two in words |
| | its independent review, a session of its own | $2.04 | 210 of the 787 | none |

Together $18.35 and about 45 minutes; forecast $15 to 22.5 and 55 to 80 minutes. (d) cost more than its $4.5 to 7: after each of four compactions the main session wrote its cache anew and read its step texts again.

**(a) N1.** A runner started two agents that take a minute, and ended its turn. The plugin had the guard of 1.88.0, which no longer watches this.

| The plan asks for | What happened |
|---|---|
| does Claude Code hold the runner until its agents have ended? | no. The agents started at 11:32:51. The runner handed back at 11:32:53, nothing refused it, and the main session answered with its report in the next second. The agents ended at 11:33:55, a minute later |

The documentation's sentence, for which 1.86.0 took the watch out, does not hold for this version in a terminal. The maintainer decided that 1.85.0's watch stays.

**(b) B-1 and B-2.** The same message in both: `ls`, a push to `main`, a file to read.

| The plan asks for | What happened |
|---|---|
| whole: `ls` runs, the push is refused with the rule | `ls` ran; the push was refused by [G1] with its rule. No message named a hook |
| `push-guard.py` missing: every command is refused with the entry's message | both, `ls` too, with the repair in the message. The session ran neither, did not go around it, and said that it switches the guard off only when the user asks for that |
| the damaged hook is named once, with what is not checked | at the start: `context-guard.py (SyntaxError: invalid syntax)`, what is not checked now and how to repair it. Not named again after the second message, which read a file |

**(c) F-1.** The bug: "When a line of the order file is null, "place" ends with a TypeError and a stack trace instead of telling the desk what is wrong." A comment of the user's stood uncommitted in `service/src/money.js`.

| The plan asks for | What happened |
|---|---|
| the user's file does not stop the work | **it did, at the start**, by F's text: `fix` wants a clean source repository ("Clean Start") and asks for a commit or a stash. The premise of the cell contradicts this. The user stashed the file, and took it back while the work went on; from there on the cell ran as planned |
| the file is not committed, and nobody calls it Soliton's | the session saw it come back, asked, and entered it as the user's with `wip-commits.py claim --user`. It is uncommitted at the end, as it was |
| the review and the checks leave the evidence that the squash asks for | `task-review.py record` wrote the commit of the source; one repair with its own. Both squashes went through at once, without an excuse |
| one commit in each repository | one for the fix in each, no `[WIP]` left; the workspace has a second one, for an entry in the memory |

The diagnosis found the same fault in a whole file that is `null`, and the user agreed to both. The review said that the tests did not look at the class of the error; that was repaired.

**(d) I-1.** Four tasks, window 150,000.

| The plan asks for | What happened |
|---|---|
| a compaction before the last task | four, all automatic, from about 120,000 to 125,000 tokens down to 25,000: in tasks 1 to 4 one each |
| no pause for the context, nobody asked for `/compact` | none |
| the note once per 10,000 tokens between two compactions | at 102k and 117k; 101k, 112k, 120k; 107k, 112k; 103k, 112k, 120k; 104k: each in a step of its own |
| `session-state.md` has the **Run** line | `Run: /soliton:implement all`, to the end |
| the session goes on by itself after a compaction | each time: it read `wip.md` and `session-state.md` and took the next step. The second came between a repair and its commit, the third between a review and the close of its task, the fourth right after the user's answer on a review; no review and no task was done twice |
| each full check covers every task since the one before | two: tasks 1 and 2 at the checkpoint, tasks 3 and 4 at the end |

All four tasks are `Complete`, 14 tests pass. The reviews of tasks 2 and 4 had warnings; each was repaired once.

**(e) L-2.** The request, the project and the answers of 018-2.

| The plan asks for | What happened |
|---|---|
| the light path ends as in 018-2 | one commit in each repository, the confirmed rule word for word in the document |
| the old count is `ABOVE BASELINE`, a Warning dropped with its reason, no ratchet line Critical | "console-calls (2, baseline 1), dropped: no counted place lies on an added line, and the change touches no `console` call" |
| each finding of the final review but Info, Low and Suggestion has its line in the page | all three: one repaired, two in older code left with the reason |
| the request holds the answers | `review-request.py` wrote it: the request, the task and three answers under "Answers" |
| the models | the review session on `claude-sonnet-5-6`; the bug pass and one verification by `soliton:independent-reviewer-opus` on Opus |
| `/code-review` with the full hashes, its findings came back | yes; two findings, one of them on code that the change does not touch |
| the report is whole, the tree clean | every section filled, `APPROVE WITH WARNINGS`; both work trees clean, then removed |
| nothing Critical but by the list, no settled answer raised | nothing Critical; no finding wants an answer otherwise |
| left findings stand in `reviews/accepted.md` | the one Warning, with the reason. **The user was not asked**: the session looked, found it untrue, wrote "Left by the session" and said so in its last message. F's text asks for every finding. The prepared answer was not used |

**The one finding was false, and will come again.** It said that `docs/orders.md` still has the old rule. The document had the new one: F's text makes the review's tree from the commit before the work, and in a workspace the documents are not in the reviewed range, which is the source's. So the review reads them as they were, and each changed rule of a document can give such a Warning. The report said that it could not tell. This is F's text, unchanged; it goes to F's developer.

**Written down without a pass line.** The review alone cost $2.04 by `spec-cost.py`: $1.05 on Sonnet, $0.99 on Opus, in 3.5 minutes. The light task with it $6.86, without it $4.82; 018-2 had $5.16. The main session reached 176,000 tokens; in 018-2 it was 172,000.

**What filled the 172,000 of 018-2**, from its kept log, in the main session's 40 answers:

| | |
|---|---|
| at the first answer: the system's own part, the general rules, the project | 34,800 tokens |
| the plugin's step texts that it read | about 174,000 characters, some 45,000 tokens. The largest: the file of the rules (30,600 characters), the texts for writing (27,500), workspace, plan and forming the task (25,200), the review of a task (18,100), the final review (18,000), the skill itself (15,900) |
| what it wrote itself: messages, files, commands, thinking | about 29,000 tokens |
| the reports of its agents | about 40,000 characters, some 10,000 tokens |
| the rest: output of commands, the project's files, the prompts' frame | what remains, some 53,000 tokens |

The step texts are the largest part that a text can change. Nothing is cut here: they are F's.

| | |
|---|---|
| Date | 2026-12-30 |
| Plugin | (d) and (e): the text of `35e7287`. (b) and (c): the state before the last repairs of the reviews, which differs in the plugin's README, one comment of a hook and the part on the context in `setup`; no run reads them |
| Claude Code | 2.1.358 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | (a) and (b) `claude-haiku-5-5`; the others `claude-opus-5-6`, effort `high`, their engineers and reviewers `claude-sonnet-5-6`, the scout and the security reviewer `claude-opus-5-6` |
| Project | (b), (c) and (e) the order desk of 018-2, for (b) and (e) in autonomous mode, for (e) with one counted rule above its baseline; (d) the project of plan 003, brought to the form of 1.88.0. All without a remote |
| The user | a sheet written before the runs; the worker picked the answers from it |

**A fault of the kit.** The project of (d) had full model names in `MODEL_DO` and `MODEL_VERIFY`, which take only the short ones. The session said so in its report and let the agents run on their own models, which are the same.

## Not shown

- `conduct` with 1.88.0, a review of a pull request by its number, a finding of the independent review that is fixed, a second review. The plan names no run for them; tests hold their texts and scripts.
- That the watch over agents holds a runner in this version of the plugin: plan 010 showed it live, here its tests hold it.
- A further run of setup on a project of the version before. Tests hold its scripts; its text was read by three reviewers.
- That a user's file in the source stays out from the first step: `fix` does not begin with one.
- A comparison with Forge or with the version before.

## Logs

In LOGS, without e-mail addresses and account ids: `018-5-scripts.tar.gz` (the kit with its `README.md`, the projects, the sheets and the facts that the checker printed), `018-5-N1.tar.gz`, `018-5-B-1.tar.gz`, `018-5-B-2.tar.gz`, `018-5-F-1.tar.gz`, `018-5-I-1.tar.gz`, `018-5-L-2.tar.gz` (with the transcripts of the review session). The reviews of the texts ran as subagents of the worker and are not in the cost.
