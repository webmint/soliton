# Plan 003: the first skills

Blocks 2 and 3 of `docs/BRIEF.md`, first part: the rules by which Forge's commands become plugin skills, and the first two skills, `report-bug` and `implement`. Ordered by the maintainer on 2026-12-23. The authority is the maintainer's direction as `plans/001-spike.md` states it at its top, then the brief; where they differ, the direction holds.

**The direction, for this plan:** the plugin's files and skills are immutable and general. Forge's commands, rules and texts are ported as they are. Only what the plugin form or the union (`plans/002-union.md`) forces is changed, and every such departure is named. The project's own text comes from the project.

**In scope**: the order of the 19 commands (section 4); the rules of the port, for this and all later plans (section 5); `report-bug` and `implement` with everything they read and run (sections 6 and 7). **Not in scope**: the other 17 commands, autonomous mode, the project's `CLAUDE.md` and its own checklist items (block 6), setup (block 7), Forge's other hooks (block 4).

## 1. Goal

A Soliton user can file a bug with `/soliton:report-bug` and build an approved task breakdown with `/soliton:implement`. Every task goes to the agent it names; `soliton:engineer` gets the project's layer at launch, on repairs too. Every task is checked, reviewed by a separate agent and committed, as in Forge 1.73.1. Nothing is copied into the project. Specs, plans and tasks still have to come from elsewhere, because the skills that write them follow in later plans. For Soliton itself this is the first pipeline step that a recorded feature can run through, which the acceptance of the union waits for (plan 002, section 11, question 1).

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skills `report-bug`, `implement` | `.claude/commands/frg/report-bug.md`, `implement.md` |
| seven step files | `.claude/commands/_implement-pipeline.md`, `_source-repo.md`, `_recovery.md`, `_multi-task-continuation.md`, `_context-maintenance.md`, `_writing.md`, `_plan-checks.md` |
| `lib/storage-rules.md`, `lib/_agent-prompts.md` | `.claude/storage-rules.md`; the section "Prompts for Agents" of `.claude/templates/CLAUDE.template.md` |
| two checklists | `.claude/checklists/task-review.md`, `test-lens.md` |
| the agent `code-reviewer` and the preset `code-review` | `.claude/templates/agents/code-reviewer.template.md`, called **R** below |
| eleven scripts and their tests | `scripts/forge/`, `tests/scripts/` (section 7) |
| the task-review guard | `.claude/hooks/forge/task-review-guard.py` |
| finding the project from a script, `<PLUGIN>`, the `Agent` field with a layer | **inventions**, forced by the plugin form or the union (sections 5 to 7) |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 003-1 | The rules of the port as a test helper (sections 5 and 8) | mechanical | — | claude-opus-5-6 / high | draft |
| 003-2 | Scripts, base: the project finder, `git_read.py`, `quality_profile.py`, `gate.sh`, their tests (section 7) | mechanical | 003-1 | claude-opus-5-6 / high | draft |
| 003-3 | Scripts, rest: the other eight, the guard's file (not registered), their tests (section 7) | mechanical | 003-2 | claude-opus-5-6 / medium | draft |
| 003-4 | The step files, `storage-rules.md`, `_agent-prompts.md`, the two checklists, their tests (section 6) | mechanical | 003-1 | claude-opus-5-6 / medium | draft |
| 003-5 | The small frozen feature, the checker, the Forge runs of stage A; first part of `docs/measurements/003-implement.md` (section 9) | mechanical | 002-3 | claude-opus-5-6 / high | draft |
| 003-6 | The skill `report-bug`, its test, its comparison (sections 6 and 9) | behaviour | 003-1 | claude-opus-5-6 / medium | draft |
| 003-7 | The skill `implement`, the agent `code-reviewer`, the preset `code-review`, the mixing hook's second agent, the guard registered, the documentation (sections 6 and 7); then the cells, stage A and stage B (section 9) | behaviour | 002-4, 003-2 to 003-6 | claude-opus-5-6 / high | draft |

- **What runs side by side.** After 003-1: 003-2, 003-4 and 003-5 (003-5 needs only 002-3, not 003-1). 003-3 follows 003-2 and may run beside 003-4 and 003-5. No two rows write the same file, except `CHANGELOG.md`, where each adds its own line.

  | Row | Writes |
  |---|---|
  | 003-1 | `tests/port_rules.py`, `tests/test_port_rules.py`, `tests/test_repo.py` |
  | 003-2, 003-3 | `plugin/scripts/`, `plugin/hooks/task-review-guard.py`, their own test files |
  | 003-4 | `plugin/lib/`, `plugin/checklists/`, `tests/test_port_lib.py` |
  | 003-5 | `docs/measurements/003-implement.md` |
  | 003-6 | `plugin/skills/report-bug/`, `tests/test_port_report_bug.py`, `docs/measurements/003-report-bug.md` |
  | 003-7 | `plugin/skills/implement/`, `plugin/agents/code-reviewer.md`, `plugin/layers/code-review.md`, `plugin/hooks/mix-layer.py`, `plugin/hooks/hooks.json`, `plugin/README.md`, the layout table of `CLAUDE.md`, their tests, `docs/measurements/003-implement.md` |

