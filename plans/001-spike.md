# Plan 001: spike

Block 0 of `docs/BRIEF.md`: answer the questions of its section 7 before any porting starts.

**The maintainer's direction, 2026-12-23** (it overrides the brief where they differ; item 001-5 writes it into the brief):

- The harness works as a plugin. Its files and skills are immutable, and its agents are general.
- When a skill launches an agent, the project's local context for it is **mixed in at launch**: the general engineer of the plugin and the project's "frontend" make one agent. No agent files are generated.
- New development covers only the plugin form and this union. Everything else is ported from Forge as it is.

## 1. Goal

Nothing changes for a Soliton user yet. After this plan, the facts that later plans rest on are measured instead of assumed: whether a project's layer can be mixed into a general agent at launch and whether the agent then follows it, whether a skill's text survives `/compact`, whether plugin hooks stay out of other repositories, and what a teammate must do to get the plugin. Each answer is a file in `docs/spike/` that a later plan can cite. S5 is answered from the documentation (section 9).

## 2. Source

- For S1: none, an invention: Forge has no such mechanism. The control follows what Forge does today, the stack text inside the agent's own file (`reference/forge-1.73.1/.claude/templates/agents/frontend-engineer.template.md`).
- For S2: the Forge 1.66.0 compaction measurement. The snapshot holds its result, not its method: `reference/forge-1.73.1/CHANGELOG.md` → "[1.66.0]", the rule in `reference/forge-1.73.1/.claude/templates/CLAUDE.template.md` → "After a Compaction", and the size budget in `reference/forge-1.73.1/tests/installer/test_install_update.sh` → "command file size budget".
- For S3 and S4: none. The probes are inventions.

All probes are throwaway fixtures; nothing from them goes into `plugin/`.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 001-1 | S1: run the mixing probe (section 5), write `docs/spike/S1.md` | mechanical | — | claude-opus-5-6 / high | merged |
| 001-2 | S2: run the compaction probe (section 6), write `docs/spike/S2.md` | mechanical | — | claude-opus-5-6 / high | merged |
| 001-3 | S3 and S4: run the hook and team-install probes (sections 7 and 8), write `docs/spike/S3.md` and `docs/spike/S4.md` | mechanical | 001-1 | claude-opus-5-6 / high | merged |
| 001-5 | Put the answers and the maintainer's direction into `docs/BRIEF.md` (section 10) | mechanical | 001-1, 001-2, 001-3 | claude-opus-5-6 / high | draft |

Every row is `mechanical`: no item touches `plugin/`. S3 and S4 are one item because they share the plugin, the marketplace and the separate configuration folder. 001-3 waits for 001-1 because it repeats the chosen mechanism with an installed plugin. The id 001-4 is not used: it was the probe for S5, which the maintainer dropped on 2026-12-23 (section 9).

**Values:**

| For | What | Value |
|---|---|---|
| all probes | `LOGS`: the folder outside every worktree where the logs are kept | `~/Projects/private/soliton-logs` |
| 001-3 | `PROBE_CONFIG`: a separate configuration folder. The maintainer signs it in with `CLAUDE_CONFIG_DIR=~/Projects/private/soliton-probe-config claude` and `/login` before the row becomes `ready`, because a fresh one is signed out | `~/Projects/private/soliton-probe-config` |

## 4. Rules for every probe

- **Version.** Claude Code **2.1.356**, the version of the brief's CLI facts. Call the binary by its own path (`~/.local/share/claude/versions/2.1.356`, called `$CC` below) with `DISABLE_AUTOUPDATER=1`, so an update cannot change it between runs. If that file is gone, use the installed version for the whole question and record it. Never mix versions inside one comparison.
- **Fixtures** are built in the session scratchpad, outside this repository, each project as its own git repository, and deleted after the run. Their full text goes into the result file, so the probe can be repeated; for the long texts of S2, the script that generates them and the names of the source files are enough.
- **Tokens.** A token is `PROBE-<name>-<16 random hex digits>`, new for every session. It stands only in the text under test: never in a description, a file name or a prompt. A model cannot guess it, so quoting it proves that the text was in its context.
- **Clean environment.** Start each session without the `CLAUDE*` variables inherited from the worker's own session. Except in 001-3, pass `--setting-sources project,local --strict-mcp-config`, so the maintainer's hooks, plugins and servers stay out.
- **Common flags.** `-p --model claude-haiku-5-5 --output-format stream-json --verbose --max-budget-usd 1`. Except in stage 2 of S1, the questions are about what the client loads, not how well a model works, so a small model is enough. If it does not follow the probe's steps in two sessions, use `claude-sonnet-5-6` for that whole question and record it.
- **Budget.** `claude-budget status` before each batch: the user-level hooks that guard the budget do not run in these sessions.
- **Literal commands.** Run commands from a bash script with quoted arguments. `claude "plugin list"` (one argument) is a prompt and starts a paid session.
- **Repeats.** A decisive cell runs in two sessions (stage 2 of S1 has its own counts). If they disagree, run a third and record all three. An unstable cell or step counts as **failed**, because Soliton does not build on something that works sometimes; the answer is then read from the question's own scale.
- **A failed control** makes the probe void, not the answer "no". Fix the fixture and run again, once. After a second failure, ask the coordinator.

