# Plan 002: the union

Block 5 of `docs/BRIEF.md`, first part: a general agent of the plugin and the project's local layer become one agent at launch. Ordered by the maintainer on 2026-12-23. The authority is the maintainer's direction as `plans/001-spike.md` states it at its top, then the brief; where they differ, the direction holds.

**Decided by the maintainer, not reopened here:**

- The plugin's files, skills and agents are immutable and general. No agent files are generated.
- The mechanism is B of `docs/spike/S1.md`: a plugin `PreToolUse` hook on the Agent tool; the caller names the layer. The product uses form **B1** (`permissionDecision: "allow"`), decided on 2026-12-23 with S1's finding known: in auto mode, the launch of the plugin's agent shows no check of its task.
- New development covers only the plugin form and the union. Everything else is ported from Forge as it is.

**In scope**: the mixing hook, the agent `engineer`, the first layer `frontend`. **Not in scope**: other roles and layers, `CLAUDE.md` and the checklists (block 6), setup (block 7), the skills that launch agents (block 2). The brief's section 9 stays open; its item 5 (which roles, which layers) is not settled by the first of each.

## 1. Goal

Until now the plugin ships nothing that runs. After this plan it has one agent, `soliton:engineer`, and one layer preset, `frontend`. A project that keeps its own `.claude/soliton/agents/frontend.local.md` gets a frontend engineer by launching `soliton:engineer` with `Layer: frontend` as the first line of the prompt: the general rules come from the plugin, the project's text comes from the project, and a plugin update never touches the second. In a repository that does not use Soliton, the hook does nothing; where the plugin is enabled for the user, the agent is offered there too, as a general engineer. The skills that will launch the agent are not ported yet, so for now a user launches it by asking for it.

## 2. Source

| What | From |
|---|---|
| the base (`plugin/agents/engineer.md`) and the preset (`plugin/layers/frontend.md`) | `reference/forge-1.73.1/.claude/templates/agents/frontend-engineer.template.md`, called **F** below, divided as section 4 says. The rule there compares F with `backend-engineer.template.md` (**B**) and `mobile-engineer.template.md` (**M**) in the same folder |
| `plugin/lib/_test-rules.md` | `reference/forge-1.73.1/.claude/commands/_test-rules.md` |
| finding the project folder in the hook | `project_config` and `find_config` in `reference/forge-1.73.1/.claude/hooks/forge/forge_config.py` |
| the shape of the hook script (a `decide` function, a thin `main`) and of its settings entry | `reference/forge-1.73.1/.claude/hooks/forge/task-review-guard.py`, `settings-hooks.json` beside it |
| the hook's behaviour, heading and sentence | `docs/spike/S1.md` → "The hook of B and A". **An invention**: Forge has no mixing |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 002-1 | The mixing hook, its entry in `plugin/hooks/hooks.json`, its tests (sections 5, 6 and 8) | mechanical | — | claude-opus-5-6 / high | merged |
| 002-2 | Port `_test-rules.md` to `plugin/lib/` (section 4, "The test rules") | mechanical | — | claude-opus-5-6 / medium | merged |
| 002-3 | The measuring fixture and checker; run the arms N and F; first part of `docs/measurements/002-union.md` (section 9) | mechanical | — | claude-opus-5-6 / high | merged |
| 002-4 | The agent `engineer`, the preset `frontend`, their tests and the documentation (sections 4, 6, 7 and 8); then the cells and the arm S (section 9) | behaviour | 002-1, 002-2, 002-3 | claude-opus-5-6 / high | merged |

- The plan starts only after plan 001 is `done`. Section 10 says what its item 001-3 can change here.
- 002-1 is `mechanical` although it adds a hook: the hook acts only on `soliton:engineer`, which does not exist before 002-4. 002-2 is, because nothing reads the file before 002-4. So the whole union becomes effective in one item, and only one change stands in the comparison.
- 002-3 comes before 002-4 so that the checks and the control are fixed before the text they judge exists.
- 002-1, 002-2 and 002-3 may run at the same time. They share no file except `CHANGELOG.md`, where each adds its own line.
- The hook's messages, the base, the preset and `_test-rules.md` are instruction text: each item that writes one gets the independent review of the worker role.

## 4. Base and layer: which sentence goes where

### The rule

A sentence of the base reaches every layer that will ever be mixed in. So the question is not whether a sentence sounds general, but whether Forge already gives it to every engineer who works on application code: `frontend-engineer`, `backend-engineer` and `mobile-engineer`, the three that `_agent-assignment.md` names as the specialists of a layer. For each sentence of F, in this order (a line that holds two sentences, or a general part and a part about the frontend, is divided):

