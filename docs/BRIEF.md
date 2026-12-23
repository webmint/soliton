# Soliton: brief

Written 2026-12-23 from the maintainer's analysis sessions of 2026-12-22 and 2026-12-23. This is the starting brief, not a plan: decisions still open are marked as open.

## 1. What Soliton is

Soliton is a new spec-driven development harness for Claude Code, shipped as a **Claude Code plugin**. It is a separate framework with its own name, not a release of AIDevTeamForge ("Forge"). Forge 1.73.1 is its source material and its measuring baseline.

The idea behind it: the plugin holds the general rules, and every project holds only what is its own. A project's agent is **composed** from two parts:

- the plugin's **base** for the role (for example "engineer": workflow, reuse check, comment rules, test rules), owned by Soliton and replaced on every plugin update;
- the project's **local layer** for that role (for example "frontend": framework, styling, state, paths, the project's own conventions), owned by the project and never touched by an update.

At setup, Soliton detects the stack and, for each role the project needs, either generates the local layer from a stack preset or lets the user write it. An update of Soliton then never merges anything: the base changes, the local layer stays, and the composed agent is rebuilt from both.

## 2. Decisions made

1. Separate repository and framework, own name (Soliton). Not a port that must stay compatible with Forge.
2. Distribution as a Claude Code plugin through a marketplace; Forge's `install.sh` / `update.sh` model is not carried over.
3. Forge's commands become plugin skills (or stay plugin commands where a skill gives nothing; per item).
4. No migration of existing Forge installs. Forge projects keep running Forge.
5. Agents are composed: plugin base + project local layer (section 5).
6. Source: Forge **1.73.1** (tag `v1.73.1`, commit `4b0a68ae8da9031fd8ac44493a761941fcd81a4e`, `main` on 2026-12-23), frozen under `reference/forge-1.73.1/` (`reference/README.md`).
7. Development runs in Orca IDE: a coordinator dispatches work items to workers in their own worktrees (`docs/orca.md`).

## 3. What the platform gives (verified)

From the Claude Code docs (code.claude.com: `plugins-reference`, `sub-agents`, `skills`, `plugins`), read 2026-12-22:

- Plugin agents are namespaced: agent `reviewer` in plugin `soliton` is `soliton:reviewer`. When agents share a name, the higher-priority location wins; the project's `.claude/agents/` ranks above a plugin's `agents/` (lowest).
- Plugin agents ignore the `hooks`, `mcpServers`, `permissionMode` and `initialPrompt` frontmatter fields. Forge's 16 agent templates use only `name`, `description`, `model`, `tools`, `effort`.
- `${CLAUDE_PLUGIN_ROOT}` (and `${CLAUDE_PLUGIN_DATA}`, `${CLAUDE_PROJECT_DIR}`) are substituted anywhere in the Markdown body of skills, commands and agents, and in hook `command`/`args`.
- `${CLAUDE_PLUGIN_DATA}` is "created on first reference and kept across plugin updates" (deleted on uninstall unless kept).
- Plugin hooks live in `hooks/hooks.json` (or `plugin.json`) and fire at their events once the plugin is enabled: no merge into the project's `settings.json`.
- `commands/` is still supported ("Prefer `skills/` for new plugins"); a plugin skill runs as `/plugin-name:skill-name`.
- The subagent `skills:` field preloads skills "into the subagent's context at startup"; "The full skill content is injected, not only the description." Whether a plugin agent can list a **project** skill there is not stated.
- Skills support dynamic context injection: a `` !`command` `` line is run and replaced by its output before Claude sees the skill.
- The Agent tool has no documented way to append text to an agent's system prompt (only the CLI flag `--append-subagent-system-prompt`, non-interactive).
- No plugin manifest key for permissions or settings was found: setup still writes the project's `settings.json` permissions.

From the CLI (Claude Code 2.1.356, `--help`, 2026-12-23):

- `claude --plugin-dir <path>` loads a plugin from a directory for one session: the development loop.
- `claude plugin validate [--strict] <path>` validates a plugin or a marketplace (used by `scripts/dev/check.sh`).
- `claude plugin tag` creates a `{name}--v{version}` git tag.
- `claude plugin eval` runs eval cases against a plugin and adds a no-plugin baseline arm. A candidate for the measurement runs; not yet tried.

## 4. What disappears compared to Forge

- `update.sh` (1235 lines), `install.sh`, `tools/merge_checklists.py`, `tests/installer/test_install_update.sh`, `.claude/template-manifest.json`, `.claude/template-checksums`.
- The three-way merge of generated agents and of `CLAUDE.md`, and the agent baselines under `.claude/agents/.baseline/`.
- Merging Forge's hook fragment into the project's `settings.json`.
- The `{{PLACEHOLDER}}` substitution of templates at update time.

## 5. Composing agents

### Ways to compose, and the choice

| Way | Verdict |
|---|---|
| The agent's body says "read the local file first" | Rejected. Forge 1.61.0 measured it: implementers and reviewers did not open files a prompt only pointed to; text pasted verbatim worked. |
| **Materialise by concatenation** (recommended) | Setup writes `.claude/agents/<role>.md` = frontmatter from the project config + the plugin base verbatim + the local layer verbatim. A SessionStart hook rebuilds it when the plugin version or the layer's hash changed. No merge ever: base is the plugin's, layer is the project's, output is generated and never hand-edited. |
| `skills:` preload | The plugin ships real agents (`soliton:frontend-engineer`) whose `skills:` names a project skill holding the local layer. No generated files, but the role list is fixed in the plugin and project-skill resolution is unverified. Spike item S1; if it works, it may replace materialising. |
| The orchestrator pastes the layer into the prompt | Already how Forge passes the general rules: `_implement-pipeline.md` pastes "Implementer Rules" verbatim into implementer prompts. Not for the local layer: orchestrators rewrite text in their own words unless forbidden. |

