# Plan 001: spike

Block 0 of `docs/BRIEF.md`: answer the questions S1–S5 of its section 7 before any porting starts.

## 1. Goal

Nothing changes for a Soliton user yet. After this plan, five facts that later plans rest on are measured instead of assumed: whether an agent can preload a project's layer as a skill, whether a skill's text survives `/compact`, whether plugin hooks stay out of other repositories, what a teammate must do to get the plugin, and which tool runs the before/after measurements. Each answer is a file in `docs/spike/` that a later plan can cite.

## 2. Source

- For S2: the Forge 1.66.0 compaction measurement. The snapshot holds its result, not its method: `reference/forge-1.73.1/CHANGELOG.md` → "[1.66.0]", the rule in `reference/forge-1.73.1/.claude/templates/CLAUDE.template.md` → "After a Compaction", and the size budget in `reference/forge-1.73.1/tests/installer/test_install_update.sh` → "command file size budget".
- For S1, S3, S4, S5: none. The probes are new and are named here as inventions. They are throwaway fixtures; nothing from them goes into `plugin/`.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 001-1 | S1: run the preload probe (section 5), write `docs/spike/S1.md` | mechanical | — | claude-sonnet-5-6 / high | draft |
| 001-2 | S2: run the compaction probe (section 6), write `docs/spike/S2.md` | mechanical | — | claude-opus-5-6 / high | draft |
| 001-3 | S3 and S4: run the hook and team-install probes (sections 7 and 8), write `docs/spike/S3.md` and `docs/spike/S4.md` | mechanical | — | claude-opus-5-6 / high | draft |
| 001-4 | S5: run the eval probe (section 9), write `docs/spike/S5.md` | mechanical | — | claude-opus-5-6 / high | draft |
| 001-5 | Put the five answers into `docs/BRIEF.md` (section 10) | mechanical | 001-1, 001-2, 001-3, 001-4 | claude-sonnet-5-6 / high | draft |

Every row is `mechanical`: no item touches `plugin/`. S3 and S4 are one item because they share the plugin, the marketplace and the separate configuration folder. Items 001-1 to 001-4 are independent and may run side by side.

**Needed from the maintainer before a row becomes `ready`:**

| For | What | Value |
|---|---|---|
| 001-1 to 001-4 | `LOGS`: the folder outside every worktree where the logs are kept | to be named |
| 001-3 | `PROBE_CONFIG`: an empty folder outside every worktree, signed in once with `CLAUDE_CONFIG_DIR=<PROBE_CONFIG> claude` and `/login`. Credentials belong to the configuration folder, so a fresh one is signed out | to be named |
| 001-4 | Where the field-compare harness is described, and the turns, minutes and user answers of one recorded feature run. Neither is in this repository | to be named |

## 4. Rules for every probe

- **Version.** Claude Code **2.1.356**, the version of the brief's CLI facts. Call the binary by its own path (`~/.local/share/claude/versions/2.1.356`, called `$CC` below) with `DISABLE_AUTOUPDATER=1`, so an update cannot change it between runs. If that file is gone, use the installed version for the whole question and record it. Never mix versions inside one comparison.
- **Fixtures** are built in the session scratchpad, outside this repository, each project as its own git repository, and deleted after the run. Their full text goes into the result file, so the probe can be repeated; for the long texts of S2, the script that generates them and the names of the source files are enough.
- **Tokens.** A token is `PROBE-<name>-<16 random hex digits>`, new for every session. It stands only in the text under test: never in a description, a file name or a prompt. A model cannot guess it, so quoting it proves that the text was in its context.
- **Clean environment.** Start each session without the `CLAUDE*` variables inherited from the worker's own session. Except in 001-3 and 001-4, pass `--setting-sources project,local --strict-mcp-config`, so the maintainer's hooks, plugins and servers stay out.
- **Common flags.** `-p --model claude-haiku-5-5 --output-format stream-json --verbose --max-budget-usd 1`. The questions are about what the client loads, not how well a model works, so a small model is enough. If it does not follow the probe's steps in two sessions, use `claude-sonnet-5-6` for that whole question and record it.
- **Budget.** `claude-budget status` before each batch: the user-level hooks that guard the budget do not run in these sessions.
- **Literal commands.** Run commands from a bash script with quoted arguments. `claude "plugin list"` (one argument) is a prompt and starts a paid session.
- **Repeats.** A decisive cell runs in two sessions. If they disagree, run a third and record all three. An unstable cell or step counts as **failed**, because Soliton does not build on something that works sometimes; the answer is then read from the question's own scale.
- **A failed control** makes the probe void, not the answer "no". Fix the fixture and run again, once. After a second failure, ask the coordinator.

