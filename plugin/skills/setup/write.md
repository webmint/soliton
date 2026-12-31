## STEP 3: Write the Project's Part

Based on detection + user answers, write the project's own part of Soliton. The templates are in `<PLUGIN>/templates/`, the presets of the layers in `<PLUGIN>/layers/`.

**Only what this step names.** No agent file, and no copy of a skill, a step file, a checklist, a script or a hook: they stay in the plugin, and an update replaces them there. No file of the project names a path of the plugin.

**What is there stays.** Every file below belongs to the project. One that exists is never replaced, and no line of it is changed or removed without the user's yes to that very line; what is missing is added. This holds for a further run as well. `CLAUDE.md` and `AGENTS.md` are one file through a link: ask too, then leave the team's text in `AGENTS.md` as a plain file and write `CLAUDE.md` as another. An existing `.claude/project-config.json` and `CLAUDE.md` give the defaults of the questions; `.claude/settings.local.json`, the agents in `.claude/agents/` and an existing `constitution.md`, `.claude/memory/MEMORY.md`, `docs/` or `.claude/quality-profile.json` are not touched, not even to add something, but for the one key that 3.9 asks about.

### 3.0: Overview

Settle the branches of 3.8 and 3.9 first, and ask now what those steps ask, but for the count of the audit gate, which 3.9 asks when the binding stands; in wrapper mode for the source's branch when `git -C <SOURCE_ROOT> symbolic-ref --quiet --short refs/remotes/origin/HEAD` names none. Then, before the first write, show the user:
- the values, each with where it comes from: the file you found it in, your count, the user's answer, or a default; and "not checked" beside a server that is not connected;
- the Type Check Command, the packages it does not reach, and that you run it once after the yes;
- each layer: its folders, its own values, what you wrote for it: the type-safety rules and the patterns you found, and what of the preset you left out or changed (3.2);
- each folder with source code that no layer and no agent of the project's own covers: in a project with layers no engineer of Soliton starts there; offer to add it to a layer you write now, and for one that is there name it;
- each `AGENTS.md` of the project, and what loads it from now on (3.8.1): one at the top, above it or at the top of the inner repository by a line in `CLAUDE.md`, one in a folder by a new file of one line, `CLAUDE.md` beside it, or for the inner repository a rule in `.claude/rules/`;
- each agent of the project's own named `architect`, `performance-analyst`, `api-designer` or `design-auditor`: it keeps its work, and Soliton's agent of that name is not written into `CLAUDE.md` (3.1); when `CLAUDE.md` names Soliton's already, say that the tasks go to that one until the user removes the line;
- each file: new, or what is added to it, or "stays as it is";
- by name, what `.claude/settings.json` gets: the permissions, with what is not read (`.env` files) and what asks first (a force push); the size at which Claude Code compacts a session by itself; that the plugin `soliton` from the GitHub repository `webmint/soliton` is switched on for everyone who works in this repository, and that these servers of `.mcp.json` start without a question: [their names]; and the answer on the prompt cache, when it was asked: on Yes `"promptCacheTtl": "1h"` in `.claude/settings.json`, on No, also a No that is only the default taken, `"PROMPT_CACHE_1H": "off"` in `.claude/project-config.json`.

Ask: "Write this?" — **Yes** / **Change something** (then show the overview again). The yes covers what was shown and nothing else.

### 3.1: Generate CLAUDE.md

Read `<PLUGIN>/templates/CLAUDE.project.md` and generate `CLAUDE.md` at project root: only the project's facts. Soliton's general rules come from a hook of the plugin; copy none of them here.

