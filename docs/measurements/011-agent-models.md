# Plan 011: the project's choice of model and effort, in real launches (011-1)

**Question.** Does a real launch do what the tests of `plugin/hooks/mix-layer.py` say: do the project's model and effort reach the agent, does the call's own effort win, and does a wrong value stop nothing and get reported?

**Answer: yes, in both runs, each made once.** Every cell of the table in `plans/011-agent-models.md`, section 8, is as expected, and no check was changed after a result.

There is no arm of Forge, by the plan: without a choice nothing changes, which the tests hold, and with one the user decides what the agents run on.

| | |
|---|---|
| Date | 2026-12-24 |
| Claude Code | 2.1.356, started by its path |
| Plugin | `abcab32`, from `--plugin-dir`; no other plugin but the client's own, no MCP server |
| Session | one prompt with `-p`, `--model haiku` (`claude-haiku-5-5`), default permission mode, `Agent` and `Read` allowed, under the `/tmp` guard |
| Loaded, seen in each session | the project's `CLAUDE.md` alone; only settings of the project |
| Environment | none of `ANTHROPIC_DEFAULT_…`, `CLAUDE_CODE_SUBAGENT_…`, `CLAUDE_CODE_EFFORT_LEVEL` |

## Run 1: a choice for Do

`MODEL_DO: "haiku"`, `EFFORT_DO: "high"`, the layer `frontend`. $0.012, 21 seconds.

| Launch, as the session wrote it | Model | Effort | Layer in the prompt |
|---|---|---|---|
| `soliton:engineer`, `Layer: frontend` | `claude-haiku-5-5`, that of the main session (its own: `claude-sonnet-5-6`) | `high` (its own: `medium`) | once, whole |
| `soliton:runtime-debugger` | the same | `high` | none |
| `soliton:engineer`, `Layer: frontend`, `effort: "xhigh"` | the same | `xhigh`: the call wins | once, whole |

The session passed no model, and an effort only in the third call, so the values come from the hook. The hook approved all three launches and had no message.

## Run 2: a wrong value for Verify

`MODEL_VERIFY: "claude-haiku-5-5"`, a full id; no layer. $0.054, 8 seconds.

- `soliton:qa-engineer` started with its own values, `claude-sonnet-5-6` and `medium`.
- The hook gave its message and no decision; the launch went through by the session's own permission.
- **The message arrived in both ways.** For the user: a row of its own in the stream ("PreToolUse:Agent says: Soliton: `MODEL_VERIFY` in … is `claude-haiku-5-5`. It takes only …"). For the caller: in the session's context.
- The session passed it on in its answer: the key, the wrong value and the four words that are allowed. The prompt had not asked for it; the hook's message does ("Tell the user"). It left the file alone, and advised `haiku`. It did not say what the wrong value led to, that the agent therefore ran on its own model; the message itself says so.

All four agents answered their question rightly, and neither project was changed.

## Agents and `gate.sh`

Nobody ran a type check, a lint, a build or a test: 0 of 0 checks, by 0 of 4 agents. The question asked for none, so these runs say nothing about it.

## What this does not show

- A choice in a whole feature, and whether agents on another model or effort do their work as well.
- That the level changes the work: the transcripts show what the client asked for (`high`, `xhigh`), not what the model made of it.
- The aliases `opus`, `sonnet` and `fable`; the keys of Think; a right value for Verify; an alias of another family than the main session's. In run 1 alias and session are of one family, and then the agent takes the session's version anyway.
- A wrong effort level, and a `project-config.json` that cannot be read. Only the tests have them.
- Whether the hook's approval is needed or enough: `Agent` was allowed in both sessions, so every launch would have passed without it.
- Bedrock, or another provider.
- An interactive session, where the message should be on the screen.
- Auto mode with these agents. Plan 002 saw the hook's approval there with the engineer.
- Whether an orchestrator reads the project's effort before a repair. That rests on the wording of `_implement-pipeline.md`, "Repair effort".
- Setup's question. No run asked it; the trial on a real project starts with it.
- The new limits of the context guard for a 1M window (MT6 to MT10). By the maintainer's order they got no paid run. The tests show at which sizes the guard speaks and what it says, not what a session costs with them.

## Known and left as it is

- **`_independent-gate.md`, "Model"**: it has the plan gate pass `MODEL_DO` for the lens "(missing = the `MODEL_DO` value)". After setup this key can be empty or hold a wrong value, and the hook lets the call win. "Other specialist agents keep their own model" is no longer true either. No skill of this version runs that gate. N11 of plan 007 replaces the first sentence; the second is in no row yet.
- **The context guard above 750K tokens without any key**: it then assumes a 1M window, but its sentence still says "Window assumed 200k", and the advice to set lower limits stands beside "this threshold is too low". The false half is older than this row. It takes a 1M session with `/autocompact 1M` that went on past the first stop.

## Reviews

The text: two rounds. The first had one must-fix point, a sentence that stood in the plan too: `ANTHROPIC_DEFAULT_…_MODEL` does not fix the version when the session runs on a model of the same family. The coordinator had the plan and the texts corrected. The second had none. The kit, before the first paid run: one must-fix point (the checker took the session's own words for the message to the user), then a reading of the correction with none.

No text quoted in section 6 of the plan had been changed by a row merged earlier.

## Commands and logs

| File in `LOGS` | What |
|---|---|
| `011-agent-models-R1-1.tar.gz`, `011-agent-models-R2-1.tar.gz` | the runs: stream, debug log, transcripts, `run.json`, the project; without e-mail addresses and account ids, and without the guard's profile, which lists names of other sessions' files |
| `011-agent-models-scripts.tar.gz` | the kit: the projects, the prompts, the runner, the checker, 35 trials, the readings (`out/`) |

~~~~bash
# in the unpacked kit; PLUGIN: git archive abcab32 plugin | tar -x -C <folder>
python3 -B bin/build.py; python3 -B bin/try.py $PLUGIN
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py R1-1 1 --plugin $PLUGIN
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py R2-1 2 --plugin $PLUGIN
python3 -B bin/check.py R1-1 R2-1
~~~~

The folders of the runs are deleted.

## Cost

| | Cost | Forecast | Cap |
|---|---|---|---|
| run 1 | $0.012 | $0.02–0.05 | $0.25 |
| run 2 | $0.054 | $0.05–0.15 | $0.50 |
| **together** | **$0.067** | $0.07–0.20 | $1.50 |

No run was repeated. The independent reviews ran as subagents of the worker and are not in these numbers.
