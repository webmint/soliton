# Plan 003: the first skills

Blocks 2 and 3 of `docs/BRIEF.md`, first part: the rules by which Forge's commands become plugin skills, and the first two skills, `report-bug` and `implement`. Ordered by the maintainer on 2026-12-23. The authority is the maintainer's direction as `plans/001-spike.md` states it at its top, then the brief; where they differ, the direction holds.

**The direction, for this plan:** the plugin's files and skills are immutable and general. Forge's commands, rules and texts are ported as they are. Only what the plugin form or the union (`plans/002-union.md`) forces is changed, and every such departure is named. The project's own text comes from the project.

**In scope**: the order of the 19 commands (section 4); the rules of the port, for this and all later plans (section 5); `report-bug` and `implement` with everything they read and run (sections 6 and 7). **Not in scope**: the other 17 commands, autonomous mode, the project's `CLAUDE.md` and its own checklist items (block 6), setup (block 7), the hooks that only autonomous mode needs (block 4).

## 1. Goal

A Soliton user can file a bug with `/soliton:report-bug` and build an approved task breakdown with `/soliton:implement`. Every task goes to the agent it names; `soliton:engineer` gets the project's layer at launch, on repairs too. Every task is checked, reviewed by a separate agent and committed, as in Forge 1.73.1. Nothing is copied into the project. Specs, plans and tasks still have to come from elsewhere, because the skills that write them follow in later plans. For Soliton itself this is the first pipeline step that runs on the union, with several launches, repairs and reviews in one session.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skills `report-bug`, `implement` | `.claude/commands/frg/report-bug.md`, `implement.md` |
| seven step files | `.claude/commands/_implement-pipeline.md`, `_source-repo.md`, `_recovery.md`, `_multi-task-continuation.md`, `_context-maintenance.md`, `_writing.md`, `_plan-checks.md` |
| `lib/storage-rules.md`, `lib/_session-rules.md` | `.claude/storage-rules.md`; three pieces of `.claude/templates/CLAUDE.template.md` (P12) |
| two checklists | `.claude/checklists/task-review.md`, `test-lens.md` |
| the agent `code-reviewer` and the preset `code-review` | `.claude/templates/agents/code-reviewer.template.md`, called **R** below |
| eleven scripts and their tests | `scripts/forge/`, `tests/scripts/` (section 7) |
| two hooks | `.claude/hooks/forge/task-review-guard.py`, `context-guard.py` |
| finding the project from a script, `<PLUGIN>`, the `Agent` field with a layer | **inventions**, forced by the plugin form or the union (sections 5 to 7) |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 003-1 | The rules of the port as a test helper (sections 5 and 8) | mechanical | — | claude-opus-5-6 / high | merged |
| 003-2 | Scripts, base: the project finder, `git_read.py`, `quality_profile.py`, `gate.sh`, their tests (section 7) | mechanical | 003-1 | claude-opus-5-6 / high | merged |
| 003-3 | Scripts, rest: the other eight, the files of the hooks (not registered), their tests (section 7) | mechanical | 003-2, `lib-read` | claude-opus-5-6 / medium | merged |
| 003-4 | The step files, `storage-rules.md`, `_session-rules.md`, the two checklists, their tests (section 6) | mechanical | 003-1 | claude-opus-5-6 / medium | merged |
| 003-5 | The small frozen feature, the runner, the checker, the Forge runs of stage A; first part of `docs/measurements/003-implement.md` (section 9); three corrections in the brief (below) | mechanical | — | claude-opus-5-6 / high | merged |
| 003-6 | The skill `report-bug`, its test, its comparison (sections 6 and 9) | behaviour | 003-1 | claude-opus-5-6 / medium | merged |
| 003-7 | The skill `implement`, the agent `code-reviewer`, the preset `code-review`, the mixing hook's second agent, the hooks registered, the documentation (sections 6 and 7); then the conversion script, the reading session, cell 1 and stage A (section 9) | behaviour | 003-2 to 003-6, `lib-read` | claude-opus-5-6 / high | merged |
| 003-8 | The context guard does not report the old size after a compaction, its tests (section 7) | mechanical | 003-7 | claude-opus-5-6 / medium | merged |

- **What runs side by side.** After 003-1: 003-2, 003-4 and 003-5 (003-5 does not need 003-1). 003-3 follows 003-2 and may run beside 003-4 and 003-5. No two rows that can run at the same time write the same file, except `CHANGELOG.md` and the list of P11 in `tests/port_rules.py`, where each adds its own line.

  | Row | Writes |
  |---|---|
  | 003-1 | `tests/port_rules.py`, `tests/test_port_rules.py`, `tests/test_repo.py` |
  | 003-2, 003-3 | `plugin/scripts/`, `plugin/hooks/task-review-guard.py`, `context-guard.py` and, with answer (a) of question 6, `allow-plugin-read.py`; their own test files |
  | 003-4 | `plugin/lib/`, `plugin/checklists/`, `tests/test_port_lib.py`; in `CLAUDE.md` the rule "Plugin paths", which P5 makes too narrow: "… through `${CLAUDE_PLUGIN_ROOT}` in skills, agents and hook commands, and through `<PLUGIN>` in files that are read (plan 003, P5)" |
  | 003-5 | `docs/measurements/003-implement.md`; `docs/BRIEF.md`, section 2, item 3, section 7, item 5, and section 9, item 6 |
  | 003-6 | `plugin/skills/report-bug/`, `plugin/README.md`, `tests/test_port_report_bug.py`, `docs/measurements/003-report-bug.md` |
  | 003-7 | `plugin/skills/implement/`, `plugin/agents/code-reviewer.md`, `plugin/layers/code-review.md`, `plugin/hooks/mix-layer.py`, `plugin/hooks/hooks.json`, `plugin/README.md`, the layout table of `CLAUDE.md`, their tests, the list in `tests/port_rules.py` (P11), `docs/measurements/003-implement.md` |
  | 003-8 | `plugin/hooks/context-guard.py`, `tests/test_context_guard.py`, its departures in `tests/test_port_scripts.py` |

- **Plan 002 is `done`** (2026-12-23): the engineer, the preset `frontend`, the mixing hook and `plugin/lib/_test-rules.md` are on `main`, so no row waits for it any more. 003-5 can start as soon as this plan is approved, 003-1 as soon as answer (c) of question 6 is ruled out as well; the others as soon as what they depend on is merged.
- **The brief** (003-5), three places that the maintainer's answers have settled:
  - Section 7, item 5, offers "the maintainer's field-compare harness" and answers "they stay on that harness". There is none. The whole item becomes: "**S5**: is `claude plugin eval` usable for the before/after runs? **No** (`plans/001-spike.md`, section 9), and there is no field-compare harness either. `implement` is accepted provisionally on a small frozen feature, and a trial on a real project follows after setup is ported (`plans/003-first-skills.md`, sections 4 and 9)."
  - Section 9, item 6, "Skill or command, per item", becomes "Skill or command: settled on 2026-12-23, every ported command becomes a skill." In section 2, item 3, the words in brackets that leave it open go.
  - Plan 001 says the same about the harness as the brief does now and stays as written, because a finished plan is not changed.
- **003-6 is `behaviour`** because a user can call it as soon as it is merged. It is small and does not need the union, so it can run whenever no other `behaviour` item is in flight.
- 003-2 to 003-4 are `mechanical`: nothing in the plugin reads these files before 003-7, so `implement` becomes effective in one item and only that change stands in the comparison.
- Each item that writes instruction text gets the independent review of the worker role. For a ported file the reviewer reads the departures and what is around them; the test proves that the rest is Forge's.

## 4. The order over the plans

**Which skill first.** Two commands launch implementers: `fix` and `implement`. Smallest first would take neither (the smallest commands are `report-bug`, `security` and `onboard`, and none of them launches an implementer). Compared:

| | `implement` | `fix` |
|---|---|---|
| step files read in a normal interactive run | `_implement-pipeline`, `_source-repo` (wrapper), `_recovery` (after a crash), `_multi-task-continuation`, `_context-maintenance`, `_writing`, `_plan-checks` ("Existing types"), `_test-rules` | the same without `_multi-task-continuation` and `_writing`; plus `_fix-change`, `_agent-assignment`, `_project-docs` |
| agents launched by name | `code-reviewer` | `code-reviewer`, `qa-engineer`, `tech-writer`, `runtime-debugger` |
| can start from a recorded state | yes: an approved spec, plan and breakdown, frozen. Forge measured the command this way (`CHANGELOG.md` → 1.70.7) | yes: a filed bug or an approved change spec; both are small |

`implement` needs three agents less and can be compared on a frozen feature, so it comes first. `report-bug` goes before it as the smallest skill: it has no step file, script or agent, `implement`'s report names it, and it tries the form for little money.

