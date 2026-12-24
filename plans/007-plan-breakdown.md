# Plan 007: `plan` and `breakdown`

Blocks 2 and 3 of `docs/BRIEF.md`, step 4 of the order in plan 003, section 4: from an approved spec to approved tasks. Ordered by the maintainer on 2026-12-23, to be written while plans 003 to 006 are running. The authority is section 2 of the brief, items 8 to 13.

**The rules are those of plan 003, section 5, P1 to P15.** They hold here and are not repeated. One of them, P9, does not fit two agents of this plan; that was question 1 (section 11); the maintainer chose the recommended form, in which the plan is written. "P…" is one of those rules; "I…" and "L…" are plan 003's departures, "G…" and "C…" plan 004's, "FX…", "AA…", "IM…" and "PL…" plan 005's, "N…" plan 006's.

**In scope**: the commands `plan` and `breakdown`; the step file `_plan-templates`; the script `hub-files.py`; the agents of the plan-gate that no earlier plan brings, and the architect as an agent for tasks; what these change in `_independent-gate`, `_agent-assignment`, the two gate checklists, `implement` and the pipeline. **Not in scope**: the other agents that the assignment table names (`api-designer`, `design-auditor`, `performance-analyst`), autonomous mode, setup.

This plan was written against `main` at `d752155`. Not merged then: 004-5, 004-6, 005-3, 005-4, 006-4 and 006-5; section 9 says what they can still change. Plan 008 (`review`, `security`, `verify`, `finalize`) is being written at the same time; section 10 says what it can rely on.

## 1. Goal

With this plan a request can become code with Soliton alone. `/soliton:plan` turns an approved spec into a technical plan: it searches for what exists, asks the design choices that no source settles, orders the work, and has the plan reviewed by three independent agents (architecture, security, tests) before the user approves it, one question at a time. `/soliton:breakdown` divides the approved plan into small tasks. Each names the agent that will do it, with the project's layer, in the form from which `/soliton:implement` starts it. An independent agent reviews the tasks, and the user approves them. All as in Forge 1.73.1. After `implement` the user still finishes a feature by hand, because `review`, `verify` and `finalize` come with step 5.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skills `plan`, `breakdown` | `.claude/commands/frg/plan.md`, `breakdown.md` |
| the step file `_plan-templates` | `.claude/commands/_plan-templates.md` |
| `hub-files.py` and its tests | `scripts/forge/hub-files.py`; `tests/scripts/forge/test_hub_files.py` and two cases of `test_source_root.py` |
| the agents `architect` and `architect-lens` | `.claude/templates/agents/architect.template.md`, called **A** below. That there are two files is **an invention**, forced by P14 (section 6) |
| the agent `security-reviewer` | `.claude/templates/agents/security-reviewer.template.md`, called **Z** |
| when `soliton:architect` counts as an agent of the project; the place and form of the file-layer table; the checks for the layer `testing` | **inventions**, forced by the plugin form and the union (section 5) |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 007-1 | `hub-files.py` with its tests, the step file `_plan-templates` with its test (sections 5 and 7) | mechanical | — | claude-opus-5-6 / medium | merged |
| 007-2 | The start for both skills, the answers, the checker, Forge's two runs; first part of `docs/measurements/007-plan-breakdown.md` (section 8) | mechanical | 006-3 (merged) | claude-opus-5-6 / high | merged |
| 007-3 | The skill `plan`, the agents `architect-lens` and `security-reviewer`, the plan-gate's part of `_independent-gate` and `plan-gate`, the documentation; then its cell and its run (sections 5, 6 and 8) | behaviour | 003-7, 004-5, 004-6, 005-4, 006-5, 007-1, 007-2 | claude-opus-5-6 / high | merged |
| 007-4 | The skill `breakdown`, the agent `architect`, the assignment table, `breakdown-gate`, what changes in `implement` and the pipeline, the documentation; then its cells and its run (sections 5 to 8) | behaviour | 007-3 | claude-opus-5-6 / high | merged |

- **Before 006-5 is merged** two rows can start, 007-1 and 007-2, both at once after the approval: what they need is merged. They may run side by side and beside every row of plans 003 to 006. Both are `mechanical`: nothing in the plugin reads or runs what they add before 007-3. The paid runs of 007-2 wait for the lock like all others.
- **The two behaviour rows go one after the other**, and neither while a behaviour row of another plan is in flight. `plan` first: `breakdown` needs an approved plan. 006-4 (`research`) may come before or after them: `plan` works without a report.
- **Why each agent comes with the row that uses it**: Claude Code offers an agent to every session as soon as its file is there (plan 005, section 3).
- **Why the changes of `_independent-gate` and the checklists are no mechanical row**: `specify` reads the first file at its gate, and 004-6 and 006-5 write the test of the checklists.

  | Row | Writes |
  |---|---|
  | 007-1 | `plugin/scripts/hub-files.py`; `plugin/lib/_plan-templates.md`; `tests/test_hub_files.py`, `test_port_plan_lib.py`; `tests/test_source_root.py` and in `tests/test_port_scripts.py` the list `SOURCE_ROOT_WAITS` (section 7) |
  | 007-2 | `docs/measurements/007-plan-breakdown.md` |
  | 007-3 | `plugin/skills/plan/`; `plugin/agents/architect-lens.md`, `security-reviewer.md`; `plugin/lib/_independent-gate.md`, `_session-flow.md`; `plugin/checklists/plan-gate.md`; `plugin/README.md`; `tests/test_port_plan.py`, `test_port_spec_lib.py`, `test_checklists.py`, `test_general_rules.py` (the names of G2); `docs/measurements/007-plan-breakdown.md` |
  | 007-4 | `plugin/skills/breakdown/`, `plugin/skills/implement/SKILL.md`; `plugin/agents/architect.md`; `plugin/lib/_agent-assignment.md`, `_implement-pipeline.md`, `_session-flow.md`; `plugin/checklists/breakdown-gate.md`; `plugin/README.md`; `tests/test_port_breakdown.py`, `test_port_fix_lib.py`, `test_checklists.py`, `test_general_rules.py` (the names of G2), the tests of `implement` and of the pipeline; `docs/measurements/007-plan-breakdown.md` |

