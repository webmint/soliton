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