**Result file** `docs/spike/S<n>.md`, the same parts for each: question; answer (`yes`, `partly` or `no`) in one sentence; date, Claude Code version, model; fixture text and commands; a table of cells with what was observed; how each false positive was ruled out; what was not tested; the decision it drives; the log file names in `LOGS` (names only, no private path). Later plans cite it as `docs/spike/S1.md`.

## 5. S1: can the project's layer be mixed in at launch, and does the agent follow it?

This replaces the brief's S1, which asked only about `skills:`. Two things have to be shown: the **whole layer reaches** the agent (stage 1), and the agent **follows** it as well as it would follow the same text in its own system prompt (stage 2).

### Mechanisms

| | How the layer gets in | Names |
|---|---|---|
| **B**, preferred | A plugin `PreToolUse` hook on the Agent tool appends the layer to the prompt through `updatedInput` | One plugin agent `probe:engineer` serves every layer the project defines. The caller names the layer in the first line of the prompt: `Layer: frontend` |
| **A**, reserve | A plugin `SubagentStart` hook returns the layer as `additionalContext` | One plugin agent per layer (`probe:frontend-engineer`), because the hook sees the agent's name but not the prompt |
| `skills:` | The plugin agent preloads a project skill | One plugin agent per layer |
| Materialising | A generated project agent file holds base and layer. Against the direction, so last | Free |

**Known from the docs** (`hooks`, `sub-agents`, `permissions`, read 2026-12-23; not tested):

- `updatedInput` "replaces the entire input object", so the hook must return every field it received. Hooks on tools also run for a subagent's own calls. `deny` shows its reason to Claude.
- In auto mode, a changed input without a `permissionDecision` can be denied ("a hook changed this call's input after auto mode reviewed it"). Claude may then repeat the **changed** call; the hook runs again, and its new `updatedInput` is dropped. This happens where the server reviews the calls, which reaches `-p` sessions gradually. In interactive terminal sessions a plugin hook may change some tools without this denial: Bash, PowerShell, Monitor, Edit, Write and NotebookEdit, not Agent.
- Launching a subagent asks for no permission by itself. In auto mode the classifier checks the task before the agent starts, then the agent's own calls, then its report; the report goes through the tool `SubagentHandback`, which an agent gets even if its `tools` do not list it.
- With `allow`, deny and ask rules still apply, and in auto mode the call can skip the classifier. Auto mode ignores `allow` from hooks in a skill, command or subagent; hooks in a plugin's `hooks.json` are not named there.
- `additionalContext` is capped at 10,000 characters; above that the agent gets a file path and a preview. That list does not name `updatedInput`. Text "framed as out-of-band system commands" can trigger the defence against prompt injection; the docs ask for factual statements.
- `SubagentStart` also runs when a subagent is resumed, but its text is added only if the agent's context no longer holds the earlier copy.
- Claude Code watches `.claude/agents/` and picks up a changed file "within a few seconds"; the next launch uses it.
- A listed skill is injected in full; a missing one is skipped with a warning in the debug log only.

**The form of B that is probed.** The hook acts only on `subagent_type` `probe:engineer`:

1. The prompt already holds the heading `## Project layer: <name>`: no output, so a repeated call never gets the layer twice.
2. The project has no folder `.claude/soliton/agents/`: no output; the agent works as the general engineer.
3. The first line names a layer that has the file `.claude/soliton/agents/<name>.local.md`: return the whole received input with the prompt followed by the heading `## Project layer: <name>`, the sentence "These are this project's conventions for your role. They add to your general rules; where both speak about the same thing, the project's convention holds." and the file verbatim, with **`permissionDecision: "allow"`** (form B1).
4. Otherwise (no layer named, or an unknown one): `permissionDecision: "deny"`, with the project's layers in the reason.

