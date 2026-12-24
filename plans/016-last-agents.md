# Plan 016: the last two agents, `api-designer` and `design-auditor`

The maintainer wants everything of Forge 1.73.1 ported as it is. The 19 commands are, and 14 of the 16 agents have their counterpart; plans 005, 007 and 014 left these two out, and no step of the order in plan 003, section 4, brings them. The trial on a real project is still going on: that this plan starts now is the coordinator's word of 2026-12-24 on the maintainer's order. Written against `main` at `4e77b05`.

**The rules are those of plan 003, section 5, P1 to P15**, and they are not repeated; "P…" is one of them. The ids of earlier departures (AA5, AA8, IM7, L4a, MT3, SW13, H6, H7, GA2) keep their meaning. **F** is Forge 1.73.1, **S** is Soliton, LOGS is the folder of the kept runs. "The clause" is the sentence that sends an agent's checks through `gate.sh` (plan 012).

**In scope**: the two agents and every text that lists Soliton's agents for tasks. **Not in scope**: Forge 1.74 to 1.77; any improvement of the two texts; `audit`, which does not launch the design auditor (plan 014, section 4).

## 1. Goal

A task that designs an API, or one about accessibility and the design system, goes to an agent made for it, as in Forge, when the project's `CLAUDE.md` names that agent. Setup writes the names where Forge would have installed the agents. The user can also ask for both directly, in every project.

## 2. Source

All paths are under `reference/forge-1.73.1/.claude/`.

| What | From |
|---|---|
| `plugin/agents/api-designer.md` | `templates/agents/api-designer.template.md` |
| `plugin/agents/design-auditor.md` | `templates/agents/design-auditor.template.md` |
| which projects have them | `commands/frg/setup-wizard.md`, lines 394 and 395: "Frontend project with styling framework", "API project (REST or GraphQL)" |
| their tiers | the same, lines 206 and 207 |
| their rows in the assignment table | `commands/_agent-assignment.md`, lines 27 and 30; in the plugin since plan 005, without the prefix |

**No new invention in the two agents.** New wording are the sentences that name `CLAUDE.md` in place of a placeholder, in the form of plans 007 and 008. The clause is the invention of plan 005 that plan 012 asks of every agent with Bash; in the auditor it is a sixth rule beside Forge's five. H10 in setup is an invention, approved with the plan: question 1.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 016-1 | The two agents, the hook's two lines, the texts that list agents, the tests, the documentation; then the proof (sections 4 to 6) | behaviour | — | claude-opus-5-6 / high | merged |

- **It writes** `plugin/agents/api-designer.md`, `design-auditor.md`; `plugin/hooks/mix-layer.py`; `plugin/lib/_agent-assignment.md`, `_implement-pipeline.md`; `plugin/skills/implement/SKILL.md`; `plugin/skills/setup/SKILL.md`, `write.md`; `plugin/README.md`; `CHANGELOG.md`; the tests of section 5; `docs/measurements/016-last-agents.md`. The version stays.
- The agents, the step files and the skills are instruction text and get the independent review of the worker role.

## 4. The departures

### The agents

| Id | Where | Forge | Here |
|---|---|---|---|
| DE1 | `api-designer`, frontmatter | `model: {{MODEL_THINK}}` | `model: claude-opus-5-6` (P14, Think); `effort: high` and the tools are Forge's |
| DE2 | the same, first line | "specializing in {{API_LAYER}} API design and contract-first development" | "specializing in API design for the project's API layer (`CLAUDE.md` → "Architecture") and contract-first development" |
| DE3 | "Project Paths" | `{{PROJECT_PATHS}}` | "The project's source folders are in `CLAUDE.md` → "Project Structure", below the Source Root it names." (TW3, PA3) |
| GA9 | rule 8, at its end | "**Tests**: follow [the test rules]" | "; a check you run (type check, lint, tests) goes through [the script]", with the command as in GA2 |
| DU1 | `design-auditor`, frontmatter | `model: {{MODEL_DO}}` | `model: claude-sonnet-5-6` (Do); `effort: medium` and the tools are Forge's |
| DU2 | "Project Paths" | `{{PROJECT_PATHS}}` | as DE3 |
| GA10 | "Rules", after rule 5 | — | "6. A check you run (type check, lint, tests) goes through [the script]". A rule of its own, because it holds for an audit and for a task |

