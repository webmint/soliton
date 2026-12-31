# Soliton: brief

Written 2026-12-23 from the maintainer's analysis sessions of 2026-12-22 and 2026-12-23. This is the starting brief, not a plan: decisions still open are marked as open. Updated the same day with the answers of the spike (section 7) and the maintainer's later decisions (section 2).

## 1. What Soliton is

Soliton is a new spec-driven development harness for Claude Code, shipped as a **Claude Code plugin**. It is a separate framework with its own name, not a release of AIDevTeamForge ("Forge"). Forge 1.92.0 is its source material and Forge 1.73.1 its measuring baseline (section 2, item 6).

The idea behind it: the plugin holds the general rules, and every project holds only what is its own. The plugin's files, skills and agents are immutable and general. A project's agent is **composed** from two parts, at the moment a skill launches it:

- the plugin's **base** for the role (for example "engineer": workflow, reuse check, comment rules, test rules), owned by Soliton and replaced on every plugin update;
- a **local layer** of the project (for example "frontend": framework, styling, state, paths, the project's own conventions), owned by the project and never touched by an update.

At setup, Soliton detects the stack and, for each layer the project needs, either generates it from a stack preset or lets the user write it. An update of Soliton then never merges anything: the base changes and the local layer stays.

## 2. Decisions made

1. Separate repository and framework, own name (Soliton). Not a port that must stay compatible with Forge.
2. Distribution as a Claude Code plugin through a marketplace; Forge's `install.sh` / `update.sh` model is not carried over.
3. Forge's commands become plugin skills.
4. No migration of existing Forge installs. Forge projects keep running Forge.
5. Agents are composed at launch: a plugin hook on the Agent tool mixes the project's local layer into the prompt of the plugin's general agent (mechanism B of `docs/spike/S1.md`; section 5). No agent files are generated. The product uses form **B1**: the plugin approves the launch of its own agents. The maintainer decided this with S1's finding known: in auto mode, the logs show no check of the task at such a launch.
6. Source, first: Forge **1.73.1** (tag `v1.73.1`, commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`, `main` on 2026-12-23), frozen under `reference/forge-1.73.1/` (`reference/README.md`). Since `plans/017-forge-1.81.md`, which moved every ported text: Forge **1.81.2** (tag `v1.81.2`, commit `6718c210479510f0d82f530ddda850852b63db67`), the maintainer's decisions of 2026-12-25: first 1.81.0, then each of its two patches in its place. Since `plans/018-forge-1.85.md`, which moved every ported text again and took the snapshot of 1.81.2 out: Forge **1.85.0** (tag `v1.85.0`, commit `ae5851c641fac0521ed0a5987d90a8fecf3c13f1`), the maintainer's order of 2026-12-28; and by its last row, 018-5, Forge **1.88.0** (tag `v1.88.0`, commit `546b2159dcc1a26227465cf1110f0609447444c8`), his decision of 2026-12-30, which took the place of 1.85.0. Since row 019-6 of `plans/019-roles-and-tickets.md`: Forge **1.91.0** (tag `v1.91.0`, commit `17cbcbfb9122fde979da02f1a045cac69355f87a`), the maintainer's order of 2026-12-31, which took the place of 1.88.0; and since row 019-9 Forge **1.92.0** (tag `v1.92.0`, commit `2e86968b1875511552edee08bbcdf9c147341744`), his decision of the same day, which took the place of 1.91.0 and is frozen under `reference/forge-1.92.0/`. 1.73.1 stays as the control of the measurements.
7. Development runs in Orca IDE: a coordinator dispatches work items to workers in their own worktrees (`docs/orca.md`).
8. The plugin's files, skills and agents are immutable and general. What belongs to one project stays in that project.
9. New development covers only the plugin form and the union (the plugin's general part and the project's own part working as one). Everything else is ported from Forge as it is.
10. The union also covers `CLAUDE.md` and the checklists: a base in the plugin, the project's own part in the project, nothing merged. How, `plans/004-general-part.md` decided: hooks give the general rules to every session and nearly every subagent, and a gate reads both parts of a checklist (section 5, "The same pattern elsewhere").
11. A repository uses Soliton when it has the folder `.claude/soliton/` (`plans/002-union.md`, section 11).
12. The remote is https://github.com/webmint/soliton, a public repository. Changes reach `main` only through a pull request, and only the maintainer has write access.
13. The plugin is not tied to Orca: people use it without Orca. Orca is only how Soliton is developed (item 7). Nothing under `plugin/` may need or name Orca or another tool of the development setup, such as `claude-budget`.

## 3. What the platform gives (verified)

From the Claude Code docs (code.claude.com: `plugins-reference`, `sub-agents`, `skills`, `plugins`), read 2026-12-22:

- Plugin agents are namespaced: agent `reviewer` in plugin `soliton` is `soliton:reviewer`. When agents share a name, the higher-priority location wins; the project's `.claude/agents/` ranks above a plugin's `agents/` (lowest).
- Plugin agents ignore the `hooks`, `mcpServers`, `permissionMode` and `initialPrompt` frontmatter fields. Forge's 16 agent templates use only `name`, `description`, `model`, `tools`, `effort`.
- `${CLAUDE_PLUGIN_ROOT}` (and `${CLAUDE_PLUGIN_DATA}`, `${CLAUDE_PROJECT_DIR}`) are substituted anywhere in the Markdown body of skills, commands and agents, and in hook `command`/`args`.
- `${CLAUDE_PLUGIN_DATA}` is "created on first reference and kept across plugin updates" (deleted on uninstall unless kept).
- Plugin hooks live in `hooks/hooks.json` (or `plugin.json`) and fire at their events once the plugin is enabled: no merge into the project's `settings.json`.
- `commands/` is still supported ("Prefer `skills/` for new plugins"); a plugin skill runs as `/plugin-name:skill-name`.
- The subagent `skills:` field preloads skills "into the subagent's context at startup"; "The full skill content is injected, not only the description." Whether a plugin agent can list a **project** skill there is not stated; S1 showed that it can (below).
- Skills support dynamic context injection: a `` !`command` `` line is run and replaced by its output before Claude sees the skill.
- The Agent tool has no documented way to append text to an agent's system prompt (only the CLI flag `--append-subagent-system-prompt`, non-interactive).
- No plugin manifest key for permissions or settings was found: setup still writes the project's `settings.json` permissions.

From the CLI (Claude Code 2.1.356, `--help`, 2026-12-23):

- `claude --plugin-dir <path>` loads a plugin from a directory for one session: the development loop.
- `claude plugin validate [--strict] <path>` validates a plugin or a marketplace (used by `scripts/dev/check.sh`).
- `claude plugin tag` creates a `{name}--v{version}` git tag.
- `claude plugin eval` runs eval cases against a plugin and adds a no-plugin baseline arm. Not usable for the before/after runs (S5, section 7): by the docs, no `.claude/` directory or `CLAUDE.md` of a project loads there, so the control arm cannot run Forge as a project has it.

From the spike (`docs/spike/S1.md`, Claude Code 2.1.356, 2026-12-23), seen in sessions:

- A plugin `PreToolUse` hook on the Agent tool can change the prompt through `updatedInput`. A layer of about 14,000 characters reached the agent whole. The hook has to return every field it received: by the docs, `updatedInput` replaces the whole input.
- The hook also runs when a subagent launches the agent.
- The calling model sees only the prompt it wrote and the agent's report: the layer does not enter its context.
- `permissionDecision: "deny"` stops the launch, and the caller gets the reason as a "hook error".
- With `permissionDecision: "allow"` in auto mode, the logs show no effective check of the launch: neither of the layer nor of the caller's own prompt. (The server was asked to review the response that held the original call, without the layer; no verdict is visible.) The approval did not spread to another agent launched in the same response. A review of the agent's own calls and of its report was requested; its result is not visible in the logs.
- A plugin `SubagentStart` hook can add the layer as `additionalContext`. When the agent is resumed, the hook runs again, and the agent still has one copy.
- `skills:`: a plugin agent that lists a **project** skill gets that skill's text. Tried with a skill of a few lines only.

## 4. What disappears compared to Forge

- `update.sh` (1235 lines), `install.sh`, `tools/merge_checklists.py`, `tests/installer/test_install_update.sh`, `.claude/template-manifest.json`, `.claude/template-checksums`.
- The three-way merge of generated agents and of `CLAUDE.md`, and the agent baselines under `.claude/agents/.baseline/`.
- Merging Forge's hook fragment into the project's `settings.json`.
- The `{{PLACEHOLDER}}` substitution of templates at update time.

## 5. Composing agents

### Ways to compose, and the choice

| Way | Verdict |
|---|---|
| **Mixing at launch, `PreToolUse` hook on the Agent tool** (mechanism B) | **Chosen.** The caller names the layer in the first line of the prompt (`Layer: frontend`); the hook appends the project's layer file verbatim. One plugin agent serves every layer a project defines. S1: the layer reached the agent whole in every session, and the agent kept as many of its conventions as with the same text in its system prompt (45 of 45 each; five runs per arm would reveal a clear loss, not a small one). |
| Mixing at launch, `SubagentStart` hook (mechanism A) | Reserve. The layer reaches the agent (S1); whether the agent follows it was not measured. It needs one plugin agent per layer, because the hook sees the agent's name but not the prompt (`plans/001-spike.md`, section 5). So the plugin's agent list fixes the possible layers, and by the docs the added text is limited to 10,000 characters. |
| `skills:` preload | Fallback, not planned. A plugin agent does load a project skill (S1), but it needs one plugin agent per layer, and whether the agent follows a whole layer given this way was not measured. |
| Materialise by concatenation | Fallback, the last one, and only if the maintainer reopens decision 5 (section 2), because it generates agent files. An agent with base and layer in its own file follows the layer (S1's control); whether a file written at session start is used at once was not tested. |
| The agent's body says "read the local file first" | Rejected. Forge 1.61.0 measured it: implementers and reviewers did not open files a prompt only pointed to; text pasted verbatim worked. |
| The orchestrator pastes the layer into the prompt | Rejected for the local layer: orchestrators rewrite text in their own words unless forbidden. (Forge passes the general rules this way: `_implement-pipeline.md` pastes "Implementer Rules" verbatim into implementer prompts.) Mechanism B is different: the orchestrator only names the layer, and a hook appends the text verbatim. |

**The price of form B1.** The hook returns `permissionDecision: "allow"`, because by the docs a changed Agent call without a decision can be denied in auto mode. In auto mode the plugin's agent therefore starts without any check of its task that the logs show. A layer is trusted like the project's `CLAUDE.md`: whoever can change it steers the agent. The exact cases of the hook are in `plans/002-union.md`, section 5.

### What goes into a base, what into a layer

The general rules already reach agents through the prompt, so a base is thin. Forge's templates hold the stack as placeholders (`{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{PROJECT_PATHS}}`, `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}`, `{{ERROR_HANDLING}}`, `{{ARCHITECTURE}}`, `{{API_LAYER}}`, `{{TYPE_SAFETY_RULES}}`, `{{BUILD_TOOL}}`) next to role principles and short shared rules. The split:

- **Base** (`plugin/agents/`): a general agent of the plugin, with role principles, workflow, the short reuse/comment/test rules, what the role never does. It is an agent, not a file for a generator, so a separate folder `plugin/bases/` is not needed.
- **Layer preset** (`plugin/layers/`): one per stack family (frontend, backend, mobile, db, infra …), the starting text setup offers.
- **Local layer** (project, `.claude/soliton/agents/<layer>.local.md`): the preset as the user accepted or rewrote it. It is named after the layer, not the role: `frontend.local.md`. A project may have any number of layers.

Instead of 16 templates, about 5–6 bases by role family: engineer, architect, reviewer, verifier, debugger, writer. Forge's `frontend-engineer` becomes the agent `soliton:engineer` launched with `Layer: frontend`. The file-layer assignment table (`_agent-assignment.md`) keeps working: where it names a composed agent, it names the agent and the layer. Roles that need no stack (for example an acceptance-criteria verifier) ship as plugin agents without a layer.

### The same pattern elsewhere

The union also covers `CLAUDE.md` and the checklists: a base in the plugin, the project's own part in the project, nothing merged. How the two parts come together, `plans/004-general-part.md` decided on 2026-12-23:

- **CLAUDE.md**: the general rules are three files of the plugin, `lib/_session-rules.md`, `lib/_session-flow.md` and `lib/_session-state.md` (two until plan 018). A hook on `SessionStart` and `SubagentStart` gives them to every session and subagent of a project with `.claude/soliton/`; Explore, Plan, web-fetch and `soliton:explorer` get none, as they get no `CLAUDE.md`, and a fork inherits them. `docs/spike/S7.md`: they arrive whole and are followed as well as from `CLAUDE.md` (measured on seven rules of part 1). The project's `CLAUDE.md` holds only its own part and goes first where both speak about the same thing. The first idea, a generated file that `CLAUDE.md` imports, is dropped, because harness files are immutable.
- **Checklists**: the general checklist is in the plugin, the project's part in `.claude/soliton/checklists/<gate>.local.md`: its own items with ids from 501, general items it takes out, the switch of the gate. A gate reads both (for the review checklists from 004-6 on, for the other gates with their skills). Nothing is merged, so `merge_checklists.py` and its `.delivered` record are gone.

## 6. Work blocks

Forge 1.73.1 sizes, measured on the snapshot:

| # | Block | Content | Size |
|---|---|---|---|
| 0 | Spike | The probes for S1–S4 and the answer to S5 (section 7, `plans/001-spike.md`); results in `docs/spike/` | done |
| 1 | Plugin skeleton and marketplace | Manifests, layout, checks, Orca setup (the initial tree) | done |
| 2 | Commands → skills | 19 commands; `audit` (692 lines) and `setup-wizard` (598) exceed the 500-line skill body limit and must be split. The 20 shared step files (`_*.md`) stay plain files under `plugin/lib/`, read by path. | medium |
| 3 | Paths | Markdown: about 151 occurrences of `scripts/forge/`, 95 of `.claude/commands/_`, 17 of `.claude/checklists`, 32 of `storage-rules`. Scripts and hooks: about 208 path occurrences in 27 files. Each is a plugin file (→ `${CLAUDE_PLUGIN_ROOT}`) or a project file (stays). | medium, 1–2 plans |
| 4 | Hooks | `hooks/hooks.json` with `${CLAUDE_PLUGIN_ROOT}`; the push guard's path checks; hook test fixtures (about 65 KB). Hooks must do nothing in a repository without the folder `.claude/soliton/`: exit code 0, no output (S3). | small–medium |
| 5 | **Agent composition** | Base agents, layer presets, the mixing hook, tests; first part: `plans/002-union.md` | **large: the main design work** |
| 6 | CLAUDE.md and checklists | Section 5, "The same pattern elsewhere": the mechanism is decided here; 8 files read checklists | medium |
| 7 | Setup | Rewrite of Forge's `setup-wizard` as the skill `setup` (`plans/009-setup.md`): it writes layers and no agent files, no baselines; layer choice: generate from preset or write own; settings permissions and the two plugin keys (S4) | medium–large |
| 8 | Docs | README with the install command for a team and how to notice that it was not run (S4), `docs/` | small |
| 9 | **Measurements** | Before/after runs against Forge 1.73.1 as control on recorded features | **the main cost** |

Estimate: 8–10 plans when ported item by item; more where the plugin form or the union forces a redesign; nothing else is redesigned (section 2, item 9). Measurement money: for scale, Forge 1.61.0 alone cost $106; at least two full field runs (before, after) are needed.

## 7. Spike (block 0): the questions and their answers

Measured on Claude Code 2.1.356, 2026-12-23; S5 is answered from the documentation. Each result file also says what was not tested.

1. **S1**: when a skill launches a general agent of the plugin, can the project's layer be mixed in at that moment, and does the agent follow it? **Yes**, with mechanism B (`docs/spike/S1.md`). Block 5 builds on it; S4 saw the mixing work for an installed plugin too.
2. **S2**: do invoked skills come back after `/compact` the way commands did (Forge 1.66.0 measurement on Claude Code 2.1.352)? **Yes**, whole; but not when the session was resumed before compacting (one session), as with Forge's commands (`docs/spike/S2.md`). Forge's rule "After a Compaction" keeps its content and is not measured again. It names no file any more: the skill is loaded again with the Skill tool (`plans/004-general-part.md`, G9).
3. **S3**: do plugin hooks stay silent in repositories that do not use Soliton, and does enabling at project scope keep them there? **Yes**, both (`docs/spike/S3.md`). Setup enables the plugin at project scope, and the check in each hook is the second barrier.
4. **S4**: can a project's `settings.json` declare the marketplace and the enabled plugin so a team gets it without manual install? **Partly** (`docs/spike/S4.md`): after the trust dialog the marketplace is there, but new sessions load the plugin only after `claude plugin install <plugin>@<marketplace> --scope project`, once per clone on each machine and not again for its worktrees. (For one session, `/reload-plugins` loads it too, or `CLAUDE_CODE_SYNC_PLUGIN_INSTALL=1` with `-p`.) Setup writes both keys, and setup and the README give the command. Repeated with the GitHub remote (`docs/spike/S8.md`): the same command; a new version comes with `claude plugin update <plugin>@<marketplace> --scope project`, and neither changes a file of the project.
5. **S5**: is `claude plugin eval` usable for the before/after runs? **No** (`plans/001-spike.md`, section 9), and there is no field-compare harness either. `implement` is accepted provisionally on a small frozen feature, and a trial on a real project follows after setup is ported (`plans/003-first-skills.md`, sections 4 and 9).

## 8. Method

- Port one item at a time, smallest first; each plan has a work-items table (`plans/README.md`). At most one behaviour-changing item is in flight.
- Every behaviour change is measured against Forge 1.73.1 on the same recorded features; a large change goes alone, small defect fixes may batch.
- A miss found in one project is a class: verify on other workspaces, keep project-specific text out of Soliton.
- New development covers only the plugin form and the union; everything else is ported from Forge as it is. Cut repetition only where the plugin form or the union forces it, and name the cut in the commit. Do not invent where Forge has a working answer, and name every departure.

## 9. Open decisions

1. License: none is chosen (Forge is MIT; Soliton may be closed). The repository is public, and a plugin reaches users as plain text in any case.
2. Remote: settled on 2026-12-23 (section 2, item 12).
3. Forge's future: freeze at 1.73.x with defect fixes only, or keep both alive to a set point.
4. Which Forge commands not to port: settled on 2026-12-23, none is left out. `constitute` and `refresh-docs` come with `plans/009-setup.md`, `decompose` with the last step (`plans/003-first-skills.md`, section 4).
5. The role families for bases (section 5): settled by the plans that port the roles, 002 to 008. The stack families for layer presets: settled by `plans/009-setup.md`, section 4: `frontend`, `backend`, `mobile`, `db`, `infra` and `migration`, beside the fixed layers `code-review` and `testing`; and by `plans/013-checked-claims.md`: `core`, for code with neither user interface nor server.
6. Skill or command: settled on 2026-12-23, every ported command becomes a skill.
