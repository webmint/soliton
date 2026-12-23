# Plan 011: the project's choice of model and effort for Soliton's agents

Ordered by the maintainer on 2026-12-23. Forge let the user choose a model for three groups of agents, and the effort stood in agent files that belonged to the project. Plan 009 dropped both (section 5, the row on Forge's lines 201–219, and point 4 of "Settled here"), which is a loss against Forge. This plan supersedes that point, the sentence on the `MODEL_…` keys in plan 009, "What is held back", and point 2 of "Settled here" in plan 010, by which a project cannot choose the model of a phase. Written against `main` at `e6b8ff7`.

**Decided by the maintainer, not reopened here**: the choice of model and the choice of effort come back; for Forge's three tiers, Think, Do and Verify, and for no single layer; asked by setup and kept in the project, so an update of the plugin never touches them; before the trial on a real project.

"P…" is a rule of plan 003, section 5; "SW…", "S…" and "H…" are plan 009's, "PL…" plan 005's and its followers', "case …" is plan 002, section 5.

## 1. Goal

`/soliton:setup` asks which model and which effort each tier of agents gets. The default is what Soliton ships, and with it nothing changes. A choice stands in `.claude/project-config.json`, holds for everyone who works in the repository, and takes effect at the next launch. A project whose provider or budget does not fit Soliton's own models no longer has to live with them.

## 2. Source

| What | From (`reference/forge-1.73.1/`) |
|---|---|
| the tiers, their agents and the question | `.claude/commands/frg/setup-wizard.md`, lines 201–216; `docs/agents.md`, "Model tiers" |
| the keys `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY` | the same, lines 509–511 |
| the tier of each agent, its default effort | the frontmatter of `.claude/templates/agents/*.template.md` |
| which models the writer of `onboard`, the architect lens and the conductor's runners get | `.claude/commands/frg/onboard.md`, line 50; `_independent-gate.md`, "Model"; `frg/conduct.md`, "Phases" |
| the keys `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY` | none: **an invention**. In Forge a project edited the `effort:` line of an agent; an agent of the plugin has no line that a project may edit |
| the hook that sets both at the launch, and what it says about a wrong value | none: **an invention**, forced by the plugin form. In Forge the wizard wrote the model into the agent's file |

**What the platform does.** From the coordinator's probe (Claude Code 2.1.356, 2026-12-23, $0.01): a plugin's `PreToolUse` hook may set `model` and `effort` through `updatedInput`, and both then win over the agent's frontmatter. `model` takes only the aliases `sonnet`, `opus`, `haiku` and `fable`; with a full id the launch fails. From the docs (`sub-agents`, `model-config`, `hooks`, read 2026-12-23): the levels are `low`, `medium`, `high`, `xhigh` and `max`; a level that a model does not have falls back to the next lower one it has; `CLAUDE_CODE_EFFORT_LEVEL` goes before every other effort; while `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is on, no model can be passed at a launch.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 011-1 | The keys, the hook, setup's question, the repair effort, the documentation, the tests; then the two runs (sections 4 to 8) | behaviour | 009-8 | claude-opus-5-6 / high | merged |

- **One row**: the hook without the question is of no use, and the question without the hook has no effect.
- **When**: after 009-8 and before the trial. As a behaviour row it runs beside no other behaviour row; mechanical rows may run beside it. The rows still open in plans 006, 007, 008 and 010 may be merged before or after it, and none of them waits for it (section 4, "Agents that come later").
- **For a row that is measured after it on a frozen project of Forge's**: such a project has `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` in its `project-config.json`, with full ids. The hook would report them as wrong at every launch, in one arm only. So the row takes the three keys out of arm S and says so in its result file; the coordinator puts this into the row's spec.
- **Where a row merged earlier has changed a text quoted in section 6**, the merged form holds, and the result names the difference.
- **It writes** `plugin/hooks/mix-layer.py`; `plugin/skills/setup/SKILL.md`; `plugin/lib/_implement-pipeline.md`, `_autonomous-mode.md`; `plugin/README.md`; `CHANGELOG.md`; `tests/test_mix_layer.py`, `test_port_setup.py`, `test_port_lib.py`, `test_port_autonomous_texts.py`, `test_repo.py`; `docs/measurements/011-agent-models.md`. The version stays: raising it is the maintainer's pull request (plan 009, section 8).
- The hook's messages, setup's question and the two sentences on repairs are instruction text and get the independent review of the worker role.
- **Added on 2026-12-24 by the maintainer's order: the limits of the context guard for a 1M window**, MT6 to MT10 in section 6. It has nothing to do with models; it is in this row because the row changes the same question of setup. No paid run is made for it. For it the row also writes `plugin/lib/_session-flow.md`, `plugin/hooks/context-guard.py`, `tests/test_general_rules.py`, `tests/test_context_guard.py`, `tests/test_port_scripts.py`, and a note at SW7 in `plans/009-setup.md`.

## 4. The keys, and which agent follows which

Six keys in `.claude/project-config.json`, each a string: `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY` with an alias, `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY` with a level. White space around a value and upper case do not matter, as with `DELIVERY_MODE`. A key that is missing, `null` or empty means: the agent's own frontmatter. So a project that chose nothing keeps exactly what it has today, and each key works without the others.

| Agent | Model from | Effort from | Why |
|---|---|---|---|
| `architect`, `security-reviewer` | `MODEL_THINK` | `EFFORT_THINK` | Forge's Think tier; `api-designer` is not ported |
| `engineer`, `runtime-debugger`, `performance-analyst` | `MODEL_DO` | `EFFORT_DO` | Forge's Do tier; the engineer stands for its six engineers; `design-auditor` is not ported |
| `code-reviewer`, `qa-engineer`, `ac-verifier` | `MODEL_VERIFY` | `EFFORT_VERIFY` | Forge's Verify tier |
| `architect-lens` | `MODEL_DO` | `EFFORT_THINK` | in Forge the lens is the architect, with its effort, on `MODEL_ARCHITECT_LENS`, which is `MODEL_DO` when missing. That fourth key does not come back: the maintainer ordered three tiers, and Forge's wizard never asked for it |
| `tech-writer-opus` | `MODEL_THINK` | — | Forge's `onboard` passes the writer the Think model and leaves its effort |
| `phase-runner-opus`, `phase-runner` | `MODEL_THINK`, `MODEL_DO` | — | Forge's `conduct`; the conductor passes the effort of each phase itself |
| `tech-writer` | — | — | Forge: `sonnet`, "regardless of tier choices" |
| `independent-reviewer`, `independent-reviewer-opus` | — | — | the skill chooses between the two so that the reviewer runs on another model than the session. A choice could make both the session's model, and the gate would lose its point |
| `explorer`, `phase-runner-haiku` | — | — | Forge's fourth tier, `MODEL_LIGHT`, which its wizard does not ask for: they search or only start others |

The names `…-opus` and the words "on Sonnet" in some descriptions name the default. They stay.

**Agents that come later.** The table stands in one place, `SETTINGS` in `plugin/hooks/mix-layer.py`: agent → its two keys, `None` where it has none. An agent stands there by its bare name (`"architect"`), and the hook looks up only a name that begins with `soliton:`, without that part, so an `architect` of the project's own is never touched. The reason for the bare names: `tests/test_repo.py` refuses a `soliton:<name>` that is not there yet. 011-1 enters all seventeen agents above at once, also those that a row of plan 007, 008 or 010 or 006-5 still has to bring. So these rows have nothing to add, whichever is merged first. An agent that no plan names today gets one line there from the row that brings it. **The test that notices a forgotten one** is new in `tests/test_mix_layer.py`: every file in `plugin/agents/` has its line in `SETTINGS`.

**A departure from P14.** P14 names every model by its full id, because an alias can give an older version (`sonnet` was `claude-sonnet-5-5` on 2.1.356). It holds on for every file of the plugin. The project's choice is an alias, because the Agent tool takes nothing else. Setup and the README say so and name the way to fix the version: `ANTHROPIC_DEFAULT_OPUS_MODEL` and its siblings. **Corrected by the coordinator, 2026-12-24, after the docs** (`sub-agents`, "Which version a model alias selects"), here, in MT1 and for the README: these variables decide only when the session runs on a model of another family. When it is of the same family, the agent takes the session's version, and for `opus` on a provider other than the Anthropic API also when Claude Code cannot tell the session's family.

## 5. The hook

`mix-layer.py` stays the one hook that changes a launch (plan 002, "With other hooks"). It acts on every agent in `SETTINGS`, in this order:

1. Cases 1 to 4 as today: input that is no launch of Soliton's, a project without `.claude/soliton/`, a prompt that is no text: silent.
2. The layer, for the three agents that have layers, as today. A refusal is returned unchanged; the choice plays no part in it.
3. For each of the agent's keys: the project's value goes into `model` or `effort`, **unless the call has that field itself: the call wins**. So a repair's raised effort, the conductor's effort for a phase and a user's "run it on Opus" stay. While `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` is on (set, and not `0`, `false`, `no` or `off` in any casing; the last two **added by the coordinator, 2026-12-24, after the docs**, `env-vars`), no model is added: the user has asked for one model for all agents, and whether a launch with a model gets through there is not tested.
   A key is read only when its field would be set. So a call that has the field, or a model while that variable is on, brings no message about a wrong value either.
4. Something was mixed or set: one answer with `permissionDecision: "allow"` and every received field in `updatedInput`. The reason with a layer is today's; without one: "The plugin starts its own agent with the project's model or effort." Nothing was: silent, as today.

**A wrong value** (a full id, a misspelt level, a number) is not passed on, because the launch would fail. The agent starts with its own value for this one field; the other field is still set. And the hook says so, in `systemMessage` for the user and in `additionalContext` for the caller, at every such launch. An error in this part never refuses a launch; it counts as a file that cannot be read:

- "Soliton: `<KEY>` in <path> is `<value>`. It takes only <the allowed words>. `<agent>` starts with its own <model | effort>. Tell the user; do not change the file yourself."
- When the file is there and is no JSON object: "Soliton: <path> cannot be read, so the project's choice of model and effort does not count. `<agent>` starts with its own. Tell the user; do not change the file yourself." Only for an agent that has a key.

When there is a message and nothing to set, the answer holds only the two texts and no decision, so Claude Code treats the launch as it would without the hook.

**What this widens.** Form B1 approves a launch, and in auto mode the logs then show no check of its task (brief, section 5). Until now that held for the three agents with layers. In a project that chose a model or an effort it now holds for every agent in the table with a key. This is the brief's decision 5, "the plugin approves the launch of its own agents", and a changed Agent call without a decision can be denied in auto mode. A project that chose nothing sees no difference.

**What the hook does not reach**: an agent file of the project's own, which names its model itself; an agent that is resumed, which keeps what it started with; hooks that are switched off, where every agent runs on its own values.

*Rejected*: full ids through `ANTHROPIC_DEFAULT_…_MODEL` written by setup, because they would change the user's own session too; agent files in the project, which the brief excludes (decision 5).

## 6. The texts

| Id | Where | Departure |
|---|---|---|
| MT1 | `setup`, Question 7 (SW7), before "Then ask: "Which context window" | the question below, in the place it has in Forge |
| MT2 | `setup`, 3.8 (S38) | in the example after `"PROJECT_MODE"`: the lines `"MODEL_THINK": "", "MODEL_DO": "", "MODEL_VERIFY": "",` and `"EFFORT_THINK": "", "EFFORT_DO": "", "EFFORT_VERIFY": "",`; "a key of Question 10 that is skipped or does not apply is `""`" → "a key of Question 7 or 10 that is skipped or does not apply is `""`" |
| MT3 | `_implement-pipeline`, "Repair effort" (PL1) | "one level above the agent's own (" → "one level above the agent's own: for an agent of Soliton the level that `.claude/project-config.json` has for it (`EFFORT_THINK`: the architect and the security reviewer; `EFFORT_VERIFY`: the test engineer; `EFFORT_DO`: the others), and when that is missing, empty or no level, the one in its file (" |
| MT4 | the same | "(`medium` → `high` → `xhigh`; never `max`)." → "(`low` → `medium` → `high` → `xhigh`; never `max`; for an agent that is at `xhigh` or `max` already, pass no `effort`)." |
| MT5 | `_autonomous-mode`, "Repeated repairs" | "one `effort` level above its definition (`medium` → `high` → `xhigh`; never `max`)" → "one `effort` level above its own (`_implement-pipeline.md` → "Repair effort")" |

MT1, with Forge's first sentence, tiers and purposes; the rest is **new wording**. Forge offered `opus` and `sonnet` alone; `haiku` and `fable` are added, because the tool takes them:

~~~~markdown
Then ask: "Agents are grouped into three tiers based on the reasoning they require. Which model and which effort should each tier use?"

| Tier | Soliton's own | Agents | Purpose |
|------|---------------|--------|---------|
| **Think** | Opus, `high` | architect, security reviewer | Design decisions, interface contracts, security analysis — requires deep reasoning |
| **Do** | Sonnet, `medium` | engineer, runtime debugger, performance analyst | Building code following established patterns — benefits from speed |
| **Verify** | Sonnet, `medium` | code reviewer, test engineer, acceptance-criteria verifier | Code review, AC verification, test generation — needs to understand intent but not design from scratch |

- **Soliton's own** (default): every agent keeps the exact model version and the effort that Soliton ships
- **My own choice**: for each tier a model (`opus`, `sonnet`, `haiku`, `fable`), an effort (`low`, `medium`, `high`, `xhigh`, `max`), both or neither → `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY`, `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY`. Say with the question: such a model is an alias. When the session runs on a model of the same family, the agent takes the session's version. Otherwise Claude Code decides which version the alias stands for, and that can be an older one than Soliton's own; `ANTHROPIC_DEFAULT_SONNET_MODEL` and its siblings fix it

On a first run in a project whose `.claude/project-config.json` has such values already, offer first to keep those that are right. The writer of `/soliton:onboard` and the runners of `/soliton:conduct`, except the one for a wave, follow the model of Think or Do; the architect as a reviewer of plans follows the model of Do and the effort of Think. The writer of all other documents, the independent reviewers and the search agent keep Soliton's own.
~~~~

- **A further run** needs no text of its own: by SW2 a key that is there is the answer and is not asked again, also when it is `""`; a project set up before this plan lacks the keys and is asked once. `CLAUDE.md` gets nothing, so the choice stands in one place.
- **A project moved from Forge by hand** keeps its `project-config.json` (SW2), with Forge's `opus`, `sonnet`, `sonnet` in it. They count, as aliases. That is why the question is asked there too, with "keep" first and the sentence on aliases.
- **"Its own" in a repair** is thus the project's level where it chose one. With `EFFORT_DO: "high"` a repair runs at `xhigh`; without MT3 it would run at `high`, no higher than the first attempt.
- **MT3 leaves the bracket after it alone**, because PL2 (007-4) and PL3 (008-4) add agents there. It names the architect and the security reviewer in words, so nothing points to an agent that is not ported yet.
- **Length**: the skill grows from 478 to 493 lines. The rows that bring H1 to H3 cross 500 with or without this plan and cut it by P8.

**The limits of the context guard (added on 2026-12-24, the maintainer's order).** For a 1M window setup writes `"SOLITON_CONTEXT_WARN": "200000"` and `"SOLITON_CONTEXT_STOP": "250000"` instead of `"SOLITON_CONTEXT_WINDOW": "400000"`, which stood for 300K and 340K. **The reason**: in a comparison of two runs of a large real task about half of the saving came from smaller contexts, because every turn reads the whole context again. All of it is **new wording**:

| Id | Where | Departure |
|---|---|---|
| MT6 | `setup`, "A Further Run" (SW2) | "(no `SOLITON_CONTEXT_WINDOW` there: 200k)" → "(no key there that begins with `SOLITON_CONTEXT_`: 200k)" |
| MT7 | `setup`, Question 7 (SW7), after MT1 | the question has two answers, **200k** and **1M**; its explanation is below |
| MT8 | `setup`, 3.3 (SW18) | the paragraph below |
| MT9 | `_session-flow`, "Context Guard" | "At 75 % of the window it asks" → "At `SOLITON_CONTEXT_WARN` tokens (not set: 75 % of the window) it asks"; "at 85 % it asks" → "at `SOLITON_CONTEXT_STOP` (not set: 85 %) it asks"; "The window defaults to 200k tokens; set `SOLITON_CONTEXT_WINDOW` (or absolute `SOLITON_CONTEXT_WARN` / `SOLITON_CONTEXT_STOP`) in the `env` block of `.claude/settings.json` to change it." → "The window is `SOLITON_CONTEXT_WINDOW`, by default 200k tokens. All three are set in the `env` block of `.claude/settings.json`." |
| MT10 (**added by the coordinator, 2026-12-24**) | `context-guard.py`, the sentence for a session whose window it assumes | "If this session's window is larger, this threshold is too low: tell the user to set SOLITON_CONTEXT_WINDOW in the env block" → "If this session's window is 1M, this threshold is too low: tell the user to set SOLITON_CONTEXT_WARN to 200000 and SOLITON_CONTEXT_STOP to 250000 in the env block". The old advice led to limits of 750K and 850K |

MT7:

~~~~markdown
Then ask, unless `env` in `.claude/settings.json` has a key that begins with `SOLITON_CONTEXT_`: "Which context window does your main session use?" — **200k** (default) or **1M**. The context guard asks to wind down and then to stop: at 150K and 170K tokens for 200k, at 200K and 250K for 1M (step 3.3). That is far below 1M on purpose: every turn reads the whole context again, so a smaller one costs less. With a wrong answer it stops a 1M session too early, or never speaks in a 200k session.
~~~~

MT8:

~~~~markdown
**Context window** (Question 7): write `"env": { "SOLITON_CONTEXT_WARN": "200000", "SOLITON_CONTEXT_STOP": "250000" }` for **1M**, with or without `/autocompact 1M` (merge into an existing `env` object). For 200k, add nothing. When `env` already has a key that begins with `SOLITON_CONTEXT_`, it stays as it is and none is added: that is the project's answer.
~~~~

- **Two keys are enough: of the guard's code only the sentence of MT10 changes.** With both limits set it uses no share of a window, and its messages name the stop limit, "stop at 250k". Only without `SOLITON_CONTEXT_WINDOW` and `SOLITON_CONTEXT_STOP` does it add that it assumes a window of 200k.
- **The third answer, "1M with `/autocompact 1M`", goes**: it would get the same two values, because the guard stops before Claude Code compacts by itself in either case.
- **A project that was set up earlier** keeps its `SOLITON_CONTEXT_WINDOW` and so its limits: a further run counts it as the answer. The README says how to change to the new ones.

**`plugin/README.md`**: in "Setting up a project" the table's line on `project-config.json` gets the six keys, and a short part "Models and effort of the agents" says: the three tiers, who follows one in part and who in nothing (the words of MT1); the six keys, that they can be edited by hand and count from the next launch; alias against exact version; what a wrong value does; that with a choice the plugin approves the launch of these agents. Two places there become false and are corrected: the point "Trust" and the line on `mix-layer.py` under "The hooks", which speak only of the layer. **Bedrock**: 009-8 brings the paragraph on it. 011-1 does not write a second one; it adds one sentence there: a tier with an alias runs on the session's own model when that is of the same family, else on the profile that the user's settings name for this alias (corrected on 2026-12-24, see section 4), and the agents that follow no tier still need `modelOverrides`.

## 7. Tests

- **`test_mix_layer.py`**, with the hook as a process, as today. Its present cases stay unchanged: they are the proof that nothing changes without a choice. New: each agent of `SETTINGS` gets its values, one at a time and both; the agents without a key, and an agent of the same name without `soliton:`, stay silent; a call's own `model` or `effort` wins, each alone; layer and choice in one answer, the layer still byte for byte; a refusal is the same with and without a choice; the prompt that already holds its layer gets the choice; missing key, `null`, `""`, upper case; each kind of wrong value, alone and beside a right one; a broken file; `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`; a project without `.claude/soliton/`; unknown fields survive; no message where the call has the field; an error while the choice is read; the file is not written.
- **The table**, in the same file: every agent in `plugin/agents/` is in `SETTINGS`; where Forge has a template of the same name, the model's key is the template's placeholder.
- **`test_port_setup.py`**: `New` learns to take departures, as its description promises, for MT1 and MT2; the reason of `Gone(201, 219)`; the six keys in `WRITTEN`, read by the hook; the aliases and levels in Question 7 are the hook's; the tiers' defaults are the frontmatter of each agent named there that exists.
- **`test_port_lib.py`, `test_port_autonomous_texts.py`**: MT3 to MT5. The present test of the bracket stays as it is; beside it, each agent named there has in the hook's table the key that MT3 gives it.
- **`test_repo.py`**: a list of the files in which an alias may stand, with the reason: setup's skill, the hook and `plugin/README.md`. Full ids are still checked in them.
- **Added on 2026-12-24, for MT6 to MT10**: `test_port_setup.py`, `test_general_rules.py` and `test_port_scripts.py` have the new wording as departures; the limits are the same in setup and in the README; `test_context_guard.py`: with the two keys alone the guard speaks at 200,000 and at 250,000 and says nothing of an assumed window; without any key it names the two.

## 8. Measurement

**No comparison with Forge**: with no choice nothing changes, and the tests prove that; with one, the user decides what the agents run on, so there is no result that could be better or worse than Forge's. Two sessions show that real launches do what the tests say. Setup's question gets no run of its own: the trial starts with setup and asks it.

The clean environment, the trusted folder and the void runs are those of plan 003, section 9. Otherwise: Claude Code 2.1.356 by its path, one prompt with `-p`, `--output-format stream-json --verbose --include-hook-events`, `--plugin-dir`, the default permission mode with `Agent` and `Read` allowed, the guard for `/tmp`, fixtures from `mktemp -d` under `$TMPDIR`, `lockf -k /tmp/soliton-paid-run.lock`, `claude-budget status` first, logs in the folder the maintainer named. No `ANTHROPIC_DEFAULT_…`, `CLAUDE_CODE_SUBAGENT_…` or `CLAUDE_CODE_EFFORT_LEVEL` in the environment. The main session runs with `--model haiku` and only launches; each agent answers one question about a small made-up file and changes nothing. The fixture has a small `CLAUDE.md`; the first run checks that it is loaded, and the folders are deleted at the end.

| Run | The project's choice | Launches | Expected in the agents' transcripts |
|---|---|---|---|
| 1 | `MODEL_DO: "haiku"`, `EFFORT_DO: "high"`; the layer `frontend` | `soliton:engineer` with its layer; `soliton:runtime-debugger`; `soliton:engineer` with `effort: "xhigh"` in the call | the model of the main session in all three; effort `high`, `high`, `xhigh`; the layer once in both engineers |
| 2 | `MODEL_VERIFY: "claude-haiku-5-5"`; no layer | `soliton:qa-engineer` | it starts with its own values, `claude-sonnet-5-6` and `medium`; the message is in the stream, and the main session repeats it in its answer |

**Passed**: every cell as expected. A miss is corrected and that run repeated once; after that the row asks the coordinator. If only one of the two ways of the message arrives, that is enough and is written down.

| Runs | Forecast | Cap |
|---|---|---|
| run 1, on the small model | $0.02–0.05 | $0.25 |
| run 2, one agent on Sonnet | $0.05–0.15 | $0.50 |
| conditional: each once more | the same | the same |
| **together** | **$0.07–0.20**, with every repetition at most $0.40 | **$1.50** |

Basis: `docs/spike/S1.md`, 13 sessions on the small model for $0.06 and 18 with agents on Sonnet for $1.56.

**What this does not show**, for the result file: a choice in a whole feature; Bedrock; an interactive session, where the message should be on the screen; auto mode with these agents (plan 002 saw the hook's approval there with the engineer); whether an orchestrator reads the project's effort before a repair, which rests on MT3's wording.

## 9. Questions for the maintainer

None. **Settled here, for the maintainer to overrule:**

1. The architect lens follows the Do model and the Think effort, as in Forge without its fourth key (section 4).
2. The writer (`tech-writer`), the independent reviewers and the light agents keep Soliton's models whatever the project chooses.
3. A wrong value never stops a launch: the agent starts with its own, and the user is told.
4. The row is accepted without a comparison with Forge (section 8).
5. `max` can be chosen, because Claude Code has it; a repair never raises an agent to it.

## 10. Status

`done`, 2026-12-24: 011-1 is merged, with the additions and corrections of that day marked in the text; accepted provisionally until the trial on a real project. Before that `approved`, 2026-12-23: the maintainer agreed to the shape and gave the approval in advance ("if the plan is ok, then yes"); the coordinator read it against that. Independent review: two rounds; must-fix points 6, 0, all fixed, and so are the smaller points of both rounds.