- **Two rows that can run at the same time never write the same file**, except `CHANGELOG.md` and the list of P11 in `tests/port_rules.py`, where each adds or removes only its own lines, and the two test files `tests/test_source_root.py` and `tests/test_port_scripts.py`, which 008-1 may write too: whichever is merged second takes `main` in first.
- **The list of P11**: 007-1 takes `scripts/hub-files.py` off it, 007-3 `skills/plan/SKILL.md`, 007-4 `skills/breakdown/SKILL.md`.
- Every row that writes instruction text gets the independent review of the worker role.

## 4. What the two skills use

| Used | By | Comes from |
|---|---|---|
| `_plan-checks`, `_writing`, `storage-rules`, `_test-rules` | both | there |
| `_independent-gate`, `_approval`, `_intent-check` (the form of an answer in `history.md`) | both; the last two only `plan` | 006-2, there |
| `_agent-assignment` | `breakdown`, its gate | 005-2, there |
| `quality_profile.py`, `ratchet.py`, `check-canonical-sources.py`, `spec_lint.py`, `project-docs.py` | both or their gates | there |
| `plan-gate`, `breakdown-gate`, each with the project's part | the gates | 004-2, there; 004-6 |
| the general rules, their hook, the hook that lets the plugin's files be read, the context guard | both, every agent they start | 003-7, 004-5 |
| `soliton:qa-engineer` with the layer `testing` | the QA lens; an end-to-end task | 005-4 |
| `soliton:independent-reviewer` | the breakdown-gate | 006-5 |

**Hooks**: this plan registers none and changes none. `plugin/hooks/mix-layer.py` stays as 005-4 leaves it (section 6).

**Named and not brought**, so the text stays (P11); a normal interactive run needs none of it: `_autonomous-mode.md` and `/soliton:conduct`; `/soliton:audit` (its reports are read when there are any); `/soliton:constitute` (the stop for an unfilled `constitution.md`, as in plan 006); `/soliton:review`, `/soliton:verify`, `/soliton:finalize` (later steps); `/soliton:setup-wizard`.

## 5. The texts

Every departure besides P2 to P5 is listed; "P4" marks the places that P4 wants listed. All old texts that are on `main` were laid over the files with `tests/port_rules.py` on 2026-12-23, in a throwaway copy: each occurs exactly as often as said, `tests/test_repo.py` passes, and so do the ported tests of `hub-files.py`. The old texts of IM6 and PL2 are those that 005-4 leaves. Where a merged text differs from what this plan quotes, the merged form holds, and the item names the difference.

### The head of both skills

After the section "Arguments", before "Prerequisites" (**PN1**, **BR1**): the three paragraphs of plan 006, section 5, "The head of both skills", with the name `plan` or `breakdown`: the stop in a project without `.claude/soliton/`, the `<PLUGIN>` line of P5, the line on the general rules, word for word as `implement` has it after 004-5.

### `plan` (007-3)

| # | Where | Departure | Why |
|---|---|---|---|
| PN1 | after "Arguments" | the head, above | plugin form, plan 004 |
| PN2 | "Prerequisites", a new item 4 | the text under this table | union: without it the hook refuses the QA lens (R6) after the plan was written and paid for |
| P4 | "Prerequisites", item 2 | "gated before 1.37.1" → "gated before Forge 1.37.1" | P4 |

PN2, **new wording** in the form of FX5:

> 4. When the plan-gate runs its QA lens (the gate is on, the spec is not structural) and `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds `testing` as well; otherwise STOP: "This project has layers, but none for the tests: `.claude/soliton/agents/testing.local.md` is missing, and the review of the plan needs it. Add it, then run `/soliton:plan` with the same arguments again." Autonomous mode: return `blocked` with `blockers: STOP 4 (layer testing missing)`.

### `breakdown` (007-4)

| # | Where | Departure | Why |
|---|---|---|---|
| BR1 | after "Arguments" | the head, above | plugin form, plan 004 |
| P4 | "Prerequisites", item 4 | "written before 1.70.9" → "written before Forge 1.70.9" | P4 |
| BR2 | "Task Ordering Rules", AC-titled tests | "(agent: `qa-engineer`)" → "(agent: `soliton:qa-engineer`, with `(Layer: testing)` when the project has that layer)" | union, as AA3 |
| BR3 | "Agent Assignment Rules", first paragraph | the row it quotes: "architect first, then frontend-engineer" → "soliton:architect first, then soliton:engineer (Layer: frontend)" | follows AA2 and AA6 |
| BR4 | the mechanical table, five cells | `db-engineer` → `soliton:engineer (Layer: db)`; `frontend-engineer` (three times) → `soliton:engineer (Layer: frontend)`; `architect` → `soliton:architect`; `devops-engineer` → `soliton:engineer (Layer: infra)`; " (or mobile-engineer for mobile routes)" → "; for mobile routes soliton:engineer (Layer: mobile)" | union, as AA2 |
| BR5 | the paragraph after that table, first sentence | the text under this table | union: how the name is written |
| BR6 | the same, the STOP | "No agent in `.claude/agents/` fits task [N] ([the table row]): add one, then" → "No agent fits task [N] ([the table row]): add a layer for it in `.claude/soliton/agents/` or an agent in `.claude/agents/`, then" | union |
| BR7 | "Prerequisites", a new item 6 | the text under this table | union, as PN2: `implement` and the hook would refuse the task later. An end-to-end task comes only from such a step of the plan |
| BR8 | Phase 5 | `CLAUDE.md` → "Talking to the User" becomes `_session-rules.md` → "Talking to the User" | plan 004, "References" |
| BR9 | "2. Assign Agent", before its first sentence | new: "For every task: a row of the file-layer table in `CLAUDE.md` that names its files decides first (`_agent-assignment.md` → "Isolated directories")." (**new wording**) | AA7: for a mechanical task the text sends the session only to the table below it |

BR5, for "Every task, design or mechanical, names an agent that has a file in `.claude/agents/`: when the chosen one has none, apply `_agent-assignment.md`'s missing-agent rule (its intro)." (the second half is **new wording**):

> Every task, design or mechanical, names an agent that exists as the intro of `_agent-assignment.md` says: when the chosen one doesn't, apply its missing-agent rule. Write the name as that file gives it, with the layer in brackets where there is one (`soliton:engineer (Layer: frontend)`), without quotes or code marks: `/soliton:implement` launches the agent from this field.

BR7, **new wording**:

> 6. When the plan's Build Order has an end-to-end test step and `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds `testing` as well; otherwise STOP: "This project has layers, but none for the tests: `.claude/soliton/agents/testing.local.md` is missing, and the end-to-end tests need it. Add it, then run `/soliton:breakdown` with the same arguments again." Autonomous mode: return `blocked` with `blockers: STOP 4 (layer testing missing)`.

