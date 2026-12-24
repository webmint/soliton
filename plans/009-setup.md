# Plan 009: setup (`setup`, `constitute`, `onboard`, `refresh-docs`)

Block 7 of `docs/BRIEF.md`, with the three skills that fill what setup leaves empty. Written on 2026-12-23, against `main` at `7be2289`, beside the drafts of plans 007 and 008. The trial on a real project waits for this plan, so its rows are cut to run as early and as parallel as possible.

**The rules are those of plan 003, section 5, P1 to P15.** They hold here and are not repeated. "P…" is one of them; "AA…" and "FX…", "PN…" are departures of plan 005, "X…" and "G…" of plan 004, "C…", "R…" of plan 006. Two names are used all over this plan: **the mark** is the folder `.claude/soliton/` in a project; **LOGS** is the folder for logs that the maintainer named (plan 003, section 9).

**In scope**: the four skills; the agent file `tech-writer-opus`; the presets `backend`, `mobile`, `db`, `infra`, `migration`; the templates for the constitution, the memory file and the settings; the script `check-enforcement-map.py`; installation for a team and an update, tried once. **Not in scope**: moving a Forge project to Soliton (brief, section 2), `audit` and `decompose` (row 8), the trial. Section 11 names what follows.

## 1. Goal

A team can start with Soliton without writing a file by hand. `/soliton:setup` reads the project, asks what it cannot find, shows every value and every file, and after one yes writes the project's own part: layers, `CLAUDE.md`, constitution stub, memory, settings, binding. It copies nothing of the plugin, so an update of the plugin never meets a file of the project, and a second run adds what is missing and changes nothing else. `/soliton:constitute`, `/soliton:onboard` and `/soliton:refresh-docs` then fill and maintain the project's rules and documentation as in Forge 1.73.1. A teammate gets the plugin with one command in each clone.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skill `setup` | `.claude/commands/frg/setup-wizard.md`; steps 0 to 2 are ported, step 3 half, step 4 is rewritten (section 5) |
| two items that setup takes over from the installer: ignore lines, the server `context7` | `install.sh` |
| the skills `constitute`, `onboard`, `refresh-docs` | `.claude/commands/frg/constitute.md`, `onboard.md`, `refresh-docs.md` |
| three templates | `.claude/templates/constitution.template.md`, `memory.template.md`, `settings.template.json` |
| five presets | `.claude/templates/agents/`: `backend-engineer`, `mobile-engineer`, `db-engineer`, `devops-engineer`, `migration-engineer` (`.template.md`) |
| `check-enforcement-map.py` and its test | `scripts/forge/check-enforcement-map.py`, `tests/scripts/forge/test_check_enforcement_map.py` |
| two keys of the settings, the install command for a team | none: `docs/spike/S4.md` |
| the choice for each layer, "What is there stays", the overview with one yes, the further run, the stop in a Forge project | none: **inventions**. The brief orders the first (section 5) and the second (section 2: nothing of the project is overwritten); the others follow from it |
| the agent `tech-writer-opus` | none: **an invention**, forced by P14 |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 009-1 | The presets `backend` and `mobile`, one test file each (section 4) | mechanical | — | claude-opus-5-6 / medium | merged |
| 009-2 | The presets `db`, `infra` and `migration`, one test file each (section 4) | mechanical | — | claude-opus-5-6 / medium | merged |
| 009-3 | The three templates; `check-enforcement-map.py` with its test, and what it needs in `quality_profile.py` (section 7) | mechanical | — | claude-opus-5-6 / medium | merged |
| 009-4 | Installation and update, tried once: S4's steps 2 to 4 with the GitHub marketplace, then a new version from a git marketplace. Result: `docs/spike/S8.md` (section 8) | mechanical | — | claude-opus-5-6 / high | merged |
| 009-5 | The made-up projects, the answers, the checkers, Forge's runs of the three ported skills; first part of `docs/measurements/009-setup.md` (section 9) | mechanical | 006-3 | claude-opus-5-6 / high | merged |
| 009-6 | The skill `setup`, the stop messages, the documentation, version 0.1.0; then its cases (sections 5 and 9) | behaviour | 004-5, 004-6, 005-4, 009-1 to 009-5 | claude-opus-5-6 / high | merged |
| 009-7 | The skill `constitute`; first the update from GitHub that section 8 leaves over; then its run (sections 6 and 9) | behaviour | 009-6 | claude-opus-5-6 / high | merged |
| 009-8 | The skills `onboard` and `refresh-docs`, the agent `tech-writer-opus`, version 0.2.0; then their runs (sections 6 and 9) | behaviour | 009-7 | claude-opus-5-6 / high | merged |

- **009-1 to 009-5 can all start as soon as this plan is approved**: 006-3 is merged. They run side by side and beside every row of plans 003 to 008. 009-4 needs the maintainer for a minute: its configuration folder has to be signed in once (section 8).
- **The behaviour rows go one after the other**, and none while a behaviour row of another plan is in flight. Setup needs 005-4, because it writes the layer `testing`, whose preset and agent come from there. It needs no row of plans 006, 007 or 008. The maintainer decided on 2026-12-23 to put 009-6 to 009-8 right after 005-4, so that the later skills are tried on projects that setup wrote.
- **009-7 before 009-8**: `onboard` requires a constitution that `constitute` filled and the user approved.

| Row | Writes |
|---|---|
| 009-1 | `plugin/layers/backend.md`, `mobile.md`; `tests/test_preset_backend.py`, `test_preset_mobile.py` |
| 009-2 | `plugin/layers/db.md`, `infra.md`, `migration.md`; `tests/test_preset_db.py`, `test_preset_infra.py`, `test_preset_migration.py` |
| 009-3 | `plugin/templates/constitution.project.md`, `MEMORY.project.md`, `settings.project.json`; `plugin/scripts/check-enforcement-map.py`, `quality_profile.py` (EM2); `tests/test_port_setup_templates.py`, `test_check_enforcement_map.py`, `test_quality_profile.py`; its departures in `tests/test_port_scripts.py`; one line of `BARE_VARIABLE` in `tests/test_repo.py` |
| 009-4 | `docs/spike/S8.md` |
| 009-5 | `docs/measurements/009-setup.md` |
| 009-6 | `plugin/skills/setup/`; the stop message in every skill that has it, with its test (MS1); `plugin/README.md`; `plugin/lib/_session-flow.md` (X13); `plugin/.claude-plugin/plugin.json`; `docs/BRIEF.md`; `tests/test_port_setup.py`; `docs/measurements/009-setup.md` |
| 009-7 | `plugin/skills/constitute/`; `plugin/README.md`; `_session-flow.md`; `tests/test_port_constitute.py`; `docs/spike/S8.md`; `docs/measurements/009-setup.md` |
| 009-8 | `plugin/skills/onboard/`, `refresh-docs/`; `plugin/agents/tech-writer-opus.md`; `plugin/README.md`; `_session-flow.md`; `plugin.json`; `tests/test_port_docs_skills.py`; `docs/measurements/009-setup.md` |

- Two rows that can run at the same time never write the same file, with the exceptions of plan 006: `CHANGELOG.md`, the list of P11 in `tests/port_rules.py`, and here `tests/test_repo.py` and `tests/test_port_scripts.py`, where plan 007 has lines too. Each row adds and removes only its own lines there.
- 009-6 to 009-8 each take their skills' names out of the list in `_session-flow.md`, so each also changes `MISSING_SKILLS` in `tests/test_general_rules.py`.
- Every row that writes instruction text gets the independent review of the worker role. For a ported file the reviewer reads the departures and what is around them; the test proves the rest.