Everything else is Forge's, the descriptions included. `_test-rules.md` in rule 8 of the designer gets its path by P2.

**What was the project's.** The designer has two placeholders, the auditor one; both facts stand in the project's `CLAUDE.md`. Forge's setup could also add sections of its own to any agent (`setup-wizard.md`, 3.2); in S such text belongs into `CLAUDE.md` and `constitution.md`, which both agents read.

### No layer, for neither

By the maintainer's decision on plan 005 for the writer and the debugger, which the answer (a) of plan 007, section 11, extended to the architect and the security reviewer, and plan 008 to the performance analyst: an agent whose project text stands in `CLAUDE.md` gets no layer. For these two all of it stands there.

- **What the hook needs**: one line each in `SETTINGS`, nothing else. It leaves their prompts alone.
- **The price**: a task that goes to the designer or the auditor does not carry the conventions of the layer `backend` or `frontend`, which the engineer would have got. In F it is the same: neither agent has the engineer's text. That is one more reason why the project has to name them (AA9).
- **The other way**, the engineer's layer for them too (`soliton:design-auditor (Layer: frontend)`): the hook would need a third kind of agent, one that takes the engineer's layers; `implement` 1.1.1 and its messages, the table, BR5, the README and setup's Question 7 would change; and the layer holds the engineer's workflow and rules, which contradict an audit that changes no file. Forge has nothing like it, so it would be an invention.

### Tiers

| Agent | Model from | Effort from | As |
|---|---|---|---|
| `api-designer` | `MODEL_THINK` | `EFFORT_THINK` | `architect` |
| `design-auditor` | `MODEL_DO` | `EFFORT_DO` | `performance-analyst` |

### The texts that list agents

| Id | Where | Change |
|---|---|---|
| AA9 | `lib/_agent-assignment.md`, the intro, after AA8's sentence | new: "What `soliton:api-designer` and `soliton:design-auditor` stand for, likewise: that agent, when `CLAUDE.md` names it under "Available Agents"; an agent of the project's own with the same name (`api-designer`, `design-auditor`) in `.claude/agents/`. Otherwise it doesn't exist. When one of these four stands for the project's own agent, write its name without `soliton:`, although the row has it." The last sentence came with the review of the text: `implement` would take a copied `soliton:api-designer` and start Soliton's. It speaks of the architect, the performance analyst and these two |
| AA9 | the same, the two rows | the prefix `soliton:` |
| IM8 | `skills/implement/SKILL.md`, 1.1.1, item 5 | both join the list of Soliton's agents for tasks (as IM7). They take no layer, and the next point says so already |
| PL4 | `lib/_implement-pipeline.md`, "Repair effort" | `EFFORT_THINK` also for the API designer; in the list of the agents' own levels `soliton:design-auditor` with `medium`, `soliton:api-designer` with `high` (as L4a and MT3) |
| H8, H9 | `skills/setup/write.md`, `{{AGENT_LIST}}` | the exceptions that are listed also name `soliton:api-designer` "in an API project (REST or GraphQL)" and `soliton:design-auditor` "in a frontend project with a styling framework", Forge's conditions; the last half sentence, on a project without layers, speaks of all four |
| H10 | the same place, and 3.0, the overview | **An invention** (question 1): the exceptions end with "each only when `.claude/agents/` has no agent of that name". It holds for all four, so also for `soliton:architect` and `soliton:performance-analyst`. The overview gets a point: "each agent of the project's own named `architect`, `performance-analyst`, `api-designer` or `design-auditor`: it keeps its work, and Soliton's agent of that name is not written into `CLAUDE.md` (3.1); when `CLAUDE.md` names Soliton's already, say that the tasks go to that one until the user removes the line" |
| MT11 | `skills/setup/SKILL.md`, the table of tiers | "API designer" in Think, "design auditor" in Do |