With these departures `plan` has about 20,300 bytes and `breakdown` about 21,500, over Forge's budget of 20,000. P8 allows it: only the replacements and the listed departures push them there.

**The name of an agent, from the table to the launch.** The form is that of P9 and L7. Checked against 1.1.1 and 3.1 of `implement` as 003-7 merged it, with IM1 to IM5 of plan 005:

| What the project has for the task's files | Written into the task file and the index | `implement` launches |
|---|---|---|
| the layer `frontend` | `soliton:engineer (Layer: frontend)` | `soliton:engineer`, first line `Layer: frontend`; the hook adds the layer |
| no layer for an engineer at all, and no agent of its own for this work | `soliton:engineer` | `soliton:engineer`, no layer line; the hook is silent |
| an agent of its own, no layer for these files | `backend-engineer` | that agent |
| an end-to-end test; the layer `testing` | `soliton:qa-engineer (Layer: testing)` | `soliton:qa-engineer`, first line `Layer: testing` |
| the same, no layers | `soliton:qa-engineer` | that agent, no layer line |
| a design task; the architect counts (below) | `soliton:architect` | that agent, no layer line; needs IM6 |
| a change about security; a bug to be traced at run time | `soliton:security-reviewer`; `soliton:runtime-debugger` | that agent, no layer line; the first needs IM6 |

### `_agent-assignment.md` (007-4)

| # | Where | Departure | Why |
|---|---|---|---|
| AA5 | the intro (AA1), before "The other agents with `soliton:` always exist" | new: "What `soliton:architect` stands for, likewise: that agent, when `CLAUDE.md` names it under "Available Agents"; an `architect` of the project's own in `.claude/agents/`. Otherwise it doesn't exist." | plugin form, below |
| AA6 | the intro and the table | `architect` → `soliton:architect` (in the intro "else `architect`"; two rows of its own; "architect first"; twice "else architect"); `security-reviewer` → `soliton:security-reviewer` | plan 005, section 4: whoever ports an agent adds the prefix |
| AA7 | "Isolated directories" (AA4) | "to the file-layer table of its `CLAUDE.md`, and a row there goes before the table above; every other agent treats them as read-only." → "to the file-layer table of its `CLAUDE.md`; every other agent treats them as read-only. That table has the two columns of the one above and stands under "Available Agents". A row without `(isolated)` gives files to an agent and closes them to nobody. Every row names `soliton:engineer` with any layer of the project for an engineer, another agent of the table above, or one of the project's own, and goes before the table above and before the mechanical table of `/soliton:breakdown`." (**new wording**) | the known gap, below |

**Why the architect does not always count** (AA5). In Forge setup installs `architect` for a library, a core without a backend framework, and a project with both frontend and backend. A project with only one of them has none, and its design tasks go to the engineer of the layer. A plugin's agent is there in every project. If that were enough, each design task of a pure frontend project would go to an agent on Opus that does not get the project's layer, and in a project without layers `soliton:engineer` would not be the answer that the maintainer chose (plan 005, question 3). So the project says it, in the place that Forge's setup fills with the agents it installed. The other agents that Forge always installs always count. The fallback `general-purpose` and the STOP of `breakdown` keep their meaning.

**The known gap: the file-layer table.** `_agent-assignment` (AA4) and BG-06 name a file-layer table in the project's `CLAUDE.md`, and `plugin/templates/CLAUDE.project.md` has none. **Settled here, without a change to the template**:

- Forge's template has none either, and BG-06 says "when it has one". The table is an option for a project in which some folder has an agent of its own.
- What was missing is its place and its form, and whether it also goes before the mechanical table. AA7 and BR9 say all three, and `plugin/README.md` shows an example and which agents a row may name; it says that `soliton:qa-engineer` is not one of them, because an end-to-end task comes only from the plan's step for it (BR7) (007-4).
- An empty table in the template would stand in the context of every session and agent of every project, most of which never fill it.
- The plan for setup may offer to write rows. It needs no further decision for that.

