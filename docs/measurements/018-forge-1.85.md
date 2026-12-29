# 018: from Forge 1.81.2 to 1.85.0, the small runs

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