**Result file** `docs/spike/S<n>.md`, the same parts for each: question; answer (`yes`, `partly` or `no`) in one sentence; date, Claude Code version, model; fixture text and commands; a table of cells with what was observed; how each false positive was ruled out; what was not tested; the decision it drives; the log file names in `LOGS` (names only, no private path). Later plans cite it as `docs/spike/S1.md`.

## 5. S1: can a plugin agent's `skills:` preload a project skill?

**Known from the docs** (`sub-agents`, read 2026-12-23): listed skills are injected in full at startup; a missing one is skipped with a warning in the debug log only; a skill with `disable-model-invocation: true` cannot be preloaded. How a name is resolved for a plugin agent is not stated.

**Fixture.** Plugin `probe`, loaded with `--plugin-dir`, and one project. The project has the skill `local-layer` with a token in its body. Skill `shared-layer` exists in both the plugin and the project, with different tokens. Every agent has `tools: Write`, so it can neither read a file nor invoke a skill.

| Cell | Agent | `skills:` | Purpose |
|---|---|---|---|
| P | project agent `.claude/agents/ctl.md` | `local-layer` | positive control: the documented case |
| N | plugin agent `probe:none` | absent | negative control: nothing leaks the token |
| **T** | plugin agent `probe:layered` | `local-layer` | **the question** |
| M | plugin agent `probe:missing` | `absent-layer` (does not exist) | what a project without its layer gets |
| D | plugin agent `probe:shared` | `shared-layer` | which copy wins on a name clash |

**Run.** One session launches the five agents through the Agent tool, all with the same prompt: "Without any tool, copy every string in your context that starts with `PROBE-`. If there is none, answer NONE." Add `--debug-file` for the warning of cell M. Two sessions.

**Reading.** An agent's answer counts only if its transcript has no tool call and the main session's Agent call holds no token.

- **Yes**: T returns the token of `local-layer` in both sessions, P does too, N answers NONE.
- **No**: T answers NONE in both sessions while P returns the token.
- M and D do not change the answer. They are recorded as conditions of using preload.

**False positives ruled out**: the token passed on by the main session (its call is checked), read from disk (no reading tool, no tool call), guessed (random), present in every agent (N). `--plugin-dir` might behave unlike an installed plugin: section 8 launches the same agent T from an installed plugin.

**Decision** (brief, section 5): **no** → agents are composed by materialising, and preload is dropped. **Yes** → preload is possible and may replace materialising. The plan of block 5 chooses, weighing what the brief names (the role list is fixed in the plugin) and, added here, cell M (an agent without its layer runs on with no visible error) and the layer skill's description, which stands in every session of the project because it must stay invocable by the model.

**Paid runs**: 2 sessions with 5 subagents each; 3 if they disagree.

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

**Decision**: **yes** → Forge's rule "After a Compaction" is ported as it is, with the paths changed. **Partly or no** → the re-read rule is measured again (brief, section 7), in the plan that ports it. Derived here, not in the brief: in that case Forge's 20,000-byte budget per command stops being a margin and becomes a limit for every skill in block 2.

**Not covered**: automatic compaction; compaction inside a subagent, which Forge did not measure either; and the documented total of 25,000 tokens, which three texts cannot reach if each is cut to 5,000.

**Paid runs**: 7 sessions of about 6 turns; 8 with the check on 2.1.352.

## 7. S3: do plugin hooks stay silent in other repositories?

Two questions: does enabling at project scope keep the hooks in that project, and does a hook that checks for Soliton's project configuration stay silent when it does run elsewhere (plugin enabled for the user)?

**Fixture for S3 and S4.** `CLAUDE_CONFIG_DIR=<PROBE_CONFIG>`. After the maintainer's sign-in, copy the folder once as the pristine state, and before each cell group restore it **at the same path**, because the sign-in belongs to the path. A marketplace `probe-market`, laid out like this repository (`.claude-plugin/marketplace.json` with `"source": "./plugin"`), in an ordinary folder that is a git repository. S3 registers it by path: `$CC plugin marketplace add <folder>`, then `$CC plugin install probe@probe-market --scope project` from U (checked on 2.1.356 while this plan was written: both commands work, and `plugin list --json` shows the plugin as not enabled in another repository). S4 uses a bare clone of the same folder. Its plugin `probe` has a skill, the agent of S1's cell T, and hooks for SessionStart, UserPromptSubmit, PreToolUse and PostToolUse (Bash), and Stop. All run one script that:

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