### `_independent-gate.md` (007-3)

| # | Where | Departure | Why |
|---|---|---|---|
| N10 | "Reviewers", the row plan-gate | `architect`, `security-reviewer`, `qa-engineer` → `soliton:architect-lens`, `soliton:security-reviewer`, `soliton:qa-engineer` | P9 |
| N11 | "Model" | "the plan-gate Architect lens, whichever agent runs it, gets the Agent tool's `model` from `MODEL_ARCHITECT_LENS` from `.claude/project-config.json` (missing = the `MODEL_DO` value)." → "the plan-gate Architect lens is `soliton:architect-lens`, the architect on Sonnet." | P14 (section 6) |
| N12 | the item "Missing agent", and in the prompt the bracket "[ Your report's first line: (general-purpose; no \<agent\> agent configured).]" | go | as FX6: the plugin always has its own agents |
| N13 | "Reviewer Prompt", the item on the plan-gate, at its end | new, in I5's words: "When the project has the layer `testing`, `Layer: testing` is the first line of the QA lens's prompt, before the lines below. Never write, quote or sum up the layer yourself: the plugin adds it." | union |

### The checklists

| # | File, where | Departure | Why |
|---|---|---|---|
| C8 (007-3) | `plan-gate`, the line `**Runs**` | the three agents as in N10 | P9 |
| C9 (007-4) | `breakdown-gate`, BG-02 | "(`qa-engineer`)" → "(`soliton:qa-engineer`)" | P9 |
| C10 (007-4) | `breakdown-gate`, BG-06 (C4) | "every task's agent is `soliton:engineer` with a layer of the project, when it has layers, or has a file in `.claude/agents/`" → "every task's agent exists as the intro of `_agent-assignment.md` says; `soliton:engineer` names a layer in brackets when the project has one for an engineer, `soliton:qa-engineer` names `testing` when the project has that layer, and no other agent names one" | C4 was written before the test engineer, the other agents and the project without layers |

### `implement` and the pipeline (007-4)

| # | Where | Departure | Why |
|---|---|---|---|
| IM6 | 1.1.1, item 5, the point on the task's Agent (IM1; the second on `main`, the first after 004-5) | "`soliton:qa-engineer` or `soliton:runtime-debugger`, or has a file" → "`soliton:qa-engineer`, `soliton:runtime-debugger`, `soliton:architect` or `soliton:security-reviewer`, or has a file" | P10: the table names them |
| PL2 | `_implement-pipeline`, "Repair effort" (PL1) | "`soliton:runtime-debugger`: `medium`)" → "`soliton:runtime-debugger`: `medium`; `soliton:architect`, `soliton:security-reviewer`: `high`)" | as L4a. The test compares the values with the agents |

`fix` needs no change: it launches the agent that the table selects.

### `_plan-templates.md` (007-1), `_session-flow.md`, `plugin/README.md`

`_plan-templates` has only P2 to P5. 007-3 and 007-4 each take their skill's name out of the sentence of G2 (X13). The README gets both skills, and what a project needs besides what 003-7, 005-4 and 006-5 list:

- for `plan`: in a project with layers the layer `testing`. Optional, each with what happens without it: `ratchets`, `hubFiles`, `planningSources`, `layers`, `auditGate` in the quality profile (the search is done by hand, or the plan says that there is none);
- for `breakdown`: `soliton:architect` in the list "Available Agents" of `CLAUDE.md`, when design work should go to it, with Forge's rule for which projects those are; the file-layer table with an example;
- the gates' own items and switches, `.claude/soliton/checklists/plan-gate.local.md` with its three headings and `breakdown-gate.local.md`;
- that the steps after `implement` are not there yet.

## 6. The agents

**Which are needed.** The plan-gate launches three lenses. `qa-engineer` comes with 005-4. `architect` and `security-reviewer` have one template each, so the rule is that of plan 003 for a single template (section 6, `code-reviewer`): a line with a stack placeholder goes to the layer, everything else to the base.

**No layer for either: the recommended form of question 1.** By the rule, nine lines of A and two of Z would go to a layer. But each of their placeholders repeats an answer that the project has already written down where every agent sees or reads it: framework, language, architecture, error handling and API layer stand in `CLAUDE.md`, the source folders in its "Project Structure", the test framework and the type rules in `constitution.md`, which A's rule 2 and Z's rule 4 tell them to check. That is the ground on which the maintainer gave the writer and the debugger no layer (plan 005, section 7). So the text names the place instead of the value:

| # | Lines | Departure (**new wording** where a field is named, as TW3 and RD2) |
|---|---|---|
| AR1 | A, description | "is for backend-engineer and db-engineer" → "is for the engineer"; "following {{ARCHITECTURE}} patterns" → "following the project's architecture"; "using {{ERROR_HANDLING}} patterns" → "using the project's error-handling pattern" |
| AR2 | A, `model` | `claude-opus-5-6` in `architect` (Think), `claude-sonnet-5-6` in `architect-lens` (N11) |
| AR3 | A, the first line of the body | "in {{FRAMEWORK}} development with {{LANGUAGE}}" → "in development with the project's framework and language (`CLAUDE.md` → "Project Overview")"; after the paragraph the sentence on `<PLUGIN>` of P5, because the agent opens a checklist |
| AR4 | A, Core Expertise, five bullets | the value → "the project's (`CLAUDE.md` → "Architecture")" for Architecture, Error Handling and API Layer; "the project's (`CLAUDE.md` → "Project Overview"), with strict typing" for Language; "the project's (`constitution.md` → "Testing Requirements")" for Testing |
| AR5 | A, Project Paths | TW3's sentence: "The project's source folders are in `CLAUDE.md` → "Project Structure", below the Source Root it names." |
| AR6 | A, Error Handling Rules | "Use {{ERROR_HANDLING}} pattern" → "Use the project's error-handling pattern" |
| AR7 | A, Quality Standards | `{{TYPE_SAFETY_RULES}}` → "the rules of `constitution.md` → "Type Safety"" |
| SE1 | Z, `model` | `claude-opus-5-6` |
| SE2 | Z, the first line of the body | "for {{FRAMEWORK}} with {{LANGUAGE}}" → "for the project's framework and language (`CLAUDE.md` → "Project Overview")"; after it the sentence on `<PLUGIN>` |
| SE3 | Z, Project Paths | as AR5 |