Replace ALL placeholders:
- `{{PROJECT_NAME}}` — project name from package.json or user input
- `{{PROJECT_TYPE}}` — frontend/backend/fullstack/library
- `{{FRAMEWORK}}` — primary framework
- `{{LANGUAGE}}` — primary language
- `{{BUILD_TOOL}}` — build tool
- `{{BUILD_COMMAND}}` — actual build command. Detection: (1) `scripts.build` in package.json → `npm run build` / `yarn build` / `pnpm build` depending on lockfile, (2) `scripts["build:prod"]` → same pattern, (3) Makefile `build` target → `make build`, (4) Go project → `go build ./...`, (5) Rust project → `cargo build`, (6) None found → `N/A`. For wrapper mode, prefix with `cd SOURCE_ROOT &&`
- `{{TYPE_CHECK_COMMAND}}` — what the CI runs for types, else the project's own scripts (`typecheck`, `type-check`, or one for each part, such as `typecheck:<part>`), else by stack: TypeScript `npx tsc --noEmit` (Vue: `npx vue-tsc --noEmit`), Python `mypy .` when mypy is configured, Go `go vet ./...`, Rust `cargo check`; none: `N/A`. The plain command, without `| head`: a pipe hides its exit code, and `gate.sh` shortens the output. It has to check every package: several scripts become one command (the package manager's own form for all, or ` && `), and when packages have to be built first, the build stands before it. Wrapper mode: the same prefix
- `{{LINT_COMMAND}}` — the project's lint command, in the same form
- `{{STATE_MANAGEMENT}}` — state management solution (or "N/A")
- `{{API_LAYER}}` — GraphQL/REST/tRPC
- `{{ARCHITECTURE}}` — architecture pattern
- `{{ERROR_HANDLING}}` — error handling strategy
- `{{STYLING}}` — CSS framework/approach
- `{{MONOREPO_TOOL}}` — monorepo tool (or "N/A")
- `{{SOURCE_ROOT}}` — `.` for standalone projects, or the inner folder name for wrapper mode (e.g., `client-project`)
- `{{PROJECT_STRUCTURE}}` — generate a tree of the actual project structure (scanning SOURCE_ROOT)
- `{{DEV_COMMANDS}}` — actual dev/build/test/lint commands from `package.json` scripts, `Makefile`, `pyproject.toml` (from SOURCE_ROOT), no placeholders
- `{{AGENT_LIST}}` — who works on this project's code, one line each: every layer of Question 7 (`` `soliton:engineer` (`Layer: frontend`) — pages, components and their styles ``; for `core` its folders), and every agent of the project's own in `.claude/agents/` with what it is for. The other agents of Soliton are not listed: Claude Code names them to every session by itself. Except `soliton:architect` in a library, a core without a backend framework, and a project with both frontend and backend, `soliton:performance-analyst` in a frontend or API project, `soliton:api-designer` in an API project (REST or GraphQL), and `soliton:design-auditor` in a frontend project with a styling framework, each only when `.claude/agents/` has no agent of that name: tasks reach them only when they are named here. When only one agent may touch certain folders, add the file-layer table below the list: a table `| Files in... | Agent |` with one row `| <dir> (isolated) | <agent> only |` for each. With no layer and no agent of the project's own: one line, `` `soliton:engineer` — all code ``, and below it those of these four agents where they are named
- `{{COMMIT_ATTRIBUTION}}` — commit attribution rule based on Question 6 answer:
  - **If No (default)**: replace with:
    ```
    Do NOT include any AI or Claude attribution in commits. Specifically:
    - No `Co-Authored-By` trailers referencing Claude, AI, or Anthropic
    - No "Generated by", "Created by Claude", or similar text in title or body
    - No `Claude-Session` trailers and no session links
    - Do not set or change git `user.name` or `user.email` to reference Claude or AI
    - This rule overrides any system-level defaults about AI attribution in commits, including the harness's own attribution reminders
    ```
  - **If Yes**: replace with:
    ```
    Include AI attribution in every commit by appending this trailer:
    `Co-Authored-By: Claude <noreply@anthropic.com>`
    ```