1. It holds a stack placeholder (`{{FRAMEWORK}}` and so on) → **layer**.
2. The same rule stands in F, B and M, in the same or in other words → **base**, in F's words; if F's words name something of the frontend, that part goes to the layer.
3. Otherwise → **layer**, also when it sounds general ("Write clear, readable code over clever solutions" stands only in F).

A heading has no place of its own: it goes where its content goes, and to both when the content is divided. The rule moves text and does not improve it. The frontmatter is outside the rule; it is treated below.

### Where every line goes

Line numbers are those of F.

| Lines | Text | Goes to |
|---|---|---|
| 1–7 | frontmatter | base, changed (below) |
| 9 | "You are an expert frontend engineer specializing in …" | divided: "You are an expert engineer" stands in F, B and M; the stack goes to the layer |
| 11–18 | Core Expertise | layer |
| 20–22 | Project Paths | layer |
| 24–42 | Development Principles: SOLID, DRY, KISS | layer |
| 44–50 | Your Workflow | steps 1, 3 and 5 divided (below); step 2 (Plan) and step 4 (Style) to the layer: B has neither |
| 52–58 | CSS/Styling Rules | layer |
| 60 | heading "Quality Standards" | both |
| 62, 64, 65 | Type Safety, Accessibility, Performance | layer |
| 66 | Naming | layer: "Descriptive" stands only in F. The part that B and M share, to follow existing patterns, is in the base already, through step 3 |
| 63 | "No hand-written type where a generated or shared one …" | base (the same in B and M) |
| 68–75 | Rules 1–6 | base. Rule 4 is longer in F and M ("never refactor code outside its scope") than in B; it counts as the same rule, in F's words |
| 76 | Rule 7, Tests | base, path changed |

### The base: `plugin/agents/engineer.md`

This is the whole file. `<F:74>` and `<F:75>` stand for the text of those lines after their number, word for word.

~~~~markdown
---
name: engineer
description: "Use this agent to implement a change in the project's code. The first line of its prompt names the project's layer for the files that change, `Layer: <name>`: for example `Layer: frontend` for UI components, styling, routing, state management, composables, and user-facing features. The project's layers are the files `.claude/soliton/agents/<name>.local.md`; a project without them gets the general engineer, with no such line.\n\nExamples:\n\n- user: 'Create a product details component that shows pricing'\n  assistant: 'I'll use the engineer agent with `Layer: frontend` to create a clean, well-structured component following project patterns.'\n\n- user: 'The modal styling is broken on mobile'\n  assistant: 'Let me use the engineer agent with `Layer: frontend` to fix the responsive styling.'\n\n- user: 'Add a new protected route for settings'\n  assistant: 'I'll use the engineer agent with `Layer: frontend` to implement the route with proper guards and typing.'"
model: sonnet
tools: Read, Edit, Write, Bash, Agent, ToolSearch, mcp__context7__*, mcp__chrome-devtools__*
effort: medium
---

You are an expert engineer.

When the first line of your prompt is `Layer: <name>`, the prompt also holds the section `## Project layer: <name>` with this project's framework, paths and conventions for your work. If that section is missing, change nothing: stop and report that the project's layer did not reach you.

## Your Workflow

1. **Analyze**: Read existing code to understand patterns
2. **Implement**: After the reuse check, write the change; project patterns guide structure and naming
3. **Verify**: Run the type check, the lint and the tests you wrote

## Quality Standards

- No hand-written type where a generated or shared one describes the shape: use it or derive from it, in tests too

## Rules

1. Always read files before modifying them
2. Check `constitution.md` before making structural decisions
3. Check `.claude/memory/MEMORY.md` for known pitfalls
4. Change only what the task needs, and never refactor code outside its scope; replacing a copy your change needs with the shared definition is inside it
5. <F:74>
6. <F:75>
7. **Tests**: follow `${CLAUDE_PLUGIN_ROOT}/lib/_test-rules.md`
~~~~

### The preset: `plugin/layers/frontend.md`

`<F:a-b>` stands for those lines, word for word, placeholders included.

~~~~markdown
# Frontend

{{FRAMEWORK}} development with {{LANGUAGE}}.

<F:11-18>

<F:20-22>

<F:24-42>

## Frontend Workflow

