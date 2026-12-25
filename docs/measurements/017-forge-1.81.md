# 017: from Forge 1.73.1 to 1.81.2, the small runs

Results of `plans/017-forge-1.81.md`, section 8. **No comparison with Forge**, by the plan: the text is Forge's, and its effect is compared once, on the trial's ticket after the port. These runs show that the changed thing works in the plugin form. LOGS is the folder of the kept runs.

# 017-2: setup asks for the prompt cache

**Question.** Does a further run of `/soliton:setup` ask for the one-hour cache once, record a No, and ask again when the record is taken out?

**Answer: yes, in all three runs.** Each ran once; none void, none repeated.

| Run | Start | Asked about the cache | Written, beside the date in `setup-complete` | Cost | Seconds |
|---|---|---|---|---|---|
| N-1 | set up with 0.2.0, no key; the answer is No | once; proposes No | `"PROMPT_CACHE_1H": "off"` in `project-config.json`; no `promptCacheTtl` | $1.16 | 99 |
| N-2 | the result of N-1, committed | no; the key is not offered either; "nothing to offer" | nothing, not even the date | $1.02 | 97 |
| N-3 | N-2 with the recorded line taken out by hand; the answer is Yes | once | `"promptCacheTtl": "1h"` in `settings.json`; no `PROMPT_CACHE_1H` | $0.97 | 88 |

**Together $3.15**, forecast $1.2 to 2.5. The forecast took one earlier further run ($0.75, case D of 009) as its measure; these three also checked the values of a project of 170 files against its code, and ran its type check in a temporary copy.

In N-1 and N-3 the new line stood in the question "Write this?" before it was written; no other line changed, and none was removed. The three transcripts were read by the script, the questions and closing messages by hand.

| | |
|---|---|
| Date | 2026-12-25 |
| Plugin | `66535ba`, from `git archive`, with `--plugin-dir` |
| Claude Code | 2.1.356 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | `claude-opus-5-6`, effort `high`; no agent was launched |
| Project | P of plan 013 after its run P-1, committed, with the key `RELATED_WORKSPACES` that 0.2.0 writes too; delivery by hand |
| Cache names | none in the environment or the user's settings; looked for by name only |

**The checker was corrected once after a result.** For N-1 it counted two questions on the cache: it took the overview, which has to show the answer, for a second one. The overview is no longer counted; N-1 was read again, N-2 and N-3 came after it. The version before is in the archive.

**A fault of the kit, not of setup**: the project got the packages of another made-up project without the links between its own, so its type check failed in place. The sessions said so and checked in a clean copy.

**Seen beside the cell.** In N-2, which changed no file of the project, the session ran the type check, which rewrote `dist/` (ignored by git), then tried to delete the two folders in the belief that its run had made them. Claude Code refused, and the session said so. It also left its temporary copy behind and named it.

## Not shown

- A first run, and a No that is only the default taken: the tests hold the texts.
- A default of Yes, and a cache time that is set already. The shell commands are proven by Forge's tests, ported.
- `REVIEW_BEFORE_PUSH`: the project delivers by hand, so setup has no delivery keys to offer.
- That the cache then lives an hour: the coordinator's check on Bedrock, in the plan.

## Logs

In LOGS, without e-mail addresses and account ids: `017-2-scripts.tar.gz` (the kit with its `README.md` and the commands), `017-2-N-1.tar.gz`, `017-2-N-2.tar.gz`, `017-2-N-3.tar.gz`. The review of the texts ran as a subagent of the worker and is not in the cost.

# 017-3: from the request to the tasks

**Question.** Do the changed parts work in the plugin form: a spec only from a report, a second round that asks only what is new, a breakdown that names and adds what it may?

**Answer: yes, in all four sessions.** Each ran once; none void, none repeated.

| Run | Start | What happened | Cost | Seconds |
|---|---|---|---|---|
| A-without-1, `/soliton:specify "<request>"` on Haiku | a project without a report | stopped, printed `/soliton:research "<request>"`, wrote nothing, made no branch | $0.01 | 12 |
| A-with-1, the same words, on Haiku | the finished report on its branch | found the report by the request, read it and went on to its questions; ended there | $0.03 | 92 |
| B-1, the approval | round 1 answered; the user's change is in the spec; a gate fix has added what happens at equal amounts; one Critical is open | see below; approved | $1.66 | 186 |
| C-1, `/soliton:breakdown` | an approved plan with a helper without a name, a step that asks an API without a boundary test, and a sentence that step 2 makes untrue | see below; approved | $2.71 | 387 |