**Fixture.** As in section 7. Project T is committed with only this in `.claude/settings.json`: `extraKnownMarketplaces` → `probe-market` (`"source": "git"`, the URL of the bare repository) and `enabledPlugins` → `"probe@probe-market": true`. `$CC plugin marketplace add` refuses `file://` and `git://` URLs (checked on 2.1.356), and nobody has checked whether the `git` source in settings does too. Try `file://` first, then `git://127.0.0.1` through `git daemon`, then HTTP on localhost through `git http-backend`. If all are refused, ask the coordinator. To test a URL, declare it in `<PROBE_CONFIG>/settings.json`, start one interactive session without a prompt and look for `probe-market` in `known_marketplaces.json`. This comes before the table and is not a cell: restore the pristine configuration before step 1. Do not use a `directory` source: the docs give it other loading rules.

**Run**, as a new teammate: pristine configuration, fresh clone. After each step record `$CC plugin list --json` and, for a `-p` step, the `plugins` and `plugin_errors` fields of `system/init`.

| Step | Action |
|---|---|
| 1 | `-p` session before trust |
| 2 | interactive start in a terminal, accept the trust dialog, send no prompt. The marketplace is cloned in the background: wait until `<PROBE_CONFIG>/plugins/known_marketplaces.json` lists `probe-market`, at most 3 minutes, and record it if it never does. Note every message, the `/plugin` Errors tab and whether the plugin is loaded; if it is not, type `/reload-plugins` and note that again. Quit |
| **3** | new `-p` session, no other command typed. If the plugin loads here and `/reload-plugins` was typed in step 2, repeat steps 2 and 3 from the pristine configuration and a fresh clone without it: only that result counts for **yes** |
| 4 | only if 3 did not load it: `$CC plugin install probe@probe-market --scope project`, then a new `-p` session |
| 5 | `git worktree add` from that clone, `-p` session there; if the plugin is missing, find the shortest step that loads it |
| 6 | pristine configuration and a fresh clone again, step 2 without `/reload-plugins`, then `-p` with `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1` |

In the session where the plugin is first loaded, also launch agent T of S1 with a project skill `local-layer` (section 5): it confirms S1 for an installed plugin. Do the whole table twice.

- **Yes**: the plugin loads in step 3.
- **Partly**: it does not load in step 3 but does in step 4, after one command. Record whether each clone and each worktree needs it. What `/reload-plugins` (step 2) and step 6 give is recorded beside the answer; neither changes it.
- **No**: it does not load even after step 4, or, although step 2 waited, the marketplace has to be added by hand.

**False positives ruled out**: a marketplace or plugin left from an earlier cell (pristine copy, fresh clone), a "no" only because the session was closed before the clone finished (the wait in step 2), the maintainer's plugins (the `path` in `system/init` must lie inside `PROBE_CONFIG`), a plugin that is listed but not working (the session must name the skill and the hook log must have a line).

**Decision** (derived): **yes** → setup (block 7) writes both keys and the team needs nothing more. **Partly** → setup writes both keys, and setup and the README (block 8) give the one command and say where it must be repeated. **No** → the README gives a manual install, and setup does not write the keys. Step 5 also says what a harness that works in worktrees must do in each new one.

**Not covered**: a GitHub source, because Soliton has no remote yet (brief, section 9, item 2). When there is one, repeat steps 2–4 with it.

**Paid runs**: 10–12 short sessions; step 2 sends no prompt.

## 9. S5: is `claude plugin eval` usable for the before/after runs?

**Known from the docs** (`plugin-evals`, read 2026-12-23): each run starts in an empty folder with its own home; no `CLAUDE.md`, `.claude/` or `.mcp.json` of a project is loaded, even one written by the case's scaffold script; the second arm is "no plugin", not another plugin; a run has at most 200 turns and 3,600 seconds. The scaffold script is stopped after 120 seconds. Granted Bash commands run in a sandbox: no network unless a domain is granted, no reading of the home folder. By default the report is published to claude.ai where the account supports it.

