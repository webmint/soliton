# 017: from Forge 1.73.1 to 1.81.0, the small runs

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