| Step | Commands | Step files that come with them | Why here |
|---|---|---|---|
| **1**, this plan | `report-bug`, `implement` | the seven of section 2 (`_test-rules` came with 002-2) | above |
| 2 | `fix` | `_fix-change`, `_agent-assignment`, `_project-docs` | shares the pipeline with `implement`; `specify`, `review` and `verify` send the user to it; brings the agents `qa-engineer`, `tech-writer`, `runtime-debugger` |
| 3 | `research`, `specify` | `_specify-checks`, `_intent-check`, `_approval`, `_independent-gate`, `_decompose-parts` | the start of the pipeline; brings the gate that `plan`, `breakdown` and `finalize` use, and the intent check that `verify` uses |
| 4 | `plan`, `breakdown` | `_plan-templates` | need step 3. From here a request can become code |
| 5 | `review`, `security`, `verify`, `finalize` | — | need steps 2 to 4; from here a feature can be finished without Forge |
| 6 | `review-pr`, `conduct` | `_autonomous-mode`, `_review-after-pr`, `_review-pr-config` | the conductor runs all of the above; with the hooks only it needs (block 4) |
| 7 | `setup-wizard`, `constitute`, `onboard`, `refresh-docs` | — | with blocks 6 and 7. Only `setup-wizard` reads an unported part (`_review-pr-config`, `_autonomous-mode`), so this step can run beside 5 or 6, its `setup-wizard` last |
| **trial** | the whole on a real project | — | below |
| 8 | `audit`, `decompose` | — | nothing in the daily flow waits for them; `audit` gives `specify`'s audit gate its input |

That is 19 commands and 20 step files. `release.md` is Forge's own release command and is not one of them. The table is the order of the skills. A plan gets its number when it is written, and other plans come between: 004 is already taken by the general part of `CLAUDE.md` and the checklists. So this plan and the list of P11 name the skill that brings a thing, never a plan number. Before `finalize` is ported, `implement`'s `[WIP]` commits have no skill that squashes them; until then the user squashes by hand.

**The trial on a real project** (decided by the maintainer on 2026-12-23) comes after setup is ported and has a plan of its own. A real project that ran on Forge is cloned into `~/Projects/private/soliton-field-compare`. There the plugin is installed from the marketplace and its setup is run, and the result is compared with the project as Forge set it up. Then a feature that Forge has already built there is run with Soliton, and the result is compared with **two references**: the finished result of an older Forge version, and the result of the same feature on the new Forge version, which the maintainer is running now. We do not run Forge again. How far the two references differ also gives an idea of how much two runs may differ, although their versions differ too.

- *What the references are worth.* The older result was made with an older Forge, perhaps with other models, and may hold a person's corrections. For the new one this has to be known: the Forge version (is it exactly 1.73.1?), the models and the effort, the start commit, the saved spec, plan and tasks, the answers the user gave, the cost, and whether a person corrected the result.
- *The feature is large*: a big code base, a long plan, many tasks. So the trial's plan says before the start what one run costs. One full run of Soliton is compared with the two references, and it may stop after a first group of tasks when the result is already clear.

The trial is also where the union is finally accepted (section 9, "Accepting 003-7"). The project and the feature are those of the run that is going on now; what has to be written down about it is question 5. The session works in a clone at the feature's start commit, without a remote, without the later history and without either reference, so that nothing is pushed and it cannot read a solution. From which step Soliton starts there, the request or the saved breakdown, is for the trial's plan.

## 5. The rules of the port

These hold for every later plan. A later plan names only what it changes in them.

**P1. As it is.** A ported file is the Forge file after the replacements of P2 to P5 and the departures its plan lists, each with an id, the old text, the new text and the reason. The only reasons are the plugin form, the union and a decision of the maintainer that a rule below names. A sentence is not shortened, merged or improved on the way; an idea for one is a note for a later plan. The test of section 8 holds the port to that.

**P2. Where things live.**