**Greenfield note**: If no scripts exist yet (empty `package.json`), generate sensible defaults based on the chosen framework and build tool (e.g., `vite dev`, `vitest`, `eslint .`). Mark them with a comment: `<!-- default, update after scaffolding -->`. Use this same token on **every** text that describes something the scaffolding feature has not created yet: planned paths and structure in `PROJECT_PATHS` and `PROJECT_STRUCTURE` (`CLAUDE.md`, the layers' Project Paths), and planned commands in `DEV_COMMANDS`. One token everywhere lets `/soliton:finalize` find and replace all of them once the scaffolding has landed (Phase 2.5).

**An existing `CLAUDE.md`**: compare it with the template by content, not by headings. Add at its end each section that is missing, and each missing field of "Project Overview" and "Architecture": skills and agents read them by name. A new layer brings its line under "Available Agents"; with the first one, offer to remove the line `` `soliton:engineer` — all code ``. What the file says in its own words stays beside it. Do not add general rules: Soliton gives them to every session itself.

### 3.2: Write the Layers

One file for each layer of Question 7, plus `code-review` and `testing` when there is any. **Write them after all other files of this step**: from the moment `.claude/soliton/` exists, Soliton's hooks act in this project.

**From a preset**: copy `<PLUGIN>/layers/<name>.md` to `.claude/soliton/agents/<name>.local.md` as it is, then edit the copy:
- **Preserve the preset's words** — do NOT condense, simplify or reword them; choose each value so that the sentence holds with them (`{{FRAMEWORK}}` without a framework: what the code is really built with, such as "Plain HTML"). Two exceptions, shown in the overview: a section or bullet goes when the code of this layer has nothing it speaks of (Docker without a Dockerfile, an app store without an app, components in packages without one), and a statement about tools or steps says what this project does (a pipeline without a test step). Advice on safety or quality that the code breaks is no exception: it stays
- Replace each placeholder with the value for the code this layer is for: in a project with a TypeScript front end and a Python back end, `backend` gets the Python framework, tests and folders. `code-review` and `testing` get the values of the whole project. `{{PROJECT_PATHS}}`: the project's actual source directories for this layer (greenfield: planned paths, marked as the Greenfield note says). `{{TESTING}}`: the test framework. `{{DEFAULT_BRANCH}}`: the branch that 3.8 finds, in wrapper mode the source's. A value the project does not have: `N/A` where it stands alone after a label, and inside a sentence words that say what the project does instead
- Replace `{{TYPE_SAFETY_RULES}}` with bullet points for `{{LANGUAGE}}`: escape-hatch types to avoid, null/optional safety patterns, unsafe cast/assertion patterns, and language-specific type concerns. TypeScript, for example: "No `any` types without justification, use optional chaining for nullable access, no unsafe type assertions." An unfamiliar language gets generic rules: "Avoid escape-hatch types, handle nullable values explicitly, no unsafe type casts."
- Add project-specific patterns you discovered and counted during detection (existing projects) or framework best-practice patterns (greenfield) — add these as NEW sections or append to existing sections, never replace preset content but for the two exceptions above

**The user's own text**: word for word, under a heading with the layer's name. An empty layer is refused at every launch: without a text write no file, and name the layer in the summary.

### 3.3: Generate settings.json

Read `<PLUGIN>/templates/settings.project.json` and write `.claude/settings.json`. An existing file is merged, object by object: inside `permissions`, `env`, `enabledPlugins` and `extraKnownMarketplaces` too, only the missing keys are added, and each missing rule goes to the end of its list in `permissions`. Of `deny` and `ask` the rules on `.env` are added only when none of the project's own names `.env` there, and those on a force push only when none names `git push`: the user has decided. A rule in `.claude/settings.local.json` counts too; read that file, do not write it. Beside `"enableAllProjectMcpServers": true` the key `enabledMcpjsonServers` has no effect: do not add it, offer the exchange that "A Further Run" describes, on a first run too. Ask the user only where the same key already has another value.

**Context limit**: not asked. With the template's `autoCompactWindow` Claude Code compacts near 250k tokens and work is not stopped. A value already there stays; beside one in `.claude/settings.local.json` the key is not added, and beside a `SOLITON_CONTEXT_*` value in either file not unasked: a further run offers it ("A Further Run"). A 200k model gets `200000`.

**Prompt cache** (Question 7): on **Yes** add the key `"promptCacheTtl": "1h"` (Claude Code 2.1.242 or later; the main session only). Not `ENABLE_PROMPT_CACHING_1H`: it also makes the subagents' cache writes dearer, and their calls rarely pause for five minutes. On **No** write no cache key here; 3.8 records the answer.

**Commit attribution** (Question 6): if the answer is **No**, also add this key to `settings.json`, so Claude Code itself stops adding attribution and no longer contradicts the CLAUDE.md rule:
```json
"attribution": { "commit": "", "pr": "", "sessionUrl": false }
```
Empty strings and `sessionUrl: false` work on every Claude Code version that knows `attribution`; do not use the older `includeCoAuthoredBy` key (deprecated). If the answer is **Yes**, leave `attribution` unset.

Claude Code may ask the user about this write or refuse it, because it widens permissions. When it is refused, do not try another way: show the user the whole text for the file, ask them to save it themselves, and go on when they say it is done.

### 3.4: Generate Memory

Read `<PLUGIN>/templates/MEMORY.project.md` and generate `.claude/memory/MEMORY.md`.

Pre-populate with:
- Project structure summary
- Key file paths
- Architecture pattern notes
- Any patterns you discovered during detection

Replace `{{WORKSPACE_MODE}}` with `standalone` or `wrapper`, and `{{SOURCE_ROOT}}` with `.` or the inner folder name.

### 3.5: Create constitution.md stub

Read `<PLUGIN>/templates/constitution.project.md` and copy it to `constitution.md` at project root. Replace header placeholders (`{{PROJECT_NAME}}`, `{{DATE}}`, `{{PROJECT_TYPE}}`, `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{ERROR_HANDLING}}`, `{{TESTING}}`) with actual values from detection and user answers. Leave all `_Run /soliton:constitute to populate_` sections and all `[universal]` sections intact — these are the sentinel strings that other commands check to verify the constitution has been populated.

### 3.6: Create docs/ folder

Create the documentation directory structure:
```
docs/
  overview.md              # Stub with project name and "TODO: populate after /soliton:constitute"
  architecture.md          # Stub with "TODO: populate after /soliton:constitute"
  api/                     # Empty directory (created with .gitkeep) — only if API project
  guides/                  # Empty directory (created with .gitkeep)
```

The document of an area gets its place when it is written (`project-docs.py place`), so no folder is made for it.

For **existing projects**: If a `docs/` directory already exists, do NOT overwrite it. Warn the user and skip this step.

For **greenfield projects**: Create the stubs. The tech-writer agent will populate them as features are built.

### 3.7: Wrapper Mode Setup (wrapper only)

1. **Add inner folder to .gitignore**: append the line `[SOURCE_ROOT]/` to the wrapper's `.gitignore` (create it when missing), so that the wrapper repo does not track it.

2. **Check for inner project's .claude/**: when it has one, tell the user that in a session started in the wrapper root this wrapper's `.claude/` takes precedence.

### 3.8: Write Project Config

Write `.claude/project-config.json` with the values that Soliton's skills and scripts read there. Every other value stands once, in `CLAUDE.md` or in a layer. Example:

```json
{
  "SOURCE_ROOT": ".",
  "DEFAULT_BRANCH": "main",
  "PROJECT_MODE": "existing",
  "MODEL_THINK": "", "MODEL_DO": "", "MODEL_VERIFY": "",
  "EFFORT_THINK": "", "EFFORT_DO": "", "EFFORT_VERIFY": "",
  "AC_VERIFICATION": "auto",
  "AC_VERIFICATION_URL": "http://localhost:5173",
  "AC_VERIFICATION_API_BASE": "",
  "DELIVERY_MODE": "autonomous",
  "DELIVERY_GATES": "",
  "MERGE_MODE": "pr",
  "REVIEW_BEFORE_PUSH": "on",
  "ROADMAP_FILE": "",
  "PUSH_REMOTE": "origin",
  "PUSH_BRANCH_PREFIXES": "spec/ fix/ refactor/ chore/",
  "PR_VIEW_COMMAND": "gh pr view <N> --json number,title,body,author,headRefName,headRefOid,baseRefName,url,closingIssuesReferences",
  "PR_DIFF_COMMAND": "gh pr diff <N>",
  "PR_SEARCH_COMMAND": "gh pr list --search \"<KEY> in:title\" --state all --json number,title,url",
  "PR_HEAD_REF": "pull/<N>/head",
  "PR_REMOTE": "",
  "ISSUE_TRACKER": "none",
  "ISSUE_KEY_PATTERN": "",
  "JIRA_MCP_SERVER": "",
  "JIRA_SITE": "",
  "RELATED_WORKSPACES": ""
}
```

`PROJECT_MODE` is `greenfield` or `existing` (STEP 0.5). `AC_VERIFICATION` is always `auto`, `browser-only`, `api-only` or `off` (Question 8 skipped: the value it suggests for this project, else `off`). Every value is a JSON string; a key of Question 7 or 10, or an address of Question 8, that is skipped or does not apply is `""`. `PR_CHECK_COMMAND` is never proposed: it runs the PR author's code (`_review-pr-config.md`). Placeholders `<N>` and `<KEY>` stay literal: commands replace them at run time. The other keys of an existing file stay, but for a `REVIEW_PR_AFTER_OPEN` when Question 9 was asked.

**Detecting DEFAULT_BRANCH**: Use this cascade during Step 1:
1. `git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null` → parse branch name
2. The first of `main`, `master`, `develop` that `git show-ref --verify --quiet refs/heads/<name>` finds
3. None: `main`

**Optional delivery keys** (Question 9; a missing key means its default, so older configs need no migration): `DELIVERY_MODE` (`interactive` | `autonomous`; missing = `interactive`), and in autonomous mode `DELIVERY_GATES`, `MERGE_MODE`, `PR_APPROVAL`, `REVIEW_BEFORE_PUSH`, `REVIEW_PR_AFTER_OPEN`, `ROADMAP_FILE`, `PUSH_REMOTE`, `PUSH_BRANCH_PREFIXES`. Every value is a JSON string.

**Optional parts key** (Question 11): `RELATED_WORKSPACES`, written as one string on **Yes** and as `""` on **No**, like the skipped Question 10 keys. `""` and `"N/A"` mean off.

**The No to the prompt cache** (Question 7): `"PROMPT_CACHE_1H": "off"`. The key has this one value and is written only on No, in a first run too, also when it is only the default taken. With it no run asks again. It is a record and switches nothing: Claude Code does not read it. On Yes, and when a cache name was found, leave the key out, not even as `""`. Never record a No as `"promptCacheTtl": "5m"`: that shortens the hour of a subscription.

### 3.8.1: The Team's AGENTS.md

Claude Code reads no `AGENTS.md` beside a `CLAUDE.md`. Run `python3 "<PLUGIN>/scripts/agents-md.py" --root .` and write what it prints: a line for `CLAUDE.md` at its end, under `## Project Instructions` (into a kept `CLAUDE.md` after a yes), the new files as printed. Read each `AGENTS.md` against `CLAUDE.md` and Soliton's general rules (`<PLUGIN>/lib/_session-rules.md`, `_session-flow.md` and `_session-state.md` beside it); the summary lists every contradiction, and you change neither side.

### 3.9: Create the Project Binding

Create `.claude/quality-profile.json`, the per-project binding of the generic quality mechanisms: `python3 "<PLUGIN>/scripts/quality_profile.py" init --integration-ref <ref> --profile .claude/quality-profile.json` writes every key present and unset (an empty value; the mechanism then runs in its manual form), except `integrationRef` and `auditGate`, and in wrapper mode `sourceIntegrationRef`: when it prints that this one is unset, ask which branch the source's feature branches start from and write it (`origin/develop`, or `develop` when the source has no remote). `<ref>` is the integration branch that exists: `origin/<DEFAULT_BRANCH>` when `git rev-parse --verify --quiet origin/<DEFAULT_BRANCH>` finds it, else the local `<DEFAULT_BRANCH>`. When neither is there, take the branch for both, `<ref>` and `DEFAULT_BRANCH`, from the user ("Which branch is finished work merged into?"), in a repository without a commit from `git symbolic-ref --short HEAD`. In wrapper mode both are branches of the workspace's own repository, not of the inner one. The audit gate is on by default, active from the first feature spec (an audit after every 3 merged feature specs), while patterns are cheap to fix. Then run `python3 "<PLUGIN>/scripts/quality_profile.py" validate --profile .claude/quality-profile.json`. Fill nothing else here: `/soliton:constitute` and `/soliton:onboard` fill most keys from the constitution and the codebase; `ratchets`, `baselineFile` and `semanticClones` are filled by hand when the project adopts a clone detector or a counted rule. A count ratchet gets a `locationsCommand` too (`file:line` per place).

**From where the audit gate counts.** It counts every finished feature, those from before the gate too, so a project with a history would be asked for an audit before its first task. Look only while there is no `.claude/soliton/setup-complete`: later a yes would waive an audit that is due. With the binding in place, a new one or one that was there, run `python3 "<PLUGIN>/scripts/audit-gate.py" --profile .claude/quality-profile.json status --json`. Nothing to ask: it fails or says that the gate is unset, `specsSinceAudit` is 0, or the binding has a `countFrom`. Otherwise ask, with the question tool and all of it in the question: "[specsSinceAudit] finished features are on [ref] already[, since the audit of (date)]. The project is asked for an audit of the whole code after every [every] of them, so [before the first task | after (how many are missing) more]. Count only what is finished from now on?"
- **Only from now on** (recommended): the old ones never call for an audit, the first is due after [every] new features; `/soliton:audit` runs at any time by hand [the binding was there and the number has reached `every`: an audit that is due now is waived with it]
- **All of them**

On the first answer add `"countFrom": "<hash>"` to `auditGate`, and to a binding that was there nothing else; then `validate` again. `<hash>` is the whole hash that `git rev-parse <ref>` prints, with the `ref` of the status: the tip of the integration branch, not a commit that only the branch of this setup has, which a squash would lose. The last audit's triage is not done (`triage` is `false`): say with the question that this holds the gate shut all the same.

### 3.10: Ignore Lines and the MCP Server

- `.gitignore`: add each of these lines that it lacks (create the file if it doesn't exist): `.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`.
- `.mcp.json`: add this server beside the project's own, unless one of that name is there:
  ```json
  "context7": { "command": "npx", "args": ["-y", "@upstash/context7-mcp@4.9.20"] }
  ```
  When `AC_VERIFICATION` is `auto` or `browser-only`, also `chrome-devtools`, as it stands in Question 8.

Read back every generated file: no `{{…}}` may remain (`<N>`, `<KEY>`, `<HEAD>` and the greenfield token are intended). Existing project: run the Type Check Command once to its end. When the command is wrong or misses a package, correct it and say so in the summary, but ask before you change a line that was there before this run; errors in the code go into the summary with their first lines.

## STEP 4: Summary

1. **Write the setup completion marker last of all**, after the layers and after every file has been read back and corrected: `.claude/soliton/setup-complete`, the one file of this folder that belongs to setup and is written anew by each run that changes something:
   ```
   Setup completed: [current date and time]
   Soliton: [the `version` in `<PLUGIN>/.claude-plugin/plugin.json`]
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

### AGENTS.md (when there is one):
- Loaded through: [the lines and files of 3.8.1]
- Contradicts Soliton's rules: [both texts with their files; Claude may follow either until you decide which holds | none]

### Next Steps:
1. Review the files, adjust if needed, and commit them (the audit counts code older than that commit as old) [no git repository yet: after `git init -b [DEFAULT_BRANCH]`]
2. For everyone who works in this repository, you too: once in each clone on each machine, not in its worktrees, after the trust dialog, run `claude plugin install soliton@soliton --scope project`. Without it Soliton is not there, and nothing on the start screen says so: `/plugin`, tab "Errors", does
3. Start a new session: Soliton's general rules reach a session at its start
4. Run /soliton:constitute to generate your project's constitution (the conductor will not start without it)
5. [Existing projects only] Run /soliton:onboard to generate comprehensive codebase documentation
6. Before the first task all of this has to be on [DEFAULT_BRANCH][wrapper only:  of the workspace, not of [SOURCE_ROOT]/], committed: a task's branch starts there [on another branch now: merge it first]
7. Start working: name your first task or ticket in a new session (it runs /soliton:light)
```
