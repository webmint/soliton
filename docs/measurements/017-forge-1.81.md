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