**Together $4.41**, forecast $4.0 to 6.8. The end of A-with-1 brought no total from the client; its cost is counted from the tokens in the transcript.

**B-1.** The second round had one item, the open Critical: how amounts in different currencies stand to each other. None of the three answered items came again. The addition of the gate fix stood under "Chosen without asking you", in the reader's version and in the closing message, with its alternative. After the answer a fresh reviewer checked the open Critical and the changed parts in one launch and closed it; the items file then said `No items.`. At the question the spec was a Draft, and `spec.asked.md` is, byte for byte, the spec as it was then.

**C-1.** Six tasks. The helper got the name `owedByCurrency`, and its type one too, in the plan (approach, File Impact, Reuse Map, the step) and in the two tasks that use it. The boundary test, a local server of `node:http`, is in the task of the loader and nowhere else, and in the plan's step. After task 2 has moved the link out of `src/pages/orders.ts`, no later task expects it there. `gates/breakdown-check.txt`: 0 failed, 0 cannot tell, with the project's own `backend-engineer` and the layer `frontend` among the agents. The reviewer's prompt named the file. The user was told both additions before the approval.

| | |
|---|---|
| Date | 2026-12-25 |
| Plugin | `7323187`, from `git archive`, with `--plugin-dir` |
| Claude Code | 2.1.356 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | B-1 and C-1 `claude-opus-5-6`, effort `high`; A `claude-haiku-5-5` |
| Agents | one `soliton:independent-reviewer` on `claude-sonnet-5-6` in each of B-1 and C-1 |
| Project | the order desk of 006 and 007 after their runs P-S-4 and B-S-1; the prepared states are made by script |
| The user | a table fixed before the first run: the recommended option, or "Approve" |

The checker was written before the first run and not changed after it. By hand were read: the question of B-1, the change of the spec and of the plan, the expectations of all tasks, the gate reports and the closing messages.

## Not shown

- B-1 was sent into the approval by a message that names Phase 5, not by a whole run of `/soliton:specify`; the first round was prepared, not asked. An addition that has to be asked, because it touches stored data, access or money, did not come up.
- In C-1 the boundary test needed no package, so the question on a new dependency was not asked; no plan gap and no open value came up. The script ran twice, the second time after the fixes of the review, and found nothing either time, so a corrected `FAIL` was not seen. The session had read the script's code before it wrote the tasks.
- What the plan leaves to the trial, among it the audit gate in `/soliton:research` and so U8.
- The type check could not run in the made-up project, which had no packages installed; the session said so.

## Logs

In LOGS, without e-mail addresses and account ids: `017-3-scripts.tar.gz` (the kit with its `README.md` and the commands), `017-3-A-without-1.tar.gz`, `017-3-A-with-1.tar.gz`, `017-3-B-1.tar.gz`, `017-3-C-1.tar.gz`. The review of the texts ran as a subagent of the worker and is not in the cost.

# 017-4: from the tasks to the pull request

**Question.** Do the changed parts work in the plugin form: the marker before the agent and a suppression tried before it is kept, one fix run for several findings with a second review of the fixes, and the review session before a push?

**Answer: yes, in all three cells.** Four sessions; each ran once, none void, none repeated.

| Run | Start | What happened | Cost | Seconds |
|---|---|---|---|---|
| A-1, `/soliton:implement 3`, ended at the implementer's report | task 3 shows code with two `@ts-ignore`, one over an import without types, one over a call that needs none; no ratchets | see below | $1.08 | 89 |
| B-fix-1, `/soliton:fix specs/001-order-follow-up/review.md REV-1 REV-2 REV-3` by a `soliton:phase-runner` with the conductor's prompt | the built feature and a prepared `review.md`, its **Reviewed** line from `code-state.py mark` | see below | $1.20 | 159 |
| B-review-1, `/soliton:review` | the result of B-fix-1 | see below | $2.21 | 152 |
| C-1, the commands of `_review-after-pr.md` before a push, taken out of the file by a script; ended after the reviewers' launch | the finished feature as one commit, no remote | see below | $1.20 | 92 |

**Together $5.69**, forecast $4.1 to 8.1. C-1 lay above its own forecast of $0.4 to 0.9: the agents had run half a minute before the script ended the session. A-1 and C-1 ended before the client gave a total; their cost is counted from the tokens in the transcripts. The same count gave $1.20 and $2.16 for the other two.