### What goes into a base, what into a layer

The general rules already reach agents through the prompt, so a base is thin. Forge's templates hold the stack as placeholders (`{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{PROJECT_PATHS}}`, `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}`, `{{ERROR_HANDLING}}`, `{{ARCHITECTURE}}`, `{{API_LAYER}}`, `{{TYPE_SAFETY_RULES}}`, `{{BUILD_TOOL}}`) next to role principles and short shared rules. The split:

- **Base** (`plugin/bases/`): role principles, workflow, the short reuse/comment/test rules, what the role never does.
- **Layer preset** (`plugin/layers/`): one per stack family (frontend, backend, mobile, db, infra …), the starting text setup offers.
- **Local layer** (project, `.claude/soliton/agents/<role>.local.md`): the preset as the user accepted or rewrote it.

Instead of 16 templates, about 5–6 bases by role family: engineer, architect, reviewer, verifier, debugger, writer. `frontend-engineer` = base "engineer" + layer "frontend". The file-layer assignment table (`_agent-assignment.md`) keeps working on the composed names. Roles that need no stack (for example an acceptance-criteria verifier) can ship as plain plugin agents.

### The same pattern elsewhere

- **CLAUDE.md**: a generated `.claude/soliton/harness.md` that the project's `CLAUDE.md` imports with `@`; the rest of `CLAUDE.md` is the project's. Check that the import also reaches subagents.
- **Checklists**: base checklist in the plugin, the project's items in a `.local.md` beside it; gates read both. Removes `merge_checklists.py` and its `.delivered` record. Item ids need separate ranges.

## 6. Work blocks

Forge 1.73.1 sizes, measured on the snapshot:

| # | Block | Content | Size |
|---|---|---|---|
| 0 | Spike | Section 7 | 1 day |
| 1 | Plugin skeleton and marketplace | Manifests, layout, checks, Orca setup (the initial tree) | done |
| 2 | Commands → skills | 19 commands; `audit` (692 lines) and `setup-wizard` (598) exceed the 500-line skill body limit and must be split. The 20 shared step files (`_*.md`) stay plain files under `plugin/lib/`, read by path. | medium |
| 3 | Paths | Markdown: about 151 occurrences of `scripts/forge/`, 95 of `.claude/commands/_`, 17 of `.claude/checklists`, 32 of `storage-rules`. Scripts and hooks: about 208 path occurrences in 27 files. Each is a plugin file (→ `${CLAUDE_PLUGIN_ROOT}`) or a project file (stays). | medium, 1–2 plans |
| 4 | Hooks | `hooks/hooks.json` with `${CLAUDE_PLUGIN_ROOT}`; the push guard's path checks; hook test fixtures (about 65 KB). Hooks must do nothing in a repository without Soliton's project config. | small–medium |
| 5 | **Agent composition** | Bases, layer presets, materialiser, rebuild hook, tests | **large: the main design work** |
| 6 | CLAUDE.md and checklists | Section 5, "The same pattern elsewhere"; 8 files read checklists | medium |
| 7 | Setup | Rewrite of `setup-wizard`: no template filling, no baselines; layer choice: generate from preset or write own; settings permissions | medium–large |
| 8 | Docs | README, `docs/` | small |
| 9 | **Measurements** | Before/after runs against Forge 1.73.1 as control on recorded features | **the main cost** |

Estimate: 8–10 plans when ported item by item; more for each command that is redesigned rather than ported. Measurement money: for scale, Forge 1.61.0 alone cost $106; at least two full field runs (before, after) are needed.

## 7. Spike (block 0): questions to settle first

1. **S1**: can a plugin agent's `skills:` preload a project skill? Decides materialising vs preload.
2. **S2**: do invoked skills come back after `/compact` the way commands did (Forge 1.66.0 measurement on Claude Code 2.1.352)? If not, the re-read rule is measured again.
3. **S3**: do plugin hooks stay silent in repositories that do not use Soliton, and does enabling at project scope keep them there?
4. **S4**: can a project's `settings.json` declare the marketplace and the enabled plugin so a team gets it without manual install?
5. **S5**: is `claude plugin eval` usable for the before/after runs, or do the runs stay on the maintainer's field-compare harness?

## 8. Method

- Port one item at a time, smallest first; each plan has a work-items table (`plans/README.md`). At most one behaviour-changing item is in flight.
- Every behaviour change is measured against Forge 1.73.1 on the same recorded features; a large change goes alone, small defect fixes may batch.
- A miss found in one project is a class: verify on other workspaces, keep project-specific text out of Soliton.
- Take Forge's text where it was measured to work; cut repetition; do not invent where Forge has a working answer, and name every departure.

## 9. Open decisions

1. License (Forge is MIT; Soliton may be closed). A closed repository is not secret: a plugin reaches users as plain text.
2. Remote: none yet. Orca workers base on local `main` until one exists (`docs/orca.md`).
3. Forge's future: freeze at 1.73.x with defect fixes only, or keep both alive to a set point.
4. Which Forge commands not to port (candidates to check by use: `decompose`, `constitute`, `refresh-docs`).
5. The role families for bases (section 5) and the stack families for layer presets.
6. Skill or command, per item.