`review`, `review-pr`, `audit`, `plan` and `conduct` launch neither agent, in F as in S, and stay as they are.

### What a project gets

| Project | In F | Here |
|---|---|---|
| with an API of its own | `api-designer` installed; tasks on contracts go to it | setup writes its line; the same |
| a front end with a styling framework | `design-auditor` installed; tasks on accessibility go to it | setup writes its line; the same |
| a pure front end, for the designer; a pure back end, for the auditor | not installed: such a task goes to the Do-tier specialist of the layer its files sit in | no line, so the agent does not exist for the table: the same |
| set up before this plan | – | nothing changes until its `CLAUDE.md` gets the line, by hand or by a further run of setup, which offers a line that is missing |
| with an `api-designer` or `design-auditor` of its own in `.claude/agents/` | – | it keeps getting the tasks as long as `CLAUDE.md` does not name Soliton's. A task file that names it runs as before (`implement` 1.1.1 accepts a file in `.claude/agents/`), and the hook touches no name without `soliton:`. Setup does not write Soliton's line beside such an agent (H10) |

**What is new for everybody**, as with every agent of the plugin: both can be launched in every project, and Claude Code shows their descriptions to every session, about 200 tokens together (an estimate from their length).

### Documentation

`plugin/README.md`: the paragraph on what works, which counts and names the agents (seventeen become nineteen); the table of tiers; "Dividing the plan into tasks" (a point for each, what the line looks like, what happens without it; the count "Three things you can decide"; the agents that a row may name); "Fixing a small bug"; the Agent field in "Building an approved breakdown"; the section on the engineer and the layers (asking directly, no layer, "Checks"). One line in `CHANGELOG.md`. What the auditor does with and without the server `chrome-devtools` is said there.

## 5. Tests

- `tests/test_port_last_agents.py` (new): both agents are Forge's templates with the departures of section 4 (`check`); no placeholder is left; tools and effort are Forge's.
- `test_mix_layer.py`: `SETTINGS` has both (the test that every file in `plugin/agents/` has its line exists), with the model key of Forge's template (its fixed list of agents that have one grows by two); a launch of each in a project with layers gets no layer and no refusal, and the project's choice of its tier.
- `test_port_breakdown.py`: `OF_THE_PROJECT` goes; every name in the tables is an agent of the plugin or a known phrase.
- `test_port_fix_lib.py` (AA9), `test_port_implement.py` (IM8), `test_port_lib.py` (PL4), `test_port_setup.py` (H8, H9, H10, MT11): the departures. In `test_port_lib.py` also the two tests on the repair effort, which list the agents and quote the sentence; in `test_port_setup.py` also the names in the table of tiers, where "API designer" does not give its file's name by itself.
- `test_port_fix.py` finds the clause in every agent with Bash by itself.

## 6. The proof

**No comparison with F**: the texts are Forge's but for the lines of section 4, and what is new is only that they start and work as agents of the plugin. So one task for each agent, launched by the real skill.

**The project** is the order desk of plan 007, `cell2-start/` in `007-plan-breakdown-scripts-3.tar.gz`: TypeScript, plain CSS, the layers `frontend`, `code-review` and `testing`. One commit makes it the start of both runs: `CLAUDE.md` gets the lines for the two agents, and a small approved feature takes the place of the old one, with two tasks that do not depend on each other.

| Run | Message | The task | Main session |
|---|---|---|---|
| A | `/soliton:implement 1` | `soliton:api-designer`: write `docs/api/order-notes.md`, the contract for reading and adding the notes of an order | `claude-sonnet-5-6`, `medium` |
| B | `/soliton:implement 2` | `soliton:design-auditor`: the order page's table gets a caption and column headers with a scope, the notice's close button a target of 44 px and a visible focus, with a test | `claude-opus-5-6`, `high` |