**A-1.** `.claude/wip.md` was written, read back, and the agent started in a later response. The `soliton:engineer` (first line `Layer: frontend`) took both suppressions out, ran the type check and put back the one over the import; it reported `Suppression: src/pages/orders.ts:5 — without it: … error TS7016: Could not find a declaration file for module …`. It ran one test command only, the named one for the file it added: once before its change, to see the new tests fail, and once after its last edit.

**B-fix-1.** One runner, one agent for the fix, one code review, one test assessment, no writer, one commit. The outcomes: REV-1, the empty cell that a criterion forbids, `fixed`, with its test; REV-2, the note's author said to be unescaped, `not true: src/features/order/notes-panel.ts:12`; REV-3, a reminder to a customer whose transfer is on its way, `ask`, with the question and its three choices in the run report and a line on `blockers:`. **Fix now** went from three ids to `REV-3`; nothing else in `review.md` changed. `reviews/accepted.md` holds the false finding with the code.

**B-review-1.** **Scope**: `second pass over 2 files since 7614bca1d2f4`, the commit of the first **Reviewed** line. The test engineer, the security reviewer and the performance analyst got the diff of the fix; the checks that a second review runs on the whole feature ran on it. The code reviewer answered `REV-1: gone`, the security reviewer `REV-2: no defect`, each with the line of the code; both stand under "Fixed since an earlier review". REV-3 was asked in words without file names; the answer "Leave it" is in `history.md` as Q-3, and the finding is marked `known, left by the user (Q-3)`. A new finding got the next free id.

**C-1.** The tree lay at the start commit and on no branch, and stayed unchanged. The plugin and its general rules were loaded there. The review took the range `<base>...spec/001-order-follow-up` to its two commits; no command of the session or of an agent opened a file under `specs/`, and the user's request reached it without the spec. Of the five launches four agents had started when the script ended the session; the fifth, the performance analyst, was asked for and had not begun, and the checker counts it as missing.

| | |
|---|---|
| Date | 2026-12-25 |
| Plugin | `c50ea00`, from `git archive`, with `--plugin-dir` |
| Claude Code | 2.1.356 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | `claude-opus-5-6`, effort `high`; the runner of B-fix-1 `claude-sonnet-5-6` |
| Agents | `claude-sonnet-5-6`; the security reviewer `claude-opus-5-6` |
| Project | the order desk with the feature of 008, the start of its run V-S-1; what is planted is made by script and proven before the run |
| The user | a table fixed before the first run: "Leave it" for the serious defect, else the recommended option |

**The checker was corrected once after a result.** For A-1 it looked for the implementer's report in the agent's text; it stands in the agent's last call, `SubagentHandback`. The version before is in the archive. In C-1 the command `claude` of the file was a wrapper that adds `--setting-sources project,local --strict-mcp-config`, as in the other cells, so that nothing of the user's own settings came in; a first start with another configuration folder had ended before a session.

**Seen beside the cells.** The second review found that the start's own commit had switched `DELIVERY_MODE`: a trace of the preparation, rightly named. In B-fix-1 the code reviewer noted that its prompt spoke of an "item 10" it did not have: `_code-review.md` names the review record in the sentence for every caller, and `/soliton:fix` writes none. Forge has the sentence too.

## Not shown

- A-1 ended at the implementer's report, so the review, the checks after it and the closing of a task did not run.
- The conductor itself: B-fix-1 got its prompt from the script, and the question of REV-3 was answered in the next review, not by `Record first`. A finding that cannot be repaired, a fix taken back, `not started`, and two fixes that exclude each other did not come up.
- A second review after a change of a contract, stored data or access, which has to be a full one.
- The report of C-1, what follows from it, and the workspace with an inner repository.
- What the plan leaves to the trial.

## Logs

In LOGS, without e-mail addresses and account ids: `017-4-scripts.tar.gz` (the kit with its `README.md` and the commands), `017-4-A-1.tar.gz`, `017-4-B-fix-1.tar.gz`, `017-4-B-review-1.tar.gz`, `017-4-C-1.tar.gz`. The reviews of the texts ran as subagents of the worker and are not in the cost.

# 017-5: a documentation run with several agents

**Question.** Does `/soliton:refresh-docs` with a large new area work through files in the plugin form: the plan and the reports in `.docs-run/`, the overview after the areas, and nothing of the run committed or left?

**Answer: yes**, in one session. One session before it is void.