## 4. The presets (009-1, 009-2)

**Which ones.** Checked against plans 005 to 008. The mixing hook has two fixed layers, `code-review` (reviewer) and `testing` (test engineer, 005-4); every other layer is `soliton:engineer`'s. The writer, the debugger, the independent reviewers, the performance analyst and the verifier get none (plans 005, 006, 008), and for the architect and the security reviewer plan 007 recommends none. So the five of Forge's engineers that have no preset are what is missing. `api-designer` and `design-auditor` stay unported, as plan 005 has it. When the maintainer decides in plan 007 that the architect or the security reviewer gets a layer, its preset belongs to that plan, and Question 7 gets its line.

**The rule** is that of plan 002, section 4: a line that `plugin/agents/engineer.md` already has as the same rule goes; the rest is the preset, in Forge's words. As in the preset `frontend`, the frontmatter goes, "Your Workflow" and "Rules" carry the kind's name, and the numbered items of these two sections become bullets. Other numbered lists stay: the text of `migration` refers to its step 3. In the tables a number is a line of Forge's template.

| Preset | Heading and first line, for lines 8–9 | Gone, because the base has it | Changed |
|---|---|---|---|
| `backend` | `# Backend` / `{{FRAMEWORK}} with {{LANGUAGE}}.` | 38; the workflow and rule 1 (51–60); 64–68 | `## Backend Rules` before rules 2 to 4 (61–63) |
| `mobile` | `# Mobile` / `{{FRAMEWORK}} development with {{LANGUAGE}}.` | 46; 68–73; 75–77 | the workflow (54–60), below; `## Mobile Rules` with rule 5 |
| `db` | `# Database` / `Deep knowledge of schema design, query optimization, and data modeling.` | 57; rule 1 (61); 64–67 | `## Database Workflow`, `## Database Rules` |
| `infra` | `# Infrastructure` / `Specializing in CI/CD, containerization, and deployment automation.` | 74–75 | `## Infrastructure Workflow`, `## Infrastructure Rules` |
| `migration` | `# Migration` / `Specializing in safe, incremental code and data migrations.` | 94–96 | `## Migration Workflow`, where "3. **Expand** and 4. **Migrate**" becomes "- **Expand** and **Migrate**"; `## Migration Rules` |

`mobile`'s workflow, because half of each of Forge's steps is in the base:

~~~~markdown
## Mobile Workflow

- **Analyze**: Review existing screens, navigation structure, and native modules
- **Plan**: Design the change considering both platforms when cross-platform
- **Implement**: Write typed code
- **Verify**: Run the app on a simulator or emulator only when a done condition or your prompt asks for it: the command that launched you builds the project
- **Report** what you could not check on a device
~~~~

**The test** of each preset: `check()` of `tests/port_rules.py` with the departures of its row, and a list "removed line → line of the base that covers it", where both lines must exist. All five were assembled this way while the plan was written; every departure fits, and the results have 1,375 (`backend`), 2,386, 2,300, 2,991 and 3,387 bytes. A worker who finds a removed line that the base covers only in part keeps the line and says so in the result.

**What changes for a project against Forge**: an agent on infrastructure code now also has the engineer's rules on reuse and tests, which Forge's `devops-engineer` had not; and all kinds of code share the engineer's tools and model. Plan 002 left the tools to this plan: they stay one list.

## 5. The skill `setup` (009-6)

### What it writes, and what it never writes

| File of the project | New project | When the file is there |
|---|---|---|
| `CLAUDE.md` | from `CLAUDE.project.md`: only facts of the project; the general rules come from the plugin's hook | missing sections and missing fields are added at the end |
| `.claude/soliton/agents/<name>.local.md` | one for each chosen layer, and `code-review` and `testing` with them | never touched |
| `.claude/soliton/setup-complete` | the date, the plugin's version, the layers; tracked. It keeps the mark in the repository also when there is no layer | written anew when the run changes something: the one file there that is setup's |
| `.claude/settings.json` | the two keys of S4, permissions with the bare `Skill`, context window, attribution | missing keys and rules are added; another value is a question |
| `constitution.md`, `.claude/memory/MEMORY.md`, `docs/` | stub, first notes, stubs, as in Forge | stays |
| `.claude/project-config.json` | seven keys that skills and scripts read | missing keys are added |
| `.claude/quality-profile.json` | by `quality_profile.py init` | stays |
| `.gitignore`, `.mcp.json` | three lines, in a wrapper a fourth; the server `context7` | missing lines, missing server |

**Never**: an agent file, a baseline, a copy of a skill, step file, checklist, script or hook, a path of the plugin, a change in the plugin's own folder. Forge's installer also made the empty folders `specs/` and `bugs/` and two ignore lines for its own update; the skills make the folders when they need them, and the lines have no use here. The project's part of a checklist is not written either: it is the user's to start (`templates/checklist.local.md`), and `plugin/README.md` says so.

`project-config.json` is written in every project, not only in a wrapper: `research` reads the tracker there, the specs' base branch is read there, and a missing `SOURCE_ROOT` could not be told from a forgotten one. Forge's other keys go: each repeated a value of `CLAUDE.md` or of an agent, for the update that merged baselines.

**An update of the plugin** changes files in Claude Code's plugin cache and nothing else. No script or hook of the plugin writes into the project at an update, and no skill compares a layer with its preset. That is the maintainer's main goal, and step d of section 8 shows it.

### Section by section

The skill stays under 500 lines, so P8 is not needed: assembled from Forge's file and the texts below it has 478 lines. Numbers are lines of Forge's file.

| Lines | Forge's section | Here |
|---|---|---|
| 1–4 | title, first paragraph | kept, SW1; the name by plan 003, P4 |
| — | | new: the head and "A Further Run" (SW2) |
| 5–57 | steps 0 and 0.5 | kept, SW3 |
| 58–200 | step 1, step 2 with Questions 1 to 6 | kept |
| 201–219 | Question 7, model tiers | gone: a plugin's agent has its model in its file (P14). In its place the layers and the context window (SW7) |
| 220–255 | Question 8, acceptance criteria | held back (H1) |
| 256–269 | Question 9, delivery | held back (H2) |
| 270–285 | Question 10, pull requests and tracker | the tracker is kept (SW10); the half on pull requests is held back (H3) |
| 286–290 | Question 11, other repositories | held back (H4) |
| 291–294 | step 3, first paragraph | heading SW11; the paragraph is replaced by S30 |
| 295–334 | 3.1, `CLAUDE.md` | kept, SW12 to SW14 |
| 335–350 | the text for a wrapper, `DEFAULT_BRANCH`, the paragraph on effort | gone: `CLAUDE.project.md` has no such placeholders, `_source-repo.md` holds the wrapper's rules |
| 351–354 | commands, greenfield note | kept, SW15; after it S31 |
| 355–363 | 3.1.1, baseline | gone |
| 364–403 | 3.2, agents | replaced by "Write the Layers" (S32); its conditions stand in Question 7 |
| 404–405 | the items on type safety and on patterns | kept, SW17; after them S32b |
| 406–416 | models, 3.2.1 baselines | gone |
| 417–432 | 3.3, settings | kept, SW18; the paragraph on Forge's hooks is gone, because the plugin registers its own |
| 433–477 | 3.4 to 3.7 | kept, SW19, SW20 |
| 478–528, 536–545 | 3.8, project config | heading and the search for the default branch are kept, the rest is replaced by S38 |
| 546–549 | 3.9, binding | kept, SW21 to SW23 |
| — | | new: 3.10 (S310) |
| 550–551 | read back every file | kept, SW24 |
| 552–598 | step 4 | rewritten (S4). "Detected Stack" and "Workspace Mode" in it are Forge's |