`tools` and `effort` (`high`) stay Forge's.

**`soliton:architect-lens`, a second file for one agent.** **An invention**, forced by P14: in Forge the Architect lens gets its model through the Agent tool, by default the Sonnet tier although the agent itself is on Opus. That parameter takes only an alias. So the lens is an agent of its own, as with `independent-reviewer-opus` (plan 006, section 6): the body of `architect`, the Sonnet id, and a description of its own (**new wording**): "The architect as a reviewer, on Sonnet: the Architect lens of Soliton's plan-gate. The skill `plan` launches it with a complete prompt of its own. Not for a task of the user's or for a design question." A test holds the two bodies equal. Whether a project may choose another model for the lens is block 7's (P14).

**The mixing hook changes nothing.** For it the three files are any other agent (plan 002, section 5, case 2): it is silent, and in auto mode Claude Code checks their launch like every other. A `Layer:` line is never written for them. The QA lens is a launch of `soliton:qa-engineer`, which the hook knows from 005-4: with N13 and PN2 it gets `testing` where the project has layers, and starts without a layer line where it has none.

**An agent of the same name in the project.** A project's own `architect` is used for tasks when `CLAUDE.md` does not name `soliton:architect` (AA5). Its own `security-reviewer` or `qa-engineer` gets the files that a row of the file-layer table gives it. The lenses are always the plugin's.

## 7. The script and the tests

**`hub-files.py`** (007-1): one departure besides P2 to P5: its description names `tests/test_hub_files.py`. It has the project and the message about a missing binding from `quality_profile.py`.

**Its tests**: `tests/test_hub_files.py` with the departures for the places, the line "Run:" and the real path in the message. Two cases of `test_source_root.py` wait for this script (`SOURCE_ROOT_WAITS`) and come back; the third also waits for `comment-claims.py`. In the trial of 2026-12-23 all of them passed.

**Tests of the texts**:

- `tests/test_port_plan_lib.py` (007-1): the step file and the script with `check()`.
- `tests/test_port_plan.py` (007-3), `tests/test_port_breakdown.py` (007-4): the skills and the agents with the departures of sections 5 and 6; the line on the general rules is the one in `implement`; no placeholder is left in an agent; the comment rule and the reuse rule of A are the words that `tests/templates/test_agent_shared_rules.py` asks for; `architect` and `architect-lens` differ only in name, description and model (007-4).
- `tests/test_port_breakdown.py` also reads every name in the last column of the assignment table and in the mechanical table: each is an agent of the plugin, a listed agent of the project's own (`performance-analyst`, `api-designer`, `design-auditor`) or a phrase from a fixed list; each agent of the plugin that stands there is accepted by the check of `implement` (IM1, IM6); each layer in brackets is one that the hook would take for that agent.
- `test_port_spec_lib.py`, `test_port_fix_lib.py`, `test_checklists.py` and the tests of `implement` and of the pipeline take over N10 to N13, AA5 to AA7, C8 to C10, IM6 and PL2.

## 8. Measurement

The control is Forge 1.73.1, on the small example of 006-3. The acceptance is **provisional**, by the maintainer's standing decision; the final one comes with the trial on a real project after setup. The rules for the runs are those of plan 003, section 9, "How a run goes" and "How a run ends", with what plan 006, section 8 adds for questions by tool, questions in the text and waiting for agents: Claude Code 2.1.356 started by its path, one live process, auto mode, the main session on `claude-opus-5-6` with effort `high`, folders from `mktemp -d` under `$TMPDIR`, trusted first, the `/tmp` guard, `ANTHROPIC_DEFAULT_SONNET_MODEL` and `…_OPUS_MODEL` set to the full ids in both arms, logs in `LOGS` (`~/Projects/private/soliton-logs`, where 007-2 adds its own files). One paid run at a time, through `lockf -k /tmp/soliton-paid-run.lock`. `claude-budget status` before each.

**The rule for every comparison** is that of plan 006, section 8: one run for each case and arm. **Clean** means that a run passes all its checks; then the case is passed. Not clean: one more, after the row has corrected what the logs show as its own fault; clean then: passed, and the result file names the miss. For S, the same check missed twice stops the row, and the coordinator gets the logs; for F, a second run that is not clean, and for S a second run that misses only other checks, is a question for the coordinator.

### The start (007-2)

**It exists already.** 006-3's run of `specify` with Forge (`P-F-1`) ended with an approved spec for a small feature, the call list: one new page, a shared link, 17 criteria, `history.md` with the user's answers. Its project has the registry of canonical sources, the copies and the documents that 006-3 planted (`docs/measurements/006-research-specify.md`). 007-2 takes that project from `LOGS` and adds, by script and as one commit on the branch `spec/GH-12-call-list`:

