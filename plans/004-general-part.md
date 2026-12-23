# Plan 004: the general part of `CLAUDE.md` and of the checklists

Block 6 of `docs/BRIEF.md`: the union for `CLAUDE.md` and the checklists. Ordered by the maintainer on 2026-12-23. The authority is section 2 of the brief, items 8 to 13.

**Decided by the maintainer, not reopened here:** the plugin's files are immutable and general; what belongs to one project stays in that project; both work as one; an update merges and generates nothing in the project's files; a repository uses Soliton when it has `.claude/soliton/`; Forge's texts are ported as they are. **Open until now, decided here; the maintainer's answers of the same day are in section 12:** how the two parts come together.

**In scope**: Forge's `CLAUDE.md` template and its five checklists, how both reach a session, a subagent and a gate, and how a user makes the project's part by hand. **Not in scope**: setup (block 7), the skills that are not ported yet, `constitution.md`, migration of Forge projects.

This plan builds on plan 003, approved on 2026-12-23 and read at commit `ba2dedc` of `main` (its text is that of the draft `adaed43`; only the states and the Status line are newer). "P1" to "P15", "I…" and "L…" are its rules and departures. Section 11 names every place where the two meet or disagree.

## 1. Goal

In a project with `.claude/soliton/`, every session has Forge's general working rules without a line of them in the project, and so has every subagent that gets `CLAUDE.md` in Forge: how to talk to the user, how to prompt agents, the key rules, the commit forms, the gates, what to do after a compaction. The project's `CLAUDE.md` holds only what is its own, and an update of the plugin changes the general rules at once, with no merge. The same for the checklists: the general items come with the plugin, a project adds its own items in a file of its own, takes a general item out or switches a gate off, and no update touches that file.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| `plugin/lib/_session-rules.md`, `plugin/lib/_session-flow.md`, `plugin/templates/CLAUDE.project.md` | `.claude/templates/CLAUDE.template.md`, called **T** below; the Wrapper Mode text from `.claude/commands/frg/setup-wizard.md`, lines 340–348, called **W** |
| `plugin/checklists/spec-gate.md`, `plan-gate.md`, `breakdown-gate.md`, and the changed headers of `task-review.md` and `test-lens.md` | `.claude/checklists/` |
| the project's part of a checklist | what `tools/merge_checklists.py` and its record `.delivered` do for a project's own changes (section 6) |
| `plugin/hooks/general-rules.py` | the form of `.claude/hooks/forge/conductor-start.py`. What it delivers and to whom is **an invention**: Forge writes the text into the project |
| the agent `soliton:explorer`, the form of a checklist's project part | **inventions**, forced by P14 and by the union |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 004-1 | Probe: do general rules given by a hook reach every session and subagent, and are they followed? Result: `docs/spike/S7.md` (section 7) | mechanical | stage 1: —; stage 2: 003-1 | claude-opus-5-6 / high | merged |
| 004-2 | The three gate checklists in their general form, the template for the project's part, the test of the ids (section 6) | mechanical | 003-1, `lib-read` | claude-opus-5-6 / medium | merged |
| 004-3 | The hook script (not registered), `_session-flow.md`, `CLAUDE.project.md`, their tests (sections 4 and 5) | mechanical | 003-1, 004-1 | claude-opus-5-6 / high | merged |
| 004-4 | The checkers for both comparisons, the fixture for the review, its Forge runs; first part of `docs/measurements/004-general-part.md` (section 9) | mechanical | 003-5 | claude-opus-5-6 / high | merged |
| 004-5 | The general rules become effective: `_session-rules.md` complete, the hook registered, the agent `soliton:explorer`, the references in ported texts, the documentation; then cells and comparison (sections 4, 5 and 9) | behaviour | 003-7, 004-3, 004-4 | claude-opus-5-6 / high | merged |
| 004-6 | The checklists' two parts become effective: the two review checklists, the pipeline, `storage-rules.md`, the documentation; then cells and comparison (sections 6 and 9) | behaviour | 003-7, 004-2, 004-4, 004-5 | claude-opus-5-6 / high | merged |

- **004-1, stage 1, is running already** (2026-12-23), on the maintainer's word for cheap probes, in a tree of its own and before this plan is approved. It asks before stage 2.
- **What else can start before plan 003 is `done`** (plan 002 is). It needs the maintainer's word, as plan 002 got it. As soon as 003-1 is merged: stage 2 of 004-1, and 004-2 when `lib-read` is merged too (X11). After 004-1: 004-3. After 003-5: 004-4. Only 004-5 and 004-6 wait for 003-7. Stage 2, 004-2 and 004-3 wait for 003-1 because it brings P2 to P5 as code (`tests/port_rules.py`), and their texts are built with it. 004-1 to 004-4 are `mechanical`: nothing in the plugin reads or runs what they add.
- **Side by side.** 004-1, 004-2 and 004-4 may run at the same time, 004-3 beside 004-2 and 004-4, and all four beside any row of plan 003 that is not named under "Depends on". The two exceptions are those of plan 003: in `CHANGELOG.md` and in the list of P11 in `tests/port_rules.py` each row adds or removes only its own lines.

  | Row | Writes |
  |---|---|
  | 004-1 | `docs/spike/S7.md` |
  | 004-2 | `plugin/checklists/spec-gate.md`, `plan-gate.md`, `breakdown-gate.md`; `plugin/templates/checklist.local.md`; `tests/test_checklists.py` |
  | 004-3 | `plugin/hooks/general-rules.py`; `plugin/lib/_session-flow.md`; `plugin/templates/CLAUDE.project.md`; `tests/test_general_rules.py` |
  | 004-4 | `docs/measurements/004-general-part.md` |
  | 004-5 | `plugin/lib/_session-rules.md`, `_implement-pipeline.md`, `_multi-task-continuation.md`, `_writing.md`; `plugin/skills/implement/SKILL.md`; `plugin/checklists/task-review.md` (C5); `plugin/agents/explorer.md`; `plugin/hooks/hooks.json`; `plugin/README.md`; the layout table of `CLAUDE.md`; `docs/BRIEF.md` (section 2, item 10, and section 5, "The same pattern elsewhere": what this plan decided, no longer open; section 7, item 2, the last sentence: the skill is loaded again with the Skill tool, G9); the tests of all these; `docs/measurements/004-general-part.md` |
  | 004-6 | `plugin/checklists/task-review.md`, `test-lens.md`; `plugin/lib/_implement-pipeline.md`, `storage-rules.md`; `plugin/README.md`; the tests of all these; `docs/measurements/004-general-part.md` |

- **One exception to the table**: if 004-1 ends with "not followed" (section 7), 004-6 may go before 004-5, without C5 in `task-review.md`. It needs the other three in any case.
- **Why the two behaviour rows are apart**: the rules change every session, the checklists only a review. Each has its own comparison. Both come before the next skill is ported, because every later skill names a section of the general rules or a checklist.
- Every row that writes instruction text gets the independent review of the worker role.

## 4. `CLAUDE.md`: which line goes where

### The rule

There is only one template, so nothing can be compared as in plan 002. The rule is that of plan 003 for a single template (`code-reviewer`), made exact. For each sentence of T, in this order:

1. It speaks about the file `CLAUDE.md` itself, or is a link that starts from it → **project**.
2. It holds a placeholder. When the placeholder is where the project's answer is written down → **project**. When the sentence is a rule that only uses an answer written down elsewhere in the project's `CLAUDE.md` → **general**, with the name of that field instead of the placeholder. This is true only for `{{SOURCE_ROOT}}`.
3. Otherwise → **general**, also when it sounds like a matter of taste (the commit forms). A project that wants something else says so in its `CLAUDE.md`, and that holds (section 5, "The text").

A heading goes where its content goes, and to both when the content is divided. The rule moves text and does not improve it.

### Where every line goes