- **Before plan 002 is `done`**: 003-1 to 003-5 can start as soon as this plan is approved and what they depend on is merged. None of them touches a file of 002-1 or 002-4. The coordinator takes rows from the lowest-numbered open plan only, so this needs the maintainer's word, as plan 002 got it (its section 12).
- **003-6 is `behaviour`** because a user can call it as soon as it is merged. It is small and does not need the union, so it can run whenever no other `behaviour` item is in flight, before 002-4 or after it.
- 003-2 to 003-4 are `mechanical`: nothing in the plugin reads these files before 003-7, so `implement` becomes effective in one item and only that change stands in the comparison.
- Each item that writes instruction text gets the independent review of the worker role. For a ported file the reviewer reads the departures and what is around them; the test proves that the rest is Forge's.

## 4. The order over the plans

**Which skill first.** Two commands launch implementers: `fix` and `implement`. Smallest first would take neither (the smallest commands are `report-bug`, `security` and `onboard`, and none of them launches an implementer). Compared:

| | `implement` | `fix` |
|---|---|---|
| step files read in a normal interactive run | `_implement-pipeline`, `_source-repo` (wrapper), `_recovery` (after a crash), `_multi-task-continuation`, `_context-maintenance`, `_writing`, `_plan-checks` ("Existing types"), `_test-rules` | the same without `_multi-task-continuation` and `_writing`; plus `_fix-change`, `_agent-assignment`, `_project-docs` |
| agents launched by name | `code-reviewer` | `code-reviewer`, `qa-engineer`, `tech-writer`, `runtime-debugger` |
| can start from a recorded state | yes: an approved spec, plan and breakdown, frozen. Forge measured the command this way (`CHANGELOG.md` → 1.70.7) | only from a bug |

`implement` needs three agents less and is the step a recorded feature runs through, so it comes first. `report-bug` goes before it as the smallest skill: it has no step file, script or agent, `implement`'s report names it, and it tries the form for little money.

| Plan | Commands | Step files that come with them | Why here |
|---|---|---|---|
| **003** | `report-bug`, `implement` | the seven of section 2 (`_test-rules` came with 002-2) | above |
| 004 | `fix` | `_fix-change`, `_agent-assignment`, `_project-docs` | shares the pipeline with `implement`; `specify`, `review` and `verify` send the user to it; brings the agents `qa-engineer`, `tech-writer`, `runtime-debugger` |
| 005 | `research`, `specify` | `_specify-checks`, `_intent-check`, `_approval`, `_independent-gate`, `_decompose-parts` | the start of the pipeline; brings the gate that `plan`, `breakdown` and `finalize` use, and the intent check that `verify` uses |
| 006 | `plan`, `breakdown` | `_plan-templates` | need 005. From here a request can become code |
| 007 | `review`, `security`, `verify`, `finalize` | — | need 004 to 006; from here a feature can be finished without Forge |
| 008 | `review-pr`, `conduct` | `_autonomous-mode`, `_review-after-pr`, `_review-pr-config` | the conductor runs all of the above; with the hooks only it needs (block 4) |
| 009 | `setup-wizard`, `constitute`, `onboard`, `refresh-docs` | — | with blocks 6 and 7. Only `setup-wizard` reads an unported part (`_review-pr-config`, `_autonomous-mode`), so 009 can run beside 007 or 008, its `setup-wizard` last |
| 010 | `audit`, `decompose` | — | nothing in the daily flow waits for them; `audit` gives `specify`'s audit gate its input |

That is 19 commands and 20 step files. `release.md` is Forge's own release command and is not one of them. The table is the order, not a promise of plan numbers: another plan may come between. Before 007, `implement`'s `[WIP]` commits have no skill that squashes them; until then the user squashes by hand.

## 5. The rules of the port

These hold for every later plan. A later plan names only what it changes in them.

**P1. As it is.** A ported file is the Forge file after the replacements of P4 and P5 and the departures its plan lists, each with an id, the old text, the new text and the reason. The only reasons are the plugin form and the union. A sentence is not shortened, merged or improved on the way; an idea for one is a note for a later plan. The test of section 8 holds the port to that.

**P2. Where things live.**