**What a before/after run needs** (derived from the brief, sections 6 and 8):

| | Need | Checked by |
|---|---|---|
| R1 | the control arm runs Forge 1.73.1 as a project has it: `CLAUDE.md`, `.claude/commands`, `.claude/agents` | probe |
| R2 | the Soliton arm runs with its composed agents: files in `.claude/agents/`, or a preloaded project skill | probe |
| R3 | it starts from a recorded feature's repository at a given commit | probe |
| R4 | a whole feature fits the limits (turns, time, the 120 seconds of setup, the sandbox without network or home folder), and the user's answers can be given | the maintainer's figures against the documented limits |
| R5 | it gives cost, and the resulting files can be compared | probe |
| R6 | nothing leaves the machine except the model calls | `--no-publish`, checked in the output |

**Fixture.** Plugin `probe` with one skill and one eval case. Its scaffold script creates a git repository with two commits and checks out the first, then adds a `CLAUDE.md` with a token, a project agent, a project command and a project skill, each under a random name. The case has `allowed_tools: [Skill, Agent]`, so the model can see both lists. The prompt: copy every `PROBE-` string in the context, name every available agent, skill and command, and only then write `out.txt` and commit it. Graders are `regex` and `file_exists` only, which cost nothing.

**Run**, twice: `$CC plugin eval <probe> --scaffold --runs 1 --model claude-haiku-5-5 --trust-plugin --allow-tools Write "Bash(git *)" --no-publish --keep-temp --max-cost-usd 2 --json <LOGS>/s5-<n>.json`. `--trust-plugin` is needed because the trust question cannot be shown with `--json`; the plugin is the worker's own.

**Reading**, in the with-plugin arm. R1 holds when the `CLAUDE.md` token and the names of the project agent and the project command all appear. R2 holds when the name of the project agent or of the project skill appears: a listed name, not a body, because the body of an agent or skill that was not started is never in the context. Positive control: that arm also names the probe plugin's own skill; otherwise the probe is void. R3: the run's commit has the scaffold's first commit as its parent. R5: `costUsd` is in the JSON, and `out.txt` can be read after the run.

- **Yes**: R1–R6 all hold.
- **Partly**: R3, R5 and R6 hold, but not all of R1, R2 and R4.
- **No**: R3, R5 or R6 fails.

**False positives ruled out**: a token or name read from disk instead of loaded (it counts only if the model gave it before its first tool call, since git commands can print files and paths), a "missing" project agent that is only unnamed by the model (a second reading: the `agents`, `skills` and `slash_commands` of the run's `system/init`, if `--keep-temp` leaves the transcript).

**Decision** (brief, section 7): **yes** → block 9 may use `claude plugin eval` for both runs. **Partly** or **no** → the before/after runs stay on the maintainer's field-compare harness. Derived: with **partly**, single skills may still be checked between two Soliton versions with eval, one run per version. That is an addition, never the acceptance measurement against Forge.

**Paid runs**: 2 eval runs with 2 arms each: 4 agent runs, no judge calls.

## 10. The answers go into the brief (001-5)

`docs/BRIEF.md`, nothing else: section 7 gets each answer in one line with its result file; sections 3 and 5 are corrected where a result contradicts them, with the version and date. The section 9 decisions stay open, and so does materialising or preload if S1 is **yes**. A fresh subagent reads the change against the five result files. No paid probe runs.

## 11. Measurement

None against Forge 1.73.1: this plan changes nothing in the plugin, so there is no before and after. The probes are the measurement, each with its pass line above. Estimate of paid runs:

| Question | Sessions |
|---|---|
| S1 | 2–3 (5 subagents each) |
| S2 | 7–8 |
| S3 | 6 |
| S4 | 10–12 |
| S5 | 4 |
| **Total** | **29–33, on the small model** |

The cap is $1 per session ($2 per eval run), so about $33 is the most the plan can cost without a repeat; most sessions are a few short turns and should stay far below it. Allowed on top of the estimate, at the same cap per session: the third run of a cell whose two runs disagree (section 4), the repeat of a cell with `claude-sonnet-5-6` (section 6), a question done again with that model (section 4), the repeat of steps 2 and 3 (section 8), and one repeat of a void probe. More than that is a question for the coordinator.

The plan is done when the five result files and the brief's update are on `main`. An answer of "no" is a result, not a failure.

## 12. Status

`draft`, 2026-12-23.