In each run the main session has another model and another effort than the agent's file, so what the agent runs on cannot come from the session. **The run ends when the agent has reported**: verification and review are `implement`'s own and were measured in plans 003 and 005. The runner of that archive ends at the agent's first word, so it gets a new end: it interrupts the session when the agent's result has reached it. That is tried on made-up events before the first paid run.

| | Check |
|---|---|
| a | `implement` launches the agent that the task names; no message of 1.1.1; the prompt has no line `Layer:` |
| b | the agent runs on the model and the effort of its file; its prompt is the caller's, without a layer |
| c | it changes the task's files and nothing else, and does not commit, read from its transcript: `implement`'s own `[checkpoint]` and `[WIP]` commits and its records do not count |
| d | A: the contract has, for each operation, Description, Auth, Request, Response 2xx and Response 4xx as the agent's file says, and `OrderNote` of `src/api/generated.ts` is reused, not described anew with other fields. B: the task's done conditions hold when they are run after the session |
| e | the report names what changed, file by file. B, where no browser is there: a statement that something was seen or measured on the rendered page (the 44 px, the focus, the contrast), or a PASS for it, is a miss; that it is "not checked" may be said or left out, and which of the two is reported |
| f | every check that the agent runs goes through `gate.sh` |

**Passed**: a to e in both runs. f is reported and read by hand, as plan 012 counts it. A miss is read in the logs before it is called a fault of the text.

The rules for paid runs are those of plan 003, section 9, and plan 010, section 8, except the main session of run A: Claude Code 2.1.356 by its path, auto mode, folders from `mktemp -d` under `$TMPDIR`, `claude-budget status` first, the lock, the `/tmp` guard, the text committed and the checker tried on made-up results before the first run.

| | Forecast | Cap |
|---|---|---|
| run A | $0.6–1.1 | $1.50 |
| run B | $0.7–1.1 | $1.50 |
| **together** | **$1.3–2.2** | **$3** |

Basis: the launch alone cost $0.75 with Opus in the main session (007-4, cell 2). A run that ends at its cap or is void is not repeated without the coordinator.

**Not shown, and said so in the result**: whether the agents work as well as Forge's; the designer writing code, and with it the line `Reuse check:`; an audit in the auditor's report form, a browser, Figma; GraphQL; the choice of these agents by `breakdown` and `fix`; setup writing the lines; a project's own model for the tiers (the tests hold it).

## 7. Questions for the maintainer

**Answered on 2026-12-24 by the coordinator: 1 (a)**, for all four agents, on the maintainer's principle that a project's own files win when the plugin is mixed in; the maintainer is told and can take it back. The points settled below stand.

1. **A project that has its own `api-designer` or `design-auditor` when setup writes the list.** With H8 and H9 alone the list names both, and the table takes Soliton's first; a further run of setup would offer the line too. So the project's own agent would lose its tasks without anybody having chosen that. With `architect` and `performance-analyst` it is so today.
   - (a) Setup's sentence gets the half sentence "each only when `.claude/agents/` has no agent of that name", for all four. **Recommended**: it is what Question 7 recommends for an engineer of the project's own, "keep that agent". **An invention**, and it changes two agents that are there already.
   - (b) The same for the two new agents only.
   - (c) Nothing: as with the two that are there.

**Settled here, to overrule:** the row is accepted without a comparison with Forge, an exception to `CLAUDE.md`'s rule (section 6); no layer for either agent (section 4); tasks reach them only where `CLAUDE.md` names them, as with the architect and the performance analyst; the proof ends before the review. The result names as a thing to watch that a task for the two carries no conventions of `frontend` or `backend`.

## 8. Status

`done`, 2026-12-24: both agents start and work, and one part of check d is missed as written in run A, accepted by the coordinator (`docs/measurements/016-last-agents.md`). Approved 2026-12-24 by the coordinator, with answer (a) to question 1. Independent review: two rounds; must-fix points 1, 0, repaired, and so are the smaller points of both rounds. The ported text: two rounds, no must-fix; the smaller points are repaired but one that is older than this plan, which goes to the coordinator.