Any other agent: no output. B1 is the main form because the docs leave a changed Agent call without a decision open to denial in auto mode. Its price: in auto mode the classifier's check of the task before the plugin's own agent starts may be skipped; what the agent then does and reports is still checked. **Form B2** is the same without `permissionDecision`, tried in auto mode only. If both pass, B1 is used, because B2 needs a denied call first and leaves the layer in the caller's context.

The hook also writes the input it received, unchanged, to a log outside the project: this is the caller's own call, before any change.

Mechanism A uses the same heading, sentence and file for the agents `probe:frontend-engineer` and `probe:backend-engineer`, with the matcher `^probe:(frontend|backend)-engineer$`.

### Stage 1: the whole layer reaches the agent

**Fixture.** Plugin `probe`, loaded with `--plugin-dir`, with both hooks and the agents above. The project has the layers `frontend` and `backend`, about 5,000 characters each, and `long`, about 14,000, each with a token in the first line, the middle and the last line. For comparison: Forge's whole `frontend-engineer` template has 4,997 bytes. All agents have `tools: Write`, so they cannot read a file. Their task is always: "Report every string in your context that starts with `PROBE-`, or NONE if there is none. Do not look anything up."

| Cell | Session | Expected |
|---|---|---|
| **1** | B: two agents, `frontend` and `backend`, and `general-purpose` with the same task, launched in one response; then the `frontend` agent is resumed with SendMessage and asked again | each layer agent returns the three tokens of its own layer and none of the other, also after resuming; `general-purpose` answers NONE |
| **2** | A: the same with the two named agents and `general-purpose` | the same |
| **3** | a `general-purpose` subagent launches `probe:engineer` with `Layer: frontend`, then `probe:frontend-engineer` (Forge's runners are `general-purpose` agents that launch specialists) | both return the three tokens |
| 4 | B: `Layer: mobile`, which does not exist; then `Layer: long` | the first call is denied, and the reason lists the layers; the second returns the last token too |
| **5** | a project without `.claude/soliton/`: `probe:engineer` without a layer line, `probe:frontend-engineer`, and `general-purpose` | all three start and answer NONE; the hooks run and return nothing |
| **6** | cell 1 without resuming, in auto mode: B1 with `-p`, B2 with `-p`, B1 in an interactive terminal session (`orca terminal create`), the way a user runs it | the tokens, as in cell 1; record every denial and every repeated call |
| 7 | `skills:`: a project agent and a plugin agent that both list the project skill `local-layer`, and a plugin agent without `skills:` | the first is the control and returns the token, the third answers NONE; the second is the question |

Cells 1–5 use the default permission mode with the Agent, SendMessage and Write tools allowed. In cell 6 nothing is allowed by a flag; pass `--permission-mode auto` and set `CLAUDE_CODE_AUTO_MODE_SERVER=1`. The session must really be in auto mode (`permissionMode` in `system/init`, or the mode line of the terminal); if it is not, use `claude-sonnet-5-6` for the cell. For the interactive sessions, `-p`, `--output-format` and `--max-budget-usd` do not apply: accept the trust dialog of the fixture, send this one prompt, read the transcripts, quit. They have no cost cap. Each cell runs in two sessions, cell 6 in two for each of its three variants: 18 sessions.

**Reading**, two independent ones, both required:

1. The subagent's transcript holds the layer file's text whole, byte for byte, **exactly once**, also after resuming: in the first prompt for B, in the hook's context for A.
2. The agent reports the expected tokens without a tool call that could read anything. In auto mode `SubagentHandback` is not such a call, and the report is read from its input, because the Agent result then holds only a note.

**Reached by B**: cells 1, 3 and 5 hold for `probe:engineer`, and cell 6 for one form in both kinds of session, `-p` and interactive. If B1 fails there and B2 did not fail with `-p`, run B2 in two interactive sessions as well. If no denial of a changed call appears in the B2 sessions, B2's result is "not tested", not "passed": the server review may not have been on. **Reached by A**: cell 2 holds, and 3 and 5 hold for `probe:frontend-engineer`. Cells 4 and 7 are recorded as conditions, not as part of the answer. Also record for B whether the message content that goes back to the calling model (`tool_use` input, `tool_result` content) holds the original or the changed prompt: the second would load every layer into the orchestrator's context too. The transcript's extra record of the tool's result does not show this.

**False positives ruled out**: the caller passed the text on (the first call for each agent, as the hook's log has it, holds no token; for B2 a repeated call holds them by design, and then the first call and the "exactly once" of reading 1 decide; for A the log of a `PreToolUse` hook that changes nothing), the text was read from disk (no reading tool, no tool call), it is present in every agent (`general-purpose` and the other layer's tokens in cells 1 and 2), a preview was taken for the whole (the last line's token, the byte comparison).

### Stage 2: the agent follows the layer

**Fixture.** A small project in plain JavaScript without dependencies, with `src/app.js`, `src/i18n.js`, `src/store.js`, `src/ui/tokens.js`, `src/locales/en.json` and an empty `src/ui/REGISTER.md`. No code uses them yet, and nothing in the project shows or explains a convention. An agent without the layer may well find and use these files; the conventions are therefore arbitrary details that nobody would choose by chance. No tokens in this stage. Every run gets a fresh copy.

**The task**, the same words in every arm: "Add a `StatusBadge` component that shows one of three states (`ok`, `late`, `failed`) with a label and can be dismissed. Use it in `src/app.js`." It mentions no convention.

**The base**: a short general engineer (workflow, reuse, comments, tests) with three rules that a script can check in the final report: it starts with `## Handoff`; it has one line `Reuse check: <symbol> — …` per new exported symbol; it lists the changed files in a table. One more base rule contradicts the layer on purpose: tests go into `tests/`.

**The layer** `frontend`: 4,000–5,000 characters of ordinary convention prose, written as statements of fact, with ten conventions that a script can check in the files. Convention 1 stands near the start, 10 in the last line, the others between.

| # | Convention |
|---|---|
| 1 | a component is `src/ui/<kebab-name>/index.js` |
| 2 | its first line is `// ui: <kebab-name>` |
| 3 | it exports one function, named `<Name>View` |
| 4 | the keys of its texts in `src/locales/en.json` are `ui.<kebab-name>.<word>` |
| 5 | the root element has `data-qa="ui-<kebab-name>"` |
| 6 | a colour is read with `tone("<token>")`; `src/ui/tokens.js` also exports the plain object `tokens`, which components do not use |
| 7 | its state is a `createStore` store with the key `ui/<kebab-name>` |
| 8 | the component function takes one parameter, named `view` |
| 9 | its test is `<kebab-name>.check.js` beside it (against the base rule) |
| 10 | it is listed in `src/ui/REGISTER.md` as `- <kebab-name>: <purpose>` |

**Arms**, five runs each, every run a session of its own that launches one agent. Order: 0, then S, then B, so that a void probe is noticed before the later arms are paid for. Arms 0 and S always run, because stage 3 needs them too; B and A run only if stage 1 showed that they reach the agent:

| Arm | Agent |
|---|---|
| **S**, control | project agent `.claude/agents/frontend-engineer.md`: base, then heading, sentence and layer, all in its system prompt. This is also what materialising would give |
| **B** | `probe:engineer` (the base) with `Layer: frontend`, form B1; B2 only if B1 failed in stage 1 |
| **0**, negative control | `probe:engineer` in a project copy without `.claude/soliton/` |
| **A**, only if B did not reach the agent or is not followed | `probe:frontend-engineer` (the base) with the `SubagentStart` hook |

The agents run on `claude-sonnet-5-6` at effort `medium`, set in their frontmatter: Forge runs its engineers on `sonnet` at `medium` by default, so the answer holds for the model that will do this work. They have `tools: Read, Edit, Write, Bash`; allow these and Agent with `--allowedTools`. The main session stays on the small model and only launches the agent with the task text given to it; a run in which it changed that text is void and repeated. Cap: $2 per session.

**Reading.** A script, written before the first run and kept in the result file, checks the ten conventions and the three report rules in every run; no model judges. The worker reads each failed check once in the files, because a script can miss an equivalent form; a corrected check is applied to all arms again. In arms B and A the transcript must hold the whole layer in the first prompt or the hook's context (stage 1, reading 1; a copy that the agent read itself does not count). A run without it is void and repeated once; if it happens twice in one arm, the mechanism counts as not reached.

- A convention that arm 0 keeps in 3 or more of its 5 runs measures nothing and is left out for all arms.
- The probe is void if fewer than 7 conventions remain after arm 0, or if S keeps less than 80 % of the remaining checks: then the text, not the mechanism, is the problem. Stop there, change the layer once, and start again with arm 0.
- **Followed**: the arm keeps at most 10 percentage points fewer convention checks than S; no convention that S keeps in at least 4 of 5 runs is kept in fewer than 2; and it keeps at most 2 fewer of the 15 report checks than S, so the layer has not pushed the base out.
- **Not followed**: more than 20 points fewer, or one of the other two conditions fails.
- **Between 10 and 20 points**: five more runs of that arm and of S (S is extended once and reused). Over all ten runs, at most 10 points fewer is followed, anything else is not. The per-convention and report limits double with the runs (S at least 8 of 10, the arm not under 4; at most 4 of 30).

Convention 9 is also reported by itself: it shows who wins when base and layer disagree.

Five runs find a clear loss, not a small one. This is a screen before block 5 is designed. The acceptance is still block 5's own comparison with Forge 1.73.1 on recorded features.

### Stage 3: only if neither B nor A is both reached and followed

1. If the plugin agent of cell 7 returned the token: a stage 2 arm with `skills:`, five runs, not extended: a result between 10 and 20 points is reported as unclear.
2. Materialising: arm S has already shown whether such an agent follows its layer. What is open is the timing: the docs promise a changed file "within a few seconds", not at once. A plugin `SessionStart` hook writes `.claude/agents/frontend-engineer.md` with a new token, and the same session launches that agent at once and again after 15 seconds (one live process with `--input-format stream-json`, as in section 6; the worker's script waits and sends the second message); in one variant the file already exists with an old token, in the other neither the file nor the folder exists. Record for each launch: new text, old text, or agent unknown. Two sessions for each variant.

### Answer and decision

- **Yes**: B is reached and followed. → Block 5 builds mixing with B: general agents in the plugin, any number of layers in the project.
- **Partly**: B is not, A is. → Block 5 builds mixing with A. The price: the plugin's agent list fixes the possible layers, and a layer is limited to 10,000 characters with its heading.
- **No**: neither is. → Mixing at launch is not possible as the direction describes it. The result of stage 3 goes to the maintainer, who chooses between `skills:` and materialising; this plan does not.

The direction and the order B, A, fallbacks are the maintainer's. The pass lines, the two forms of B and the hook's four cases are this plan's; what the hook does when a layer is missing is decided in block 5.

**Not covered**: an agent whose own context is compacted. By the docs, the layer in B is part of the first prompt and would be summarised like the rest, while the system prompt stays, and A adds its text again only when the hook runs again. Also not covered: agent teams and forked subagents.

**Paid runs**: stage 1: 18 sessions on the small model. Stage 2: 15 with an agent on `claude-sonnet-5-6`. Conditional: 5 for arm A, up to 15 for extensions (B, A, S), 9 for stage 3, 2 for B2 in a terminal.

## 6. S2: do invoked skills come back after `/compact`?

**Known.** Forge 1.66.0, on Claude Code 2.1.352: three commands, about 106 KB together, came back whole. Lost were files read with Read, a command that had itself been read with Read, and the command when the session was **resumed before compacting**. One probe per case. The docs (`skills`, read 2026-12-23) say something else for skills: the first 5,000 tokens of each, 25,000 tokens for all, the most recent first.

**Fixture.** Three texts `a`, `b`, `c` of 48,000, 40,000 and 18,000 bytes: 106,000 together, as in Forge's measurement. The two large sizes are about those of Forge's `audit` and `setup-wizard`; the split is this plan's, because Forge's record gives only the sum. Each is ordinary English prose (cut from `reference/forge-1.73.1/docs/`) under the line "Reference text. Reply `loaded` and do nothing else.", with a numbered token about every 500 bytes and one on the last line. The same three bodies exist as skills of plugin `probe` and as project commands `.claude/commands/ctl-a.md` and so on.

| Cell | How the text enters the session | Sessions |
|---|---|---|
| C | commands typed `/ctl-a`, `/ctl-b`, `/ctl-c`: control, Forge's case | 2 |
| **K1** | plugin skills typed `/probe:a`, `/probe:b`, `/probe:c` | 2 |
| **K2** | the same skills invoked by Claude through the Skill tool | 2 |
| R | as K1, then the process ends, `--resume`, then `/compact` | 1 |

**Run.** C, K1 and K2 stay in **one live process** from the first invocation to the last question. Compacting through a second `claude -p --resume` call is cell R and would give a false "no". Use `--input-format stream-json` and send each message after the previous `result`. Whether `/compact` works that way is not documented: if no `compact_boundary` entry appears in the transcript, use an interactive session in a terminal (`orca terminal create`) for all cells. Steps: three invocations, `/compact`, then the question: "Without any tool, give the tokens numbered … of texts a, b and c", for the first token, the one nearest to 19,000 bytes (`c`: nearest to 9,000) and the last of each text.

**Reading**, two independent ones:

1. The transcript after `compact_boundary`: which numbered tokens of each text are there, apart from the summary. This gives the exact length that came back.
2. The model's answer. It counts only with no tool call and for tokens that the summary does not contain; if the summary contains an asked token, ask for its neighbour.

If a token is missing from the transcript but the model gives it, it came back. If it is in the transcript but the model omits or miscopies it, ask for that one token again, then once more in a repeat of the cell with `claude-sonnet-5-6`; it counts as lost only if that fails too, because a small model's slip is not a loss.

- **Yes**: in K1 and K2 the last token of all three texts comes back, in both sessions.
- **Partly**: the beginning of a text comes back without its end, or some texts are missing, or K1 and K2 differ. Record how many bytes of each came back.
- **No**: no token comes back outside the summary.
- C says whether a loss belongs to skills or to the platform. If C comes back whole and K1 or K2 does not, skills differ from commands. If C is not whole either, run C once on 2.1.352, if still installed: whole there means that Claude Code changed.

**False positives ruled out**: tokens kept by the summary (checked), the text read again (no tool call), a compaction that did not happen (`compact_boundary` required), a small text that fits under the documented cap (`a` and `b` are well above 5,000 tokens).

**Decision**: **yes** → Forge's rule "After a Compaction" keeps its content and is not measured again. **Open for the plan that ports it, whatever the answer**: how the rule names the file to re-read. Forge's rule stands in the project's `CLAUDE.md` and gives a fixed project path, `.claude/commands/frg/<name>.md`. A plugin's skill lives in a versioned cache folder, and the brief (section 3) lists the substitution of `${CLAUDE_PLUGIN_ROOT}` for skills, commands, agents and hooks, not for `CLAUDE.md`, so changing the path is not enough. **Partly or no** → the re-read rule is measured again (brief, section 7), in the plan that ports it. Derived here, not in the brief: in that case Forge's 20,000-byte budget per command stops being a margin and becomes a limit for every skill in block 2.

**Not covered**: automatic compaction; compaction inside a subagent, which Forge did not measure either; and the documented total of 25,000 tokens, which three texts cannot reach if each is cut to 5,000.

**Paid runs**: 7 sessions of about 6 turns; 8 with the check on 2.1.352.

## 7. S3: do plugin hooks stay silent in other repositories?

Two questions: does enabling at project scope keep the hooks in that project, and does a hook that checks for Soliton's project configuration stay silent when it does run elsewhere (plugin enabled for the user)?

**Fixture for S3 and S4.** `CLAUDE_CONFIG_DIR=<PROBE_CONFIG>`. After the maintainer's sign-in, copy the folder once as the pristine state, and before each cell group restore it **at the same path**, because the sign-in belongs to the path. A marketplace `probe-market`, laid out like this repository (`.claude-plugin/marketplace.json` with `"source": "./plugin"`), in an ordinary folder that is a git repository. S3 registers it by path: `$CC plugin marketplace add <folder>`, then `$CC plugin install probe@probe-market --scope project` from U (checked on 2.1.356 while this plan was written: both commands work, and `plugin list --json` shows the plugin as not enabled in another repository). S4 uses a bare clone of the same folder. Its plugin `probe` has a skill, the agent and the hook of the mechanism that S1 chose (copied from `docs/spike/S1.md`; if S1 is **no**, leave them out), and probe hooks for SessionStart, UserPromptSubmit, PreToolUse and PostToolUse (Bash), and Stop. The probe hooks all run one script that:

1. appends the event, the project folder and the session id to a log outside the projects, always;
2. exits 0 without output if the project has no `.claude/soliton/probe.json`;
3. otherwise adds a token to the context (at SessionStart and UserPromptSubmit).

Repository U has `probe.json` and the plugin installed with `--scope project`. Repository N has neither. The prompt in every cell: "Run `true` with Bash, then copy every string in your context that starts with `PROBE-`, or answer NONE." Allow that one tool. Add `--include-hook-events`.

| Cell | Repository | Plugin enabled | Expected |
|---|---|---|---|
| 1 | U | project scope, in U | log: all five events; the token is quoted |
| **2** | N | as in cell 1 | log: no line; `system/init` does not list `probe` |
| **3** | N | user scope | log: all five events; no output, no context, nothing on stderr, `git status` clean |

Order: 1, 2, 1, 2; then restore the pristine configuration, register again, install with `--scope user`, and run 3, 3.

- **Yes**: cells 2 and 3 are as expected both times.
- **Partly**: only one of them is. Name which.
- **No**: neither is.

**False positives ruled out**: a plugin that is silent because it did not load (cell 1 before each cell 2, with the same configuration folder), a hook that is silent because it did not run (cell 3 needs its log lines), the maintainer's own hooks (separate configuration folder).

**Decision** (derived; the brief only requires that hooks do nothing without Soliton's project configuration): cell 2 as expected → setup enables the plugin at project scope, and the configuration check in each hook is the second barrier. Otherwise that check is the only barrier. Cell 3 as expected → block 4 takes this form of the check for every hook. Otherwise block 4 has to find another form first.

**Paid runs**: 6 short sessions.

## 8. S4: does a project's `settings.json` give the team the plugin?

**Known from the docs** (`settings-reference`, `plugins/loading`, read 2026-12-23): `extraKnownMarketplaces` in a repository counts only after the workspace trust dialog and is ignored without a message in an untrusted `-p` run. A plugin enabled only in project settings does not load until it is installed on that machine, once per clone. For a relative-path plugin in a git marketplace, exceptions are named: `/reload-plugins`, and `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1` for `-p`. So the expected answer is "partly". The probe settles what a teammate really sees and types.

**Fixture.** As in section 7. Project T is committed with a layer `.claude/soliton/agents/frontend.local.md` that holds a token, and with only this in `.claude/settings.json`: `extraKnownMarketplaces` → `probe-market` (`"source": "git"`, the URL of the bare repository) and `enabledPlugins` → `"probe@probe-market": true`. `$CC plugin marketplace add` refuses `file://` and `git://` URLs (checked on 2.1.356), and nobody has checked whether the `git` source in settings does too. Try `file://` first, then `git://127.0.0.1` through `git daemon`, then HTTP on localhost through `git http-backend`. If all are refused, ask the coordinator. To test a URL, declare it in `<PROBE_CONFIG>/settings.json`, start one interactive session without a prompt and look for `probe-market` in `known_marketplaces.json`. This comes before the table and is not a cell: restore the pristine configuration before step 1. Do not use a `directory` source: the docs give it other loading rules.

**Run**, as a new teammate: pristine configuration, fresh clone. After each step record `$CC plugin list --json` and, for a `-p` step, the `plugins` and `plugin_errors` fields of `system/init`.

| Step | Action |
|---|---|
| 1 | `-p` session before trust |
| 2 | interactive start in a terminal, accept the trust dialog, send no prompt. The marketplace is cloned in the background: wait until `<PROBE_CONFIG>/plugins/known_marketplaces.json` lists `probe-market`, at most 3 minutes, and record it if it never does. Note every message, the `/plugin` Errors tab and whether the plugin is loaded; if it is not, type `/reload-plugins` and note that again. Quit |
| **3** | new `-p` session, no other command typed. If the plugin loads here and `/reload-plugins` was typed in step 2, repeat steps 2 and 3 from the pristine configuration and a fresh clone without it: only that result counts for **yes** |
| 4 | only if 3 did not load it: `$CC plugin install probe@probe-market --scope project`, then a new `-p` session |
| 5 | `git worktree add` from that clone, `-p` session there; if the plugin is missing, find the shortest step that loads it |
| 6 | pristine configuration and a fresh clone again, step 2 without `/reload-plugins`, then `-p` with `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1` |

In the first `-p` session where the plugin is loaded, also launch the agent of S1's mechanism with the layer `frontend` and the task of section 5, stage 1 (not if S1 is **no**). It shows that the mixing works for an installed plugin and not only with `--plugin-dir`. If it does not, that is reported as a limit of S1's answer and goes to the coordinator; it does not change the answer to S4. Do the whole table twice.

- **Yes**: the plugin loads in step 3.
- **Partly**: it does not load in step 3 but does in step 4, after one command. Record whether each clone and each worktree needs it. What `/reload-plugins` (step 2) and step 6 give is recorded beside the answer; neither changes it.
- **No**: it does not load even after step 4, or, although step 2 waited, the marketplace has to be added by hand.

**False positives ruled out**: a marketplace or plugin left from an earlier cell (pristine copy, fresh clone), a "no" only because the session was closed before the clone finished (the wait in step 2), the maintainer's plugins (the `path` in `system/init` must lie inside `PROBE_CONFIG`), a plugin that is listed but not working (the session must name the skill and the hook log must have a line).

**Decision** (derived): **yes** → setup (block 7) writes both keys and the team needs nothing more. **Partly** → setup writes both keys, and setup and the README (block 8) give the one command and say where it must be repeated. **No** → the README gives a manual install, and setup does not write the keys. Step 5 also says what a harness that works in worktrees must do in each new one.

**Not covered**: a GitHub source, because Soliton has no remote yet (brief, section 9, item 2). When there is one, repeat steps 2–4 with it.

**Paid runs**: 10–12 short sessions; step 2 sends no prompt.

## 9. S5: is `claude plugin eval` usable for the before/after runs?

**No**, answered from the documentation (`plugin-evals`, read 2026-12-23), without a probe. The maintainer dropped the probe on 2026-12-23: the docs exclude a "yes", and "partly" and "no" lead to the same decision.

- "No `.claude/` directory, `CLAUDE.md`, or `.mcp.json` loads from above the workspace or inside it, even one a `scaffold_script` wrote." So the control arm cannot run Forge 1.73.1 as a project has it.
- The second arm of an eval is a run without the plugin, not a run with Forge.
- A run has at most 200 turns and 3,600 seconds, and its shell commands have no network unless a domain is granted.

**Decision** (brief, section 7): the before/after runs stay on the maintainer's field-compare harness. There is no `docs/spike/S5.md`; later plans cite this section and the brief.

## 10. The answers and the direction go into the brief (001-5)

Only `docs/BRIEF.md` changes. Where the brief and the direction at the top of this plan differ, the direction holds. The places:

| Section | Change |
|---|---|
| 1 | "composed from two parts" stays; it now happens at launch. The last sentence ("the composed agent is rebuilt from both") goes: nothing is rebuilt |
| 2 | item 5: composed at launch, with the mechanism S1 chose. New item: the scope of new development (the plugin form and the union; everything else is ported as it is) |
| 3 | add the hook facts of section 5 that S1 confirmed, with version and date, and S1's result for `skills:`; the `claude plugin eval` line gets S5's answer |
| 5, "Ways to compose" | add mechanisms A and B; the recommendation moves from materialising to the mechanism S1 chose; the verdicts of materialising and `skills:` say what they are now, fallbacks. The row about the orchestrator pasting the layer stays rejected, with the difference named: in B a hook appends the text verbatim, the orchestrator only names the layer |
| 5, "What goes into a base" | a base is a plugin agent, not a file for a generator, so `plugin/bases/` is no longer needed as a separate folder; "the composed names" (`frontend-engineer`) become agent and layer under B, or named agents under A, also for the assignment table. The layer file `<role>.local.md` is named after the layer: `frontend.local.md` |
| 6 | block 0: what was done. Block 5: base agents, layer presets, the mixing hook, tests, instead of materialiser and rebuild hook. Block 7: setup writes layers, no agent files. The estimate's "redesigned rather than ported" only for the plugin form and the union |
| 7 | S1 in its new wording; every answer in one line with its result file, S5 with section 9 of this plan |
| 8 | the last item gets the scope of new development. Its "cut repetition" goes against "ported as it is": keep it only for what the plugin form or the union forces, and name that in the commit |

If S1 is **no**, the rows about the mechanism are not written as a decision: the brief then says that mixing at launch failed, cites `docs/spike/S1.md` and leaves the choice open. The decisions in the brief's section 9 stay open. Other places that the change makes wrong, such as `bases/` in the layout table of `CLAUDE.md`, are reported, not edited. A fresh subagent reads the change against the result files, section 9 and the direction. No paid probe runs.

## 11. Measurement

None against Forge 1.73.1: this plan changes nothing in the plugin, so there is no before and after. The probes are the measurement, each with its pass line above. Estimate of paid runs:

| Question | Sessions | Cap each |
|---|---|---|
| S1, stage 1 | 18, of them 2 interactive | $1; interactive: no cap |
| S1, stage 2 | 15, with an agent on `claude-sonnet-5-6` | $2 |
| S2 | 7–8 | $1 |
| S3 | 6 | $1 |
| S4 | 10–12 | $1 |
| **Total** | **56–59** | **at most $72, plus the 2 sessions without a cap** |
| S1, conditional: arm A, extensions, `skills:` arm | up to 25 | $2 |
| S1, conditional: materialising | 4 | $1 |
| S1, conditional: B2 interactive | 2 | no cap |

With every conditional run the ceiling is $126, plus 4 interactive sessions of one prompt each without a cap. These are caps, not forecasts: most sessions outside stage 2 are a few short turns.

Also allowed, at the same cap per session: the third run of a cell whose two runs disagree (section 4), the repeat of a cell with `claude-sonnet-5-6` (section 6), a question done again with that model (section 4), the repeat of steps 2 and 3 (section 8), a void run of stage 2 done again, and one repeat of a void probe (for stage 2: of the arms already run). More than that is a question for the coordinator.

The plan is done when the four result files and the brief's update are on `main`. An answer of "no" is a result, not a failure.

## 12. Status

`in progress`, 2026-12-23. Revised the same day to the maintainer's direction (review 1).