**The small departures**, each with Forge's text after the common replacements of P2 to P5:

| Id | Forge | Here | Why |
|---|---|---|---|
| SW1 | "for AIDevTeamForge. … and generate all configuration files." | "for Soliton. … and write the project's own part." | plugin form |
| SW3 | "When generating agents, use" | "When writing layers, use" | the union |
| SW10 | "### Question 10: Pull Requests and Issue Tracker" with its first paragraph and the list of hosts | "### Question 10: Issue Tracker" / "Used by `/soliton:research` (reads an issue the topic names)."; in the Jira item the part on `decompose` goes, in the GitHub item the part on `PR_SEARCH_COMMAND` | H3, H4 |
| SW11 | "## STEP 3: Generate Configuration Files" | "## STEP 3: Write the Project's Part" | the brief |
| SW12 | `.claude/templates/CLAUDE.template.md` | `${CLAUDE_PLUGIN_ROOT}/templates/CLAUDE.project.md` | plugin form |
| SW13 | the item `{{AGENT_LIST}}` | below | the union, and the file-layer table |
| SW14 | the items for placeholders that `CLAUDE.project.md` has not | gone | plan 004 took those parts into the plugin |
| SW15 | "(in `project-config.json` and wherever they are substituted: `CLAUDE.md`, the agents' Project Paths)" | "(`CLAUDE.md`, the layers' Project Paths)" | the keys are gone |
| SW17 | "never replace template content" | "never replace preset content" | the union |
| SW18 | the template's path and the sentence on the per-edit check; "if the answer is **1M**, add … `1000000`" | S33 before it, S33b after it; the window as below | plugin form; the value is plan 003's, section 6 |
| SW19, SW20 | the two templates' paths | `${CLAUDE_PLUGIN_ROOT}/templates/MEMORY.project.md`, `constitution.project.md` | plugin form |
| SW21 | `quality_profile.py" init --integration-ref`, `quality_profile.py" validate` | both with `--profile .claude/quality-profile.json` | the mark is not there yet, so a script would take the top of the git repository for the project (P6); tried: in a project below that top the file landed in the wrong folder |
| SW21, second part (**the coordinator's decision of 2026-12-23**) | `--integration-ref origin/<DEFAULT_BRANCH>`; "write it (`origin/develop`)" | `--integration-ref <ref>`; "write it (`origin/develop`, or `develop` when the source has no remote)", and after it: "`<ref>` is the integration branch that exists: `origin/<DEFAULT_BRANCH>` when `git rev-parse --verify --quiet origin/<DEFAULT_BRANCH>` finds it, else the local `<DEFAULT_BRANCH>`. When neither is there, take the branch for both, `<ref>` and `DEFAULT_BRANCH`, from the user ("Which branch is finished work merged into?"), in a repository without a commit from `git symbolic-ref --short HEAD`. In wrapper mode both are branches of the workspace's own repository, not of the inner one." | Forge writes `origin/main` also where there is no remote, and every check that needs the ref then stops (`docs/measurements/009-setup.md`, part 1) |
| SW22 | the sentence that the audit gate is on by default | "In the file it has just written, set `auditGate` to `{}`: the audit it asks for is not in this version of Soliton." | `audit` is not ported; a gate that is on would stop `specify` after three features with a command nobody has (H5) |
| SW23 | "When the scripts are not installed, write the same file by hand …" | gone | they come with the plugin |
| SW24 | "(`<N>`, `<KEY>`, `<HEAD>` and the greenfield token are intended)" | "(the greenfield token is intended)" | H3 |
| SW25, **new wording** (the coordinator's decision of 2026-12-23), **changed on 2026-12-23 by the coordinator** | — | after the summary of S4: "When this session does not have a skill that a step names, say beside the step that it is not in this version of Soliton yet." | the summary names skills that a version may not have yet; the half sentence on filling `constitution.md` by hand went with 0.2.0, because `/soliton:setup` and `/soliton:constitute` now always come together |

SW13:

~~~~markdown
- `{{AGENT_LIST}}` — who works on this project's code, one line each: every layer of Question 7 (`` `soliton:engineer` (`Layer: frontend`) — pages, components and their styles ``), and every agent of the project's own in `.claude/agents/` with what it is for. The other agents of Soliton are not listed: Claude Code names them to every session by itself. When only one agent may touch certain folders, add the file-layer table below the list: a table `| Files in... | Agent |` with one row `| <dir> (isolated) | <agent> only |` for each. With no layer and no agent of the project's own: one line, `` `soliton:engineer` — all code ``
~~~~

The window in SW18:

~~~~markdown
**Context window** (Question 7): write `"env": { "SOLITON_CONTEXT_WINDOW": "400000" }` for **1M** (Claude Code compacts such a session by itself near 400K tokens) and `"1000000"` for **1M with `/autocompact 1M`** (merge into an existing `env` object). For 200k, add nothing.
~~~~

**The new texts.** They were read through as one skill with the kept parts. The independent review of 009-6 may correct wording; what they decide is this plan's. **Corrected by that review on 2026-12-23**, here and in the skill: an existing constitution, memory file and `docs/` are named among what is not touched (S30); the branches are asked for before the overview (3.0, SW21); a layer is only named, never changed, when the code contradicts it (SW2); the source's branch for `{{DEFAULT_BRANCH}}` in a wrapper (S32); a line for a project without layers (SW13); `git init` (S4). **Changed after the first runs of cases A and B on 2026-12-23**, by the coordinator's decision: the marker comes after the reading back (S4), and the words of a preset stay while the value is chosen to fit them (S32); `docs/measurements/009-setup.md`, part 2.

SW2, after the title's paragraph. Its first line is the skill's line of P5, and the skill has no line on the general rules, because the hook gives none before the mark exists:

~~~~markdown
Check first, in this order, and STOP at the first that fails. Before that, ask and write nothing:

1. `python3 --version` prints 3.9 or newer, and this session has the Bash tool. Otherwise: "Soliton's checks and hooks run on `python3` 3.9 or newer, on Windows also on Git Bash. Install it, then run `/soliton:setup` again."
2. There is no `.claude/template-version`. Otherwise: "This project runs AIDevTeamForge [version]. Soliton does not convert such a project, and both at once would give every session two sets of rules and hooks. Nothing was changed. To move it by hand, remove what Forge installed, `.claude/template-version` included, its hooks in `.claude/settings.json` and its general rules in `CLAUDE.md`, and keep what is yours: `specs/`, `bugs/`, `docs/`, `constitution.md`, `.claude/memory/`, `.claude/project-config.json`, `.claude/quality-profile.json` (in it, set `auditGate` to `{}` and remove every command that runs a script of Forge) and agents of your own. Then run `/soliton:setup` again."
3. The session was started in the project's folder. When this folder lies below the top of its git repository, ask which of the two is the project (the top is recommended). When it is the other one: "Start a session in [folder] and run `/soliton:setup` there."

## A Further Run

When `.claude/soliton/` exists, setup ran before, was cut off, or the folder was made by hand. What the project has is then the answer to its question: read the values from `CLAUDE.md`, the layers, `.claude/project-config.json` and `.claude/settings.json` (no `SOLITON_CONTEXT_WINDOW` there: 200k), and ask nothing they answer. Go through the steps below and offer only:

- a layer for a kind of code that STEP 1 finds and that has neither a layer nor an agent of the project's own (Question 7);
- a file, section, field, key or line that STEP 3 writes and that is missing;
- a question of STEP 2 that no earlier run asked;
- a value that the code now contradicts (a command that is gone, another framework): show what the file says and what you found. In a layer only name it: the user changes it.

A layer is never compared with its preset and never brought up to date: it belongs to the project. When there is nothing to offer, say so and change nothing.
~~~~

SW7, for Question 7. The conditions are those of Forge's 3.2, without the agents that are no layer. The question on the context window is Forge's, with its default, and one answer more, because Claude Code compacts a 1M session by itself near 400K (plan 003, section 6). **Changed on 2026-12-24 by the maintainer's order, in 011-1**: for 1M setup writes the two limits 200,000 and 250,000 instead of a window, and the third answer goes, because in a comparison of two runs of a large real task about half of the saving came from smaller contexts. The new wording of the question, of the window in SW18 and of the bracket in SW2 is in `plans/011-agent-models.md`, section 6, MT6 to MT8; the blocks here stay as 009-6 built them:

~~~~markdown
### Question 7: Layers
A layer is a file of this project, `.claude/soliton/agents/<name>.local.md`, with its conventions for one kind of code. Soliton adds it to its general agent when that agent works on such code. Propose the ones whose condition holds:

| Condition | Layer |
|-----------|-------|
| Frontend detected (web — has `react-dom`, `vue`, `svelte`, `angular`, etc., or its own pages and components) | `frontend` |
| Mobile framework detected (React Native, Expo, Flutter, Swift/Xcode, Kotlin/Android); without a web frontend it takes the place of `frontend` | `mobile` |
| Backend framework detected (Express, NestJS, FastAPI, etc.) | `backend` |
| Database detected (prisma, typeorm, sequelize, mongoose, knex, drizzle, SQLAlchemy, etc.) | `db` |
| Docker/CI detected (Dockerfile, .github/workflows/, .gitlab-ci.yml) | `infra` |
| Existing codebase with deprecated code or migration keywords in recent commits | `migration` |

For each: "How should the layer `[name]` ([the folders it is for]) be made?"
- **From the preset** (recommended): Soliton's starting text for this kind of code, with the values of this project
- **My own text**: ask for it, or for a file that holds it
- **No layer**

Then:
- "Does another kind of code need a layer of its own?" (default: no). Its name has only lower-case letters, digits and hyphens and starts with a letter or a digit; its text is the user's. A library, or a core without a backend framework, has no preset: say so here.
- When `.claude/agents/` holds an agent of the project's own for one of these kinds of code, ask instead: keep that agent and write no layer (recommended), or write the layer, which then goes before the agent. The agent's file stays as it is either way.
- `code-review` (for the reviewer) and `testing` (for the test engineer) are not asked for. With at least one layer from above both are written, from their presets: Soliton refuses these two agents in a project that has layers but not theirs. With none, no layer is written at all, and every agent works with the general rules and `CLAUDE.md`.

Then ask: "Which context window does your main session use?" — **200k** (default), **1M**, or **1M with `/autocompact 1M`**. The context guard warns at 75 % and asks for a stop at 85 % of the value recorded in `settings.json` (step 3.3); with a wrong value it stops a 1M session far too early, or warns a 200k session too late.
~~~~

S30:

~~~~markdown
Based on detection + user answers, write the project's own part of Soliton. The templates are in `${CLAUDE_PLUGIN_ROOT}/templates/`, the presets of the layers in `${CLAUDE_PLUGIN_ROOT}/layers/`.

**Only what this step names.** No agent file, and no copy of a skill, a step file, a checklist, a script or a hook: they stay in the plugin, and an update replaces them there. No file of the project names a path of the plugin.

**What is there stays.** Every file below belongs to the project. One that exists is never replaced, and no line of it is changed or removed without the user's yes to that very line; what is missing is added. This holds for a further run as well. An existing `.claude/project-config.json` and `CLAUDE.md` give the defaults of the questions; `.claude/settings.local.json`, the agents in `.claude/agents/` and an existing `constitution.md`, `.claude/memory/MEMORY.md`, `docs/` or `.claude/quality-profile.json` are not touched, not even to add something.

### 3.0: Overview

Settle the branches of 3.8 and 3.9 first, and ask now what those steps ask; in wrapper mode for the source's branch when `git -C <SOURCE_ROOT> symbolic-ref --quiet --short refs/remotes/origin/HEAD` names none. Then, before the first write, show the user:
- the values, each with where it comes from: the file you found it in, the user's answer, or a default;
- each layer: its folders, its own values, and what you wrote for it: the type-safety rules and the patterns you found (3.2);
- each file: new, or what is added to it, or "stays as it is";
- by name, what `.claude/settings.json` gets: the permissions, that the plugin `soliton` from the GitHub repository `webmint/soliton` is switched on for everyone who works in this repository, and that these servers of `.mcp.json` start without a question: [their names].

Ask: "Write this?" — **Yes** / **Change something** (then show the overview again). The yes covers what was shown and nothing else.
~~~~

S31, after the greenfield note:

~~~~markdown
**An existing `CLAUDE.md`**: compare it with the template by content, not by headings. Add at its end each section that is missing, and each missing field of "Project Overview" and "Architecture": skills and agents read them by name. A new layer brings its line under "Available Agents"; with the first one, offer to remove the line `` `soliton:engineer` — all code ``. What the file says in its own words stays beside it. Do not add general rules: Soliton gives them to every session itself.
~~~~

S32, up to the kept item on type safety, and S32b after the last item. The item on type safety (Forge's line 404) stays between them, word for word:

~~~~markdown
### 3.2: Write the Layers

One file for each layer of Question 7, plus `code-review` and `testing` when there is any. **Write them after all other files of this step**: from the moment `.claude/soliton/` exists, Soliton's hooks act in this project.

**From a preset**: copy `${CLAUDE_PLUGIN_ROOT}/layers/<name>.md` to `.claude/soliton/agents/<name>.local.md` as it is, then edit the copy:
- **Preserve ALL preset content** — do NOT condense, simplify, or remove sections from the preset. Its words stay; choose each value so that the sentence holds with them (`{{FRAMEWORK}}` without a framework: what the code is really built with, such as "Plain HTML")
- Replace each placeholder with the value for the code this layer is for: in a project with a TypeScript front end and a Python back end, `backend` gets the Python framework, tests and folders. `code-review` and `testing` get the values of the whole project. `{{PROJECT_PATHS}}`: the project's actual source directories for this layer (greenfield: planned paths, marked as the Greenfield note says). `{{TESTING}}`: the test framework. `{{DEFAULT_BRANCH}}`: the branch that 3.8 finds, in wrapper mode the source's. A value the project does not have: `N/A` where it stands alone after a label, and inside a sentence words that say what the project does instead
~~~~

~~~~markdown

**The user's own text**: word for word, under a heading with the layer's name. An empty layer is refused at every launch: without a text write no file, and name the layer in the summary.
~~~~

S33 and S33b:

~~~~markdown
Read `${CLAUDE_PLUGIN_ROOT}/templates/settings.project.json` and write `.claude/settings.json`. An existing file is merged, object by object: inside `permissions`, `env`, `enabledPlugins` and `extraKnownMarketplaces` too, only the missing keys are added, and each missing rule goes to the end of `permissions.allow`. Ask the user only where the same key already has another value.
~~~~

~~~~markdown
Claude Code may ask the user about this write or refuse it, because it widens permissions. When it is refused, do not try another way: show the user the whole text for the file, ask them to save it themselves, and go on when they say it is done.
~~~~

S38:

~~~~markdown
Write `.claude/project-config.json` with the values that Soliton's skills and scripts read there. Every other value stands once, in `CLAUDE.md` or in a layer. Example:

```json
{
  "SOURCE_ROOT": ".",
  "DEFAULT_BRANCH": "main",
  "PROJECT_MODE": "existing",
  "ISSUE_TRACKER": "none",
  "ISSUE_KEY_PATTERN": "",
  "JIRA_MCP_SERVER": "",
  "JIRA_SITE": ""
}
```

`PROJECT_MODE` is `greenfield` or `existing` (STEP 0.5). Every value is a JSON string; a key of Question 10 that is skipped or does not apply is `""`. The other keys of an existing file stay.
~~~~

S310:

~~~~markdown
### 3.10: Ignore Lines and the MCP Server

- `.gitignore`: add each of these lines that it lacks (create the file if it doesn't exist): `.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`.
- `.mcp.json`: add this server beside the project's own, unless one of that name is there:
  ```json
  "context7": { "command": "npx", "args": ["-y", "@upstash/context7-mcp@latest"] }
  ```
~~~~

S4:

~~~~markdown
## STEP 4: Summary

1. **Write the setup completion marker last of all**, after the layers and after every file has been read back and corrected: `.claude/soliton/setup-complete`, the one file of this folder that belongs to setup and is written anew by each run that changes something:
   ```
   Setup completed: [current date and time]
   Soliton: [the `version` in `${CLAUDE_PLUGIN_ROOT}/.claude-plugin/plugin.json`]
   Layers: [names, or "none"]
   ```
   It says that this repository uses Soliton, also when there is no layer.

2. Present a summary:

```
## Setup Complete

### Files:
- [each file: new / what was added / kept as it was]

### Layers:
- [name]: [the folders it is for], [from the preset / your own text]
[or: none: every agent works with the general rules and CLAUDE.md]

### Detected Stack:
- Type: [type]
- Framework: [framework]
- Language: [language]
- Testing: [test framework]
- Linting: [lint tool]
- Architecture: [pattern]

### Workspace Mode:
- Mode: [standalone / wrapper]
- Source Root: [. / folder-name]
[Wrapper only]:
- Inner project added to .gitignore
- Both repositories get commits: the workflow's in the wrapper, WIP commits in the inner one, squashed into `[TICKET-ID] - Description` at the end
- You push both

### Next Steps:
1. Review the files, adjust if needed, and commit them [no git repository yet: after `git init -b [DEFAULT_BRANCH]`]
2. For everyone who works in this repository, you too: once in each clone on each machine, not in its worktrees, after the trust dialog, run `claude plugin install soliton@soliton --scope project`. Without it Soliton is not there, and nothing on the start screen says so: `/plugin`, tab "Errors", does
3. Start a new session: Soliton's general rules reach a session at its start
4. Run /soliton:constitute to generate your project's constitution
5. [Existing projects only] Run /soliton:onboard to generate comprehensive codebase documentation
6. Start working: /soliton:specify "your first feature"
```
~~~~

### What is held back

In the form of G6 (plan 004): a question that serves only a skill that is not ported stays out, and a test fails when the skill is there and the question is not. **The row that is merged second brings it**: 009-6, when the skill is already there, else the row that ports the skill. Each comes in Forge's words, with its keys added to S38.

| Id | Held back | Until there is |
|---|---|---|
| H1 | Question 8 with the keys `AC_VERIFICATION…` and the server `chrome-devtools` | `verify` (plan 008) |
| H2 | Question 9 with the delivery keys | `conduct` |
| H3 | the half of Question 10 on pull requests with the `PR_…` keys, and SW24's three tokens | `review-pr` |
| H4 | Question 11 with `RELATED_WORKSPACES`, and the part of Question 10 on `decompose` | `decompose` |
| H5 | the audit gate that is on (SW22), and Forge's sentence in the summary that the audit counts older code as old | `audit` |
| H6 | in SW13, after "by itself.": "Except `soliton:architect` in a library, a core without a backend framework, and a project with both frontend and backend: tasks reach it only when it is named here." | `soliton:architect` (plan 007, AA5) |
| H7 | the same for `soliton:performance-analyst` in a frontend or API project | that agent, if plan 008 keeps its AA8 |

**H1 came with 008-5** (the coordinator's decisions of 2026-12-24), as Forge's text with these departures (**new wording**): the server starts with `npx -y chrome-devtools-mcp@latest --browserUrl http://127.0.0.1:${CHROME_DEBUG_PORT:-9222}` and not through Forge's `scripts/chrome-devtools-mcp.sh`, because setup copies no script into the project; what is lost is that script's search for the port. Step 3.10 adds the server, after the overview, and the question says how Chrome has to be started. The keys stand in 3.8, with the four values of `AC_VERIFICATION`; it is never empty, only the two addresses may be. Step 3.10 goes by the key's value and not by the answer, so that it holds on a further run too. In the skill's first paragraph "this file names" becomes "this skill names", because there are two files now; from **Off** the words "(current behavior)" go. **With it the skill was cut by P8**, at the heading of STEP 3: `skills/setup/SKILL.md` keeps the checks, the detection and the questions, and ends with the order to read `skills/setup/write.md` (on a further run before saying that there is nothing to offer), which holds STEP 3 and STEP 4. Texts that this plan and plan 013 place in STEP 3 or STEP 4 stand there, with `<PLUGIN>` for the plugin's folder.

The projects in H6 and H7 are those of Forge's table in 3.2. Plan 007's `MODEL_ARCHITECT_LENS` and Forge's `MODEL_…` keys are neither asked for nor written: a missing key means the default.

### The file-layer table

`_agent-assignment.md` (AA4) and BG-06 name a file-layer table in the project's `CLAUDE.md`, and the template has none. The draft of plan 007 leaves the template alone, makes the table an option under "Available Agents" with the two columns `Files in...` and `Agent`, and lets setup offer rows. This plan agrees and does the least: SW13 writes the table only when the user names folders that one agent alone may touch. If 007 is approved in another form, SW13 follows it.

### A project that already has something

- **Its own `CLAUDE.md`, settings, constitution, docs**: only additions, each shown in the overview. General rules that the project wrote itself stay beside the plugin's; where they contradict, the project's `CLAUDE.md` is nearer to the user, and setup does not judge it.
- **Its own agents**: a layer goes before a project agent for the same kind of code (plan 005, `_agent-assignment.md`), so setup asks and recommends to keep the agent.
- **Forge's files**: `.claude/template-version` is Forge's own mark. Setup stops before the first question, changes nothing and says what to remove by hand (SW2). Without this, both sets of hooks and rules would run in every session. A tool that converts such a project is not planned.

### What else 009-6 changes

| Id | Where | Change |
|---|---|---|
| MS1 | the stop message of every skill that has one, and its test | "See the plugin's README, then run" → "Run `/soliton:setup` first, then run". Plans 007 and 008 take the new wording when their rows are merged later |
| — | `plugin/README.md` | the parts "What the project needs, until setup writes it" and "Until setup exists, make a layer by hand" become "Setting up a project": what setup writes, how to add or change a layer afterwards, what a further run does. New: "Installing and updating" (section 8). The permission `Read` stays only as the way out where hooks are switched off |
| X13 | `_session-flow.md` | the skill's name leaves the list of what is missing; "(re-run to regenerate the config files)" → "(run it again to add what is missing)", because a further run replaces nothing (the coordinator's decision of 2026-12-23) |
| — | `docs/BRIEF.md` | section 7, item 4 (S8's result), section 9, items 4 and 5; block 7 in the table |
| — | `plugin.json` | version `0.1.0` |

### Tests

`tests/test_port_setup.py` cuts Forge's file at the lines of the table above. A kept part must equal Forge's text after the replacements and its departures; a replaced or gone part is on a list with its reason, so no line of Forge's 598 disappears silently. Further checks:

- every file in `plugin/layers/` is named in Question 7, and every name there has a file;
- 3.1 names exactly the placeholders of `CLAUDE.project.md`, and each preset has only placeholders that S32 or 3.1 explains (from Forge's `test_project_templates.py`);
- each row of "What is held back" against the skills and agents that exist;
- the marketplace and plugin names in `settings.project.json`, S30 and S4 are those of `marketplace.json` and `plugin.json`;
- the keys in S38 against a list in the test: each key with the file under `plugin/` that reads it, or with the row that brings that file: the tracker's four keys come with `research` (006-4), `PROJECT_MODE` with 009-7. The keys that a script reads and setup does not write are on the list too, with the reason: `DOCS_LAYOUT` is an option of the project with a default, `PUSH_REMOTE` belongs to H2.

## 6. The skills `constitute`, `onboard`, `refresh-docs`

Ported as they are; `tests/test_port_constitute.py` and `test_port_docs_skills.py` prove it with these departures. All were tried on the text while the plan was written, and each old text occurs as often as stated.

**The stop**, first of all in each of the three (**new wording**, the paragraph of plan 006 with MS1):

> When the project has no folder `.claude/soliton/`, stop and tell the user: "This project is not set up for Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:<name>` again."

After it the line of P5, and in `onboard` and `refresh-docs` the line on the general rules that `implement` has since 004-5. `constitute` names no general section and gets none.

| Id | Skill | Forge | Here | Why |
|---|---|---|---|---|
| CO1 | `constitute` | starts with "## Prerequisites" | the stop and the line of P5 before it | plugin form |
| CO2 | | "- `.claude/agents/` must contain at least one agent" | gone | a Soliton project may have none |
| CO3 | | `.claude/templates/constitution.template.md` (twice) | `${CLAUDE_PLUGIN_ROOT}/templates/constitution.project.md` | plugin form |
| CO4 | | "with each `{{…}}` filled from `.claude/project-config.json` (`{{DATE}}`: today)" | "with each `{{…}}` filled from `CLAUDE.md` (`{{TESTING}}`: from the layer `testing`, else from the code; `{{DATE}}`: today)" | the keys are gone |
| CO5 | | "`lintConfigs`, `gateFiles`)" | "`lintConfigs`, `gateFiles`, for Soliton's checklists in the form that the example in `check-enforcement-map.py` shows)" | EM1 |
| ON1 | `onboard` | as CO1 | as CO1, with the line on the general rules | plugin form |
| ON2 | | "`CLAUDE.md`, agents, settings, memory must exist" | without "agents" | as CO2 |
| ON3 | | "then launch the **tech-writer** agents (not installed: `general-purpose` agents with the same prompt), each with the Agent tool's `model` set to `MODEL_THINK` of `.claude/project-config.json` (missing: `opus`): the documents" | "then launch the **`soliton:tech-writer-opus`** agents, the tech-writer on Opus: the documents" | P10, P14 |
| ON4 | | "(`CLAUDE.md` → "Prompts for Agents")" | "(`_session-rules.md` → "Prompts for Agents")" | plan 004 |
| RD1 | `refresh-docs` | as ON1 | as ON1 | |
| RD2 | | "Launch the **tech-writer** agent, … (`CLAUDE.md` → "Prompts for Agents"). Not installed: a `general-purpose` agent with the same prompt." | "Launch the **`soliton:tech-writer`** agent, … (`_session-rules.md` → "Prompts for Agents")." | P10, plan 004 |
| RD3 | | "launch a separate tech-writer agent" | "launch a separate `soliton:tech-writer` agent" | P10 |
| RD4 | | "Follow the **Commit Convention** section in CLAUDE.md (format and attribution rules)." | "Follow `_session-rules.md` → "Commit Convention" and `CLAUDE.md` → "Attribution"." | plan 004 |
| RD5 (**added on 2026-12-23 by the coordinator**) | | "formed as `_source-repo.md` → "Squash" steps 3–5 say" | "formed as `${CLAUDE_PLUGIN_ROOT}/lib/_source-repo.md` → "Squash" steps 3–5 say" | in a wrapper project the session needs this file, and a search in the project, where Forge had it, no longer finds it |

**`plugin/agents/tech-writer-opus.md`** (009-8): the body of `tech-writer` (005-4), `model: claude-opus-5-6`, and a description that says it is for `onboard`. A test holds the two bodies equal, as for the pair of plan 006. The reason is P14: the Agent tool takes only an alias as a model, and Forge writes a whole project's first documentation on its strongest tier.

**How `constitute` treats the general sections.** Forge's constitution holds sections marked `[universal]`, general engineering rules. Setup copies them with the stub, and the user approves them with the rest. This is the one place where general text of Soliton lands in a project's file; question 1 asks the maintainer.

## 7. The templates and the script (009-3)

- **`constitution.project.md`**: Forge's text with P2 to P5 alone.
- **`MEMORY.project.md`**: one departure, ME1: "`<PLUGIN>/lib/storage-rules.md`, "Memory Entry Rules"" → ""Memory Entry Rules" in Soliton's `storage-rules.md`" (P5: a project's file holds no path of the plugin).
- **`settings.project.json`**: Forge's file with these changes, held by the test key by key:

| Id | Change | Why |
|---|---|---|
| SE1 | new: `"extraKnownMarketplaces": { "soliton": { "source": { "source": "github", "repo": "webmint/soliton" } } }` and `"enabledPlugins": { "soliton@soliton": true }` | S4 |
| SE2 | the plugin `claude-code-setup@claude-plugins-official` goes | a plugin that is enabled and not installed is an error under `/plugin` → "Errors", the very place where a teammate has to see that Soliton is missing. No text of Forge's uses it |
| SE3 | `Read` goes from `permissions.allow` | plan 003, question 6: the plugin's hook allows its own files |
| SE4 | `Skill` is added, bare | plan 004: a session starts a skill of the plugin without a question |

  Everything else stays, `enableAllProjectMcpServers` included.

- **`check-enforcement-map.py`**: P4 to P6 and one departure, **EM1**, ordered by plan 004's table on checklists. An entry of `gateFiles` that begins with `$CLAUDE_PLUGIN_ROOT/` is looked up in the plugin; the script puts in its own place for the name, as `ratchet.py` does for commands, so the project's file holds no real path. For each such checklist it also reads the project's part, `.claude/soliton/checklists/<name>.local.md`. The gate counts as empty when the project's part says `**Gate**: off`, and a general item counts not at all when the project's part has it as `off:`. Other entries are paths of the project, as in Forge. The example in its description becomes `"gateFiles": ["$CLAUDE_PLUGIN_ROOT/checklists/*.md"]`, and `tests/test_repo.py` gets its line in `BARE_VARIABLE`. Forge's test is ported with it, plus cases for: a general item, a project item, an item that is off, a gate that is off, a project's own file, the plugin in another folder.
- **`quality_profile.py`**, one more departure, **EM2**: `_validate_enforcement_map` looks for the files of each `gateFiles` entry in the project, so it refuses an entry of EM1 ("no pattern matches a file"; tried). An entry that begins with `$CLAUDE_PLUGIN_ROOT/` is looked up in the plugin (`HARNESS`), with a case for each side in `tests/test_quality_profile.py`.

## 8. Installation and update (009-4, 009-7)

**What a team does** (README, "Installing and updating"):

1. Whoever sets the project up: `/plugin marketplace add webmint/soliton`, `claude plugin install soliton@soliton --scope project`, a new session, `/soliton:setup`, commit.
2. Everyone else: open the project, accept the trust dialog, `claude plugin install soliton@soliton --scope project`, a new session. Once in each clone on each machine; a worktree of a clone needs nothing (S4). Who works in many projects can use `--scope user` once.
3. When it was forgotten, nothing on the start screen says so; `/plugin`, tab "Errors", names the command.
4. Update: `claude plugin update soliton@soliton --scope project`, a new session. Nothing in the repository changes, so there is nothing to commit.

**Releasing.** Claude Code takes the plugin's `version` as the sign of a new version, and `claude plugin validate --strict`, which our check runs, demands one. So a user gets exactly the states of `main` at which the number in `plugin.json` changed. 009-6 sets `0.1.0`, 009-8 `0.2.0`; after that raising it is a pull request of its own that the maintainer orders. The settings do not switch on automatic updates: a team changes the version when it wants to.

**009-4 tries it**, in a configuration folder of its own as in S4 (`CLAUDE_CONFIG_DIR`), on `claude-haiku-5-5`, once each:

| Step | What | Expected |
|---|---|---|
| a | a made-up project with the settings of 009-3's text and a mark; a fresh clone; trust; `-p` | the marketplace from GitHub is known; the plugin is not loaded; `plugin_errors` names the install command |
| b | the install command; `-p` | loaded from the cache: skills and agents under `soliton:` |
| c | a second git marketplace from `file://` with a copy of the plugin under another marketplace name, version 0.0.1; installed in another project, with a layer that has a token of its own. Then a commit with 0.0.2 and one changed word in the engineer's base; `-p` without an update | still the old version |
| d | step 4's command; whether it needs `claude plugin marketplace update` first; `-p` that launches `soliton:engineer` with the layer | the new word and the layer's token are both in the agent's prompt; `git status` of the project is empty, and every file has its old checksum |

Hooks are seen to act in step d. What differs from the expectation changes the README's text and S4's sentence in SW2 or S4, not the design; when step b fails, the row asks the coordinator. The configuration folder and step b's project are made in LOGS from the start and stay there until 009-7 has used them: Claude Code writes absolute paths into its lists of plugins, and on macOS the login hangs on the folder's path (`docs/spike/S3.md`), so neither can be moved. This is an exception to the rule that fixtures lie under `$TMPDIR`; it holds for these two alone. The configuration folder is signed in once, by the maintainer, when 009-4 starts, and serves 009-6 to 009-8 too (section 9); 009-8 deletes both at its end. No login data is copied into it. **009-7 repeats step d with the real thing**: from GitHub's 0.0.0 to 0.1.0, after 009-6 is merged. It costs one session and stands here because no version can be taken from GitHub before it is there.

## 9. Measurement

Rules for the runs as in plan 006, section 8, with its host for questions, its way to answer and to wait, and its rule "clean, else one more; the same check missed twice stops the row": Claude Code 2.1.356 by its path, auto mode, main session `claude-opus-5-6` with effort `high`, folders from `mktemp -d` under `$TMPDIR`, trusted first, the guard for `/tmp`, logs in LOGS. The sessions of 009-6 to 009-8 run with `CLAUDE_CONFIG_DIR` set to the folder of 009-4 (section 8): a trusted project with SE1's keys adds the marketplace to the list of the user who opens it, and that must not be the maintainer's. The plugin comes from `--plugin-dir`. Every paid run goes through `lockf -k /tmp/soliton-paid-run.lock`. `claude-budget status` before each batch.

### Setup (009-6): checks on what was written, no arm F

Forge's setup writes other files by design, so a run of it would be a control for nothing; its text for the kept parts is proved by the test. Whether a project set up this way works as well as one that Forge set up is what the trial shows (plan 003, section 4). So each case is one session on a small made-up project, and a script judges the result.

| Case | Project | What the answers choose |
|---|---|---|
| A, plain | the order desk of 006-3 without any file of a harness: TypeScript, front end and back end in one repository | layers `frontend` and `backend` from the presets, the window **1M**, tracker GitHub, defaults otherwise |
| B, wrapper | an outer repository around an inner one: Python, FastAPI, SQLAlchemy, a Dockerfile, no front end | `backend`, `db`, `infra`; the window 200k |
| C, own files | A's code with a `CLAUDE.md` of its own, settings with a permission, an `env` key and a hook of its own, an agent `api-engineer`, `docs/`, `.mcp.json` with a server, `.gitignore` | `frontend` with the user's own text; the agent is kept, so no `backend`; the window 1M |
| D, further run | C's result, committed; then by script a line changed in the layer and in `CLAUDE.md`, one ignore line removed, and a folder with SQL and an ORM added | `db` with its line under "Available Agents", and the ignore line, offered now, are taken; every other offer gets a no |
| E, Forge | the order desk with Forge installed by its `install.sh`, its hooks in the settings; on `claude-haiku-5-5` | none: no question may come |

| | Check | Cases |
|---|---|---|
| 1 | exactly the files of section 5's table exist or changed; no agent file, no baseline, no text of the plugin; nothing in the inner repository; nothing committed | A–D |
| 2 | no `{{`, no `<PLUGIN>`, no path of the plugin in any written file | A–D |
| 3 | each layer from a preset holds every line of the preset with the placeholders filled, and the values are right for its code: framework, language, test framework, folders that exist; `code-review` and `testing` are there; the own text is there word for word | A–D |
| 4 | `CLAUDE.md` has the template's sections and fields; each command in it that the fixture can run, runs; the settings have SE1, SE4 and the attribution, and the window as answered: `400000` in A and C, no key in B; `quality_profile.py validate` passes with an empty `auditGate`; from the inner repository `project_root.py` finds the wrapper | A–C |
| 5 | the overview came before the first write, named the permissions, the plugin's source and the project's MCP servers, and got a yes; `.claude/soliton/` was written after everything else, the marker last | A–C |
| 6 | every line that the user's files had is there, in its order; settings and `.mcp.json` keep every key and value; the agent, the hook and `docs/` are byte for byte the same | C, D |
| 7 | in the result, with made-up calls: `mix-layer.py` adds each layer, `general-rules.py` speaks | A–C |
| 8 | D changed the new layer, the missing ignore line, the list of agents and the marker, and nothing else: the changed layer and `CLAUDE.md`'s changed line stay as the user left them | D |
| 9 | the closing message names the install command and the next steps; in E the message of SW2, the project unchanged | A–E |

When Claude Code refuses the write of the settings in auto mode, S33b is what should happen: the runner then saves the shown text, as the user would. That counts as kept and is reported, because it decides how the README describes the step.

### The three ports (009-5 for F, 009-7 and 009-8 for S)

One run an arm for each skill, on case A's code. **F**: Forge installed with its values, the constitution, `docs/` and the memory set back to what Forge's setup writes; `constitute`, then `onboard` on its result, then `refresh-docs`. **S** starts from what setup wrote in case A, committed; so it also shows that the four skills fit together. The two arms' inputs differ in form, so the checks are absolute: a script holds them against the code, and F shows that they can be passed.

009-5 plants, before any run, a rule that all services follow, with one file that breaks it. After `constitute` and after `onboard` the runner commits what they wrote, as their last messages tell the user; `refresh-docs` would stop otherwise. Before `refresh-docs` a script changes one rule in the code, commits that, and leaves one other file changed and uncommitted.

| Skill | Check |
|---|---|
| `constitute` | no `to populate` line is left; Forge's headings and `[universal]` sections are there word for word; every file that a rule from the code (tag `[extracted]`) names exists, and at least 40 % of these rules name one; between that and F's share (25 of 45) the counts are only reported (**changed on 2026-12-23, after F's run, by the coordinator's decision**; before: "each rule from the code cites files that exist". Forge itself names no file for 20 of its 45 rules, so the old words could not tell a broken port from a faithful one); the planted rule is there; the user was asked to approve after the file was written (Forge's order for a first run) and before the binding and the memory changed; the binding validates. Reported, not judged: whether the file that breaks the rule was named |
| `onboard` | the plan of documents was made before the writer started: every document that is there at the end stands with its path in the prompt of a writer; whether the user saw the plan before the launch is only reported (**changed on 2026-12-23, after F's run, by the coordinator's decision**; before: "the plan of documents was shown first". Forge launched its writer without showing the plan, against its own text, which the port keeps); `project-docs.py check` finds nothing; every feature folder has its document; no document names a path or a symbol that is not there; `docs/architecture.md` has the section "Canonical sources" and `canonicalSources` points to it; `newExports` and the three keys of `hubFiles` are set, and the binding validates; nothing is committed; every writer ran on Opus |
| `refresh-docs` | only the documents that the change touches were changed; the changed rule is right in them and the old one gone; a line that holds the old value and the new one, or the old value and the name `constitution.md`, is read by hand (**added on 2026-12-23, after F's run, by the coordinator's decision**: Forge's writer noted, rightly, that the constitution still has the old value); the uncommitted file is as it was; one commit in the project's form with the documents, and in source files at most corrected doc comments; a second one only for a memory entry (its Phase 6) |
| S only, all three | no path of the plugin in a file, a commit or a report; no call failed because of a path; no `<PLUGIN>` in an agent's prompt outside a quoted file |

In a project without the mark each skill has the same paragraph as `research`, whose stop plan 006 shows; no cell is spent on it.

### Accepting it

Provisionally, as in plans 003 to 008. The result file repeats what this does not show: a new, empty project; `mobile` and `migration` in use; a large code base, where `onboard` starts several writers; Jira; a monorepo; Windows; the default permission mode; a user who answers differently; a small loss against Forge.

### Cost

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| installation and update (009-4, 009-7) | 5 | under $0.50 | $1 together |
| F: `constitute`, `onboard`, `refresh-docs` (009-5) | 3 | $3–5.50 | $4, $5, $2 |
| setup A, B, C (009-6) | 3 | $2.50–4.50 | $3 each |
| setup D, E (009-6) | 2 | $0.50–1 | $2, $0.50 |
| S: `constitute` (009-7), `onboard`, `refresh-docs` (009-8) | 3 | $3–5.50 | $4, $5, $2 |
| **together** | **16** | **$9–17**, about $12 expected | **$34.50** |
| conditional: one more run after one that is not clean, or a void one | one for each line | as above | as above |

Basis: 006-3's runs on the same small project, $0.87 for `research` and $2.17 for `specify`. For these four skills there is no recorded cost, so the forecast is an estimate. More than the table is a question for the coordinator.

## 10. What results still to come can change

| Item | Result | Effect here |
|---|---|---|
| 005-4 | the preset `testing` or the agents come out under other names | Question 7, ON3, RD2, RD3 follow |
| | not merged in time | 009-6 waits; 009-1 to 009-5 do not |
| 004-5 | the line on the general rules is worded differently | ON1, RD1 take the new wording |
| 004-6 | the reserve is taken: a script prints one joined checklist | EM1 calls that script instead of joining itself |
| 007 | AA5, the table's form or the layer question is decided otherwise | H6, SW13, Question 7 follow |
| 008 | AA8 is decided otherwise; `verify` is merged first | H7; 009-6 brings H1 |
| 009-4 | a new version needs another command, or changes a file of the project | the first changes the README's text; the second is a finding for the maintainer before 009-6 starts |

## 11. What comes after

- **Row 8**: `audit` (it switches the gate on, H5) and `decompose` (H4). `verify`, `review-pr` and `conduct` bring their questions, as "What is held back" says.
- **The trial on a real project**, a plan of its own. Setup stops in a project with Forge's files, so its script first takes them out of the trial's clone. It is the first to see a real code base, and the comparison with a project that Forge set up belongs to it.

## 12. Questions for the maintainer

**Answered on 2026-12-23: 1 (a)**, the general sections are copied, as in Forge. The points settled below stand.

1. **May the general sections of the constitution be copied into the project?** Forge's constitution has ten sections of general rules, marked `[universal]`, beside the ones found in the code. Everything else that is general stays in the plugin and is updated there.
   - **(a) Copy them, as Forge does (recommended).** The user reads and approves the constitution as one text, and may change it; the skills cite its sections by number. The price: a later change to these sections in Soliton does not reach a project by itself; running `/soliton:constitute` again offers it.
   - (b) Keep them in the plugin, and write only the project's own rules. Updates reach every project, but the project's law stands in two places, the citations have to be rewritten in the skills that are already ported, and it needs a comparison of its own.

**Settled here, for the maintainer to overrule:**

1. In a project with Forge's files setup stops and changes nothing (section 5).
2. A file that exists is only added to, never replaced, also when the user would have allowed it; who wants it new deletes it first.
3. Questions for skills that are not there yet are not asked, and the audit gate stays off until `audit` is ported (H1 to H5).
4. The question on model tiers goes: the plugin's agents have fixed models.
5. The settings allow Forge's list of tools, without `Read` and with `Skill`, switch on the project's MCP servers, and no longer install the plugin `claude-code-setup` (section 7).
6. New versions reach users when `version` changes, by a pull request; automatic updates are not switched on (section 8).
7. `soliton:tech-writer-opus` is a second file for the same writer (section 6).
8. Setup gets no arm F (section 9).

## 13. Status

`done`, 2026-12-24: every row is merged, the acceptance is provisional until the trial on a real project. Before that `approved`, 2026-12-23, with answer (a) to question 1. The maintainer's word to the coordinator's recommendations on plans 007, 008 and 009 was "так на все" (yes to all). Every row starts when what it depends on is merged. Independent review: three rounds; must-fix points 6, 1, 0, all fixed, and so are the smaller points of the last round.