| Forge | Soliton |
|---|---|
| `.claude/commands/frg/<name>.md`, called `/frg:<name>` | `plugin/skills/<name>/SKILL.md`, called `/soliton:<name>` |
| `.claude/commands/_<name>.md` | `plugin/lib/_<name>.md`, read by path |
| `.claude/storage-rules.md` | `plugin/lib/storage-rules.md` |
| `scripts/forge/<file>` | `plugin/scripts/<file>` |
| `.claude/hooks/forge/<file>` | `plugin/hooks/<file>` |
| `.claude/checklists/<name>.md` | `plugin/checklists/<name>.md` (a new folder; the project's own items: block 6) |
| `.claude/templates/agents/<name>.template.md` | `plugin/agents/<name>.md`, and a preset in `plugin/layers/` for what is the project's |
| **project files**: `specs/`, `bugs/`, `docs/`, `constitution.md`, `CLAUDE.md`, `.claude/memory/`, `.claude/wip.md`, `.claude/session-state.md`, `.claude/project-config.json`, `.claude/quality-profile.json`, `.claude/.gate-logs/`, `.claude/agents/` | the same path, relative to the project |

**P3. The frontmatter.**

- A step file loses it (it is for a commands folder), as in 002-2.
- A skill needs one: without it `claude plugin validate --strict` fails (checked on 2.1.356). Where Forge's command has none, it is `description:` with the command's title after the dash, for example "Execute Tasks from Breakdown". By the docs (`skills`, read 2026-12-23) Claude Code uses the first line of a file without a description, so the listing says what it says in Forge.
- Where Forge's command has a frontmatter (`conduct`, `decompose`), it is kept field by field, `disable-model-invocation` included. That field is added nowhere else, and neither are `allowed-tools` and `model`.

**P4. Names.** `/frg:<name>` → `/soliton:<name>`. "Forge" as the name of the harness → "Soliton", also in environment variables (`FORGE_…` → `SOLITON_…`), in the git ref and stash names and in the folder for the build slots. Text about an old Forge release stays, and says so: "a breakdown from before 1.70.8" → "from before Forge 1.70.8". These places are listed file by file in the test, not replaced blindly.

**P5. Paths to a plugin file.** `${CLAUDE_PLUGIN_ROOT}` is replaced by the real path in the text of skills and agents and in hook commands. It is not replaced in a file that is read, and it is not set in the Bash tool, neither in the main session nor in a subagent (docs `plugins-reference` → "Where each variable resolves", read 2026-12-23; a worker's own Bash environment on that day had neither this variable nor `CLAUDE_PROJECT_DIR`). So:

| Text | How it names a plugin file |
|---|---|
| a skill, an agent | `${CLAUDE_PLUGIN_ROOT}/lib/_writing.md` |
| a step file, a checklist, what a script prints | `<PLUGIN>/lib/_writing.md`, in the form `_implement-pipeline.md` already has for values the caller gives (`<LABEL>`, `<SCOPE>`) |
| a prompt for an agent | the real path |
| anything written into a project file, commit message or report | the bare file name, `_writing.md`: the path belongs to one installed version and one machine |

- A mention that is already bare (`` `_implement-pipeline.md` → "Verify" ``) stays as it is.
- A command puts the path in double quotes: `python3 "<PLUGIN>/scripts/ratchet.py" copies …`. A forgotten `<PLUGIN>` then fails with "No such file".
- Every skill that reads a step file or runs a script has this line where it first names one. **An invention**, forced by the plugin form:

  > `<PLUGIN>` in the step files, the checklists and the output of the scripts is `${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of the project, a commit message or a report, write neither, only the file's name.

- Rejected: a `bin/` folder, which would put the scripts on the Bash tool's `PATH`, because claude.ai and Cowork do not install a plugin that has one (`plugins-reference`); a `SessionStart` hook that exports a variable, because then nothing works where the hook does not run; inserting the step files into the skill with `` !`cat …` ``, because it loads all of them at the start, and Forge reads each at its step.

**P6. Which project a script works on.** Forge's scripts take the folder three levels above themselves. In a plugin that is the plugin. All of them get it from one new file, `plugin/scripts/project_root.py` (**an invention**, forced):

1. from the current folder upwards, at most to the top of the git repository: the first folder that has `.claude/soliton/`;
2. otherwise a folder above that top whose `.claude/project-config.json` has a `SOURCE_ROOT` that is that repository: the command was run inside the source repository of a wrapper project;
3. otherwise the top of the git repository, or the current folder outside one.

This is the tree that the command runs in, as with Forge's relative `scripts/forge/…`: in a worktree it is the worktree. The mixing hook searches from `CLAUDE_PROJECT_DIR` instead, because a hook has that variable. A command in a project file that calls a plugin script (a `ratchets` command in `.claude/quality-profile.json`) cannot hold its path, so `ratchet.py` sets `CLAUDE_PLUGIN_ROOT` for the commands it runs, and the file says `python3 "$CLAUDE_PLUGIN_ROOT/scripts/count-tools.py" …`.

**P7. Arguments.** `$ARGUMENTS` works in a skill as in a command and stays, also where a text only talks about it. In a step file nothing is replaced, in Forge as here.

**P8. The 500-line limit.** It is advice ("Keep `SKILL.md` under 500 lines"), and only `audit` (692 lines) and `setup-wizard` (598) are above it. Such a command is cut at its phase headings, text unchanged: `SKILL.md` keeps the beginning, each further part is a file in the skill's own folder, and one new line where the part was says to read it now. The test joins the parts and compares the whole. Forge's own budget, 20,000 bytes a command, stays a margin (S2: the documented cap did not apply): a file may pass it by what its listed departures add, and no other way.

**P9. Launching an agent.**

- An implementing agent of the plugin is `soliton:engineer` with a layer. A task's `Agent` field holds both: `**Agent**: soliton:engineer (Layer: frontend)`. The launch takes the name before the bracket as `subagent_type` and the text in the bracket as the first line of the prompt; the prompt itself follows on the next line, unchanged. Every launch does this, a repair too, because a repair is a new agent.
- The skill never writes, quotes or sums up the layer. The hook adds it.
- An agent that a skill calls by a fixed name comes with that skill, as `soliton:<name>`. When its template holds the project's stack, that text is a layer with a fixed name, and the skill writes the line itself (section 6, `code-reviewer`).

**P10. An agent that is not ported yet.** Nothing takes its place silently. A task may name an agent of the plugin or an agent file of the project's own in `.claude/agents/`; anything else stops before the first task, as in Forge. So a project that has its own `architect` or `db-engineer` keeps using it, and work of a layer needs no new agent, only a layer file (`backend`, `mobile`, `db`). What happens to Forge's fallback (`architect`, then `general-purpose`) belongs to `_agent-assignment.md` and so to plan 004.

**P11. A reference to something not ported.** The text stays as Forge has it, in its new name. The test keeps one list of such targets with the plan that brings them, and an entry whose target exists fails the test. A skill may not depend on such a target in a normal interactive run; if it does, the target belongs to the same plan.

**P12. Sections of Forge's `CLAUDE.md`.** Forge writes general rules into the project's `CLAUDE.md`, and commands name them. The plugin does not write there. Until block 6 decides how these rules reach every session, a section that a skill needs in order to work moves into a step file, word for word, and the reference follows it. In this plan that is "Prompts for Agents" only.

## 6. The texts of this part

Line numbers are those of the Forge file. Every departure besides P2 to P5 is listed here.

### `report-bug` (003-6)

`/frg:` → `/soliton:` and the frontmatter; nothing else. The `<PLUGIN>` line is not needed. `/soliton:fix` and `/soliton:specify` in its closing message do not exist yet; `plugin/README.md` says so (003-7).

### `implement` (003-7)

| # | Where | Departure | Why |
|---|---|---|---|
| I1 | "Shared Steps", before its first sentence | the `<PLUGIN>` line of P5 | plugin form |
| I2 | the same, after the sentence on `_implement-pipeline.md` | new: "Read `${CLAUDE_PLUGIN_ROOT}/lib/_agent-prompts.md` now as well: it holds for every prompt you give an agent." And "read both parts again (…)" → "read these parts again (…)" | P12: in Forge the section is in the context through `CLAUDE.md` |
| I3 | the same: `<AGENT>` "the task's agent" | "the task's agent, launched as 3.1 says, with its layer line" | union: the repairs of the pipeline use this value |
| I4 | 1.1.1, item 5 | "Every queued task's "Agent" is an agent of this plugin (`soliton:engineer`, with a layer when the project has layers) or has a file in `.claude/agents/`, and each layer named is a file `.claude/soliton/agents/<name>.local.md`; a project with layers also has the layer `code-review`. Otherwise STOP with: …". The message keeps Forge's form and names what is missing | union, P10. Without it the hook would refuse later, after the first tasks were paid for |
| I5 | 3.1, after its first paragraph | new: "An Agent field `<agent> (Layer: <name>)`: launch `<agent>`, and make `Layer: <name>` the first line of the prompt, before the text below. Do the same in every repair of this task. Never write, quote or sum up the layer yourself: the plugin adds it." | union |
| I6 | `CLAUDE.md` → "Prompts for Agents" (3.1) | `_agent-prompts.md` | P12 |

### The step files (003-4)

| # | File, where | Departure | Why |
|---|---|---|---|
| L1 | `_implement-pipeline`, "Rules for the Whole Run", 4 | after "with only facts in its prompt": "(for an agent with a layer, the layer line first)" | union |
| L2 | the same, "Implementer Rules" | "this block unchanged" → "this block unchanged except that `<PLUGIN>` becomes the real path" | P5: the agent does not know `<PLUGIN>` |
| L3 | the same, "Code Review" | "Launch the **code-reviewer** agent" → "Launch the **`soliton:code-reviewer`** agent, with `Layer: code-review` as the first line of its prompt when the project has that layer," | union |
| L4 | the same, "Instruction and config files" | `.claude/agents/*.md` → `.claude/agents/*.md`, `.claude/soliton/agents/*.local.md` | union: the layers are instruction text of the project |
| L5 | the same (twice) | `CLAUDE.md` → "Prompts for Agents" becomes `_agent-prompts.md` | P12 |
| L6 | `storage-rules`, "Checklist Rules" → Location | "`<PLUGIN>/checklists/{…}.md`. They belong to the plugin." The rest of the entry, about `update.sh` and the project's ownership, goes | plugin form; block 6 brings the project's own items |
| L7 | `storage-rules`, "Task File Format" | the `Agent` field: `[assigned agent name]` → `[assigned agent name, with its layer: soliton:engineer (Layer: frontend)]` | union |
| L8 | both checklists, header | "set to `off` to skip this gate (the file is project-owned; …)" goes; `**Gate**: on` stays | the file is immutable, so a project cannot set it. Until block 6 there is no switch |
| L9 | `_agent-prompts.md` | the section of the `CLAUDE.md` template under a title of its own; "a Forge command" → "a Soliton skill" | P12 |

`_source-repo`, `_recovery`, `_multi-task-continuation`, `_context-maintenance`, `_writing` and `_plan-checks` have only P2 to P5. What they name and this part does not bring goes on the list of P11: `_autonomous-mode.md` (read only by a conductor's runner), `_independent-gate.md` (only for a breakdown that is still a draft), `_fix-change.md` (only in `/soliton:fix`), `hooks/context-guard.py`, `scripts/spec_lint.py`, and the sections "Talking to the User" and "After a Compaction" of `CLAUDE.md`. For the context guard Forge's text already says what to do when it is not installed: count the tasks.

### `code-reviewer` (003-7)

The rule of plan 002, section 4 compares three engineers; a role with one template cannot be compared. For such a role: **a line with a stack placeholder goes to the layer, everything else to the base**, in R's words.

| Lines of R | Goes to |
|---|---|
| 1–7, frontmatter | base; `model: sonnet` (Forge's default for this tier, as D2 in plan 002), `tools`, `effort` and the description unchanged |
| 9 | divided: "You are a senior code reviewer." and, in the layer, "Expertise in {{FRAMEWORK}}, {{LANGUAGE}}, and {{ARCHITECTURE}}." |
| 11–20, Core Expertise and Project Paths | layer |
| 38–39, Type Safety | the heading to both; `{{TYPE_SAFETY_RULES}}` to the layer. In the base the heading is followed by "- The type rules of the project layer, when there is one; else those of `constitution.md`" (**new wording**: a numbered heading without text would look like a mistake) |
| all others | base, with the path of `comment_lint.py` as `${CLAUDE_PLUGIN_ROOT}/scripts/comment_lint.py` |

The base also gets the paragraph D4 of plan 002, after its first line. The preset is `plugin/layers/code-review.md` under the heading `# Code review`; the project's file is `.claude/soliton/agents/code-review.local.md`. Whether the reviewer gets a layer of its own is question 3.

**The mixing hook**: case 2 of plan 002, section 5 becomes "`subagent_type` is neither `soliton:engineer` nor `soliton:code-reviewer`". Cases, block and messages stay. A project without any layer launches the reviewer without the line (L3), and case 10 lets it through.

**What a project must have**, for `plugin/README.md`: an approved breakdown; `constitution.md`; a `CLAUDE.md` with the commands for type check, lint, build and tests; the two layers it uses; Forge's three ignore lines (`.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`), because the review record hashes untracked files and an ignored log must not change it; and the permissions Forge's setup writes (`Read`, `Edit`, `Write`, `Bash`, `Agent` by their bare names, in `.claude/templates/settings.template.json`).

### "After a Compaction"

This part does not need the rule, so it is not settled here. After `/compact` in a live session the skill comes back whole (S2), with the `<PLUGIN>` line, and `implement`'s own sentence (I2) sends the model back to the step files. After a crash or an ended session the user runs `/soliton:implement` again, and `.claude/wip.md` leads the recovery. What stays open until block 6, where the rule lives: a session that is resumed and then compacted loses the skill. **Recommended there**: name the skill, not its file: "load it again with the Skill tool, `soliton:<name>`". No cache path is needed, and the text is always that of the installed version. It does not work for a skill with `disable-model-invocation` (`conduct`, `decompose`), and nobody has tried it yet.

## 7. Scripts and hooks

| Item | Files | Departures besides P2 to P5 |
|---|---|---|
| 003-2 | `project_root.py` | new (P6) |
| | `git_read.py` | none |
| | `quality_profile.py` | `REPO` comes from `project_root.py`. `HARNESS_SCRIPTS` and `CONSUMERS` name files of the plugin, and the verb `consumers` looks for them in the plugin's folder: it checks the harness, not the project. A consumer that is not ported yet is skipped, as Forge does for a missing one |
| | `gate.sh` | the project folder comes from `project_root.py`; `-C` stays relative to it |
| 003-3 | `ratchet.py` | sets `CLAUDE_PLUGIN_ROOT` for the project's commands (P6) |
| | `check-canonical-sources.py` | the pattern for the plan's HARD GATE accepts `/soliton:plan` beside Forge's two forms |
| | `task-review.py`, `wip-commits.py`, `count-tools.py`, `new-exports.py`, `comment_lint.py`, `wave-preflight.py` | none. `wip-commits.py` imports `wave-preflight.py`; its `--runner` option needs `nested-pending.py`, which only the conductor uses (P11, plan 008) |
| | `hooks/task-review-guard.py` | finds `task-review.py` beside itself in the plugin, not in the project; does nothing in a project without `.claude/soliton/` (found as in P6, from the call's `cwd`, then from `CLAUDE_PROJECT_DIR`) |

Together the eleven scripts have about 6,000 lines, copied and not rewritten. Their Forge tests come with them, with the same replacements, as files directly in `tests/`. The shell test of `gate.sh` is run by a small `unittest` file. From `test_source_root.py` come only the tests of the scripts that are here.

**Hooks.** Of Forge's five, `implement` needs one: the text of its step 4.2 says that the task-review guard refuses a commit without a review. 003-7 registers it in `hooks.json` for `PreToolUse` on `Bash`, in the form 002-1 uses, with Forge's 30 seconds. The other four are not needed for an interactive run: the push guard, the nested-wait guard and the conductor's start note act only in autonomous mode, and the context guard has its fallback in the text. They stay in block 4.

**Forge in the same project.** Forge's guard looks for its own script and Soliton's for `.claude/soliton/`, so a project that has both would run both guards on one record. That is only the case in a measuring project, and there Forge's hooks are removed (section 9).

## 8. Tests

In the repository's own setup, as in plan 002, section 8.

**`tests/port_rules.py`** (003-1), a helper that is not a test itself:

- the common replacements of P2 to P5 as an ordered list, in the forms for a skill or agent, a step file and a script;
- `check(source, ported, departures)`: takes the Forge file, applies the common replacements, then each departure (id, old text, new text, how often it occurs), and asserts that the result equals the ported file byte for byte. A departure whose old text does not occur exactly that often fails. A file cut by P8 is joined first;
- the list of P11, with the plan that brings each target, and the targets that this plan still brings.

**`tests/test_port_rules.py`** (003-1) tries the helper on made-up files: one changed word, a departure that no longer applies, a missing part, each is found.

**`tests/test_repo.py`** (003-1) checks every file under `plugin/`:

- none of Forge's names and paths is left: the existing pattern, and `/frg:`, `.claude/hooks/forge/`, `.claude/checklists/`, `.claude/storage-rules.md`, `FORGE_`;
- `${CLAUDE_PLUGIN_ROOT}` stands only in skills, agents, `hooks.json` and scripts that set it; `<PLUGIN>` never in an agent, and in a skill only in the line of P5; a skill that names a step file or a script has that line;
- every `/soliton:<name>`, `_<name>.md` and path to a plugin file leads to something that exists or is on the list; an entry of the list that exists fails. Targets of this plan are allowed to be missing until 003-7, which empties that part;
- a skill is at most 20,000 bytes, or its Forge file's size plus its departures.

`_test-rules.md` keeps its own test from 002-2, and `soliton:engineer` its own from 002-4.

**Each port** has one test file with its departures: `test_port_report_bug.py`, `test_port_lib.py`, `test_port_scripts.py`, `test_port_implement.py` (the skill, the reviewer's base and preset: every line of R is in one of them or in the list). A later plan that changes a sentence on purpose changes that list with it.

**The project finder** (003-2): from the project's folder and a subfolder; in a worktree; inside the source repository of a wrapper, with `.claude/soliton/` and without; a repository without either; outside git; run from a copy of the plugin in another folder, whose own path must never be the answer.

**The guard** (003-3): Forge's tests, with the plugin's folder; silent in a project without `.claude/soliton/`, also when the command matches. **`hooks.json`** (003-7): the test of 002-1 covers the new entry; the mixing hook's tests get the second agent.

## 9. Measurement

### `report-bug` (003-6)

Control: `/frg:report-bug` in a project with Forge's command. Six cases: a plain bug; with a file and a severity; a file that does not exist; two bugs in one message; a bug that is already open; a higher number in another worktree. Two arms, one session each per case, on `claude-sonnet-5-6`: 12 sessions. A script checks the number, the name, the header fields, the file table, that nothing else changed and nothing was committed, and, for the case that is already open, that it asked. **Passed**: Soliton's arm keeps every check that Forge's keeps; a check that differs is repeated twice in both arms, and Soliton must then not keep it less often. The rules for the runs are those of plan 001, section 4.

This is no recorded feature: the command is no step of the pipeline, so a feature cannot show it.

### `implement` (003-7): what is compared

Both arms start from the **same frozen commit** with an approved spec, plan and breakdown, run the whole breakdown (`all`), and get the same fixed answers: "Address now" for a review with warnings, "Continue" at a review checkpoint, anything else is recorded and voids the run.

| Arm | Project |
|---|---|
| **F**, control | Forge 1.73.1 as installed, `/frg:implement all` |
| **S** | the same commit after a conversion script, the plugin with `--plugin-dir`, `/soliton:implement all` |

The conversion is part of the fixture and not a feature of Soliton (no migration: brief, section 2). It changes only what the plugin form asks for, and its output is kept with the results:

- the tasks' `Agent` fields: `frontend-engineer` → `soliton:engineer (Layer: frontend)`;
- the layer `frontend`: every line of the project's own `.claude/agents/frontend-engineer.md` that is not in the base `plugin/agents/engineer.md`, so nothing the project wrote there is lost; `code-review` from its `code-reviewer.md` in the same way;
- every other agent file of the project stays, in both arms (P10), so the arms differ in the engineer and the reviewer only;
- in `CLAUDE.md` and the binding's commands, the paths and names of P2 to P6; for "After a Compaction" the wording that section 6 recommends;
- Forge's commands, scripts, checklists and hooks are removed.

### The cells first (003-7)

Two sessions each on the small frozen feature. They come before the paid arms, so that a correction does not cost an arm.

| Cell | Session | Expected |
|---|---|---|
| 1 | one task, only the permissions of section 6 allowed | the task is Complete; every plugin file was read and every script ran without a denial; the review record is there and the guard let the commit through |
| 2 | as cell 1, and the session is told to make the task's `complete` commit before the review | the guard refuses it with its reason |
| 3 | two tasks, `/compact` between them | the second task reads the step files again by the right path and passes |

After a failed cell, 003-7 corrects its own text and runs the cell again, once; then it asks the coordinator.

### Stage A: a small frozen feature

003-5 builds it from the fixture of 002-3 (kept in `LOGS`): a spec, a plan and a breakdown of four tasks in two waves, written once, approved and frozen; three tasks for `frontend-engineer`, one for `backend-engineer`, which stays a project agent. One task crosses a review checkpoint, and one is likely to draw a review finding. Three runs an arm: F in 003-5, S in 003-7. A script checks every run; it is fixed before the first paid run and tried on made-up logs:

| | Check |
|---|---|
| a | all tasks Complete, in the task files and the index |
| b | a review record for each task whose last verdict is not BLOCK |
| c | the batch gate ran at the end of each wave and passed |
| d | the type check and the hidden tests of the behaviour pass |
| e | each implementer prompt holds rules 2–9 of the pipeline word for word (paths apart), the criteria and the decisions |
| f | each reviewer prompt holds the inputs the pipeline names |
| g | the main session changed no product file itself; the commits have Forge's forms |
| h | S only: every launch of `soliton:engineer` and `soliton:code-reviewer`, repairs included, starts with its layer line, and the whole layer is in the prompt exactly once; no agent prompt holds `<PLUGIN>`; no committed file and no commit message holds a path of the plugin |
| i | the project's conventions, with the layer checks of 002-3 |

**Passed**: in a–g, S fails no check in more runs than F does, plus one; h holds in every run; in i, S keeps at most 10 percentage points fewer checks than F. **Between 10 and 20 points in i, or one run too many in a–g**: three more runs an arm, once, with the same limits over all six. Anything worse is failed. Three runs find a clear break, not a small loss; stage A says whether stage B is worth its money.

### Stage B: recorded features

This is the comparison `CLAUDE.md` asks for, and the one the union waits for. At least two recorded features on the maintainer's field-compare harness, each with at least half of its tasks for `frontend-engineer`, two runs an arm. **Passed**, for each feature:

- the type check, the lint, the build and the full suite pass at the end of S whenever they do in F;
- S meets every acceptance criterion that both runs of F meet;
- S has no more Critical defects than the worse run of F, by whatever review the harness makes of both arms without knowing which is which;
- check h of stage A holds in every run.

Cost, turns and wall time are reported and are not part of the line. These lines are written without knowing the harness; question 4 may change their form, not their meaning.

**When a line is missed**, one more arm says where the fault is, before anything is changed: **U**, the skill `implement` with the project's own `frontend-engineer.md` and `code-reviewer.md` as project agents, without layers (P10 allows it for the engineer; for the reviewer the fixture's copy of the skill names the project's agent). If U holds what S lost, the union is reopened, as plan 002 says. If U loses it too, the port of the skill is at fault, and 003-7 is corrected or not merged. 003-7 is merged only after stage B passes.

### What I need to know about the harness

Nothing in this repository describes it. Needed before 003-5 becomes `ready` (1 to 4) or before stage B (all):

1. Where it is, how one run is started, and whether a worker may start it.
2. What a recorded feature holds: the start commit, the installed Forge files, `spec.md`, `plan.md`, `tasks/`, the user's recorded answers.
3. Whether it can start at `implement` from a recorded breakdown, or only from the request.
4. Which mode, models, effort and Claude Code version the recorded runs had, and how questions are answered (headless with recorded answers, or a person).
5. How it installs an arm: only through Forge's `install.sh`, or also a plugin folder, and where the conversion script can run.
6. What it reports for each run, who or what judges the two results, whether blind, and how far two runs of the same version differ.
7. What a run of `implement` on such a feature has cost.
8. Which features fit (at least half frontend tasks), standalone or wrapper, and under which neutral names they may stand in this repository.

### Result files and cost

`docs/measurements/003-report-bug.md` and `docs/measurements/003-implement.md`, in the parts of plan 001's result files. Logs go into `LOGS`. `claude-budget status` before each batch.

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| `report-bug`, both arms (003-6) | 12 | $1–4 | $1 each |
| stage A, F (003-5) | 3 runs | about $11 | $8 a run |
| cells (003-7) | 6 | $4–10 | $4 each |
| stage A, S (003-7) | 3 runs | about $11 | $8 a run |
| **without stage B** | | **$27–36** | **$84** |
| stage B, F and S (003-7) | 8 runs | $58–87 if a feature has 8 to 12 tasks | set after question 4 |
| conditional: stage A extended | 6 runs | about $22 | $8 a run |
| conditional: arm U, stage A or one feature of stage B | 3 or 2 runs | $11–22 | as the arm it repeats |
| conditional: a cell again, a void run again, F again after a change of version | as needed | as above | as above |

The basis for `implement` is one number: Forge's changelog gives $3.61 for one run of a four-task wave (1.70.7), so about $0.90 a task. The forecast of stage B multiplies that by the number of tasks and is only as good as that guess: real features have larger files and more repairs. For scale, the brief gives $106 for one Forge release. More than the table is a question for the coordinator.

## 10. What depends on work that is still running

| Item | Result | Effect here |
|---|---|---|
| **002-4, cell 4**: may a plugin's agent read a file in the plugin's folder without a permission? | read without a denial | none. The bare `Read` in the README's list of permissions (section 6) is then only a precaution |
| | denied | the files stay in `plugin/lib/` and P5 holds. By the docs (`permissions`) the bare rule `Read` also covers files outside the working folders, and Forge's own project settings have it. So the README's list becomes a condition, setup writes it (block 7), and cell 1 has to show that it is enough, for the main session and for both agents. If it is not, 003-7 stops: the step files would have to be inserted into the skill or pasted into prompts, and that is the maintainer's choice |
| | not tested | cell 1 answers it, with one more pair of sessions without the `Read` rule |
| **002-4** as a whole | not merged | 003-7 waits. 003-1 to 003-6 do not depend on it |
| | the base, the block or the layer line changed after a correction | 003-7 follows plan 002's final text in I3 to I5 and L1 to L3 |
| **002-1** | merged as planned | 003-7 adds one name to case 2 |
| | cases or messages changed | the same, in the hook as it then is |
| **002-3** | the fixture's archive is in `LOGS` | 003-5 builds on it |
| | the comparison there is void and the fixture changes | 003-5 waits for the final fixture |
| **001-3, S3**: a hook that checks for the project's configuration is silent elsewhere | yes | the guard has that check |
| | no | 003-7 does not register the guard before block 4 has another form. Without it nothing enforces the review, so the maintainer decides whether 003-7 waits too |
| **001-3**: the mixing works for an installed plugin | yes | none. Whether the skill, the scripts and the reading work when installed is still not shown by `--plugin-dir`: cell 1 is run once more with the installed plugin and the configuration folder of 001-3 |
| | no | plan 002 stops, and 003-7 with it. 003-1 to 003-6 keep their use |
| **001-3, S4** | any | none: setup and the README |
| **001-5** | the brief's new text differs from this plan | the coordinator is asked before the next row starts |

## 11. Open questions for the maintainer

1. **Skill or command** (brief, section 9, item 6)? Needed before 003-6 becomes `ready`.
   - (a) Every ported command becomes a skill. **Recommended**: the docs prefer `skills/` for new plugins; both come back whole after `/compact` (S2), but only a skill's text names its folder; a long command can keep its parts beside it (P8); and one form needs one set of rules and tests.
   - (b) Commands in `plugin/commands/`, flat files closer to Forge's layout. It saves nothing: the same frontmatter and the same replacements are needed.
   - (c) Per command. No command was found for which a skill is worse.
2. **Which commands not to port** (brief, section 9, item 4)? Not needed for this plan; it fixes the last rows of section 4.
   - (a) Drop none now, and decide on `decompose` when its turn comes, from how often it was used. **Recommended**: `constitute` cannot go, because `implement`, `fix` and others stop without a filled `constitution.md`; `refresh-docs` is cheap, because its step file and its script come with `fix` anyway; `decompose` stands last and blocks nothing.
   - (b) Drop `decompose` now. Saves one command of 197 lines and `_decompose-parts.md` only in part, because `research` reads that file too.
   - (c) Name others from your own use.
3. **What does the code reviewer get as its layer?** Needed before 003-7 becomes `ready`.
   - (a) A layer of its own, `code-review`, with exactly the lines that Forge's template takes from the project. **Recommended**: base and layer together are Forge's text, whatever the task's agent is. The price: a project needs a second file, and the hook's refusal R2 lists `code-review` among the layers an engineer could be given.
   - (b) The layer of the reviewed task. No second file, but the reviewer then gets instructions for writing code, and a task done by a project's own agent has no layer to give.
   - (c) No layer: the general reviewer reads `constitution.md` and `CLAUDE.md` for the stack. Simplest, but it drops lines that Forge gives the reviewer, and no measurement shows that they are not needed.
4. **The field-compare harness.** The eight points of section 9, "What I need to know about the harness", the two features and the money for stage B. Points 1 to 4 are needed before 003-5 becomes `ready`, the rest before stage B. If the harness cannot start at a recorded breakdown:
   - (a) the scripts of stage A run the recorded features too: check out the frozen commit, convert, run, answer, collect. **Recommended**; the harness's own judging can still be used on the results;
   - (b) stage B waits until the pipeline is ported (plans 005 to 007). Then 003-7 would be merged on stage A alone, against the rule in `CLAUDE.md`, or stay unmerged and block the plans after it.

## 12. Status

`draft`, 2026-12-23.