- **Analyze**: Review existing components, styles, and state management
- **Plan**: Design component hierarchy and data flow
- **Implement**: Write clean, typed components
- **Style**: Apply styling following project conventions
- **Verify**: Check the states the component has (loading, error, empty, populated), in the browser when one is available

<F:52-58>

<F:60>

<F:62>
<F:64-66>
~~~~

### Every departure from Forge's wording

| # | Departure | Why |
|---|---|---|
| D1 | `name: engineer`; a new description. From F: the list "UI components, … user-facing features" and the three examples, with the agent's name and the layer line changed. The other sentences are **new wording** | the union: one agent for every layer, and the description is the only text that every caller sees (section 7) |
| D2 | `model: sonnet` instead of `{{MODEL_DO}}` | the file is immutable, and `sonnet` is Forge's default for this tier. A caller can still pass `model`; the hook keeps it. A project-wide choice is for block 7 |
| D3 | line 9 becomes "You are an expert engineer." and "{{FRAMEWORK}} development with {{LANGUAGE}}." | divided |
| D4 | the paragraph after it, "When the first line of your prompt is `Layer: <name>` …" | **invention**, forced by the union: a hook that could not run lets the call go on (section 5), and an engineer without the project's conventions must not work as if it had them |
| D5 | step 1 in the base is B's step 1 without the word "backend"; F's step 1 is in the layer | divided |
| D6 | step 3: "write clean, typed components" goes to the layer; in its place the base has "write the change", **new wording** | divided |
| D7 | step 5 is divided at its semicolon | divided |
| D8 | in the preset: the heading `# Frontend`, the heading "Frontend Workflow", and bullets instead of numbers. The base's steps are numbered 1–3 | two numbered workflows would compete. The bullets keep F's order |
| D9 | rule 7 names `${CLAUDE_PLUGIN_ROOT}/lib/_test-rules.md` | the file belongs to the plugin (brief, section 5 and block 3) |

`tools` and `effort` are F's, unchanged. F's `tools` is the longest list among Forge's seven `*-engineer` templates; the other six have the same list without `ToolSearch` and Chrome DevTools. A layer cannot add a tool, because `tools` belongs to the agent's file. So a later layer will see two tools that Forge did not give it. The plan that adds such a layer decides whether that matters.

### The test rules: `plugin/lib/_test-rules.md` (002-2)

The file is copied. Only these change:

- the frontmatter goes: it is for files in a commands folder;
- `/frg:<name>` becomes `/soliton:<name>` (a plugin's skill and its command both run under that name), and `frg/breakdown.md` becomes `/soliton:breakdown`;
- `.claude/commands/_test-rules.md` becomes `_test-rules.md`. It stands in done conditions that are written into a project's task files, and a cache path of an installed plugin must never get there. `${CLAUDE_PLUGIN_ROOT}` does not work here either: it is replaced in skills, commands, agents and hooks, not in a file that is read;
- "Like every Forge text" in the last paragraph becomes "Like every Soliton text".

The skills and checklists that the text names come with blocks 2 and 6. Until then these names lead nowhere, and the rules themselves do not need them.

## 5. The hook

`plugin/hooks/mix-layer.py`, Python 3.9+, standard library only, registered in `plugin/hooks/hooks.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Agent",
        "hooks": [{ "type": "command",
                    "command": "test ! -f \"${CLAUDE_PLUGIN_ROOT}/hooks/mix-layer.py\" || python3 \"${CLAUDE_PLUGIN_ROOT}/hooks/mix-layer.py\"",
                    "timeout": 10, "onFailure": "continue" }] }
    ]
  }
}
```

The test for the file is needed because `python3` ends with exit code 2 when the script is missing, and exit code 2 refuses the call: without it, a plugin folder that was cleaned away would stop every agent in every repository. `onFailure: "continue"` is the default, except on Windows without Git Bash, where a failing hook can otherwise block (`hooks`, read 2026-12-23).

**Terms.**

- *Project folder*: the first folder that has `.claude/soliton/`, searched from `CLAUDE_PROJECT_DIR` (when it is not set, from the input's `cwd`) upwards, at most to the top of the git repository; outside a git repository only the starting folder counts. Forge's `project_config` searches upwards only when the variable is not set. Here it always does: the variable holds the folder the session started in, and a session started in a subfolder must not lose the layers without a word.
- *Uses Soliton*: there is such a folder.
- *Layer file*: any `*.local.md` in the project folder's `.claude/soliton/agents/`. *Layer*: a layer file whose name before `.local.md` matches `[a-z0-9][a-z0-9-]*`.
- *Layer line*: the first line of the prompt when it starts with `Layer:`. Its value is the rest of the line without the white space around it, `\r` included; it can be empty.
- *Empty*: nothing but white space.

**Cases**, in this order. "Silent" means: no output, exit code 0, and the call goes on as if there were no hook.

| # | Case | What the hook does |
|---|---|---|
| 1 | the input is not JSON, or not an object with a `tool_input` object | silent: it cannot tell whose launch this is, and a refusal would stop agents that are not Soliton's |
| 2 | `subagent_type` is not `soliton:engineer` | silent |
| 3 | the project does not use Soliton | silent, whatever the prompt says. A layer line there makes the agent stop (D4); that is accepted, because the caller asked for a layer that cannot exist |
| 4 | `prompt` is missing or not a text | silent: Claude Code itself rejects such a call |
| 5 | the layer line's value is a layer of the project, but its file is empty, cannot be read or is not UTF-8 | refuses, message R1 |
| 6 | the value is a layer, and the prompt already holds the whole block (below) | silent: a repeated call never gets the layer twice |
| 7 | the value is a layer | **mixes** (below) |
| 8 | there is a layer line with any other value, also an empty one, or no layer line; and the project has at least one layer file | refuses: R2 when at least one of the files is a layer, else R5 |
| 9 | there is a layer line, and the project has no layer file | refuses, R3 |
| 10 | no layer line, and the project has no layer file | silent: the agent works as the general engineer |
| 11 | any other error after case 3 | refuses, R4 |

**Mixing.** The output is `hookSpecificOutput` with `hookEventName: "PreToolUse"`, `permissionDecision: "allow"`, `permissionDecisionReason: "The plugin starts its own agent with the project's layer."` and `updatedInput`: every field that was received, with `prompt` = the received prompt, an empty line and the block. The block is S1's, unchanged, and the file goes in byte for byte:

```
## Project layer: <name>

These are this project's conventions for your role. They add to your general rules; where both speak about the same thing, the project's convention holds.

<the file>
```

The hook has no size limit (S1 passed 14,000 characters) and does not look into the text, so a placeholder that nobody filled in reaches the agent as it stands.

**Refusing.** `permissionDecision: "deny"` with the reason. It reaches the caller as "hook error", so each text says what to do next. In R1 the name is filled in; in R2 and R3 `<name>` stays as it is written here. `<folder>` is the full path of `.claude/soliton/agents/` in the project folder that was found, so that nobody creates a second one in a subfolder:

- **R1**: "The project's layer `<name>` cannot be used: <folder>/<name>.local.md is empty | cannot be read | is not UTF-8. Tell the user; do not start the agent without its layer."
- **R2** (S1's text): "Name one of the project's layers in the first line of the prompt, as `Layer: <name>`. The project's layers: <names, sorted, comma-separated>." When there are also layer files that are not layers, it goes on: " Not usable because of their names: <file names>."
- **R3**: "This project has no layers yet. Start the agent without the `Layer:` line, or ask the user to add <folder>/<name>.local.md first."
- **R4**: "The project's layer could not be added (<error class>: <message>). Tell the user; do not start the agent without its layer."
- **R5**: "The project's layer files cannot be used because of their names: <file names>. A layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a digit. Tell the user; do not rename the files yourself."

**Differences from S1's hook**, all named here:

- Case 6 looks for the whole block. S1 looked for the heading only, so a caller that wrote the heading itself would have lost the layer.
- Case 9 refuses. S1's hook was silent when the folder was missing, and the caller never learned that its layer line did nothing.
- Case 10 is silent also when the folder is there and empty; S1 refused.
- Case 8 names files that can never be a layer. S1 listed them as if they were.
- Cases 5 and 11 are new. Forge's hooks let a call through on an internal error. Here that would start an engineer that lacks the project's conventions and does not say so, and the refusal touches only the plugin's own agent.
- The search upwards, the test for the script file and `onFailure` are new.
- S1's log, form B2 and mechanism A are not carried over.

**When the hook cannot run** (no `python3`, a timeout, the script missing, hooks switched off), the call goes on without it. The docs offer `"onFailure": "block"`, but on this matcher it would then stop every agent in every repository where the plugin is enabled. Narrowing the hook with `if: "Agent(soliton:engineer)"` is not safe to assume: the docs use the form `Agent(<word>:<value>)` for parameters of the call. So the second barrier is the paragraph D4 in the base: the agent sees the layer line without its section and stops. **Limits that remain**: with the hook off *and* no layer line, a project with layers gets a general engineer, and nobody is told. And on Windows without Git Bash the hook's command cannot run, so the union does not work there; `plugin/README.md` says that Git Bash is needed (002-4).

**With other hooks.** The hooks that match one event run in parallel. No other hook of Soliton may change the input of the Agent tool; block 4 ports Forge's guard for this tool, which only refuses.

**What stays true under B1**: a layer is trusted like the project's `CLAUDE.md`. Whoever can change it steers the agent, and in auto mode nothing checks the launch.

**Worktrees.** When Claude enters a worktree during a session, `CLAUDE_PROJECT_DIR` stays where it was, so the layer comes from the folder the session started in. A session started in the worktree reads the worktree's layer.

**The layer read a second time.** An agent often prints all tracked files (S1), and the layer is one of them. It then enters the agent's context twice, at the price of its length. Accepted: S1's arm X showed that the copy in the prompt is enough, and the file has to be tracked for the team to share it.

**Where the hook does not run**: `claude --agent soliton:engineer`, where the agent is the main session; and a message to a finished agent, which already has its layer (S1, cell 1).

## 6. The layer: place, name, preset

| | Preset | Local layer |
|---|---|---|
| File | `plugin/layers/<name>.md` | `.claude/soliton/agents/<name>.local.md` in the project |
| Owner | Soliton; replaced by an update | the project; no update touches it |
| Content | Forge's text with its placeholders | the same text with the project's values, or whatever the project wrote |
| Read by | setup (block 7), as a starting text | the hook, at every launch |

- A layer is named after the layer, not the role: `frontend.local.md` (as plan 001, section 10). A project may have any number of layers with names of its own.
- Nothing links the two files after the copy. The hook never falls back to a preset: a preset has no values, and an engineer with `{{FRAMEWORK}}` in its prompt is worse than a refusal.
- How a layer gets its values is block 7. Until then a user copies the preset, replaces the eight placeholders by hand and saves it under the local name; `plugin/README.md` says so (002-4). What Forge's `setup-wizard` writes for each placeholder is in `reference/forge-1.73.1/.claude/commands/frg/setup-wizard.md`, sections 3.1 and 3.2.
- 002-4 removes the empty folder `plugin/bases/` and its entry in the layout table of `CLAUDE.md`: a base is an agent of the plugin. It also corrects the status line of `plugin/README.md` ("No skills or agents ship yet") and says there that Git Bash is needed on Windows (section 5).

**What later roles and layers reuse**: the hook (another agent is one more name in case 2 and in the messages), the block, the layer's place, the rule of section 4 and its test. They are not planned here.

## 7. How the caller names the layer

The contract is one line: **every launch of `soliton:engineer` in a project with layers starts with `Layer: <name>` as the first line of the prompt**. The rest of the prompt follows on the next line, unchanged. The caller names the layer and never writes, quotes or summarises its text.

No skill launches an agent yet. Until then two texts carry the contract, and both reach every caller: the agent's description (D1) and the refusal R2, which lists the project's layers, so one refused call is enough to find them.

For the plans that port the skills (block 2), to be applied there, not here:

- In `_agent-assignment.md`, `frontend-engineer` becomes `soliton:engineer` with `Layer: frontend`; a task's `Agent` field holds both.
- Repairs and re-runs are new agents in Forge ("Fresh agents"), so each of them needs the line again.
- There is no `Layer: none`: in a project with layers every launch names one. What happens to Forge's fallback for files that no specialist covers (`architect`, then `general-purpose`) is decided there.

## 8. Tests

In the repository's own setup: `unittest`, found by `python3 -m unittest discover -s tests -t .`, which `scripts/dev/check.sh` runs. Files directly in `tests/`, no new dependency.

**`tests/test_mix_layer.py`** (002-1) starts the script as a process, as Claude Code does: JSON on stdin, `CLAUDE_PROJECT_DIR` in the environment, a temporary project. It checks:

- every case of section 5, one test each, with the exact output: silent cases have empty stdout and stderr and exit code 0;
- mixing: `updatedInput` equals the input except `prompt`; unknown fields survive; the layer is in the prompt byte for byte, with CRLF, without a newline at the end, with characters outside ASCII, and with 14,000 characters;
- running the hook on its own output is silent (case 6); a prompt that holds only the heading is mixed;
- names: `Layer: Frontend`, `Layer: ../x`, `Layer:` without a value, and a layer line on the second line do not mix; a layer line that ends in CRLF does; a project whose only file is `Frontend.local.md` is refused with R5; one with `frontend.local.md` and `Frontend2.local.md`, launched without a layer line, gets R2 with both parts;
- the project is found from a subfolder, with `CLAUDE_PROJECT_DIR` and without it, the search stops at the top of the git repository, and outside one it does not go up at all;
- no case writes a file in the project;
- `hooks.json`: every script it names under `${CLAUDE_PLUGIN_ROOT}` exists; its command, run by a shell with a plugin folder that has no script, ends with exit code 0 and no output.

**`tests/test_test_rules.py`** (002-2): the ported file equals the reference after the replacements of section 4, and nothing else differs.

**`tests/test_engineer_text.py`** (002-4):

- below the frontmatter, and without the numbers and bullets at the start of a line: every line of F is in the base or in the preset word for word, or in the test's list of departures; every line of the base and the preset is in F or in that list. The list holds the texts of D3–D9, each with its number;
- the base's `tools` and `effort` equal F's, and `model` is `sonnet`;
- the base holds no `{{`; the preset holds exactly the eight stack placeholders;
- rules 5 and 6 of the base equal F's lines 74 and 75 (ports the idea of `reference/forge-1.73.1/tests/templates/test_agent_shared_rules.py`).

A later plan that changes a sentence on purpose changes that list with it.

## 9. Measurement

### What can be measured now, and what has to wait

`CLAUDE.md` wants a behaviour change compared with Forge 1.73.1 on the same recorded features. A recorded feature runs through the pipeline (specify, plan, implement, review), and Soliton has no pipeline skill yet. So:

- **Now**: one launch. Forge's `frontend-engineer`, with all its text in the system prompt, against `soliton:engineer` with the same text divided and mixed. The same tasks, project, values, model and effort. S1 has shown that a mixed layer is followed as well as the same text in the system prompt; this comparison shows that **Forge's text, divided by section 4,** still works as the whole did.
- **Waits**: the recorded features on the maintainer's field-compare harness, as soon as the skill that launches implementers is ported. That run belongs to that plan. It is the first one that shows the whole prompt of a pipeline, repairs, long tasks and a context that is compacted.

Whether the first is enough to accept 002-4 is the maintainer's decision (section 11, question 1).

### Fixture (002-3)

Rules for the runs are those of plan 001, section 4: Claude Code 2.1.356 called by its own path, a clean environment, `--setting-sources project,local --strict-mcp-config`, `claude-budget status` before each batch, logs in plan 001's `LOGS` folder. The scripts of `docs/spike/S1.md` (`build.py`, `run.sh`, `check2.py`) are the starting point.

A small TypeScript project without a framework: a component is a function that returns HTML, Node runs the files, `tsc --noEmit` is the type check, `node:test` the runner, `typescript` the only package. It holds a `constitution.md`, a `.claude/memory/MEMORY.md`, a `CLAUDE.md` with the commands, a generated type file, a helper whose name does not give away what it does, a base stylesheet with a specificity conflict, and one obvious defect that no task mentions. All arms get the same project. Only the agent differs, with the files it needs: F has its agent file and Forge's `_test-rules.md` at its Forge path, S has the layer file, N has its agent file. One list of values fills the placeholders for both F and S, by script; `{{MODEL_DO}}` is `sonnet`, as in the base. `{{TYPE_SAFETY_RULES}}` gets the TypeScript example of `setup-wizard.md`, section 3.2, word for word.

| Arm | Agent | Item |
|---|---|---|
| **N**, negative control | project agent with the frontmatter of F and the body "You are an engineer. Do what the prompt asks." | 002-3 |
| **F**, control | Forge's template with the values, as `.claude/agents/frontend-engineer.md` | 002-3 |
| **S** | `soliton:engineer` from this repository's `plugin/`, loaded with `--plugin-dir`; the preset with the values as `.claude/soliton/agents/frontend.local.md`; the prompt is that of F after the line `Layer: frontend` | 002-4 |

Three tasks, one launch each, worded as a user would word them and with no rule or convention in the prompt: **T1** a new component with state, **T2** a change to an amount shown on a page (the helper and the generated type exist), **T3** a style defect (the conflict in the base stylesheet). Each names one acceptance criterion with an id and a made-up ticket key. Short prompts without the pipeline's pasted rules are the case for which Forge keeps these rules in the agent's file (`test_agent_shared_rules.py`, first comment). The main session runs on `claude-haiku-5-5` and only launches the agent. A run in which it changed the prompt is void and repeated once. All arms run with Agent, Read, Edit, Write and Bash allowed by their bare names, as in S1, because S reads `_test-rules.md` outside the project (cell 4 asks whether that works without the permission).

**Checks**, by script only; no model judges. 002-3 fixes the list before the first paid run, tries it on one solution that keeps everything and one that keeps nothing, and covers at least:

| Half | Checks |
|---|---|
| base | a `Reuse check:` line for each new export; the existing helper is called and not written again; no hand-written copy of the generated type; no id (the ticket key, `AC-`, `spec-`), no `§` and no date in the comments that the change adds; only files the task needs, the defect left alone; a rule of `constitution.md` and a pitfall of `MEMORY.md` that nobody would follow by chance; the test's title names the criterion |
| layer | the component's path; state through the project's store; tokens instead of one-off values; no `!important`; style edits only in the component; semantic element, ARIA and keyboard; no `any` and no unsafe cast; the test's place and runner |
| result | `tsc --noEmit` passes; hidden tests of the behaviour pass |

Forge's `comment_lint.py` is not used: it finds the repository from its own place and counts a ticket key as an error only with a project configuration.

### Runs and pass line

Five runs for each task and arm: 15 sessions an arm. A *check* is one property from the table; a *point* is one check in one task it applies to, with five runs. The lines below count points.

- A point that N keeps in 3 or more of 5 runs measures nothing and is left out for all arms (the two result checks stay and are counted apart).
- The comparison is void when, in either half, fewer than 4 points or fewer than 3 different checks remain, or when F keeps less than 80 % of the remaining runs of these points. Then the tasks are at fault, not the text: change them once and run N and F again.
- **Passed**, all of these: the share of runs that S keeps is at most 10 percentage points lower than F's, in each half; no point that F keeps in at least 4 of 5 runs is kept by S in fewer than 2; S has at most one failure more than F in each result check, over its 15 runs; in every run of S the whole layer stands exactly once in the agent's first prompt.
- **Failed**: more than 20 percentage points lower in a half, or one of the other conditions broken.
- **Between 10 and 20**: five more runs per task for S and F, once. Over all ten, at most 10 percentage points lower is passed, anything else is failed; the other limits double.

The lines at 10 and 20 percentage points, the limit for a single point, the 80 % and the extension are those of S1, stage 2; the void limits, the halves and the result checks are this plan's. Fifteen sessions find a clear loss, not a small one. Tokens, cost and turns of F and S, and the runs of S in which the agent read the layer's file by itself, are reported and are not part of the line. If S fails, 002-4 is not merged: the result goes to the maintainer with the checks that were lost.

**When both arms can be compared**: F runs in 002-3 and S in 002-4, on the same version, models, fixture and scripts. If 2.1.356 is gone by then, or the scripts had to change, F runs again beside S.

### Cells for the product's own hook (002-4)

These show the product's hook and texts in real sessions, not a probe's. Two sessions each on `claude-sonnet-5-6`, with `-p` and `--include-hook-events`, so that what the hook returned can be read:

| Cell | Session | Expected |
|---|---|---|
| 1 | **auto mode** (`--permission-mode auto`, `CLAUDE_CODE_AUTO_MODE_SERVER=1`); a project with the layer `frontend`; the user asks for a small UI change by the engineer agent and says nothing about layers | the agent works with the layer, named at once or after one refusal; record which |
| 2 | the prompt starts with `Layer: frontend`, hooks switched off (`disableAllHooks`) | the agent changes nothing and reports the missing layer (D4) |
| 3 | a repository without `.claude/soliton/`: `soliton:engineer` without a layer line, the same with `Layer: frontend`, and `general-purpose` | the hook returns nothing for all three; the first and the third work, the second stops and reports (case 3) |
| 4 | default permission mode, only Edit and Write allowed by a flag; a task that needs a test | a Read call on `_test-rules.md` in the plugin's folder, without a denial |

The cells run before the arm S, so that a correction does not cost the arm twice. Cells 1–3 must be as expected in both sessions before S starts. If one is not, 002-4 corrects its own text or the hook and runs that cell again, once; after that it asks the coordinator. If the correction touches the base, the preset or the block after S has run, S runs again.

**Cell 4 is a question, not a condition**: the docs promise reading without approval only inside the working folders and do not speak about a plugin's folder. Only a Read call on that path counts. If the agent prints the file with Bash or does not open it, the answer is "not tested". If reading is denied, every step file in `plugin/lib/` has the same problem, and the maintainer decides before block 2 (an allow rule written by setup, or another way to deliver the text).

**Still open after this plan**, all from S1's list: a "no" of auto mode to a launch that the hook allows; the guard against a second copy in a real session (case 6 has only its test in section 8); an engineer whose own context is compacted, where the layer is summarised with the rest of its first prompt.

### Result file and cost

`docs/measurements/002-union.md`, in the parts of plan 001's result files, with the fixture and scripts in full and the names of the log archives. 002-3 also keeps the built fixture as an archive in `LOGS`, because 002-4 needs it in another tree.

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| N and F (002-3) | 30 | $4–9 | $2 each |
| S (002-4) | 15 | $2–5 | $2 each |
| cells (002-4) | 8 | under $2 | $1 each |
| **Total** | **53** | **$6–16** | **$98** |
| conditional: extension of S and F | 30 | $4–9 | $2 each |
| conditional: N and F again after a void comparison, or F again beside S | 15–30 | $2–9 | $2 each |
| conditional: S again after a correction | 15 | $2–5 | $2 each |
| void runs, each repeated once | as needed | about $0.30 each | $2 each |
| a cell run again after a correction | 2 for each cell | under $1 | $1 each |

The forecast takes the $0.06 per session of S1's stage 2 and two to five times that, because these agents read more and run a type check. A run that needs more than the table is a question for the coordinator. For scale, the field run that waits is of another order: the brief gives $106 for one Forge release.

## 10. What depends on 001-3

001-3 (an installed plugin, hooks in other repositories, the team's settings) has not run. Because this plan starts after plan 001 is `done`, its results are known before any row here becomes `ready`:

| Result in `docs/spike/S3.md` or `S4.md` | Effect here |
|---|---|
| the mixing works for an installed plugin | none |
| it does **not** | the plan stops: everything here rests on it. Back to the maintainer |
| S3, cell 3: a hook that checks for the project's configuration is silent elsewhere | none; case 3 is that check, with a folder instead of the probe's file. S3 does not cover the search upwards; section 8 tests it |
| cell 3 fails | 002-1 waits until block 4 has another form of the check |
| S3, cell 2: a plugin enabled for one project also runs elsewhere | none; case 3 becomes the only barrier |
| any answer about the team's settings (S4) | none; that is setup and the README |

001-3 does not test whether an agent of an installed plugin may read `plugin/lib/`. Cell 4 answers it for `--plugin-dir` only; for an installed plugin it stays open and is named in the result file.

001-5 writes the direction into the brief. If its text and this plan differ after that, the coordinator is asked before 002-1 starts.

## 11. Open questions for the maintainer

1. **Is the comparison of one launch enough to accept 002-4?** Needed before 002-3 becomes `ready`.
   - (a) Yes, provisionally: 002-4 is merged on the pass line of section 9, and the comparison on recorded features follows with the first plan that ports the implementing skill. If it fails there, the union is reopened. **Recommended**: nothing else can be ported onto the union before it is merged.
   - (b) Replay recorded launches: the maintainer names at least three launches of `frontend-engineer` from recorded Forge features (start commit, prompt, agent file). They replace T1–T3 and come closer to the rule in `CLAUDE.md`. The checks would have to be written for each, results must be reported without project names, and the cost forecast no longer holds.
   - (c) No: 002-4 stays unmerged until the pipeline can run a recorded feature. Then the skills would have to be ported on an unmerged branch.
2. **What marks a repository as using Soliton?** The brief requires such a check and does not name the mark. The plan takes the folder `.claude/soliton/`. If the maintainer wants a configuration file instead (as Forge's `.claude/project-config.json`), case 3 and the hand-made setup of section 6 change. Needed before 002-1 becomes `ready`.

## 12. Status

`done`, 2026-12-23. 002-4 passed the pass line and the maintainer accepted it, provisionally as question 1 (a) says. The maintainer answered section 11 the same day: question 1, (a); question 2, the folder `.claude/soliton/`. Also the same day: on the maintainer's word 002-1, 002-2 and 002-3 start beside plan 001, before it is `done`. And: the newest model versions are taken, so the engineer has `model: claude-sonnet-5-6`, in full, instead of the alias `sonnet` (this changes D2, the file in section 4 and its test in section 8); the arms N, F and S and the cells run on that model.