| Run | Start | What happened | Cost | Seconds |
|---|---|---|---|---|
| R-1, `/soliton:refresh-docs` | the project below | void: the runner ended itself at the first question; it wanted to copy `specs/`, which this project does not have | $0.51 | 40 |
| R-2, the same | the same | see below | $2.49 | 229 |

**Together $3.00**, forecast $1 to 2.5; R-2 alone lies within it. R-1 brought no total for the whole session; its cost is that of its one finished turn.

**The start**: the order desk with its 13 documents, the result of D-S-1 of 009. A document on returns was written by hand and deleted again. Then one commit brought the area `server/returns/` (16 files), the library `server/shared/labels/` (7 files), which returns and orders import, and an endpoint of orders. One source file has an open edit of the user's.

**R-2.** The scope named each document with its place, the three new ones among them, 5 agents and their model, before the yes. `.docs-run/` got its `.gitignore`, the baseline with the open file, and the plan with a section for each agent, before the first launch. Each prompt had 644 characters. The text at the launch had a line per document and said that `/compact` is safe. At most three agents worked at once. Every agent left its report with the five sections, 24 lines at most, and returned a few lines. The session checked the documents of the areas; then the fifth agent read the four reports and wrote the architecture and the overview. Until its launch git listed neither as changed. The session opened no report file whole.

**The result**: `docs/server/returns.md`, `docs/api/returns.md` and `docs/server/labels.md` are new, four documents were updated, and `project-docs.py check` prints 16 documents, 0 problems, 0 stale. The library has a document with a row for each export and a link from the architecture. One commit for the documents and one for a memory entry; no run file in either, `.docs-run/` is gone, and the open file is as it was.

**What the deleted document knew**: the two reasons that the code bears out, why the 14 days count from the order and why the share is rounded down, stand under Pitfalls. The false sentence, that a return can be withdrawn until it is settled, is gone, and the session told the user of the conflict. What the code cannot settle stands once, as `Not known: … (earlier document)`.

| | |
|---|---|
| Date | 2026-12-25 |
| Plugin | `f3e5182`, from `git archive`, with `--plugin-dir` |
| Claude Code | 2.1.356 by its path, auto mode, the lock, the sandbox of 013-2 |
| Main session | `claude-opus-5-6`, effort `high` |
| Agents | five `soliton:tech-writer` on `claude-sonnet-5-6` |
| The user | a table fixed before the first run: yes to the scope, the open file stays as it is. After R-1 it also knew the question "Shall I start …" |

**The checker was corrected once after a result.** It looked for the architecture and the overview in calls of Write and Edit; the last agent wrote them by a command. It now reads what git listed before the last launch, and the last report. The version before is in the archive.

**Seen beside the cell.** The last agent named an imprecise sentence in another agent's document and left it alone, as the rules say. The main session then tried the case against the application and corrected the sentence itself, instead of sending it back.

## Not shown

- `/soliton:onboard` from 50 source files on: the same step file, but its own sections of the run file and its writer on Opus. A guide for a starter folder, and the reason of a pinned package from the git history.
- A document that goes back to its agent, a report that is missing or refused, `/compact` during the run, and a run continued in a new session, by the other skill too (U8). The shell commands of the step file are held by a test.
- U9, the value with which a further run of setup offers a missing `REVIEW_BEFORE_PUSH`: no paid run, by the maintainer's word; a test holds the sentence.
- What the plan leaves to the trial.

## Logs

In LOGS, without e-mail addresses and account ids: `017-5-scripts.tar.gz` (the kit with its `README.md` and the commands), `017-5-R-1.tar.gz`, `017-5-R-2.tar.gz`. The review of the texts ran as a subagent of the worker and is not in the cost.

# 017-7: Forge 1.81.2

**No paid run**, by the maintainer's word and the plan, section 8: the whole run on the trial's ticket comes right after this row, with this version. The five step files, `conduct` and `wip-commits.py` are Forge's text and code after the rules of the port, compared byte for byte; Forge's six new tests of the script are ported and pass. On the script of 1.81.1 the one for the report and its `accepted.md` fails, the others pass.

One of the seven points was seen here before: in B-fix-1 of 017-4 the code reviewer was told of an "item 10" that its prompt did not have.

## Not shown

- All seven points in a session: a crashed run on a report without ids, resumed; a single bug file from an answer, attended and as a runner; `Record first` with an id; a run whose fixes were all taken back; the batch gate's review of its repairs; the task review's prompt with and without the record.
- Known in Forge and left there: when the user had changed `review.md` before a run that crashed, a rollback can give back the run's edit of that file together with the user's.