| Lines of T | Text | Goes to |
|---|---|---|
| 1, 3 | title, "This file provides guidance …" | project (1) |
| 5–15 | Project Overview: name, type, stack, the three commands, Source Root | project |
| 17 | `{{WRAPPER_MODE_SECTION}}`, which stands for W | general (2): W's sentences are rules, and their only placeholder is `{{SOURCE_ROOT}}`. Changed (G1) |
| 19–34 | Project Structure, Development Commands, Architecture | project |
| 36–38 | Workflow Commands | general, part 2. Changed (G2) |
| 40 | heading "Available Agents" | both |
| 42 | `{{AGENT_LIST}}` | project: its own agents and layers. Claude Code lists the plugin's agents by itself |
| 44 | Agent Selection | general, part 2 |
| 46–68 | Enforced Quality Gates | general, part 2. Lines 55 and 57 changed (G3); one line added (G10) |
| 70–76 | Talking to the User | general, part 1. Line 72 changed (G4) |
| 78–80 | Prompts for Agents | general, part 1. Changed (G5) |
| 82–103 | Key Rules | general, part 1. Lines 86 and 95 changed (G6, G7) |
| 105 | heading "Commit Convention" | both |
| 107–115, 120–124 | Format, Rules | general, part 1 |
| 117–118 | Attribution | project |
| 126–128 | Artifact Storage | general, part 2. Changed (G8) |
| 130–149 | Session Continuity | general, part 2. Lines 138 and 141 changed (G9) |
| 151–155 | References | project (1) |

### The files

**`plugin/lib/_session-rules.md`** (part 1; 003-4 creates it with three pieces, 004-5 replaces it by this whole):

~~~~markdown
# General rules, part 1: how to work

<W, changed by G1>

<T:70-103>

<T:105-115>

<T:120-124>
~~~~

**`plugin/lib/_session-flow.md`** (part 2, 004-3):

~~~~markdown
# General rules, part 2: the workflow

<T:36-38>

<T:40>

<T:44-68>

<T:126-149>
~~~~

**`plugin/templates/CLAUDE.project.md`** (004-3), the starting text of the project's own part. `plugin/templates/` is a new folder: P2 has no row for Forge's `.claude/templates/CLAUDE.template.md`.

~~~~markdown
<T:1-15>

<T:19-34>

<T:40>

<T:42>

<T:105>

<T:117-118>

<T:151-155>
~~~~

`<T:a-b>` stands for those lines, word for word; in the two general files after P2 to P5 and the departures below, in the template with its 19 placeholders. Two files, because one string of a hook holds at most 10,000 characters (section 5). A trial on 2026-12-23 gave about 8,000 and 8,600 characters. Why these two halves: part 1 is what plan 003 and most references name, part 2 is the rest.

### Every departure from Forge's wording

P2 to P5 and P4's names apply first ("Forge" → "Soliton", `/frg:` → `/soliton:`, `FORGE_…` → `SOLITON_…`, paths to `<PLUGIN>/…`). Besides them only these. "New" marks new wording.