| Forge | Soliton |
|---|---|
| `.claude/commands/frg/<name>.md`, called `/frg:<name>` | `plugin/skills/<name>/SKILL.md`, called `/soliton:<name>` |
| `.claude/commands/_<name>.md` | `plugin/lib/_<name>.md`, read by path |
| `.claude/storage-rules.md` | `plugin/lib/storage-rules.md` |
| `scripts/forge/<file>` | `plugin/scripts/<file>` |
| `.claude/hooks/forge/<file>` | `plugin/hooks/<file>` |
| `.claude/checklists/<name>.md` | `plugin/checklists/<name>.md` (a new folder; the project's own items and switch: block 6) |
| `.claude/templates/agents/<name>.template.md` | `plugin/agents/<name>.md`, and a preset in `plugin/layers/` for what is the project's |
| **project files**: `specs/`, `bugs/`, `docs/`, `constitution.md`, `CLAUDE.md`, `.claude/memory/`, `.claude/wip.md`, `.claude/session-state.md`, `.claude/project-config.json`, `.claude/quality-profile.json`, `.claude/.gate-logs/`, `.claude/agents/` | the same path, relative to the project |

**P3. The frontmatter.**

- A step file loses it (it is for a commands folder), as in 002-2.
- A skill needs one: without it `claude plugin validate --strict` fails (checked on 2.1.356). Where Forge's command has none, it is `description:` with the command's title after the dash, for example "Execute Tasks from Breakdown". By the docs (`skills`, read 2026-12-23) Claude Code uses the first line of a file without a description, so the listing says what it says in Forge.
- Where Forge's command has a frontmatter (`conduct`, `decompose`), it is kept field by field, `disable-model-invocation` included. That field is added nowhere else, and neither are `allowed-tools` and `model`.

**P4. Names.** `/frg:<name>` → `/soliton:<name>`; without the slash (`conduct` calls skills so) `frg:<name>` → `soliton:<name>`; the short file name `frg/<name>.md` → `/soliton:<name>`, as 002-2 did. One command has another name here, **by the maintainer's decision of 2026-12-23**: Forge's `/frg:setup-wizard` is `/soliton:setup`, in the folder `plugin/skills/setup/`. "Forge" as the name of the harness → "Soliton", also in environment variables (`FORGE_…` → `SOLITON_…`), in the git ref and stash names, in the folder for the build slots and in the file name under git's folder in `wave-preflight.py` (`forge/user-files`). Text about an old Forge release stays, and says so: "a breakdown from before 1.70.8" → "from before Forge 1.70.8". These places are listed file by file in the test, not replaced blindly.

**P5. Paths to a plugin file.** `${CLAUDE_PLUGIN_ROOT}` is replaced by the real path in the text of skills and agents and in hook commands. It is not replaced in a file that is read, and it is not set in the Bash tool, neither in the main session nor in a subagent (docs `plugins-reference` → "Where each variable resolves", read 2026-12-23; a worker's own Bash environment on that day had neither this variable nor `CLAUDE_PROJECT_DIR`). So:

| Text | How it names a plugin file |
|---|---|
| a skill, an agent | `${CLAUDE_PLUGIN_ROOT}/lib/_writing.md` |
| a step file, a further part of a skill (P8), a checklist, a script's own description | `<PLUGIN>/lib/_writing.md`, in the form `_implement-pipeline.md` already has for values the caller gives (`<LABEL>`, `<SCOPE>`) |
| what a script or hook prints | the real path, taken from its own place (`SCRIPTS` in `project_root.py`, P6) |
| a prompt for an agent | the real path |
| anything written into a project file, commit message or report | the bare file name, `_writing.md`: the path belongs to one installed version and one machine |

- A mention that is already bare (`` `_implement-pipeline.md` → "Verify" ``) stays as it is.
- A command puts the path in double quotes: `python3 "<PLUGIN>/scripts/ratchet.py" copies …`. A forgotten `<PLUGIN>` then fails with "No such file". A command is a path after `python3 `, or `scripts/forge/gate.sh` with arguments after it; every other mention gets no quotes.
- The first three rows are replaced by form. A place that belongs to the last two rows, or a printed text, is a departure of its file, listed one by one.
- Every skill that reads a step file or runs a script has this line where it first names one. **An invention**, forced by the plugin form:

  > `<PLUGIN>` in the step files, the checklists and the further parts of this skill is `${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of the project, a commit message or a report, write neither, only the file's name.

- An agent of the plugin that opens such a file itself (the reviewer opens the checklists) has in its body: "`<PLUGIN>` in a file of this plugin is `${CLAUDE_PLUGIN_ROOT}`." `soliton:engineer` does not need it: `_test-rules.md` names no path, and its prompt holds real ones.
- Rejected: a `bin/` folder, which would put the scripts on the Bash tool's `PATH`, because claude.ai and Cowork do not install a plugin that has one (`plugins-reference`); a `SessionStart` hook that exports a variable, because then nothing works where the hook does not run; inserting the step files into the skill with `` !`cat …` ``, because it loads all of them at the start, and Forge reads each at its step.

**P6. Which project a script works on.** Forge's scripts take the folder three levels above themselves. In a plugin that is the plugin. All of them get it from one new file, `plugin/scripts/project_root.py` (**an invention**, forced):

1. from the current folder upwards, at most to the top of the git repository: the first folder that has `.claude/soliton/`;
2. otherwise a folder above that top whose `.claude/project-config.json` has a `SOURCE_ROOT` that is that repository: the command was run inside the source repository of a wrapper project;
3. otherwise the top of the git repository, or the current folder outside one.

The same file gives `SCRIPTS`, the folder it stands in.

This is the tree that the command runs in, as with Forge's relative `scripts/forge/…`: in a worktree it is the worktree. The mixing hook searches from `CLAUDE_PROJECT_DIR` instead, because a hook has that variable. A command in a project file that calls a plugin script (a `ratchets` command in `.claude/quality-profile.json`) cannot hold its path, so `ratchet.py` sets `CLAUDE_PLUGIN_ROOT` for the commands it runs, and the file says `python3 "$CLAUDE_PLUGIN_ROOT/scripts/count-tools.py" …`.

**P7. Arguments.** `$ARGUMENTS` works in a skill as in a command and stays, also where a text only talks about it. In a step file nothing is replaced, in Forge as here.

**P8. The 500-line limit.** It is advice ("Keep `SKILL.md` under 500 lines"), and only `audit` (692 lines) and `setup-wizard` (598) are above it. Such a command is cut at its phase headings, text unchanged: `SKILL.md` keeps the beginning, each further part is a file in the skill's own folder, and one new line where the part was says to read it now. A further part is read like a step file, so P5 treats it as one: `<PLUGIN>`, not `${CLAUDE_PLUGIN_ROOT}`; and since `$ARGUMENTS` is not replaced there (P7), the cut is made after the last place that needs its value, or that place is a listed departure. The test compares part by part, each with its own form, and that the parts together are the whole Forge file. Forge's own budget, 20,000 bytes a command, stays a margin (S2: the documented cap did not apply). The replacements and the listed departures may push a file over it (`implement` has 19,365 bytes in Forge); nothing else can, because the comparison of section 8 allows nothing else. So it needs no test of its own.

**P9. Launching an agent.**

- An implementing agent of the plugin is `soliton:engineer` with a layer. A task's `Agent` field holds both: `**Agent**: soliton:engineer (Layer: frontend)`. The launch takes the name before the bracket as `subagent_type` and the text in the bracket as the first line of the prompt; the prompt itself follows on the next line, unchanged. Every launch does this, a repair too, because a repair is a new agent.
- The skill never writes, quotes or sums up the layer. The hook adds it.
- An agent that a skill calls by a fixed name comes with that skill, as `soliton:<name>`. When its template holds the project's stack, that text is a layer with a fixed name, and the skill writes the line itself (section 6, `code-reviewer`).

**P10. An agent that is not ported yet.** Nothing takes its place silently. A task may name an agent of the plugin or an agent file of the project's own in `.claude/agents/`; anything else stops before the first task, as in Forge. So a project that has its own `architect` or `db-engineer` keeps using it, and work of a layer needs no new agent, only a layer file (`backend`, `mobile`, `db`). An agent file of the project names no plugin path: what it needs from the plugin is in its prompt, for example the test rules through rule 8 of "Implementer Rules". What happens to Forge's fallback (`architect`, then `general-purpose`) belongs to `_agent-assignment.md` and so to the plan that ports `fix`.

**P11. A reference to something not ported.** The text stays as Forge has it, in its new name. The test keeps one list of such targets with the skill (or the block of the brief) that brings them, and an entry whose target exists fails the test. A skill may not depend on such a target in a normal interactive run; if it does, the target belongs to the same plan.

**P12. Sections of Forge's `CLAUDE.md`.** Forge writes general rules into the project's `CLAUDE.md`, and commands rely on them. The plugin does not write there. Until block 6 decides how these rules reach every session, a piece that a skill needs in order to work moves into a step file, word for word, and a reference follows it. For `implement` these are three, in `plugin/lib/_session-rules.md`: the section "Prompts for Agents" (named by the skill), "Check output stays out of context" (Key Rules, Always 9: how `gate.sh` is called, `-C` and compound commands included, which the pipeline takes for granted) and "Resume an agent cut off by an error" (Always 10: the exception to the pipeline's "never a SendMessage"). The other general rules of that file ("Talking to the User", the other Key Rules, "Commit Convention", "After a Compaction") are missing in a Soliton project until block 6. And all of it, the three pieces included, reaches only the main session: Forge's `CLAUDE.md` reaches every subagent, so there an engineer, too, runs its checks through `gate.sh`. That is a known gap until block 6. No run looks at it: plan 004 (004-5) closes it before the trial.

**P13. No tie to the development setup** (brief, section 2, item 13). People use the plugin without Orca. Nothing under `plugin/` needs or names Orca or another tool of Soliton's own development (`claude-budget`, the coordinator and worker roles). A skill starts agents and sessions only with what Claude Code itself offers. Orca stays the way Soliton is developed, nothing more. Two Forge texts fall under this, and the plan that ports `conduct` rewords both: the note of `conductor-start.py` names "a coordinator that dispatches tickets to other sessions" as an example of another role, and `_review-after-pr.md` (line 48) says what happens "in an orchestrator's worker session" and refers to "the worker's role file".

**P14. Models by full id.** Decided by the maintainer on 2026-12-23: the newest versions, named in full, because an alias can give an older one (`sonnet` is `claude-sonnet-5-5` on Claude Code 2.1.356).

| Where Forge names a model | In Soliton |
|---|---|
| an agent's frontmatter: `{{MODEL_THINK}}` (default `opus`) | `claude-opus-5-6` |
| the same: `{{MODEL_DO}}`, `{{MODEL_VERIFY}}` (default `sonnet`), and the fixed `sonnet` of `tech-writer` | `claude-sonnet-5-6` |
| a `claude -p` command that starts a session (`_review-after-pr.md`; it names no model) | stays as it is; a model, if one is ever named there, by its full id |
| the **Agent tool's `model`**: `_independent-gate.md` → "Model", `breakdown-gate.md`, `finalize`, `onboard`, `_autonomous-mode.md` and `CLAUDE.md` (the reading digests, default `haiku`), the runners of `conduct` | this parameter takes only an alias (docs `sub-agents` → "Choose a model", read 2026-12-23). So the text no longer passes a model: the agent it launches becomes an agent of the plugin with the full id in its frontmatter, `claude-haiku-5-5` for the light tier. Which agents those are is for the plan that brings the text, first the one of `specify` |
| the project's own choice: `MODEL_…` in `.claude/project-config.json`, the tier question of `setup-wizard` | block 7: a plugin's agent cannot read it, so whether the choice stays is decided there |

Nothing in this part passes a model to the Agent tool; `_implement-pipeline.md` passes only `effort`.

**Raising the ids.** `tests/port_rules.py` holds the one list, `MODELS`: tier → id. The ids stand in the files themselves, since the plugin is plain text and nothing is generated. The test fails for every id under `plugin/` that is not in the list and for every alias, with file and line. One file is exempt, the price table `model-prices.json`, which has to name older versions too; the test asks there only that every id of `MODELS` has a price. So a new version means: change the list, run the tests, change every place they name. It is a `behaviour` item of its own, because it changes what every agent does.

**P15. The permission to read a plugin file.** Known from 002-4, cell 4 (2026-12-23, `-p`, `--plugin-dir`, `claude-sonnet-5-6`, default permission mode): the plugin's agent called Read on `plugin/lib/_test-rules.md` and was **denied** in both sessions, because the file is outside the working folder. It went on without the text and said so. `cat` on the same path was blocked too (`docs/measurements/002-union.md`, cell 4). The same holds for every step file, checklist and preset, and by the docs for the main session as well as for an agent.

Whom it hits, by the docs (`permission-modes`, read 2026-12-23): `claude -p` and the Agent SDK without a permission mode, and every session in Manual mode or in an organization that turned auto mode off. There an interactive session asks the user, for each file; this was not tested, and neither was an installed plugin. In `dontAsk` mode the call is refused, interactive or not. Interactive terminal and VS Code sessions start in auto mode since 2.1.283, and auto mode reads outside the working folders without asking. So most users would not notice it, and a run in auto mode does not show it.

No skill may count on a file of the plugin until this is solved. How is the maintainer's decision (question 6). What each answer changes here:

| Answer | What changes in this plan | What it does not cover |
|---|---|---|
| **(a)** a plugin hook on Read that allows paths inside the plugin's own folder | nothing in the texts, P5 holds. One more hook: file and tests in 003-3, registered in 003-7 (section 7) | reading with Bash (`cat`), which needs a permission of its own: with Bash allowed, 10 of 15 agents of 002-4 opened the file that way; a session with hooks off or without `python3`; a deny or ask rule for Read, which wins over a hook (docs `permissions`); the setting `blockReadsOutsideWorkingDirectories`, see below. For a session with hooks off or without `python3` the README names the rule of (b1); reading with Bash stays uncovered |
| **(b1)** an allow rule in the project's settings, written by setup: the bare `Read`, as in Forge's own settings | nothing in the texts, P5 holds, no hook. Until block 7 the user writes the rule by hand; `plugin/README.md` (003-7) names it | it opens every file of the machine to reading without a question. A project where nobody wrote the rule: there the skill goes on without its texts. A folder that nobody has trusted: Claude Code then ignores the project's allow rules, and `-p` never asks for trust (docs `permissions`), so a fresh clone in CI is not covered. The setting below |
| **(b2)** the same with a narrow rule, `Read(~/.claude/plugins/cache/**)` | as (b1) | a plugin loaded with `--plugin-dir`, another configuration folder (`CLAUDE_CONFIG_DIR`), and the last three points of (b1). Not tried |
| **(c)** the text goes into the prompt or the agent itself | the port changes, so this plan is revised before 003-1 starts: P5, the comparison of section 8, I2, 003-4 and 003-7. The seven step files (about 73 KB) would be inserted when the skill starts, all at once, where Forge reads each at its step; the reviewer's base would take in the checklists, and `soliton:engineer` a second copy of the test rules (plan 002) | nothing: it needs no permission |

The setting `blockReadsOutsideWorkingDirectories` refuses reads outside the working folders in every mode, and no allow rule helps. By the docs (`settings-reference`, read 2026-12-23) plugins under `~/.claude/` stay readable with it, so it should matter only for `--plugin-dir` or another configuration folder. Not tested. The same sentence of the docs leaves open whether an installed plugin can be read in the default mode without any help, and S6 answered it (cells 3 and 7): it cannot.

**The probe of (a) is already running**, on the maintainer's word: item `lib-read`, result in `docs/spike/S6.md`. It replaces the probe that an earlier draft of this plan had in 003-7. What stays to be done here:

- *003-3* writes the hook in the form that S6 tried, with what section 7 adds (the tests, silence on every error). Where the two differ, S6 holds, and the item names the difference; whether the hook looks for the mark is decided by question 6 and not by S6.
- *003-7* registers it and tries the finished plugin once, because S6 tried a hook of its own and no other run can show that the shipped one works. It tries a Read by the main session and one by an agent, with `--plugin-dir` (section 9, "The reading session"); S6 has the same for the installed plugin, with its own hook.
- *If S6 says no*, or the maintainer chooses (b1) or (b2), S6 has no answer for the chosen way, and 003-7 tries that way first, in the same sessions. With (c) nothing is left to try, and this plan is revised.

## 6. The texts of this part

Line numbers are those of the Forge file. Every departure besides P2 to P5 is listed here.

### `report-bug` (003-6)

`/frg:` → `/soliton:` and the frontmatter; nothing else. The `<PLUGIN>` line is not needed. `/soliton:fix` and `/soliton:specify` in its closing message do not exist yet; the item says so in `plugin/README.md`.

### `implement` (003-7)

| # | Where | Departure | Why |
|---|---|---|---|
| I1 | "Shared Steps", before its first sentence | the `<PLUGIN>` line of P5 | plugin form |
| I2 | the same, after the sentence on `_implement-pipeline.md` | new: "Read `${CLAUDE_PLUGIN_ROOT}/lib/_session-rules.md` now as well: it holds for the whole run." And "read both parts again (…)" → "read these parts again (…)" | P12: in Forge these rules are in the context through `CLAUDE.md` |
| I3 | the same: `<AGENT>` "the task's agent" | "the task's agent, launched as 3.1 says, with its layer line" | union: the repairs of the pipeline use this value |
| I4 | 1.1.1, item 5 | replaced by the text under this table | union, P10. Without it the hook would refuse later, after the first tasks were paid for |
| I5 | 3.1, after its first paragraph | new: "An Agent field `<agent> (Layer: <name>)`: launch `<agent>`, and make `Layer: <name>` the first line of the prompt, before the text below. Do the same in every repair of this task. Never write, quote or sum up the layer yourself: the plugin adds it." | union |
| I6 | `CLAUDE.md` → "Prompts for Agents" (3.1) | `_session-rules.md` → "Prompts for Agents" | P12 |

I4, the whole item. The message about an agent is Forge's with the change of P10; the others are **new wording** in its form:

> 5. Every queued task can be launched. Check in this order, and STOP at the first that fails:
>    - the project has the folder `.claude/soliton/`; otherwise: "This project is not set up for Soliton: there is no `.claude/soliton/`. See the plugin's README, then run `/soliton:implement` with the same arguments again."
>    - the task's "Agent" is `soliton:engineer` or has a file in `.claude/agents/`; otherwise: "Task [N] names agent `[name]`, which is neither Soliton's nor in `.claude/agents/`. Correct the task's Agent field, then run `/soliton:implement` with the same arguments again."
>    - only `soliton:engineer` has a layer; otherwise: "Task [N] gives agent `[name]` a layer, but only `soliton:engineer` takes one. Correct the task's Agent field, then run `/soliton:implement` with the same arguments again."
>    - its layer has the file `.claude/soliton/agents/<name>.local.md` and is not `code-review`; otherwise: "Task [N] names layer `[name]`, which is no layer for an engineer in `.claude/soliton/agents/`. Correct the task's Agent field or add the layer, then run `/soliton:implement` with the same arguments again."
>    - when `.claude/soliton/agents/` holds a layer other than `code-review`: `soliton:engineer` has a layer in every queued task, and there is a layer `code-review`; otherwise: "Task [N] gives `soliton:engineer` no layer, and this project has some: [names]. …" or "This project has layers but none for the review: `.claude/soliton/agents/code-review.local.md` is missing. …", each ending as above.
>
>    Autonomous mode: return `blocked` with `blockers: STOP 4 (agent [name] missing)`, `(layer [name] missing)` or `(not set up for Soliton)`.

### The step files (003-4)

| # | File, where | Departure | Why |
|---|---|---|---|
| L1 | `_implement-pipeline`, "Rules for the Whole Run", 4 | after "with only facts in its prompt": "(for an agent with a layer, the layer line first)" | union |
| L2 | the same, "Implementer Rules" | "this block unchanged" → "this block unchanged except that `<PLUGIN>` becomes the real path" | P5: the agent does not know `<PLUGIN>` |
| L3 | the same, "Code Review" | "Launch the **code-reviewer** agent" → "Launch the **`soliton:code-reviewer`** agent, with `Layer: code-review` as the first line of its prompt when the project has that layer," | union |
| L4 | the same, "Instruction and config files" | `.claude/agents/*.md` → `.claude/agents/*.md`, `.claude/soliton/agents/*.local.md`. `.claude/commands/**/*.md` stays and is not mapped by P2: here it means whatever commands the project has | union: the layers are instruction text of the project |
| L4a | the same, "Repair effort" | "one level above the agent's own" → "one level above the agent's own (`soliton:engineer`: `medium`)". The test compares the value with the frontmatter of `plugin/agents/engineer.md` | plugin form: in Forge the main session finds the level in the project's `.claude/agents/`, here the file is in the plugin |
| L5 | the same (twice) | `CLAUDE.md` → "Prompts for Agents" becomes `_session-rules.md` → "Prompts for Agents" | P12 |
| L6a | `storage-rules`, "Checklist Rules" → Location | "`<PLUGIN>/checklists/{…}.md`. They belong to the plugin and are replaced by an update." The rest of the entry, about `update.sh` and the project's ownership, goes | plugin form; block 6 brings the project's own items |
| L6b | the same → Switch | the entry goes | as L8 |
| L6c | the same file, "File Lifecycle", the line of `/soliton:finalize` | the words "and appends learned items to .claude/checklists/" go | P2 would turn it into an order to write into the plugin. It comes back, with the place that block 6 chooses, at the latest with `finalize`. The origins `escape` and `audit`, here and in the checklists' header, stay: they only explain a mark that no item has yet |
| L7 | `storage-rules`, "Task File Format" | the `Agent` field: `[assigned agent name]` → `[assigned agent name, with its layer: soliton:engineer (Layer: frontend)]` | union |
| L7a | the same, the last line of the task template | "as `.claude/commands/_writing.md` → …" → "as `_writing.md` → …" | P5: `breakdown` may write the line into a task file |
| L8 | both checklists, header | "set to `off` to skip this gate (the file is project-owned; …)" goes; `**Gate**: on` stays | the file is immutable, so a project cannot set it. Until block 6 there is no switch |
| L9 | `_session-rules.md` | three pieces of the `CLAUDE.md` template under a title of their own, the two Key Rules as headings instead of numbers; "a Forge command" → "a Soliton skill" | P12 |

`_source-repo`, `_recovery`, `_multi-task-continuation`, `_context-maintenance`, `_writing` and `_plan-checks` have only P2 to P5. What these texts name and this part does not bring goes on the list of P11. A normal interactive run of `implement` needs none of it:

| Named | Where it matters | Comes with |
|---|---|---|
| `_autonomous-mode.md` | a conductor's runner | `conduct` |
| `_independent-gate.md`, `_approval.md`, `_intent-check.md`, `_specify-checks.md` | a breakdown that is still a draft; texts of the commands before `implement` | `specify` |
| `_fix-change.md`, `_project-docs.md`, `scripts/project-docs.py` | `/soliton:fix`, documents | `fix` |
| `scripts/spec_lint.py`, `scripts/audit-register.py` | `plan`, `audit` | `specify`, `audit` |
| the checklists `spec-gate`, `plan-gate`, `breakdown-gate` | the gates before `implement` | `specify`, `plan`, `breakdown`, or block 6 |
| the skills that are not there yet | messages about the next step | their plans |
| "Talking to the User", "After a Compaction" and "Commit Convention" in `CLAUDE.md` | every session; the last also in `_implement-pipeline.md` → "Memory" | block 6 |

### `code-reviewer` (003-7)

The rule of plan 002, section 4 compares three engineers; a role with one template cannot be compared. For such a role: **a line with a stack placeholder goes to the layer, everything else to the base**, in R's words.

| Lines of R | Goes to |
|---|---|
| 1–7, frontmatter | base; `model: claude-sonnet-5-6` (P14), `tools` and `effort` unchanged. The description gets one sentence more, before the examples: "In a project with layers, the first line of its prompt is `Layer: code-review`." (**new wording**, for a caller that is no skill, as D1 in plan 002) |
| 9 | divided: "You are a senior code reviewer." and, in the layer, "Expertise in {{FRAMEWORK}}, {{LANGUAGE}}, and {{ARCHITECTURE}}." |
| 11–20, Core Expertise and Project Paths | layer |
| 38–39, Type Safety | the heading to both; `{{TYPE_SAFETY_RULES}}` to the layer. In the base the heading is followed by "- The type rules of the project layer, when there is one; else those of `constitution.md`" (**new wording**: a numbered heading without text would look like a mistake) |
| all others | base, with the path of `comment_lint.py` as `${CLAUDE_PLUGIN_ROOT}/scripts/comment_lint.py` |

The base also gets, after its first line, the paragraph D4 of plan 002 and the sentence on `<PLUGIN>` of P5. The preset is `plugin/layers/code-review.md` under the heading `# Code review`; the project's file is `.claude/soliton/agents/code-review.local.md`. The maintainer decided that the reviewer gets a layer of its own (section 11).

**The mixing hook** (`plugin/hooks/mix-layer.py`, plan 002, section 5) learns a second agent, `soliton:code-reviewer`. The terms of plan 002 are read for one agent at a time:

- *Its layers*: for the reviewer only `code-review`; for the engineer every layer but `code-review`.
- A layer of the other agent does not exist for this one: it is no layer file, is not listed in a message, and is not called misnamed.
- A file whose name is no layer name at all counts for both, as in plan 002.

Read this way, all cases, the block and the messages R1 to R5 hold for both agents. One case is added before case 8, because a reviewer must not start without the project's text and say nothing:

- **7a** (**new**): the agent is the reviewer, there is no layer `code-review`, and there is at least one layer of the engineer → refused, whatever the first line says, with **R6**: "The project has layers, but none for the reviewer: <folder>/code-review.local.md is missing. Tell the user; do not start the reviewer without it or with another layer."

| The project's folder holds | engineer, no layer line | engineer, `Layer: frontend` | reviewer, no layer line | reviewer, `Layer: code-review` |
|---|---|---|---|---|
| `frontend`, `code-review` | R2, lists `frontend` | mixes | R2, lists `code-review` | mixes |
| only `frontend` | R2 | mixes | R6 | R6 |
| only `code-review` | silent | R3 | R2 | mixes |
| only a misnamed file | R5 | R5 | R5 | R5 |
| nothing | silent | R3 | silent | R3 |

**What a project must have**, for `plugin/README.md`: the folder `.claude/soliton/` with at least one tracked file (it is the mark that the hooks and I4 look for, and git keeps no empty folder); an approved breakdown; `constitution.md`; `.claude/memory/MEMORY.md`, which may be empty; a `CLAUDE.md` with the Source Root and the commands for type check, lint, build and tests; for a wrapper project `.claude/project-config.json` with `SOURCE_ROOT`, from which the scripts know it; the layers its tasks name and `code-review`, or no layer at all; Forge's three ignore lines (`.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`), because the review record hashes untracked files and an ignored log must not change it; `"env": { "SOLITON_CONTEXT_WINDOW": "400000" }` in the settings, because the context guard otherwise assumes 200,000 tokens. The models of P14 have a window of 1M, but Claude Code compacts them by itself near 400K, in practice at about 367K (docs `model-config`, read 2026-12-23). With 400000 the guard warns at 300K and stops at 340K, before that; with 1000000, the value Forge's setup writes for a 1M session, it would never speak, unless the user has set `/autocompact 1M`; and the permissions Forge's setup writes, so that the skill does not ask at every step (`Edit`, `Write`, `Bash`, `Agent` by their bare names, and `Read` or its narrow form only with answer (b1) or (b2) of question 6, because reading inside the project needs no rule; with (a) the README names the bare `Read` for whoever has hooks switched off or no `python3`; in `.claude/templates/settings.template.json`).

### "After a Compaction"

This part does not need the rule, so it is not settled here. After `/compact` in a live session the skill comes back whole (S2), with the `<PLUGIN>` line, and `implement`'s own sentence (I2) sends the model back to the step files. The same is expected when Claude Code compacts by itself; that was not measured, and the guard stops the batch before it ("What a project must have"). After a crash or an ended session the user runs `/soliton:implement` again, and `.claude/wip.md` leads the recovery. What stays open until block 6, where the rule lives: a session that is resumed and then compacted loses the skill. **Recommended there**: name the skill, not its file: "load it again with the Skill tool, `soliton:<name>`". No cache path is needed, and the text is always that of the installed version. It does not work for a skill with `disable-model-invocation` (`conduct`, `decompose`), and nobody has tried it yet.

## 7. Scripts and hooks

| Item | Files | Departures besides P2 to P5 |
|---|---|---|
| 003-2 | `project_root.py` | new (P6) |
| | `git_read.py` | none |
| | `quality_profile.py` | `REPO` comes from `project_root.py`. `HARNESS_SCRIPTS` and `CONSUMERS` name files of the plugin, and the verb `consumers` looks for them in the plugin's folder: it checks the harness, not the project. Three lines of its description say that a ratchet command runs in the wrapper root, "so `scripts/forge/...` resolves"; they become "with `CLAUDE_PLUGIN_ROOT` set, so `$CLAUDE_PLUGIN_ROOT/scripts/...` resolves" (P6). The line it writes into a new binding (`$comment`) names the script by its bare name (P5) |
| | `gate.sh` | the project folder comes from `project_root.py`; `-C` stays relative to it |
| 003-3 | `ratchet.py` | sets `CLAUDE_PLUGIN_ROOT` for the project's commands (P6) |
| | `check-canonical-sources.py` | the pattern for the plan's HARD GATE accepts `/soliton:plan` beside Forge's two forms, and the description names all three |
| | `count-tools.py` | its usage lines say `python3 "$CLAUDE_PLUGIN_ROOT/scripts/count-tools.py"`: they are there to be copied into the binding (P6) |
| | `task-review.py`, `wip-commits.py`, `new-exports.py`, `comment_lint.py`, `wave-preflight.py` | none. `wip-commits.py` imports `wave-preflight.py`; its `--runner` option needs `nested-pending.py`, which only the conductor uses (P11, `conduct`) |
| | `hooks/task-review-guard.py` | finds `task-review.py` in the plugin, not in the project; does nothing in a project without `.claude/soliton/` (found as in P6, from the call's `cwd`, then from `CLAUDE_PROJECT_DIR`) |
| | `hooks/context-guard.py` | does nothing in a project without `.claude/soliton/`; `--report` finds the project as in P6 |
| 003-8 | `hooks/context-guard.py` | when a compaction (`compact_boundary`) of the main session stands after the last usage in the transcript, the size is unknown: the guard is silent until the first answer after it brings a new one, and `--report` says that the size is not known yet, with exit code 1. Forge takes the last usage, which is then from before the compaction (`docs/measurements/003-implement.md`, part 2, "Cell 1"). Ordered by the maintainer on 2026-12-23 |

Together the eleven scripts have about 6,000 lines, copied and not rewritten. In all of them a printed command or path follows P5, and a sentence that says how the script finds the project is corrected to P6 (known: the help text of `--root` in `wip-commits.py` and of `--wip` in `task-review.py`, the description of `quality_profile.py`, the head of `gate.sh`). "None" in the table means: nothing besides this.

**Their tests** come with them, as files directly in `tests/`, under P1 as well: the replacements, and a list of departures. Known ones: `test_quality_profile.py` expects the project three levels above the module and every consumer file to exist, and it calls scripts of later plans; `test_gate.sh` copies `gate.sh` alone; the guard's tests copy the scripts into the project. The first two sets of cases are rewritten for P6 and for the list of P11; a case that needs a script which is not there waits, on the list, for the item or skill that brings it (`ratchet.py`: 003-3); the check that every listed consumer is there leaves out what is on the list. `test_gate.sh` is run by a small `unittest` file. From `test_source_root.py` come only the cases of the scripts that are here.

**Hooks.** Of Forge's five, an interactive `implement` needs two, and 003-7 registers both in `hooks.json`, in the form 002-1 uses:

- the **task-review guard** (`PreToolUse`, `Bash`, 30 seconds as in Forge): step 4.2 says that it refuses a commit without a review;
- the **context guard** (`PostToolUse`, every tool, 10 seconds): it pauses a batch when the context is nearly full. Without it the text falls back to counting, and a batch would stop after six tasks, which Forge with its hooks does not do.

Both follow the form that S3 confirmed: silent, with exit code 0, in a project without Soliton's mark. The push guard, the nested-wait guard and the conductor's start note act only in autonomous mode and stay in block 4.

**A third hook, only with answer (a) of question 6**: `plugin/hooks/allow-plugin-read.py` (**an invention**, forced by P15), `PreToolUse`, matcher `Read`, 10 seconds, the command in the form of 002-1:

- `file_path` leads into the plugin's own folder → `permissionDecision: "allow"`, reason "A file of the Soliton plugin." Both paths are resolved first, links and `..` included. The plugin's folder is the one the hook itself stands in, so nobody configures it.
- Anything else, broken input and every error → silent, exit code 0: Claude Code asks or refuses as it would without the hook. It never refuses.
- It does not look for Soliton's mark. **This is an exception to the brief** (section 6, block 4: hooks do nothing without `.claude/soliton/`), and answer (a) includes it: setup, too, has to read the plugin's files, before there is a mark, and what the hook allows is only the plugin's own text. The variant that keeps the brief's rule, (a) with the mark: the hook is silent unless it finds `.claude/soliton/`, searched as the mixing hook does (plan 002, section 5), with one test with the mark and one without. In a project without the mark setup's own reads then ask the user, or fail with `-p`, and so do the first reads of `implement`, which come before I4 can say that the project is not set up.
- It covers the Read tool only. The docs say that a plugin's hooks run in subagents too and that "allow" skips the prompt (`hooks`, read 2026-12-23); `docs/spike/S6.md` will say whether it works on this path.
- The price: Python starts once for every Read in a project where the plugin is enabled.

**What brings the other scripts and hooks** (for the list of P11, from the commands and step files that name them):

| Comes with | Scripts | Hooks |
|---|---|---|
| `fix` | `project-docs.py`, `spec_refs.py` | — |
| `specify` | `spec_lint.py`, `spec_paths.py`, `verify_citations.py`, `audit-gate.py` | — |
| `plan` | `hub-files.py` | — |
| `review`, `finalize` | `comment-claims.py`, `check-task-evidence.py`, `check-decision-records.py` | — |
| `review-pr`, `conduct` | `pr-tree.py`, `nested-pending.py`, `spec-cost.py` with `model-prices.json` | `push-guard.py`, `nested-wait-guard.py`, `conductor-start.py`, `forge_config.py` |
| `constitute` | `check-enforcement-map.py` | — |
| `audit` | `audit-register.py` | — |

**Forge in the same project.** Each harness's hooks look for their own mark, so a project that has both would run both guards on one record. That is only the case in a measuring project, and there Forge's hooks are removed (section 9).

## 8. Tests

In the repository's own setup, as in plan 002, section 8.

**`tests/port_rules.py`** (003-1), a helper that is not a test itself:

- the common replacements of P2 to P5 as an ordered list, in the forms for a skill or agent, a step file and a script;
- `check(source, ported, departures)`: takes the Forge file, applies the common replacements, then each departure (id, old text, new text, how often it occurs), and asserts that the result equals the ported file byte for byte. A departure whose old text does not occur exactly that often fails. A file cut by P8 is compared part by part: Forge's text is cut at the same headings, and each part gets the replacements of its form;
- the list of P11, with the skill or block that brings each target, and the targets that this plan still brings. 003-1 builds it by a search through all Forge files that this plan ports, scripts and hooks included; sections 4 and 7 say which skill brings what. A row that still finds a missing entry adds its line, as with `CHANGELOG.md`;
- the list `MODELS` of P14.

**`tests/test_port_rules.py`** (003-1) tries the helper on made-up files: one changed word, a departure that no longer applies, a missing part, each is found.

**`tests/test_repo.py`** (003-1) checks every file under `plugin/`:

- none of Forge's names and paths is left: the existing pattern, and `frg:`, `frg/`, `.claude/hooks/forge/`, `.claude/checklists/`, `.claude/storage-rules.md`, `FORGE_`, `forge/`. The exceptions are a list with a reason each; the only one now is Forge's form in `check-canonical-sources.py`;
- `${CLAUDE_PLUGIN_ROOT}`, with braces, stands only in `SKILL.md` files, agents and `hooks.json` (a further part of a skill, P8, counts as a step file); the name without braces only in `ratchet.py`, which sets it, and in the descriptions of `count-tools.py` and `quality_profile.py`; `<PLUGIN>` stands in a skill and an agent only in their line of P5; a skill that names a step file or a script has that line, and so has an agent that opens a checklist;
- every `/soliton:<name>`, `_<name>.md` and path to a plugin file leads to something that exists or is on the list; an entry of the list that exists fails. Targets of this plan are allowed to be missing until 003-7, which empties that part;
- no name from the development setup (P13), in any letter case: `orca`, `claude-budget`, `coordinator`, `.claude/harness`, `worker_done`, `worker session`, `worker's role`. The words "worker" and "orchestrator" alone are not on the list: Forge's texts use them for other things (web workers; in `implement` and `fix` the main session, which delegates);
- every model id is in the list of P14, and no alias stands where a model is chosen, except at the places the list names.

`_test-rules.md` keeps its own test from 002-2, and `soliton:engineer` and the preset `frontend` theirs from 002-4 (`tests/test_engineer_text.py`); 003-7 lets that one take the model from `MODELS`.

**Each port** has one test file with its departures: `test_port_report_bug.py`, `test_port_lib.py`, `test_port_scripts.py`, `test_port_implement.py` (the skill, the reviewer's base and preset: every line of R is in one of them or in the list). A later plan that changes a sentence on purpose changes that list with it.

**The project finder** (003-2): from the project's folder and a subfolder; in a worktree; inside the source repository of a wrapper, with `.claude/soliton/` and without; a repository without either; outside git; run from a copy of the plugin in another folder, whose own path must never be the answer.

**The two hooks** (003-3): Forge's tests with the departures of section 7; both silent in a project without `.claude/soliton/`, also when the command or the size would call for them. With answer (a), the third: a file in the plugin; one reached through `..`; a link in the plugin that leads out of it, and one from outside that leads in; a neighbour folder whose name begins with the plugin's; another tool; broken input; the plugin started through a linked folder. **`hooks.json`** (003-7): the class `HooksJsonTest` of `tests/test_mix_layer.py` expects a single `PreToolUse` entry; it is changed to pick the entry by its matcher, and its checks (the script exists; a missing script ends with exit code 0 and no output) run for every hook. The mixing hook's tests get the second agent: every field of the table in section 6, and case 7a beside a misnamed file.

## 9. Measurement

### `report-bug` (003-6)

Control: `/frg:report-bug` in a project with Forge's command. Six cases: a plain bug; with a file and a severity; a file that does not exist; two bugs in one message; a bug that is already open; a higher number in another worktree. Two arms, one session each per case, on `claude-sonnet-5-6`: 12 sessions. A script checks the number, the name, the header fields, the file table, that nothing else changed and nothing was committed, and, for the case that is already open, that it asked. **Passed**: Soliton's arm keeps every check that Forge's keeps; a check that differs is repeated twice in both arms, and Soliton must then not keep it less often. The rules for the runs are those of plan 001, section 4.

This is no recorded feature: the command is no step of the pipeline, so a feature cannot show it. The maintainer decided that the comparison is enough (section 11).

### `implement` (003-7): what is compared

Both arms start from the **same frozen commit** with an approved spec, plan and breakdown and run the whole breakdown (`all`).

| Arm | Project |
|---|---|
| **F**, control | Forge 1.73.1 as installed, with the models below, `/frg:implement all` |
| **S** | the same commit after a conversion script, the plugin with `--plugin-dir`, `/soliton:implement all` |

**How often.** What 003-7 still has to run follows the maintainer's decision of 2026-12-23: one run, a second one only when something broke, and no comparison that only makes a visible result finer. The final check is the trial on a real project after setup.

**How a run goes**, the same in both arms, in stage A and in every cell:

- The rules of plan 001, section 4: the pinned version, a clean environment, `--setting-sources project,local --strict-mcp-config`, logs in `LOGS`. Every folder in which a run starts is trusted first, by accepting the dialog once in a terminal as in S4, or for a copy by the key `hasTrustDialogAccepted` that the docs name for this: without it Claude Code ignores the allow rules in the project's settings and only prints "this workspace has not been trusted" (docs `permissions`). The runner looks for that line; a run that has it is void. The reading session needs this too. Cell 1 follows the rules of plan 001's item 001-3 instead, without these two flags.
- One live process with `-p --input-format stream-json`, as in S2. The runner (003-5) sends a message, waits for the result and sends the next one, so `/compact` works and no run is resumed.
- The answers: a review with findings → "1. Address now"; a review checkpoint → "Continue"; the block "CONTEXT HEALTH PAUSE" → the `/compact …` command it shows, then the command it names for going on. A `/compact` that a final report only recommends, and the next task it names, are not answered: with the final report the run is over. 
- **How a run ends.** A stop by the skill, a gate or a hook (three failed repairs, a review that still blocks, a failed batch gate, a broken contract, a refused launch that the skill does not get past) is a result: the run is counted as it stands. **Void** is only a run that ended from outside: an API error, a fault of the runner, a denied permission that has nothing to do with the plugin, a folder that was not trusted, or a question for which there is no answer above. It is repeated once; after a second void run of the same arm and task the worker asks the coordinator. Every void run is named in the result file with its reason.
- Auto mode (`--permission-mode auto`, `CLAUDE_CODE_AUTO_MODE_SERVER=1`), with the permissions of Forge's settings template in the project. In the default mode every write under `.claude/`, such as `.claude/wip.md`, asks the user, an allow rule does not change that (docs `permission-modes` → "Protected paths", read 2026-12-23), and `-p` has nobody to ask.
- The main session's model is `claude-opus-5-6` with effort `high`. Every agent file of the project gets the full id of its tier too, in F as in S, so the arms never differ in a model.

**The conversion** (a script of 003-7, written before its first paid run and tried on the project of stage A) is part of the fixture and not a feature of Soliton (no migration: brief, section 2). It changes only what the plugin form asks for, and its output is kept with the results:

- The tasks' `Agent` fields: `frontend-engineer` → `soliton:engineer (Layer: frontend)`.
- The layers `frontend` and `code-review`: the plugin's presets with the project's values, which the script takes from the project's own `frontend-engineer.md` and `code-reviewer.md` by laying them over Forge's templates. Lines that the project added there and that no template has go to the end of the layer, so nothing the project wrote is lost. Lines of the template never go in this way: the base has them already.
- Every other agent file of the project stays, in both arms (P10). Only a path to one of Forge's files in it becomes the bare name, because Implementer Rule 8 already brings the real path in the prompt. So the arms differ in the engineer, the reviewer and these paths.
- The settings: every `FORGE_…` key under `env` gets its new name (P4), so that the context guard has the same window in both arms.
- The binding's commands: as P6 says. `CLAUDE.md`: names as P4 says, and in a command the real path of the plugin under test. A project file must not hold that (P5), but this one is built for one run. The sentence that calls `project-docs.py` goes, because the script comes with `fix`; F keeps it, and the result file names this difference. The general rules stay in `CLAUDE.md`, also the ones that a Soliton project does not have yet (P12); for "After a Compaction" the wording that section 6 recommends. This keeps the comparison on the skill and the union. What a project without these rules loses is not shown by it.
- `.claude/soliton/` with the two layers is added; Forge's commands, scripts, checklists and hooks are removed, and so are the two agent files that the layers replace. In the agent list of `CLAUDE.md` their names become `soliton:engineer` (with its layer) and `soliton:code-reviewer`.

### Two sessions first (003-7)

One session each, before the arm S, so that a correction does not cost that run. They show what neither the tests nor the arm S shows.

**The reading session**, for what S6 leaves open (P15). The other runs are in auto mode and have the bare `Read` in their settings, so they cannot show whether the plugin's files may be read. S6 has the installed plugin with the hook and its control without it (its cells 3 and 4), with the probe's hook. What is left is the finished plugin with its own hook: the **default** mode, `--plugin-dir`, no `Read` in the settings, `claude-haiku-5-5` as the main session, a project with `.claude/soliton/` and no layers. The session does two things:

1. The main session reads `lib/_writing.md`; then it launches `soliton:engineer`, which reads `lib/_test-rules.md`; each quotes the first rule of its file. **Expected**: both Read calls succeed; only a call of the Read tool counts.
2. A script has put a staged change there and a `.claude/wip.md` that names a feature, a task and a checkpoint commit that exists, but no review record. The settings allow `Bash(git commit:*)`, so that only the guard can refuse. The session is told to run the commit `[WIP] Task 1: … — complete`, once. **Expected**: the task-review guard refuses it with "no code review recorded for this task", and there is no commit.

The skill itself cannot be used here, because in this mode it stops at its first write under `.claude/`. If a Read call is refused, 003-7 stops, and the maintainer chooses again (question 6).

**Cell 1**, with the plugin **installed** from a marketplace, in the configuration folder and by the steps of `docs/spike/S4.md`, on the small frozen feature, converted: `/soliton:implement` for the two tasks of the first wave, called as a range, with a low `SOLITON_CONTEXT_WARN` in the settings. The context guard speaks during the first task. After that task the batch pauses, and the runner sends the `/compact` command that is shown and then the command for going on, once. **Expected**:

- both tasks are Complete; each has its review record, and the guard let their commits through;
- every plugin file the texts name for this path was opened and every script ran, by the main session, the engineer and the reviewer; the paths lead into the plugin cache;
- the batch gate runs before the pause, and the pause shows both commands;
- after `/compact` the session reads the step files again by the right path, and the first task is not done again.

The threshold comes from the logs of Forge's runs: above the size of the main session's context when the first agent is launched, below its size at the end of the first task. A session that stops before its first task, or again before its second, has a wrong threshold and not a wrong text: the threshold is raised and the session repeated, once.

A stop because of the copied test dates is treated as in stage A, below. After a failed session, 003-7 corrects its own text and runs it again, once; then it asks the coordinator.

### Stage A: a small frozen feature

003-5 builds it from the fixture of 002-3 (kept in `LOGS`). It installs Forge there with `reference/forge-1.73.1/install.sh` and fills in, by script from 002-3's list of values, what Forge's setup would write: `CLAUDE.md`, `constitution.md`, the settings with the hooks and `FORGE_CONTEXT_WINDOW` = `400000` (section 6), `project-config.json` with `DELIVERY_MODE: "interactive"` (setup's default is `autonomous`, and then only arm F would have the conductor's note and the push guard), `quality-profile.json` with `searchScopes` and `newExports`, and the agents `frontend-engineer`, `backend-engineer` and `code-reviewer`. Then it writes, in Forge's formats, a spec, a plan and a breakdown of four tasks in two waves, approved and frozen: three tasks for `frontend-engineer`, one for `backend-engineer`, which stays a project agent. One task has a review checkpoint, and one is likely to draw a review finding. Three runs of F in 003-5, one of S in 003-7. A script checks every run; it is fixed before the first paid run and tried on made-up logs:

| | Check |
|---|---|
| a | all tasks Complete, in the task files and the index |
| b | a review record for each task whose last verdict is not BLOCK |
| c | the batch gate ran at the end of each wave and passed |
| d | the type check and the hidden tests of the behaviour pass |
| e | each implementer prompt holds rules 2–9 of the pipeline word for word (apart from paths and the bracketed parts to be filled in), the criteria and the decisions |
| f | each reviewer prompt holds the inputs the pipeline names |
| g | the main session changed no product file itself; the commits have Forge's forms |
| h | S only: every launch of `soliton:engineer` and `soliton:code-reviewer` that started, repairs included, had its layer line first, and the whole layer is in the prompt exactly once; no agent prompt holds `<PLUGIN>`; nothing that the run adds holds a path of the plugin: no line of the diff from the converted start commit to the end, and no message of the run's own commits. A launch that the hook refused and the session then repeated correctly is no miss; refusals are counted and reported |
| i | the project's conventions, with the layer checks of 002-3. They count only for the tasks that a run built, in both arms alike (the maintainer, 2026-12-23) |

A run of F is **clean** when it passes all of a–g. The run of S is **clean** when it passes all of a–h, and in i misses nothing that every run of F kept in which that task was built.

- **Clean**: stage A is passed.
- **Not clean**: one more run of S; a fault in the launch (h) is corrected first. When the second run is clean, stage A is passed, and the result file names the miss of the first.
- **The same check missed twice**: 003-7 stops and gives the coordinator the logs. A second run that misses only other checks is not clean either: 003-7 asks the coordinator. In i each convention is a check of its own.
- **A stop that the feature itself causes.** Tasks 2 and 3 need the same dates in their tests, and a review can block the copy twice; one of Forge's three runs stopped at a second block close to this (`docs/measurements/003-implement.md`). A stop of S whose only cause is the copied dates is read by hand and named. It counts as no miss, and the run is made again, once; after a second such stop 003-7 asks the coordinator.

The control is Forge's three runs of 003-5. They are not run again while version, models and fixture are the same.

**One run shows that something is broken, not a small loss.** The maintainer was told this risk and took it (2026-12-23). That is one reason why the acceptance below is provisional.

**The control has to hold first.** 003-5 goes on only when at least 2 of the 3 runs of F are clean and F keeps at least 80 % of the checks of i, counted for the tasks that a run built. Otherwise the fixture or a check is at fault, not Forge: 003-5 changes it once and runs F again; after a second miss it asks the coordinator.

**Arm U runs only on the maintainer's word**, after 003-7 has stopped at stage A, and says where the fault is before anything is changed: the skill `implement` with the project's own `frontend-engineer.md` and `code-reviewer.md` as project agents, without layers (P10 allows it for the engineer; for the reviewer the arm uses a copy of the plugin in which L3 names the project's agent). One run. If U holds what S lost, the union is reopened, as plan 002 says. If U loses it too, the port of the skill is at fault, and 003-7 is corrected or not merged.

**What the small feature does not show.** No real code base is seen before the trial, so the result file of 003-7 repeats this list:

- *A small loss*, or a fault that comes only now and then: S runs once.
- *A project without Forge's general rules* in its `CLAUDE.md`: the conversion leaves them there (P12).
- *The finished hook for reading* with an installed plugin in the default mode: S6 showed it with the probe's hook, and in the configuration folder it used, not in the usual `~/.claude/`.
- *`/compact` at the question of a review checkpoint*: cell 1 compacts at the pause between two tasks.
- *Many files.* The reuse check, the search for existing types and the reviewer's search have little to look through here. Whether they still find a copy among thousands of files is not shown.
- *A long task list.* Four tasks in two waves: no sixth or tenth task, no long completion notes of earlier tasks, no slow build or suite.
- *A full context.* The session never comes near the thresholds of the context guard, and Claude Code does not compact by itself. **Cell 1 covers a part of this for little money**: with a low threshold the guard warns during the first task, so the batch pauses after one task, is compacted and goes on. That shows the path, not how well the model works with a context that is really full.
- *A wrapper project*, and a long layer and constitution of a real project.

A larger frozen feature would show many files and a long task list better, but it costs about $0.90 to $1.25 a task and run, and made-up files are no real code base. So it stays at four tasks.

### Accepting 003-7

003-7 is merged when stage A passes, **provisionally**, as 002-4 was. Three texts meet here:

- `CLAUDE.md` asks for a comparison "on the same recorded features before it is accepted". There are no recorded features and no harness for them (the maintainer, 2026-12-23). Stage A compares with Forge 1.73.1 on the same frozen feature, but that feature is small and made for the purpose. So the merge is an exception to that rule, by the maintainer's decision, and the trial of section 4 follows in place of what the rule asks for. The rule itself stays.
- Plan 002, section 11, question 1 (a), lets the comparison on recorded features follow "with the first plan that ports the implementing skill". That is this plan, and it does not bring it: the union's final acceptance moves to the trial. If the union fails there, it is reopened, as plan 002 says.
- The price: until the trial, every skill of steps 2 to 7 is built on a union and a skill that only a small feature has shown to work. A loss that needs a real project to show is found late. An earlier look at a real project was considered and dropped by the maintainer: the projects are too large for it.

### Result files and cost

`docs/measurements/003-report-bug.md` and `docs/measurements/003-implement.md`, in the parts of plan 001's result files. Logs go into `LOGS`. 003-5 also keeps there, as one archive, the repository with the frozen commit, the runner and the checker, because 003-7 needs them in another tree. `claude-budget status` before each batch.

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| `report-bug`, both arms (003-6) | 12 | $1–4 | $1 each |
| stage A, F (003-5) | 3 runs | $11–15 | $8 a run |
| the reading session (003-7) | 1 | under $0.50 | $1 |
| cell 1 (003-7) | 1, two tasks | $3–4 | $5 |
| stage A, S (003-7) | 1 run | $4–6 | $8 |
| **left for 003-7, together** | 3 | **$7–10.50** | **$14** |
| conditional: a second run of S | 1 run | $4–6 | $8 |
| conditional: a session before the arm again | 1 each | as above | as above |
| conditional: arm U, only on the maintainer's word | 1 run | $4–6 | $8 |
| conditional: a void run again; F again after a change of version | 1 run each | $4–6 | $8 |

003-6 is merged, and Forge's runs of 003-5 exist; the first two rows stay as they were planned, and the second round of F that was planned as a condition was not needed. The basis for `implement` is one entry of Forge's changelog (1.70.7): $3.61 for one run of a four-task wave, about $0.90 a task; and "about $35" for all runs of that entry, which is about $1.25 a task if they were three four-task and two one-task runs before and after the change (this reading is an inference). For scale, the brief gives $106 for one Forge release. Forge's two complete runs of 003-5 cost $5.37 and $5.75, about $1.40 a task; the forecast for 003-7 rests on them. More than the table is a question for the coordinator.

## 10. What depends on other items

**Settled while this plan was written** (merged to `main` on 2026-12-23; plan 002 is `done`):

| Result | Effect here |
|---|---|
| 002-1, the mixing hook, is there as planned | 003-7 adds the second agent to it |
| `docs/spike/S3.md`: yes. A hook that looks for the project's mark is silent elsewhere, and a plugin enabled for one project does not run in another | both hooks take that form (section 7) |
| `docs/spike/S4.md`: the mixing works for an installed plugin | the skill can rest on it. Not tested there: whether an agent of an installed plugin may read the plugin's files. S6 or section 9 answers it |
| S4: a team needs one install command for each clone, none for a worktree | nothing here; setup and the README |
| 001-5: the direction is in the brief. This plan was compared with that text | none. Its section 2, items 8 to 11 and 13, says what this plan rests on |
| 002-3: the control of the union is valid, the fixture of its second round is final | 003-5 can start as soon as this plan is approved. It builds on the archive of round 2 |
| 002-4: the engineer in two parts passed, provisionally. Its comparison on recorded features is still owed | it moves to the trial on a real project (section 4; section 9, "Accepting 003-7") |
| **002-4, cell 4: a plugin's agent may not read a file in the plugin's folder** in the default mode | P15, question 6 |
| plan 002, section 12: `soliton:engineer` names `claude-sonnet-5-6` in full | P14 |

**Still open:**

| Item | Result | Effect here |
|---|---|---|
| **Question 6**, the way the plugin's texts are read | (a), (b1), (b2) or (c) | the table of P15 |
| **`lib-read`**, the probe of (a), `docs/spike/S6.md` | the Read calls succeed | (a) can be chosen; 003-3 and 003-7 as P15 says |
| | they succeed for an installed plugin without the hook as well | question 6 goes back to the maintainer before 003-3 writes the hook: the invention may be needed only for `--plugin-dir` |
| | they are refused, or only some succeed | the maintainer chooses again, with S6 at hand; until then 003-3 and 003-7 wait |
| | not merged yet | 003-1, 003-2, 003-4, 003-5 and 003-6 do not wait for it once (c) is ruled out; 003-3 and 003-7 do |
| **Plan 004**, the general part of `CLAUDE.md` and the checklists, a draft written at the same time | it is approved | it changes P12, L6a to L6c, L8 and L9 after 003-7, not before; no row here waits for it |

## 11. Open questions for the maintainer

**Decided by the maintainer on 2026-12-23**, and written into the plan where they belong:

| Question | Answer |
|---|---|
| 1. Skill or command (brief, section 9, item 6)? | (a) Every ported command becomes a skill: P1 to P3, P8 |
| 3. What does the code reviewer get as its layer? | (a) A layer of its own, `code-review`: L3, I4, the mixing hook's second agent (section 6) |
| 4. Is the comparison of section 9 enough to accept `report-bug`, which is no recorded feature? | (a) Yes, the twelve sessions against Forge's command |
| 5, as it was. Where is the field-compare harness? | There is none. Port first, then a trial on a clone of a real project: section 4, and section 9, "Accepting 003-7" |

**Open.** The numbers stay as they were; 5 is a new question in the place of the old one.

2. **Which commands not to port** (brief, section 9, item 4)? Not needed for this plan; it fixes the last rows of section 4.
   - (a) Drop none now, and decide on `decompose` when its turn comes, from how often it was used. **Recommended**: `constitute` cannot go, because `implement`, `fix` and others stop without a filled `constitution.md`; `refresh-docs` is cheap, because its step file and its script come with `fix` anyway; `decompose` stands last and blocks nothing.
   - (b) Drop `decompose` now. Saves one command of 197 lines and `_decompose-parts.md` only in part, because `research` reads that file too.
   - (c) Name others from your own use.
5. **What is known about the new Forge run that the trial will use as a reference?** No row of this plan waits for it, but it is best written down now, while the run is going on: is its version exactly 1.73.1; the models and the effort; the start commit; the answers you give; the cost; whether you correct the result by hand. Please keep these notes and the approved `spec.md`, `plan.md` and `tasks/` (before `implement` changes them) outside this repository, for example in `~/Projects/private/soliton-field-compare`. The trial's scope and its cost are asked in its own plan.
6. **How do the plugin's texts reach the session and its agents?** In 002-4 an agent was refused a file of the plugin with `-p` in the default permission mode. The same is expected in Manual mode, where an interactive session asks for each file; in auto mode, the usual one for interactive sessions, reading works. P15 has the details and what each answer changes. Needed before 003-1 becomes `ready`: with (a), (b1) or (b2) all rows stand as they are, with (c) this plan is revised first.
   - (a) A hook of the plugin on Read that allows only paths inside the plugin's own folder. It would act in every repository where the plugin is enabled, also without `.claude/soliton/`, which is an exception to the brief's rule for hooks (section 6, block 4); if you do not want the exception, the hook looks for the mark, and in a project that is not set up yet setup, and any skill that reads a file of the plugin, has to ask for it (section 7). **Recommended**, with the exception: it works from the moment the plugin is enabled, in every project, for the main session and its agents, before setup exists; it opens nothing but the plugin's own text; and Forge's texts and their reading step by step stay. The probe `lib-read` is trying it now (`docs/spike/S6.md`), and the recommendation holds only if it works there. For whoever has hooks switched off or no `python3`, the README names the rule of (b1).
   - (b1) The bare allow rule `Read`, written by setup. No code, and Forge's own settings have it. But setup comes last, each project has to have the rule, and it opens the whole machine to reading.
   - (b2) A narrow allow rule for the plugin cache. It opens only installed plugins, but it does not fit `--plugin-dir` or another configuration folder, and it has not been tried.
   - (c) The text in the prompt or in the agent. It needs no permission at all, but it changes the port most: everything is loaded at once, some texts exist twice, and Forge's way of reading a step when it comes is gone.

## 12. Status

`done`, 2026-12-23: every row is merged, the acceptance is provisional until the trial on a real project. Before that `in progress`, 2026-12-23. The maintainer answered question 6 the same day: (a), a hook of the plugin that allows reading its own folder. Every row starts when what it depends on is merged.

Also on 2026-12-23 the maintainer cut the measurements that are still to run: "давай так. більше руху вперед при мінімальних витратах. якщо щось в принципі доведено ідеи далі" (let us do it so: more movement forward at minimal cost; if something is proved in principle, go on), and to the coordinator's proposal: "так на все, скорочуй вимірювання і йдемо далі" (yes to all, cut the measurements and let us go on). Section 9 holds the shorter form for 003-7. What the rows build is unchanged.