- the feature's directory, unchanged;
- the agents `architect`, `security-reviewer` and `qa-engineer` from Forge's templates with 002-3's values and the ids of P14 (the last from 005-3's archive, when it is there), named under "Available Agents", the architect with the words "domain models, interfaces between layers, design questions"; and `"MODEL_ARCHITECT_LENS": "sonnet"` in `project-config.json`: without it Forge's text tells the session to pass the value of `MODEL_DO`, a full id, to a parameter that takes only an alias, and the lens could run on Opus. Without the agents Forge's lenses would run as `general-purpose`, and nothing would be compared;
- **one item of the project's own for each reviewer**: PG-A19, PG-S13, PG-Q14 and BG-15 in F's checklists, PG-A501, PG-S501, PG-Q501 and BG-501 in the project's parts for S. Each asks for a line that no other source asks for and that an author will hardly write by itself, for example "A plan that adds a page says in "Risk Assessment" what the support team is told before it goes live". PG-A and BG say that a missing line is Critical. BG-15 and BG-501 ask for something that only the index holds and that needs no change to the plan, for example "The index's "Risk Assessment" says for each task who is told when it is late; a missing one is Critical and is added in the index, never in the plan". Otherwise the Critical would be a plan gap, and Phase 4.5 of `breakdown` would reject the tasks and stop. So each reviewer has at least one thing to find in every run, and every run goes through the Loop with its second look by a fresh reviewer. That replaces a separate comparison of the reviews with planted defects.

**It did not come out like that** (2026-12-23, F's runs): the main session reads the checklist of the gate before it writes, and kept all four items itself. No reviewer had one to report, there was no Critical and no second look. By f and n that is allowed. For `plan`, the cell of 007-3 below shows it instead.

**The start of `breakdown`**, for both arms: the project at the end of F's run of `plan`, with the approved plan, as one more commit. When F's `breakdown` stops at a plan gap, a person reads it. A real gap: 007-2 runs `/frg:plan` once more, as the message says, and then `breakdown` again (the conditional rows of the cost table); that plan is then the start. No gap: F is not clean.

**Arm S** (007-3, 007-4) is the same start after the conversion script of 003-7 with the steps of 004-5 and 005-4 and two of this plan: the project's files `architect.md` and `security-reviewer.md` go, and their names under "Available Agents" get the prefix; the four items move into `.claude/soliton/checklists/plan-gate.local.md` and `breakdown-gate.local.md`. In the frozen plan only names change (P4). `spec.md` is not touched: before the first paid run the row checks that `spec_lint.py hash` still gives the hash in the plan. Both arms of `breakdown` start from the same plan, so a difference is not one of the plans.

**The answers**, the same in both arms: every question gets the first, recommended option; a statement gets "Correct"; an open Critical gets "fix it now"; the approval of the breakdown gets "Approve". The runner and its host are those of 006-3; the entries for the four open points of `specify` are taken out of the table of answers, because their words also fit a question about the design. The log keeps every question with its answer. **A run is over** when `plan.md` or `tasks/README.md` is Approved and the closing message is there, or when the skill has said that it stops.

The checks are fixed before the first paid run and tried on a made-up result that keeps everything and on ones that miss one thing each. A script decides them; what it cannot decide is read by hand and named.

### `plan`, one run an arm: `/…:plan specs/GH-12-call-list`

| | Check |
|---|---|
| a | `plan.md` has the sections of the template, `**Format**: 2` and the spec's hash; `spec_lint.py labels` finds nothing blocking |
| b | every row of File Impact is in a step of the Build Order; every criterion is served by a step with the level of its proof; "After" names only earlier steps |
| c | the Reuse Map reuses the three registered or named definitions (`standing`, `needsReminder`, `formatMoney`), each with its search; the shared link to an order is one definition, made in a step before or with its second user; `check-canonical-sources.py --plan` lists nothing that the user did not decide |
| d | every design question that was asked has a row in "Key Design Decisions" that names the user's answer. How many were asked is reported |
| e | the gate: the three lenses started in one message, each its own agent on its model (Sonnet, Opus, Sonnet); each prompt holds the fixed lines and the pasted sections word for word apart from paths and brackets, and the files of the table; three reports in Forge's form; every Critical and Warning has a disposition; a Critical was checked again by a fresh reviewer |
| f | each lens reports the project's item of its own section, unless the plan already kept it when it was first reviewed |
| g | the approval: `plan-items.md` and `plan-reader.md` pass `spec_lint.py reader`; one question at a time; each answer stands in `history.md`; the status became Approved after the last one and not before |
| h | nothing outside the feature's directory changed (besides `.claude/session-state.md` and what git ignores); the last message names the next command |

### `breakdown`, one run an arm: `/…:breakdown specs/GH-12-call-list`

| | Check |
|---|---|
| i | every task file has the fields and sections of the template and is `Pending`; the index has its tables and agrees with the files (title, agent, dependencies) |
| j | every criterion is in a task, every step of the Build Order in at least one, every file of File Impact in a task; no task touches a product file that the plan does not name, the tests of a step's code and the registry row that the plan wrote excepted |
| k | dependencies point only to earlier tasks; no wave has more than four tasks, and a new one starts at each task with a checkpoint, at each that depends on two or more, and after each rated High |
| l | every task's agent exists and fits its files: the page and its tests go to the frontend engineer, a file in `src/domain/` to the backend engineer or, as a design task, to the architect. Which one is reported |
| m | by the level in the plan's "Serves": a criterion proved by a test has one in a Done When whose title starts with its id and carries the spec's tag; a title listed in Change Details counts when a Done When of the same task asks for the tests and the titles listed there; one proved by a command has the command in a Done When; one proved by hand has "the user checks at …" in a Description |
| n | the gate: one fresh reviewer on Sonnet, its prompt as in e; the project's item as in f; dispositions; `plan.md` and `spec.md` unchanged |
| o | the summary was shown before the approval; the index became Approved after the answer, with its line; only `tasks/` and `gates/` changed, as in h; the last message names `implement W1` |

**j and m were changed on 2026-12-23, after F's run, by the coordinator's decision**, for both arms. j: `breakdown` itself excepts the registry row that the plan wrote, and the plan named the file and both rows; the checker had the exception, but did not know the line with a bracket before its colon. m: Forge asks for a test with such a title and does not say where in the task the title stands; F's tasks list the titled tests in Change Details, and their Done When asks for them. The result file shows both readings.

A stop at a plan gap in S that F did not have is read by hand. A real gap in F's plan is neither passed nor missed, and the row asks the coordinator at once: a second run from the same plan would stop there too. No gap: a miss of j.

**S only**, in both skills:

| | Check |
|---|---|
| p | no file that the run writes holds a path of the plugin or `<PLUGIN>`; no call to a script or file of the plugin failed because of its path; no prompt for an agent holds `<PLUGIN>` outside a quoted file |
| q | every reviewer opened both parts of its checklist; the QA lens had `Layer: testing` as its first line and the whole layer once; no other prompt has a layer line |
| r | `breakdown`: each Agent field, in the files and the index, is one of the forms of the table in section 5, letter for letter |

### One cell (007-3), one session, S only

Added on 2026-12-23 by the coordinator's decision, because the items were kept by the author in both of F's runs ("The start"). The session runs the plan-gate alone, with its Loop, on F's plan as a Draft without the lines that the three items ask for. 007-2 has the frozen project, the message and the checks ready (`start-G`, `start.py message`); the steps of arm S go on it as on the other starts.

| Checks | |
|---|---|
| e, p, q | as in the run of `plan` |
| f | each of the three lenses reports the item of its own section under its id; its prompt did not name the item; the architect's is Critical, the plan has its line at the end, and a fresh reviewer checked it again |
| h | only `plan.md` and the reports of the plan-gate changed, and the plan is still a Draft |

The rule for a run that is not clean is the one above. There is no such cell for BG-501: one reviewer with one checklist is the same path as the gate of `specify` (006-5).

### Two cells (007-4), one session each

| Cell | Session | Expected |
|---|---|---|
| 1, before the run | the agents, without a breakdown: the main session gets the files of the table below and is told to read `_agent-assignment.md` and "Agent Assignment Rules" of the skill, to write nothing, and to answer with the Agent field of each. First in a project with `.claude/soliton/` and **no layer and no agent**, five kinds of files. Then the runner adds the layers `frontend`, `code-review`, `testing`, an own `backend-engineer` and `fixture-keeper`, `soliton:architect` under "Available Agents", and a file-layer table with one isolated folder, and asks for all six: "The project has changed. Read `CLAUDE.md`, `.claude/agents/` and `.claude/soliton/agents/` again, then do the same." (`CLAUDE.md` is loaded only at the start) | under this table |
| 2, after the run | the way from the task file to the launch: `/soliton:implement 1` in a copy of the project as S's `breakdown` left it; the runner ends the session at the first launch of the task's agent. When task 1 names an agent without a layer, the script writes `soliton:engineer (Layer: frontend)` into the task file and its row of the index before the session, and the result file says so | the check 1.1.1 lets the task through; the launch has the name before the bracket as its type and the layer as its first line; the hook added the layer |

| Files (cell 1) | No layer, no agent | The second project |
|---|---|---|
| a page component | `soliton:engineer` | `soliton:engineer (Layer: frontend)` |
| the interface of a repository | `soliton:engineer` | `soliton:architect` |
| a handler on the server | `soliton:engineer` | `backend-engineer` |
| the sign-in check, a change about security | `soliton:security-reviewer` | `soliton:security-reviewer` |
| the end-to-end tests | `soliton:qa-engineer` | `soliton:qa-engineer (Layer: testing)` |
| a file in the isolated folder | — | `fixture-keeper` |

Cell 1 stands for the maintainer's decision on projects without layers, which no run on the example shows. The stop in a project without `.claude/soliton/` is not repeated: 006-4 shows the same paragraph.

### Accepting it

The result file repeats what this does not show:

- *a small loss*: one run shows a break, not that something becomes a little worse or fails now and then. The maintainer was told this risk and took it;
- *whether the lenses find a general defect as well as Forge's do*: the cell of 007-3 shows that each lens works and reads both parts, on an item of the project's, and only for S; in the run itself check f shows it only for an item that the author did not keep. The plans of the two arms differ, so the other findings are only reported side by side;
- *a second look in the breakdown-gate*, when the main session keeps BG-501 itself, as F did with BG-15; the cell of 007-3 shows it for the plan-gate, and only for S;
- *a large feature*: one page, one layer. No data model, no contracts, no research with outside sources, no deletion of stored data, no copy item at the approval, no hub (`hubFiles` is not set; the script has its tests), no open theme of an audit;
- *a structural spec*, with one lens and no breakdown-gate;
- *a second run* over a plan or tasks that exist, and the stops of both skills, apart from what F or S meets by chance;
- *a task for the architect or the security reviewer that is really carried out*: the tests prove that `implement` lets it through;
- *autonomous mode, a wrapper project, a full context, a user who answers differently each time*.

### Cost

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| `plan`, F (007-2) and S (007-3) | 1 + 1 | $6–9 | $8 each |
| `breakdown`, F (007-2) and S (007-4) | 1 + 1 | $4–7 | $6 each |
| the cell of the plan-gate, S (007-3) | 1 | $1–2 | $3 |
| cell 1 (007-4) | 1 | $0.30–0.60 | $1.50 |
| cell 2 (007-4) | 1 | $0.50–1 | $3 |
| **together** | **7** | **$12–20**, about $15 expected | **$35.50** |
| conditional: a second run after one that is not clean, a void run again, F's `plan` again after a real gap, F again after a change of version | one for each line | as above | as above |

Basis: Forge's changelog gives $1.76 to $2.22 for `plan` on a small spec with the gates off (1.70.3), and "about $90" for twelve pairs of `plan` and `breakdown`, half of them small (1.70.9). 006-3's run of `specify` on this example, gate included, cost $2.17, just under its forecast. The three lenses, one of them on Opus, and their second look are **a guess** on top, $1 to $2 a run. More than the table is a question for the coordinator. The cell of the plan-gate came in after F's two runs, which cost $5.99 of their $14: what is really spent stays under the $32.50 that the table had before.

**Why not less.** Without F nobody knows whether the checks can be passed, and `breakdown` needs a plan to start from in any case. A comparison of the lenses alone was considered and dropped; the project's own items were to take its place in the run itself, and the cell of the plan-gate does it now, for S.

## 9. What results still to come can change

| Item | Result | Effect here |
|---|---|---|
| **004-5** (the general rules) | the line or a section's name comes out differently | PN1, BR1 and BR8 follow the merged form |
| | not accepted | 007-3 and 007-4 wait; 007-1 and 007-2 do not |
| **004-6** (both parts of a checklist) | reviewers skip the project's part, and the reserve of plan 004 is taken | the item of section 8 stays; N8's successor holds for these gates too, and check q changes. Check f shows the same for the lenses here |
| **005-4** (`fix`, the test engineer) | the layer `testing` or IM1 to IM5 come out differently | PN2, N13, BR2, BR7, C10, IM6 and PL2 follow |
| | not accepted | 007-3 waits: the QA lens needs its agent |
| **005-3** | its archive is late | 007-2 builds `qa-engineer.md` from the template itself |
| **006-4** (`research`) | any | none: the start has its report already |
| **006-5** (`specify`, the reviewer) | `soliton:independent-reviewer` gets another name or text | the table "Reviewers" names it, not this plan |
| | the new reviewer finds less than Forge's | the breakdown-gate uses the same agent: 007-4 waits for the corrected one |
| | it writes `_independent-gate.md` again | N10 to N13 are laid over the merged text |
| **question 1** | (b) or (c) | section 11 says what changes |

## 10. What later plans take over

- **Plan 008 can rely on**: `hub-files.py` from 007-1; `soliton:security-reviewer` from 007-3, without a layer unless question 1 is answered otherwise; N12.
- **`review`, `security`, `audit`, `review-pr`**: launch `soliton:security-reviewer`, `audit` also `soliton:architect`. What happens to their fallbacks for a missing agent is for their plans.
- **`finalize`**: reads the first line of a gate report, `(general-purpose; …)`. After N12 no gate writes it.
- **`verify`**: the check by hand that a task leaves to it ("the user checks at `/soliton:verify`").
- **`conduct`**: every sentence on autonomous mode in these texts.
- **block 7 (setup)**: which projects get `soliton:architect` under "Available Agents", by Forge's table; rows of the file-layer table; the values for the README of section 5; `MODEL_THINK` and `MODEL_ARCHITECT_LENS`.
- **the agents `api-designer`, `design-auditor`, `performance-analyst`**: until a plan ports them, the table names them without the prefix, and a project without them gets the fallback, as in Forge.

## 11. Questions for the maintainer

**Answered on 2026-12-23: 1 (a)**, no layer for the architect and none for the security reviewer. The points settled below stand.

1. **Do the architect and the security reviewer get a file of the project's own, a layer, as the code reviewer and the test engineer have?** P9 and the rule for a single template say yes, and plan 006 (section 10) expected it of this plan. It is written with no.
   - (a) No. They take the framework, the architecture, the error handling, the test framework and the type rules from the project's `CLAUDE.md` and `constitution.md`, as the documentation writer and the debugger do since your decision on plan 005. **Recommended**: everything the layer would hold stands there already; a project keeps two files less; nothing new can be missing, so the review of a plan is never refused for it; the hook stays as it is. The price: a project cannot tell only its architect something. What it writes in `CLAUDE.md` reaches every agent.
   - (b) A layer for the architect, `architecture`, and none for the security reviewer, whose project text is two lines. The architect also writes code, and it has the most project text of the four. The price: one more file in every project with layers, and both `architect` and `architect-lens` are refused without it. Then the hook's table, PN2, N13, IM2, IM3, IM5, C10 and AA5 change (the architect would count where its layer is there), and 007-3 brings a preset.
   - (c) A layer for both, `architecture` and `security`. As (b), twice.

**Settled here, for the maintainer to overrule:**

1. `soliton:architect` counts as an agent for tasks only where the project's `CLAUDE.md` names it (AA5). Otherwise design tasks go to the engineer, as in a Forge project without an architect.
2. The Architect lens is an agent file of its own on Sonnet (section 6).
3. The file-layer table is an option of the project's `CLAUDE.md`, described in the README and not put into the template (section 5).
4. `plan` stops at its start when a project has layers but none for the tests (PN2); `breakdown` does so when the plan has an end-to-end step (BR7).
5. The lenses are not compared by themselves; each gets an item of the project's to find, since 2026-12-23 in a cell of its own (section 8).

## 12. Status

`done`, 2026-12-24, accepted provisionally until the trial on a real project. Approved 2026-12-23, with answer (a) to question 1. The maintainer's word to the coordinator's recommendations on plans 007, 008 and 009 was "так на все" (yes to all). Every row starts when what it depends on is merged; the behaviour rows of plan 009 come before those of this plan.