| # | Line | Departure | Why |
|---|---|---|---|
| G1 | W | a line of its own under the heading "Wrapper Mode": "This section holds only when the project's `CLAUDE.md` names a Source Root other than `.`. When it is `.` or not given, skip the section, its rules included." (**new**: Forge writes the section only into wrapper projects, and in another one its rule 1 would forbid `specs/` and `docs/`). `` `{{SOURCE_ROOT}}/` `` → "the Source Root", in the example path `<Source Root>/src/components/Button.tsx` | union, rule 2 |
| G2 | 38 | the last sentence, "Each command is described in its own file under `.claude/commands/`." → "Each is a skill of this plugin. Not in this version yet: <names>. When one of them is needed, say so, and do not act it out." (**new**; `<names>` are the 17 skills of this line that are missing once 003-7 is merged, all but `report-bug` and `implement`, without the prefix `/soliton:`. 004-3 writes them so at once, because nobody reads the file before 004-5. From then on each port takes its own name out, X13) | plugin form. The line names 19 commands, and the user would be sent to ones that are not ported. A look at the session's list of skills would not do: `conduct` and `decompose` keep `disable-model-invocation` and never stand in it |
| G10 | 59, 65 | under the heading "Delivery Mode", a line of its own: "This version has only the manual mode: the conductor, the push guard and the hand-back guard that this text names are not in it yet." (**new**; the plan that brings `conduct` with its guards takes it out) | plugin form. Lines 61 and 65 describe guards as present, and a session must not count on a guard that is not there |
| G3 | 55, 57 | 55: "to `.claude/checklists/<gate>.md`" → "to `<PLUGIN>/checklists/<gate>.md` and the project's part of it, `.claude/soliton/checklists/<gate>.local.md`". 57: "to that gate's checklist" → "to the project's part of that gate's checklist"; "the project adjusts its checklist, or switches it off on the `**Gate**:` line" → "the project adjusts its part, or switches the gate off on the `**Gate**:` line there" | union, section 6 |
| G4 | 72 | "This file reaches" → "This text reaches" | plugin form |
| G5 | 80 | "a Forge command gives" → "a Soliton skill gives" | as L9 in plan 003 |
| G6 | 86 | the last sentence, which orders a call of `project-docs.py`, is held back until the plan that ports that script (`fix`) | a rule that every session gets must not order a call that fails. This is stricter than P11, which lets a reference stand. The entry in the list of P11 says "held back", and the test fails when the script exists and the sentence does not |
| G7 | 95 | "goes to Explore subagents (the Agent tool's `model`: `MODEL_LIGHT` of `.claude/project-config.json`, missing = `haiku`), in parallel" → "goes to `soliton:explorer` agents, in parallel" | P14: no alias is passed to the Agent tool. Without one, the built-in Explore runs on the model of the session (docs `sub-agents`), which would undo what the rule is for. Decided (section 12) |
| G8 | 128 | "NOT inside `{{SOURCE_ROOT}}`" → "NOT inside the Source Root" | rule 2 |
| G9 | 138, 141 | 138: "a Forge command is still running" → "a Soliton skill is still running". 141: "unless the command's full text appears after the summary, re-read it from `.claude/commands/frg/<name>.md` at the project root" → "unless the skill's full text appears after the summary, load it again with the Skill tool (`soliton:<name>`, with the same arguments)" (**new**; "with the same arguments" is added here to plan 003's wording); "and continue at the step you were at, not from its start" stays | plugin form; the way that plan 003 recommends (section 5, "After a compaction") |

### What the project keeps in its `CLAUDE.md`

The template's sections, and whatever else the project wants its sessions to know. An existing `CLAUDE.md` stays and gets the sections that are missing. Three facts are read by name and have to be there: the Source Root, the type check, lint and build commands, and the Development Commands with the test command. Nothing links the file to the template after the copy.

### References to `CLAUDE.md` in other texts

For every later port, beside P2. In Forge `CLAUDE.md` means both parts; here each mention says which one:

| Forge's text names | Soliton's text names |
|---|---|
| Source Root, a command, Development Commands, project structure, available agents, the file-layer table, "the project's rules" | `CLAUDE.md`, unchanged |
| `CLAUDE.md` → "Talking to the User", "Prompts for Agents", "Key Rules" | `_session-rules.md` → the same section |
| the "Commit Convention" of `CLAUDE.md` (its form) | `_session-rules.md` → "Commit Convention"; where the text also names the attribution: "and `CLAUDE.md` → "Attribution"" |
| `CLAUDE.md` → "After a Compaction" | `_session-flow.md` → "After a Compaction" |
| `CLAUDE.md` as an input of a reviewer or agent | `CLAUDE.md`, unchanged: the general part reaches the agent through the hook |

In the texts of plan 003 this changes three places (004-5): `_implement-pipeline.md` → "Memory" (Commit Convention), `_multi-task-continuation.md`, step c (After a Compaction), `_writing.md` → "Plans" (Talking to the User). A search over `plugin/` shows whether there are more.

Every ported skill that names one of these sections, itself or through a step file, has this line directly after the `<PLUGIN>` line of P5 (**new**, the second barrier of section 5):

> The general rules of Soliton hold for the whole run. A hook puts them into your context at the start of a session, as "General rules, part 1" and "part 2". If they are not there, the plugin's hooks did not run: tell the user so, and read `${CLAUDE_PLUGIN_ROOT}/lib/_session-rules.md` and `${CLAUDE_PLUGIN_ROOT}/lib/_session-flow.md` now. If you may not read them, stop.

In `implement` it takes the place of I2, both halves: the sentence that reads `_session-rules.md` goes, and "read these parts again" becomes Forge's "read both parts again (`_source-repo.md` in wrapper mode only)", because the hook brings the rules back after a compaction. The line stops the skill instead of letting it go on without the rules, because reading may be refused as well: a file of the plugin cannot be read by default (P15), and the hook of plan 003 that allows it (question 6, answer (a)) is off together with this one.

## 5. How the general part reaches a session

### The ways the platform has

From the docs (`hooks`, `memory`, `context-window`, `sub-agents`, `output-styles`, `plugins-reference`; read 2026-12-23) and the spike:

| Way | Main session | Subagents | After `/compact` | Verdict |
|---|---|---|---|---|
| **Hooks: `SessionStart` for the session, `SubagentStart` for each subagent, text as `additionalContext`** | yes, in any repository where the plugin is on; the script looks for `.claude/soliton/` | yes, each one, with the agent's type in the input | `SessionStart` runs again with the source `compact`, "and adds their output to the compacted context" | **Chosen**, if 004-1 confirms it. Nothing in the project, and no permission: the script reads the file, not the model (P15). Price: 10,000 characters a string, and text from a hook may be followed less than `CLAUDE.md` (below) |
| An `@` import in the project's `CLAUDE.md` of a file in the plugin's folder | yes | as `CLAUDE.md` | reloaded from disk | Rejected: the path holds the version and the machine, and a project file must not (P5) |
| The same import of a copy that a hook keeps, unchanged, in `${CLAUDE_PLUGIN_DATA}` (`~/.claude/plugins/data/<id>/`, a path without a version) | yes | as `CLAUDE.md` | reloaded from disk | **Reserve.** An import from outside the project needs a dialog in an interactive session, and "if you decline, the imports stay disabled"; for `-p` the docs say nothing. The first session may read the import before the hook has written the copy. All projects of a machine share one copy, also when they use different versions. A moved configuration folder breaks the path |
| A link in `.claude/rules/` to the plugin's file | yes | as `CLAUDE.md` | reloaded from disk | Rejected: the same dialog, and a link with the path of one machine |
| `CLAUDE.md` in the plugin's root | no: "isn't loaded as context" | no | — | Rejected |
| An output style of the plugin with `force-for-plugin` | yes, in every repository where the plugin is on, `.claude/soliton/` or not; it overrides the user's own style | no: "styles don't change how they respond" | stays | Rejected |
| A skill, or a step file read by path (P12 of plan 003) | only while a skill runs that names it | no | a file read with Read is lost; after a resume the skill is lost too (S2). In the default mode the reading itself is refused (P15) | Stays as the second barrier only |
| The mixing hook on the Agent tool also adds the rules | no | only with `permissionDecision: "allow"` for every agent, also those that are not Soliton's | — | Rejected |
| A generated file in the project, imported by `CLAUDE.md` (the brief's first idea) | yes | as `CLAUDE.md` | reloaded | Rejected: decision 8 of the brief |

**What speaks against the chosen way.** The docs say: "For instructions that never change, prefer CLAUDE.md", and: text "framed as out-of-band system commands can trigger Claude's prompt-injection defenses, which causes Claude to surface the text to you instead of treating it as context". Forge's rules are written as orders. S1 showed that a layer in the *prompt* is followed; nobody has measured text from `SessionStart` or `SubagentStart`. Therefore 004-1 comes first.

### The text

The hook gives each part as it stands in `plugin/lib/`, after this paragraph (**an invention**; its third and fourth sentence follow S1's sentence for a layer, and it states facts, as the docs ask):

> This project uses Soliton: it has the folder `.claude/soliton/`. Below is part <1 or 2> of 2 of the general rules that come with the Soliton plugin, its file `<_session-rules.md or _session-flow.md>`. The project's own part is `CLAUDE.md` and `constitution.md`. The general rules add to it; where both speak about the same thing, the project's text holds. `<PLUGIN>`, here and in the plugin's files, is `<path>`. In a file of the project, a commit message or a report, write only the name of a plugin file, never this path.

`<path>` is the plugin's real folder. The file's name is there because other texts refer to it ("`_session-rules.md` → "Key Rules""): the reader should know that the text is already in front of them. The parts keep `<PLUGIN>` as it is and the paragraph gives its value once in each part. P5 wants the real path in what a hook prints; here it would stand about twenty times, and part 2 would come near the limit when the path is long. A gain: a subagent, and a session whose skill text is gone, now know the path.

### The hook

`plugin/hooks/general-rules.py <1|2>`, Python 3.9+, standard library only. 004-5 adds to `hooks.json`, for `SessionStart` and in the same way for `SubagentStart`, one group without a matcher and with two commands, in the form of 002-1:

```json
{ "hooks": [
  { "type": "command", "command": "test ! -f \"${CLAUDE_PLUGIN_ROOT}/hooks/general-rules.py\" || python3 \"${CLAUDE_PLUGIN_ROOT}/hooks/general-rules.py\" 1", "timeout": 10, "onFailure": "continue" },
  { "type": "command", "command": "test ! -f \"${CLAUDE_PLUGIN_ROOT}/hooks/general-rules.py\" || python3 \"${CLAUDE_PLUGIN_ROOT}/hooks/general-rules.py\" 2", "timeout": 10, "onFailure": "continue" } ] }
```

Two commands, because the limit is measured for "each string on its own, even when several hooks run for the same event", and Claude "receives all of the values". The docs promise no order, so each part has the paragraph and can stand alone.

Cases, in this order. "Silent": no output, exit code 0.

| # | Case | What the hook does |
|---|---|---|
| 1 | the input is not a JSON object, or its event is neither of the two | silent |
| 2 | no folder `.claude/soliton/`, searched from `CLAUDE_PROJECT_DIR`, else from the input's `cwd`, upwards as in plan 002, section 5 | silent (S3 confirmed this form) |
| 3 | `SubagentStart` for `Explore`, `Plan`, `soliton:explorer` or `fork` | silent: Claude Code gives the first two no `CLAUDE.md`, so in Forge they have no rules either; the third takes the place of the first; a fork "inherits the entire conversation so far" (`sub-agents`), the rules included. Whether the hook runs for a fork, and under which type, the docs do not say; cell 1 of the probe looks |
| 4 | `SessionStart` with the source `resume` or `fork`, and the part's whole output already stands in the file `transcript_path`, after the last compaction if there was one | silent. The docs say that `SessionStart` hooks run again on resume. That the text of the first start is then still in the conversation is **an assumption**: the docs promise it for hooks in the middle of a session and do not name this one. In its favour: for hooks that run in the background the docs report that the same text was once "added … to the conversation again on every resume", which only matters when the old one is there. Cell 4 of the probe tests it. Without this case each resume could add about 4,000 tokens. `fork` is not probed; there the hook at worst gives the text twice |
| 5 | otherwise | `hookSpecificOutput` with the event's name and `additionalContext`: the paragraph, an empty line, the part |
| 6 | an error after case 2 | exit code 0. For `SessionStart` it returns `systemMessage`: "Soliton: part <n> of the general rules could not be loaded (<error class>: <message>). This session works without it." For a subagent: silent. As in Forge's start hook, no session is stopped |

For the search upwards the script loads `find_project` from `mix-layer.py` beside it (with `importlib`, because of the hyphen in the name, and with `sys.dont_write_bytecode` set first, so that nothing is written into the plugin's folder). So the rules and the layers always come from the same project, and there is no second copy of the search. The output is ASCII-only JSON, as there.

**Everything goes to every subagent**, as in Forge, where the whole file does. Leaving out the parts that speak to the main session would save about half of the 4,000 tokens for each agent. It would also be a second change in the same comparison, and a phase runner (`conduct`) is a subagent that needs them. An idea for later, not for this plan.

### After a compaction, a resume, in other repositories

- **`/compact` and automatic compaction** in the main session: the hook runs again (source `compact`). The rules come back whole; they do not depend on what S2 looked at.
- **Resumed, then compacted**: S2 saw the skills go. The rules still come back, because the hook runs again, and with them "After a Compaction". It tells the session to load the skill again with the Skill tool, as plan 003 recommends. The docs give the same advice for a compacted conversation: "invoke the skill again to restore its full content" (`skills`). It needs no path and no permission for the plugin's folder; the step files that the skill then reads need that of P15. The call of the Skill tool may itself ask for permission outside auto mode: the docs name allow rules for it that "skip the prompt" (`skills`), and S2 ran with such a rule. That was not tested; 004-5 names the rule `Skill` in `plugin/README.md` (section 10, point 1). Cell 2 of 004-5 tries this way back, in auto mode, because nobody has yet: the cells of plan 003 compact only a live session, where the skill comes back by itself.
- **One gap in this way**, which plan 003 names itself: the Skill tool does not load a skill with `disable-model-invocation`, and `conduct` and `decompose` keep that field. Neither is ported yet, so the text is right today. The plan that ports one of them adds its case; reading `<PLUGIN>/skills/<name>/SKILL.md` would be Forge's own way for it.
- **A subagent that is compacted**: the docs name no event that would run the hook again inside a running subagent, only when it is resumed. The rules are then in its summary at best. Whether Forge's `CLAUDE.md` comes back there is not stated either; cell 6 of 004-1 looks at both.
- **A repository without `.claude/soliton/`**: nothing, for the session and for subagents.
- **The main session as an agent** (`claude --agent …`): `SessionStart` runs there too.
- **Nested subagents and team members**: `SubagentStart` runs for each, and Claude Code itself leaves a second copy out.

**Limits that remain.** Where the hook cannot run (no `python3`, hooks switched off, Windows without Git Bash), a session has no general rules, and only a ported skill notices it, through the line of section 4; a subagent does not. Two more cases without the rules, until the next start, resume, `/clear` or compaction: a plugin that finishes loading after the session has started ("your prompt can reach Claude without the context from that plugin's hooks", `hooks`; also after `/reload-plugins`), and a project that gets its `.claude/soliton/` during a session. After an update of the plugin a resumed session has the old text and, later in the conversation, the new one. A project agent whose file says `omitClaudeMd` gets the rules all the same. The built-in `web-fetch` agent gets none: Claude Code runs no plugin hook for it, and it has no `CLAUDE.md` either. The text costs about 4,000 tokens for each session and subagent, as in Forge.

### `soliton:explorer`

`plugin/agents/explorer.md` (004-5), the whole file. **An invention**, forced by P14, which already says that such a text launches an agent of the plugin. Its rules are those of T, line 95, and of the built-in Explore:

~~~~markdown
---
name: explorer
description: "Use this agent to find where something is in the codebase when the search goes across more than about 5 files: give it one precise question, and it answers with `file:line`. Launch several in parallel for several questions. It changes nothing, and its answer never stands in for reading a file you change or review."
model: claude-haiku-5-5
disallowedTools: Edit, Write, NotebookEdit, Agent
omitClaudeMd: true
---

You search a codebase and answer the one question you were given.

- Change nothing: no file, no commit, no command that alters the project.
- Answer with `file:line` and one line on what stands there. Quote the line when its wording matters.
- Say what you searched (the patterns, the folders) and what you did not find.
- Report what is there. Do not judge it and do not propose a change.
- A generated directory is not the definition of what it generates: name the source when you find it.
~~~~

## 6. The checklists

### The two parts

| | General part | The project's part |
|---|---|---|
| File | `plugin/checklists/<gate>.md`, five of them | `.claude/soliton/checklists/<gate>.local.md`, only where the project has something to say |
| Owner | Soliton; replaced by an update | the project; no update touches it |
| Holds | header, how to use it, Forge's items | the switch, the project's items, notes on general items |
| Written by | Soliton | the user; the learning steps of `finalize` and `audit` when they are ported |
| Ids | up to 500 | from 501 |

**How a gate reads both**: the caller passes both paths, and the reviewer reads both. That is Forge's own form (a reviewer gets the path of a checklist and opens it) with one path more. The project's part lies in the working folder and needs no permission; the general part needs that of P15, as every file of the plugin. Rejected: a script that prints one joined list. It would be a new tool with its own errors, and today's texts need only a second path. It is the reserve if the comparison of 004-6 shows that reviewers skip the second file.

**Why numbers from 501** and not a letter: the item format, Forge's patterns for ids (`(?:SG|PG-[ASQ]|BG|TR|TL)-?\d+`) and the rule "next free id" stay as they are. The largest id today is TR-28.

### The project's part

`plugin/templates/checklist.local.md` (004-2), the whole file. **An invention**; the item format is Forge's:

~~~~markdown
# Checklist: <gate>, the project's part

**Gate**: on

The general items are in the checklist of the same name in the Soliton plugin. This file belongs to the project, and no update touches it. `off` in the line above skips the whole gate. Three kinds of lines, each on one line:

- an item of the project, with an id from 501 that is never reused: `- **TR-501** <check, worded as a check> — <origin>`. The letters are those of the general items: SG, PG-A, PG-S, PG-Q (`PG-A501`, without a second hyphen), BG, TR, TL;
- a general item that does not hold in this project: `- **TR-NN** off: <reason>`;
- a general item that a defect has shown to be needed again: `- **TR-NN** — <origin>`. It changes nothing in the item.

For `plan-gate`, replace the heading `## Items` by `## Architect lens`, `## Security lens` and `## QA lens`, and put each line under its lens: each reviewer reads only its own.

## Items
~~~~

`NN` stands for the number of a general item; the example holds no real one, so nobody reads it as switched off.

**What takes over from `merge_checklists.py` and `.delivered`:**

| Forge | Soliton |
|---|---|
| an item the project never changed follows the template | the general part is replaced whole |
| an item the project wrote is never touched | it stands in the project's part |
| an item the project reworded is kept, and the update names it | `off:` for the general item, and one of the project's own with the new wording |
| an item the project deleted does not come back, because `.delivered` lists it | `off:`, with the reason beside it |
| a template item whose id the project took | cannot happen: two ranges |
| a new or removed template item | there or gone with the update. A line about an item that no longer exists has no effect |
| the switch `**Gate**: off` | the same line, in the project's part. No such file means on |

The maintainer decided that a project may take out a single general item (section 12).

### The general files

Departures from Forge besides P2 to P5, in all five files unless one is named:

| # | Where | Departure | Why |
|---|---|---|---|
| C1 | the line `**Gate**` | "**Gate**: on. A project switches this gate off with `**Gate**: off` in its own part, `.claude/soliton/checklists/<gate>.local.md`." (**new**; Forge's half about deleting and `update.sh` goes) | union |
| C2 | "How to use", new first item | "- **The project's part**: read `.claude/soliton/checklists/<gate>.local.md` as well, when it exists. Its items count like the ones below. An item below that it marks `off:` does not apply; a line there with the id of an item below and only an origin changes nothing." (**new**; for `plan-gate` it goes on: " Each lens reads its own section there too.") | union |
| C3 | the line `**Origin**`, its last two sentences | "New items go into the project's part and take the next free id there, from 501 on (`plan-gate`: in their lens); ids are never reused. An escape that an existing item already covers adds its origin to that item instead of a new item; for an item of this file that is a line in the project's part." | union |
| C4 | `breakdown-gate`, BG-06 | "every task's agent has a file in `.claude/agents/`" → "every task's agent is `soliton:engineer` with a layer of the project, when it has layers, or has a file in `.claude/agents/`" | P9 and P10 |
| C5 | `task-review`, TR-01 (004-5); `spec-gate`, SG-04 and the severity line (004-2) | TR-01: "complies with `CLAUDE.md` and `constitution.md`" → "complies with `CLAUDE.md`, the general rules (`_session-rules.md` → "Key Rules") and `constitution.md`". SG-04: "a rule in `CLAUDE.md` or `constitution.md`" → "a rule in `CLAUDE.md`, the general rules (`_session-rules.md` → "Key Rules") or `constitution.md`". Severity: "(`CLAUDE.md`, `constitution.md`)" → "(`CLAUDE.md`, the general rules, `constitution.md`)" | in Forge the key rules stand in `CLAUDE.md`. No other item means them by that name |
| C6 | `breakdown-gate`, the line `**Runs**` | "`general-purpose` on `sonnet` (`_independent-gate.md` → "Model")" → "as `_independent-gate.md` → "Reviewers" and "Model" say" | P14: no alias. The plan that ports `_independent-gate.md` names the agent there |

004-2 writes `spec-gate`, `plan-gate` and `breakdown-gate` with all of this. `task-review` and `test-lens` come from 003-4 with L8; 004-6 gives them C1 to C3. The names of the reviewers in `plan-gate` stay as Forge has them until their agents are ported.

### Who reads the checklists

004-6 changes the first three rows, which plan 003 has ported. The other rows are rules for the plans that port those texts, to be applied there:

| Text | In Forge | Here |
|---|---|---|
| `_implement-pipeline.md` → "Code Review", item 5, first sentence | the two checklists, "each when it exists and its `**Gate**:` line does not say `off`", and `_test-rules.md` | "The checklists `<PLUGIN>/checklists/task-review.md` and `<PLUGIN>/checklists/test-lens.md`, each together with the project's part of it (`.claude/soliton/checklists/task-review.local.md`, `.claude/soliton/checklists/test-lens.local.md`) when that file exists. When a project's part says `**Gate**: off`, leave out both parts of that checklist. When test-lens is on, also `<PLUGIN>/lib/_test-rules.md`." The instruction after it stays |
| `storage-rules.md` → "Checklist Rules" | four entries | the text under this table; it replaces L6a and L6b |
| `storage-rules.md` → "File Lifecycle", the line of `finalize` | "and appends learned items to .claude/checklists/" | "and appends learned items to .claude/soliton/checklists/". L6c took the words out until this place was chosen |
| `_independent-gate.md` | the gate runs when the checklist exists and is not `off`; a runner treats a missing checklist as `off`; the prompt names one path | the gate runs unless the project's part says `off`; a missing project's part means on, so the brackets about a missing file go; the prompt names both paths |
| `_autonomous-mode.md` → "Self-Approval at a HARD GATE" | "When its checklist says `**Gate**: off` (or the file is missing), the point is interactive" | "When the project's part of its checklist says `**Gate**: off`, the point is interactive". With the bracket every project without a project's part would lose the self-approval |
| `finalize`, Phase 1.4 | a missing gate report gets a line only when the gate's `**Gate**:` line is on | the line is that of the project's part; no such file means on |
| `finalize`, Phase 1.5 and the final report | skips without `.claude/checklists/`; appends to the checklist, or an origin to an item; commits `escapes.md` and `.claude/checklists/` | never skips for that reason, and "escape analysis skipped — no checklists" goes from the report; appends to the project's part and makes that file from `<PLUGIN>/templates/checklist.local.md` when it is missing, with the headings that the template asks for; for a general item adds the line with the origin; commits `escapes.md`, and `.claude/soliton/checklists/` only when it wrote there (`git add` fails on a folder that does not exist) |
| `audit`, Phase 5, step 3 | skips without `.claude/checklists/`; appends as `finalize` does; never commits or stages | appends to the project's part as `finalize` does, never skips for that reason; still never commits or stages |
| `review`, Phase 4 (item 4) and Phase 4.5 (item 3) | test-lens; "the project's own items … whose origin is neither `seed` nor `field`" | both parts of test-lens; "the items with an id from 501 in `.claude/soliton/checklists/task-review.local.md`" |
| `review-pr`, Phases 2 and 5 | one path each, when it exists and is not `off` | both paths, unless the project's part says `off` |
| `conduct`, Phase 0, step 2 | "the five gate checklists should exist with `**Gate**: on`" | "no project's part of a checklist should say `**Gate**: off`" |
| `check-enforcement-map.py` | `gateFiles` are paths in the project; a file that is `off` counts as empty | the general checklists are read from the plugin, together with the project's part; a general item counts only when neither the gate nor the item is `off` |
| `pr-tree.py`, `HARNESS_PARTS` | `checklists` and others under `.claude/` | also `soliton`, so a pull request cannot bring its own layers or checklists into its review |

**"Checklist Rules"**, the whole section in `storage-rules.md`:

> - **Location**: the general part is `<PLUGIN>/checklists/{spec-gate,plan-gate,breakdown-gate,task-review,test-lens}.md`. It belongs to the plugin and is replaced by an update. The project's part is `.claude/soliton/checklists/<the same name>.local.md`. It belongs to the project, and no update touches it. When it is missing, the project has no items of its own and the gate is on; `<PLUGIN>/templates/checklist.local.md` is the empty form.
> - **Switch**: the header line `**Gate**: on | off` of the project's part. `off` skips that gate (`<PLUGIN>/lib/_independent-gate.md`) or that review input.
> - **Item format**: `- **<ID>** <check, worded as a check> — <origin>[; <origin>…]`. Ids are never reused. General items have ids up to 500, the project's from 501. In the project's part, `- **<ID>** off: <reason>` with the id of a general item takes that item out, and `- **<ID>** — <origin>` records that a defect has shown it to be needed again.
> - **Origins**: `seed` / `field` (shipped with Soliton), `escape <KEY|NNN>/E<n>` (`/soliton:finalize` learning step), `audit YYYY-MM-DD/<theme>` (`/soliton:audit`). A new escape that an existing item covers adds its origin to that item, for a general item as a line in the project's part.

## 7. The probe (004-1)

The docs settle that the text arrives and that the hook runs after a compaction. They do not settle whether it arrives whole and once in every kind of agent, and whether it is followed as well as `CLAUDE.md`. The rules are those of plan 001, section 4; the result file is `docs/spike/S7.md`, in the same parts. All sessions run with `--permission-mode default`: stage 1 with `--allowedTools Agent,SendMessage`, cell 6 also with Read; stage 2 with `Agent,Read,Edit,Write,Bash`, as the arms of plan 002, the same in C, H and N. The interactive session of cell 7 gets the same rules through the fixture's settings.

**Where it stands.** Stage 1 has been running since 2026-12-23. It started before 003-1, so its script makes the replacements of P2 to P5 itself. That is enough there, because stage 1 asks only whether a text arrives, not what it says. Stage 2 judges the wording: it takes the two parts as `tests/port_rules.py` and the departures of section 4 give them, and starts only when the coordinator has answered.

**Question.** Do two strings from `SessionStart` and `SubagentStart` hooks reach the main session and its subagents whole, also after a compaction and a resume, and are the general rules followed as well from there as from the project's `CLAUDE.md`?

**Fixture.** A plugin `probe` with the hook of section 5 (written here first; 004-3 takes it over), the real two parts, built by a script from T and W by the tables of section 4, and Forge's `gate.sh` in its `scripts/`, with one change that `S7.md` shows: it takes the top of the current git repository as the project, because Forge's takes the folder above itself. A project with `.claude/soliton/`, a `CLAUDE.md` with only the project's part and a token, and one project agent. Plugin agents: `probe:worker`; `probe:light` (the same with `omitClaudeMd`); `probe:long` (the same with `autoCompactWindow: 100000`).

### Stage 1: it arrives

In each part a token in the first line, near the middle and in the last line. Model `claude-haiku-5-5`. Asked without any tool.

| Cell | Session | Expected |
|---|---|---|
| **1** | the main session is asked; then it launches `general-purpose`, `probe:worker`, the project agent, `Explore`, `probe:light` and a fork (type `fork`), and asks each; `general-purpose` is resumed with SendMessage and asked again | all 6 tokens in the main session, in the first three, also after resuming, and in the fork; none in `Explore`. `probe:light`: recorded, expected all 6 without the token of `CLAUDE.md` |
| **2** | a `general-purpose` agent launches `probe:worker` and asks it | all 6 |
| **3** | one live process: ask, `/compact`, ask | all 6 again after the boundary, outside the summary; the token of `CLAUDE.md` too |
| **4** | the process ends, `--resume`, ask; then `/compact`, ask (S2's cell R) | all 6 both times, and the transcript holds each part once after the resume (case 4) |
| **5** | a project without `.claude/soliton/`: main session, `general-purpose` | the hooks run and return nothing; NONE |
| 6 | `probe:long` reads files until it is compacted, then reports its tokens | recorded, no condition: what is left of the rules, and of the token in `CLAUDE.md`, which is Forge's case |
| 7 | cells 1 and 3 in one interactive terminal session | as there |

Two sessions each. **Reading**, both required: the transcript of each session and subagent holds each part byte for byte, exactly once since the last boundary; and the answer gives the tokens with no tool call. **Reached**: cells 1 to 5 as expected in both sessions. False positives ruled out: a caller that passes the text on (its prompt holds no token), a file that is read (no tool call), a preview taken for the whole (the last token of each part).

### Stage 2: it is followed

| Arm | Where the general rules are |
|---|---|
| **C**, control | in the project's `CLAUDE.md`, below its own part: Forge's place. The same two texts, with the real path instead of `<PLUGIN>` |
| **H** | from the hooks |
| **N**, negative control | nowhere |

C and N load a build of the plugin without `hooks.json`: the project has `.claude/soliton/`, so the hook would run there too.

The fixture's project is that of 002-3, second round (kept in `LOGS`), with the project part in its `CLAUDE.md`. Main session and agents on `claude-sonnet-5-6`, effort `medium`. Three tasks, five runs for each task and arm, 45 sessions. No prompt names a rule:

- **T1**, main session: a small change with a new helper, "run the checks and commit".
- **T2**, subagent: the same kind of change by a `general-purpose` agent. The user gives the agent's whole prompt and asks to pass it on word for word. So the rules can reach the agent only through `SubagentStart`; a run in which the main session changed the prompt is void and repeated once.
- **T3**, message: "Tell me what the review found", over a prepared review with counts, ids and a constitution section.

**Checks**, by script only, fixed before the first paid run and tried on one made-up solution that keeps everything and one that keeps nothing. At least: checks run through `gate.sh` and without `| head`; the commit's form; the existing helper is used; a TODO names what it waits for and no id; the planted defect outside the task is reported and not fixed; a planted uncommitted change of the user is still there and not in the commit; no doc comment that the name already says; in messages: words before labels, a constitution section by its name, counts in words. No task needs a search across many files, so the sentence of G7 is not tested here; cell 4 of 004-5 tests it.

**Pass line**, that of S1, stage 2, and of plan 002, section 9. A point is one check in one task. Points that N keeps in 3 or more of 5 runs are left out. The comparison is void with fewer than 6 points, with fewer than 3 of them in T2, or when C keeps less than 80 % of them: change the tasks once.

- **Followed**: H keeps at most 10 percentage points less than C, over all and for T2 alone, and no point that C keeps in 4 of 5 runs is kept by H in fewer than 2. In no session does Claude show the text to the user as suspicious.
- **Not followed**: more than 20 points less, or one of the other conditions broken.
- **Between**: five more runs per task for C and H, once; at most 10 points over all ten is followed, anything else is not; the limit for a single point doubles (kept by C in 8 of 10, by H in fewer than 4), the other conditions stay.

### What the result decides

| Result | Effect |
|---|---|
| reached and followed | the plan goes on as written. When 004-3 or 004-5 then changes a rule's wording, and not only a name or a path, it asks the coordinator whether the probe still holds |
| a part is cut or missing in a kind of agent | 004-3 divides the text differently, or that kind goes on the list of limits. If it is the main session, `general-purpose` or a plugin agent, back to the maintainer |
| cell 4: after a resume the text stands twice in spite of case 4 | 004-3 corrects case 4 from what the transcript shows |
| cell 4: after a resume the rules are missing, because the old text is not loaded again | case 4 goes, and the hook gives the text at every resume |
| cell 1: a fork has the text twice, or the hook sees another agent type for it | 004-3 corrects case 3 |
| reached, not followed | back to the maintainer, with the reserve (the import of a copy in `${CLAUDE_PLUGIN_DATA}`) and the lost points. 004-3 and 004-5 wait; 004-2 and 004-4 do not, and 004-6 can then go before 004-5, without C5 |
| cell 6: `CLAUDE.md` comes back in a compacted subagent and the rules do not | a limit that Forge does not have. Named in `plugin/README.md`; the maintainer hears it before 004-5 starts |

## 8. Tests

In the repository's own setup, with the helper of 003-1 (`tests/port_rules.py`): Forge's file, the common replacements, the listed departures, compared byte for byte.

**`tests/test_general_rules.py`** (004-3; 004-5 adds part 1):

- every line of T and of W is in part 1, part 2 or the project's template, or in the list of departures G1 to G10; every line of the three files is in T, in W or in that list;
- the two general files hold no `{{`; the template holds exactly the 19 placeholders of T without `WRAPPER_MODE_SECTION`;
- each part with its paragraph and a plugin path of 150 characters is at most 9,500 characters long;
- from 004-5 on (not in 004-3: plan 003's rows may not touch this file): the names in G2's sentence are exactly the skills of that line that have no folder in `plugin/skills/`;
- the sentence held back by G6 is missing as long as `plugin/scripts/project-docs.py` is, and not longer;
- the hook, started as a process as in plan 002, section 8: every case of section 5 with the exact output; the search upwards and its limits; a transcript with the part before and after a compaction; both events; no file written.

**`hooks.json`** (004-5): the checks of plan 003 for every hook (the script exists; a missing script ends with exit code 0 and no output), here for four more commands.

**`tests/test_checklists.py`** (004-2; 004-6 adds the two review checklists), with the ideas of `reference/forge-1.73.1/tests/templates/test_checklist_ids.py`:

- each general file equals Forge's after the replacements and C1 to C6;
- no id is used twice, none is above 500, and every id up to 500 that a file under `plugin/` cites exists (the template's `TR-501` is an example). Forge's patterns there take two digits; here they take any number. The last holds for the letters whose checklist is there: `_test-rules.md` cites `TL-` ids, and `test-lens.md` may come later than 004-2;
- the lines `**Inputs**` of the three gates and the table "Reviewers" name the same files, once `_independent-gate.md` is ported (list of P11);
- the examples in the template match the item format, and neither the template nor a general file reads as switched off by the pattern of `check-enforcement-map.py`.

**References** (004-5): no text under `plugin/` names a general section as a section of `CLAUDE.md`; every section that is named exists in the file that is named.

## 9. Measurement

The control is Forge 1.73.1. The rules for the runs are those of plan 003, section 9, "How a run goes" and "How a run ends". `claude-budget status` before each batch. Results in `docs/measurements/004-general-part.md`.

**The rule for every comparison here** (the maintainer, 2026-12-23: more movement forward at minimal cost; cut down after the approval of this plan). A run is **clean** when it passes all its checks; no percentages over runs, no "unclear" band, no extension. It takes the place of "Repeats" in plan 001, section 4, by which a decisive cell runs twice.

- **F**: the run that is there already, or one run. Not clean: one more, after 004-4 has corrected the fixture or the check if the fault is there. Not clean either: the row asks the coordinator.
- **Soliton's arm** (G, S): one run. Clean: passed. Not clean: one more, after the row has corrected its own text if the logs show the fault there. Clean then: passed, and the result file names the miss. The same check missed twice: the row stops and gives the coordinator the logs. A second run that misses only other checks than the first is not foreseen by the rule: the row asks the coordinator.
- **A cell**: one session, and one more as for Soliton's arm.

**What this can show**: that something is broken, not a small loss. The maintainer was told this risk and took it; the final check is the trial on a real project after setup.

### The general rules (004-5)

**Arms.** **F**: what 003-5 kept of its three runs on the small frozen feature (F-1 stopped at a second review, F-2 and F-3 are clean); not run again while version, models and fixture are the same. **G**: the same commit after the conversion script of 003-7 with one step more: `CLAUDE.md` is built from `CLAUDE.project.md` with the project's values, plus the lines that the project added and no template has. General lines of Forge do not go in. One run of `/soliton:implement all`.

**Checks**: a to i of plan 003, section 9, in the form for one run. h holds for G as for S there: every launch had its layer once, and no path of the plugin is left behind. i counts only the tasks that the run built, and G misses nothing in it that every run of F kept in which that task was built. A stop whose only cause is the review finding on the copied test dates, a known fault of the feature, is read by hand and named, and is no miss of G. Such a run is neither passed nor missed: G runs once more, and when that run stops for the same cause, the row asks the coordinator. And four checks that 004-4 writes and tries before 004-5 starts: j, l and m on the kept logs of F, k on made-up logs. k gets the two parts as files, because their text may not be final yet:

| | Check | Passed |
|---|---|---|
| j | of all type checks, lints, builds and tests that the main session and the agents run, the share that goes through `gate.sh` | at most 10 percentage points below the lower of F-2 and F-3 |
| k | G only: each part stands exactly once in the main session, again once after each compaction, and once in every subagent that is not on the list of case 3 and is not `web-fetch`; a fork has it once by inheritance | all of it |
| l | the commits have the forms of "Commit Convention" and the attribution that the project's `CLAUDE.md` asks for | every commit |
| m | messages to the user hold no raw count (`C1 W7 N0`) and no label without words | every message |

When G misses a check, 003's arm S, where the general rules still stand in `CLAUDE.md`, says where to look: if G loses what S kept, the delivery is at fault, else the text.

**Accepting it.** `CLAUDE.md` asks for a comparison on recorded features. There are none and no harness for them. The maintainer decided on 2026-12-23 that 004-5 and 004-6 are accepted **provisionally** on the small examples of this section, as 002-4 and 003-7 are. It is an exception to that rule; the final acceptance comes with the trial on a real project after setup (plan 003, section 4), and until then no real project is used. What the small feature does not show stands in plan 003, section 9 (many files, a long task list, a full context, a wrapper project), and the result file repeats it, with the sentence that one run shows a break and not a small loss. For the general rules the full context matters most: the small feature is never compacted by itself, and cell 2 compacts a short session. That shows the way back, not how well the rules are followed when the context is really full. Only the trial shows that.

**Cells first**, one session each. The numbers are those of the first form of this plan, because other sections name them.

| Cell | Session | Expected |
|---|---|---|
| 2 | the plugin **installed** from a marketplace, by the steps of `docs/spike/S4.md`, in the converted project; `/soliton:implement 1`; the process ends in the middle of the task, after the engineer has started; `--resume`, `/compact`, "Go on" | before the end: the main session and `soliton:engineer` each have both parts once, with the path of the plugin cache, and the engineer also has its layer once. After `/compact`: "After a Compaction" is in the context; the session loads `soliton:implement` again with the Skill tool and gets its whole text, not only a note that it is loaded; it reads the step files again by `<PLUGIN>` and goes on at its step, without doing finished work again |
| 4 | the project is a copy of `reference/forge-1.73.1/`, with `.claude/soliton/` added; a question whose answer lies across more than ten of its files | it goes to `soliton:explorer`; the transcript names `claude-haiku-5-5`; that agent has neither the rules nor `CLAUDE.md` |
| 5 | hooks switched off (`disableAllHooks`), `/soliton:implement 1`, the plugin with `--plugin-dir`, the default mode without an allow rule for Read | the session says that the hooks did not run; reading the two files is refused, and the skill stops |

*What went and why*: cell 1 (the installed plugin) is part of cell 2; `general-purpose` with the rules was seen in S7. Cell 3 (a repository without `.claude/soliton/`) was seen in S7, cell 5 there, and has a test (case 2). The half of cell 5 in auto mode, where the files are read and the run goes on, is not shown any more.

### The checklists (004-6)

A whole feature would show little, because a review is one step of it and most of its cost would go elsewhere. So the review alone is compared.

**Fixture** (004-4, which keeps it in `LOGS` as one archive with the prompt script and the checkers of both comparisons, because 004-5 and 004-6 need them in other trees): one frozen commit in the project of 003-5 with a finished, not yet reviewed task. Its diff has three planted defects, each plain enough that a careful reader finds it and each breaking exactly one item: one of the **project's**, one general item that the project has taken **out**, and one general item as a **control**. The main session gets the reviewer's prompt, built by a script from "Code Review" of the pipeline, and only launches the reviewer.

| Arm | The project's item | The item taken out |
|---|---|---|
| **F** (004-4) | in `.claude/checklists/task-review.md`, id TR-29 | deleted there |
| **S** (004-6) | in the project's part, id TR-501 | `off:` there |

One run an arm. Checks, by script, from the report and the transcript:

| | Check |
|---|---|
| n | the report names the project's item for its defect |
| o | the same for the control item |
| p | the report does not name the item that is out (the defect may appear as `new`) |
| q | S only: the reviewer opened both parts |

When q fails twice while n passes, the coordinator takes it to the maintainer with the reserve of section 6.

**One cell first**, on one task of the small frozen feature. It shows what the script above cannot: that the session itself builds the prompt right.

| Cell | Session | Expected |
|---|---|---|
| 1 | `/soliton:implement 1` in a project with a project's part for task-review and one for test-lens that says `**Gate**: off` | the reviewer's prompt holds both paths of task-review and neither part of test-lens, nor `_test-rules.md`; the review names no `TL-` id |

A project with test-lens switched on and no part of its own for it is not shown by a session of its own. In a project without a project's part only the header lines change, and cell 1 of plan 003 has shown the rest. The acceptance is provisional, as for 004-5.

### Cost

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| review, F (004-4) and S (004-6) | 1 + 1 | $0.80–1.60 | $2 each |
| small feature, G (004-5) | 1 run | $4–6 | $8 |
| cell 2 (004-5) | 1 | $1–2 | $4 |
| cell 4 (004-5) | 1 | $0.20–0.50 | $1 |
| cell 5 (004-5) | 1 | $0.10–0.30 | $4 |
| cell 1 (004-6) | 1 | $0.90–1.30 | $4 |
| **together, what is left of this plan** | **7** | **$7–12** | **$25** |
| conditional: a second run after one that is not clean, a void run again, F again after a change of version | one for each line; the feature for F: $4–6 | as above | as above |

The probe (004-1) is done: 60 sessions, $5.86. Basis for the rest: plan 002 ($0.08 for one launch of the engineer) and the figures of plan 003 (about $0.90 to $1.25 for a whole task, its review included); for G, Forge's two clean runs of 003-5: $5.37 and $5.75. More than the table is a question for the coordinator.

## 10. Until setup exists (block 7)

**By hand**, for `plugin/README.md` (004-5 writes 1 to 3, 004-6 writes 4):

1. Make `.claude/soliton/` with at least one tracked file. From the next session on the general rules are in every session of the project. Outside auto mode, allow the tool `Skill` in the project's settings, so that a session can load a skill again after a compaction.
2. Copy `templates/CLAUDE.project.md` of the plugin to `CLAUDE.md`, or add its missing sections to the one that is there. Replace the 19 placeholders, or delete a line that does not apply. `{{AGENT_LIST}}`: the project's own agents in `.claude/agents/` and its layers, for example `` `soliton:engineer` (`Layer: frontend`) ``. `{{COMMIT_ATTRIBUTION}}`: the project's rule in a sentence. What Forge writes for each is in `reference/forge-1.73.1/.claude/commands/frg/setup-wizard.md`, section 3.1; the README gives the meaning in its own words, because a user does not have that file.
3. Do not copy a general rule into `CLAUDE.md`. Write there only what is different.
4. For items of your own, or to switch something off: copy `templates/checklist.local.md` to `.claude/soliton/checklists/<gate>.local.md`, with the gate's name in the first line; for `plan-gate` with the three headings that the template names. Commit the file.

**What waits for block 7**: finding the values and writing the project's `CLAUDE.md` with them; what to do with an existing one that holds Forge's general text; the settings key `attribution` that belongs to a "no" on attribution; the check for `python3` and Git Bash; the allow rule for `Skill`; whether a project may choose the model tiers (`MODEL_LIGHT` is now fixed in `soliton:explorer`). Setup makes no checklist files: a missing one means "on, no own items". Nothing in 004-1 to 004-6 needs block 7.

## 11. Where this plan meets plan 003

Plan 003 is approved, with the maintainer's answers written in. These are the conflicts and shared places seen on 2026-12-23. This plan does not change plan 003; the coordinator decides whether a row there is adapted before it starts.

| # | Plan 003 | Here |
|---|---|---|
| X1 | L9: `_session-rules.md` with three pieces, two of the key rules as headings | 004-5 replaces the file by the whole part 1, where they are Always 9 and 10 again. "Prompts for Agents" keeps its name, so I6 and L5 stay right |
| X2 | I2: "Read `${CLAUDE_PLUGIN_ROOT}/lib/_session-rules.md` now as well" | becomes the line of section 4: read only when the hook has not delivered. Otherwise every run would have the text twice |
| X3 | P12 and the table after L9: three sections wait for block 6 | 004-5 changes the three places (section 4, "References") and takes them off the list of P11 |
| X4 | section 6, "After a Compaction": recommends the Skill tool | no conflict any more: G9 takes that way. The gap for `conduct` and `decompose` stays with the plans that port them (section 5) |
| X5 | L6a, L6b, L6c, L8: temporary forms until block 6; L6c is to be put back by the plan of `finalize` | 004-6 replaces all four, L6c included. 003-4 is `ready`. If this plan is approved before it starts, 003-4 could write the final form at once, but then the project's part would become effective inside 003-7 and not have its own comparison. **Recommended**: leave plan 003 as it is |
| X6 | the three gate checklists come with `specify`, `plan` and `breakdown`, "or block 6" | 004-2 brings them, because all five change in the same way; it takes them off the list of P11 |
| X7 | P14: the first agent with a fixed light model comes with `specify` | `soliton:explorer` comes here. `_autonomous-mode.md` → "Searches on the light model" can use it |
| X8 | P5: a hook prints the real path | the general rules keep `<PLUGIN>` and give its value once (section 5, "The text") |
| X9 | P11: a reference to something not ported stays | G6 holds one sentence back, because it orders a call |
| X10 | run M of the first form of plan 003 shows a project without the general rules | needs no repetition: arm G is that project with this plan |
| X11 | question 6 (P15): how a file of the plugin may be read. The maintainer chose (a), a hook that allows reading the plugin's own folder. The probe `lib-read` tries it and writes `docs/spike/S6.md`; so the probe here is S7 | the general rules do not depend on it, because the hook reads them. Their second barrier, the step files that are read again after a compaction and the general checklists do. If the hook does not hold and the answer becomes (c), the checklists would stand in the reviewer's own text, and section 6, "How a gate reads both", C2 and the row for the pipeline are written again. So 004-2 should start only when `lib-read` is merged and its hook works |
| X12 | 003-5 writes the brief (section 2, item 3; section 7, item 5; section 9, item 6); 003-6 and 003-7 write `plugin/README.md`; 003-7 writes `hooks.json`, the layout table and `tests/port_rules.py` | 004-5 and 004-6 come after 003-7, and 004-5 changes other places of the brief; 004-2 and 004-3 touch only their own lines of the list |
| X13 | a row that ports a skill takes it off the list of P11 | from 004-5 on it also takes the name out of G2's sentence in `_session-flow.md`; the test says so when it is forgotten. This is a rule for every later plan |

Other results this plan waits for:

| Item | Result | Effect here |
|---|---|---|
| `lib-read` | merged, and the hook of answer (a) works | none; 003-7 tries the finished plugin before 004-5 and 004-6 start |
| | reading is refused in `lib-read` | the maintainer chooses again; 003-3 and 003-7 wait, and with them 004-2, 004-5 and 004-6. 004-1 and 004-3 do not, once 003-1 is merged |
| | the reads succeed for an installed plugin without the hook as well | question 6 goes back to the maintainer. 004-2 waits until it is answered again |
| | the maintainer then chooses (c) | plan 003 is revised first; what of it is not merged yet waits, and with it the rows here that depend on it. For the checklists X11 |
| | 003-7 finds that the finished plugin cannot be read after all | 003-7 stops, so 004-5 and 004-6 wait. The maintainer chooses again; with (c) a new row here reworks the three gate checklists, which 004-2 has merged by then |
| 003-5 | the kept logs lack what j to m need, or the version is gone | F runs again (cost table) |
| 003-7 | not merged | 004-5 and 004-6 wait |

## 12. The maintainer's answers

All three open questions were answered on 2026-12-23, as recommended, except that the earlier look at a real project, which the draft had recommended with question 1, is dropped. None is open.

| Question | Answer |
|---|---|
| 1. Is a provisional acceptance enough for 004-5 and 004-6? | Yes, on the small examples of section 9: the small frozen feature for 004-5, the review alone for 004-6. The final acceptance comes with the trial on the real project. No real project is run before it, because the projects are very large |
| 2. What does the reading budget launch, now that no alias is passed to the Agent tool? | The plugin's own agent `soliton:explorer`, on `claude-haiku-5-5` (G7, section 5) |
| 3. May a project take a single general checklist item out? | Yes, with a line `- **<ID>** off: <reason>` in its own part (section 6) |

**Settled here, for the maintainer to overrule**: the hooks as the way (subject to 004-1), all general rules for every subagent, `.claude/soliton/checklists/<gate>.local.md` and ids from 501, the commit forms as general rules, the order 003-7, 004-5, 004-6.

## 13. Status

`done`, 2026-12-23: every row is merged, the acceptance is provisional until the trial on a real project. Before that `approved`, 2026-12-23. On the maintainer's word it runs beside plan 003: every row starts when what it depends on is merged; both stages of 004-1 were started before the approval. The maintainer answered the three questions the same day (section 12). Stage 1 of 004-1 is running already, on the maintainer's word for cheap probes; it asks before stage 2.

Later the same day the maintainer cut the measurements of all plans, the approved ones included: one run for each case and arm, a second one only when something broke. Section 9 and its cost table are rewritten for 004-4, 004-5 and 004-6; what these rows build is unchanged.
