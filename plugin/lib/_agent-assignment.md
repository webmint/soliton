# Agent Assignment: File-Layer Mapping

This file is the single source of truth for assigning agents based on the files being changed. Referenced by `/soliton:breakdown`, `/soliton:fix` and the breakdown-gate.

Each command reads this table and selects the agent whose row best matches the files involved. What `soliton:engineer (Layer: <name>)` stands for, the first that the project has: its layer file `.claude/soliton/agents/<name>.local.md`: that agent with that layer; an agent of its own for that work in `.claude/agents/` (`backend-engineer`, `db-engineer`): that agent; no layer for an engineer at all (`code-review` and `testing` are none): `soliton:engineer` without the bracket. Otherwise it doesn't exist. What `soliton:architect` stands for, likewise: that agent, when `CLAUDE.md` names it under "Available Agents"; an `architect` of the project's own in `.claude/agents/`. Otherwise it doesn't exist. What `soliton:performance-analyst` stands for, likewise: that agent, when `CLAUDE.md` names it under "Available Agents"; a `performance-analyst` of the project's own in `.claude/agents/`. Otherwise it doesn't exist. What `soliton:api-designer` and `soliton:design-auditor` stand for, likewise: that agent, when `CLAUDE.md` names it under "Available Agents"; an agent of the project's own with the same name (`api-designer`, `design-auditor`) in `.claude/agents/`. Otherwise it doesn't exist. When one of these four stands for the project's own agent, write its name without `soliton:`, although the row has it. The other agents with `soliton:` always exist, and a name without it is an agent of the project's own, which exists when it has a file in `.claude/agents/`. If the specific agent doesn't exist (not all projects have all layers and agents), use the Do-tier specialist of the layer the files sit in (`soliton:engineer` with the project's layer for them, whatever its name, or the project's own agent for them), else `soliton:engineer` without the bracket when the project has no layer for an engineer at all, else `soliton:architect`; when none of them exists, launch `general-purpose` with the selected row's role, and its prompt says so.

**The layer `core`**: in a project that has it, a file in its folders goes to `soliton:engineer (Layer: core)`, also where a table names another layer for that kind of file. A row that names another agent keeps it, and a row of `CLAUDE.md`'s file-layer table still goes first.

**Mechanical tasks** (`/soliton:breakdown` only): a task that follows an existing pattern and makes no design choice goes to the agent that the mechanical table of `<PLUGIN>/skills/breakdown/SKILL.md` → "Assign Agent" names, not by the table below. A reviewer reads that table before calling such an assignment wrong.

`soliton:phase-runner`, `soliton:scout` and `soliton:spec-reviewer` get no task, nor do their `-opus` and `-haiku` forms.

## Assignment Table

| Files in... | Agent |
|-------------|-------|
| Domain models, the interfaces of repositories and use cases, contracts, architectural decisions | soliton:architect |
| State management with orchestration logic (BLoC, Redux reducers with business rules, Pinia stores with computed logic) | soliton:architect |
| API endpoints, controllers, middleware, services, server-side logic; implementations of use cases and repositories (in an app: the specialist of its layer) | soliton:engineer (Layer: backend) |
| UI components, styles, routes, composables, stores | soliton:engineer (Layer: frontend) |
| Mobile screens, navigation, native modules, platform-specific code, app lifecycle | soliton:engineer (Layer: mobile) |
| Both core + UI (tightly coupled change) | soliton:architect first, then soliton:engineer (Layer: frontend) (`/soliton:breakdown`: two tasks; `/soliton:fix` runs one agent: the one whose layer holds the root cause) |
| Bug investigation with runtime symptoms | soliton:runtime-debugger |
| Performance-critical path or optimization task (a change primarily about performance; other changes go by their layer) | soliton:performance-analyst |
| Auth, secrets, input validation, security hardening (a change primarily about security; other changes go by their layer) | soliton:security-reviewer |
| Database schemas, migrations, queries, seed data | soliton:engineer (Layer: db) |
| API contract design, OpenAPI specs, endpoint structure | soliton:api-designer |
| CI/CD, Docker, deployment config, infrastructure | soliton:engineer (Layer: infra) |
| Data migration scripts, backward compatibility layers | soliton:engineer (Layer: migration) |
| Accessibility, design system compliance, UI audit | soliton:design-auditor |
| Shared utilities, type definitions, cross-cutting concerns | the Do-tier specialist of the layer the files sit in (soliton:engineer with that layer; when the project has no such specialist: soliton:engineer without the bracket if it has no layer for an engineer at all, else soliton:architect) |
| Unclear or mixed | the Do-tier specialist of the layer that holds most of the files (when the project has no such specialist: soliton:engineer without the bracket if it has no layer for an engineer at all, else soliton:architect) |

**Tests follow the code under test**: tests for a change are written by the agent and in the task that changes that code; a dedicated end-to-end test task is the exception and goes to `soliton:qa-engineer`, with `(Layer: testing)` when the project has that layer.

**Isolated directories**: a project may name directories that only one agent or phase may touch (generated code, fixtures owned by one task, a held-out test set). It adds them as rows `| <dir> (isolated) | <agent> only |` to the file-layer table of its `CLAUDE.md`; every other agent treats them as read-only. That table has the two columns of the one above and stands under "Available Agents". A row without `(isolated)` gives files to an agent and closes them to nobody. Every row names `soliton:engineer` with any layer of the project for an engineer, another agent of the table above, or one of the project's own, and goes before the table above and before the mechanical table of `/soliton:breakdown`.
