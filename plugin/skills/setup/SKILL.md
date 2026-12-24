---
description: Project Initialization Wizard
---

# /soliton:setup — Project Initialization Wizard

You are running the initial setup wizard for Soliton. Your job is to analyze the current project, ask the user targeted questions, and write the project's own part. Never guess: a value you cannot detect is asked, except the defaults and generated text this file names (`N/A`, greenfield defaults).

`<PLUGIN>` in the step files, the checklists and the further parts of this skill is `${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of the project, a commit message or a report, write neither, only the file's name.

Check first, in this order, and STOP at the first that fails. Before that, ask and write nothing:

1. `python3 --version` prints 3.9 or newer, and this session has the Bash tool. Otherwise: "Soliton's checks and hooks run on `python3` 3.9 or newer, on Windows also on Git Bash. Install it, then run `/soliton:setup` again."
2. There is no `.claude/template-version`. Otherwise: "This project runs AIDevTeamForge [version]. Soliton does not convert such a project, and both at once would give every session two sets of rules and hooks. Nothing was changed. To move it by hand, remove what Forge installed, `.claude/template-version` included, its hooks in `.claude/settings.json` and its general rules in `CLAUDE.md`, and keep what is yours: `specs/`, `bugs/`, `docs/`, `constitution.md`, `.claude/memory/`, `.claude/project-config.json`, `.claude/quality-profile.json` (in it, set `auditGate` to `{}` and remove every command that runs a script of Forge) and agents of your own. Then run `/soliton:setup` again."
3. The session was started in the project's folder. When this folder lies below the top of its git repository, ask which of the two is the project (the top is recommended). When it is the other one: "Start a session in [folder] and run `/soliton:setup` there."

## A Further Run

When `.claude/soliton/` exists, setup ran before, was cut off, or the folder was made by hand. What the project has is then the answer to its question: read the values from `CLAUDE.md`, the layers, `.claude/project-config.json` and `.claude/settings.json` (no key there that begins with `SOLITON_CONTEXT_`: 200k), and ask nothing they answer. Go through the steps below and offer only:

- a layer for a kind of code that STEP 1 finds and that has neither a layer nor an agent of the project's own (Question 7);
- a file, section, field, key or line that STEP 3 writes and that is missing;
- a question of STEP 2 that no earlier run asked;
- a value that the code now contradicts (a command that is gone, another framework): show what the file says and what you found. In a layer only name it: the user changes it.

A layer is never compared with its preset and never brought up to date: it belongs to the project. When there is nothing to offer, say so and change nothing.

## STEP 0: Workspace Mode Detection

Before scanning source code, determine whether this is a standalone project or a wrapper workspace.

### 0.1: Auto-Detect Nested Git Repos

Scan for directories at depth 1 (direct children of the workspace root) that contain a `.git/` directory. Exclude `node_modules`, `.git`, and hidden directories (directories starting with `.`).

### 0.2: Present Finding & Ask

**If exactly one nested `.git` directory is found** (e.g., `client-project/.git`):
Use AskUserQuestion: "I found a nested git repository at `[folder-name]/`. Is this a wrapper workspace where Claude artifacts live here and the actual source code lives in that subfolder?"
- Yes, this is a wrapper around `[folder-name]`
- No, this is a standalone project

**If zero nested `.git` directories are found:**
Use AskUserQuestion: "Is this a standalone project, or a wrapper workspace around a client project folder?"
- Standalone project (default)
- Wrapper workspace (then ask: "Which folder contains the client's source code?")

**If multiple nested `.git` directories are found:**
Use AskUserQuestion: "I found multiple nested git repositories: [list]. Is this a wrapper workspace? If so, which folder is the primary source root?"
- Standalone (default)
- Wrapper around [user picks one]

### 0.3: Set Source Root

Store the result for use in all subsequent steps:
- **Standalone**: `SOURCE_ROOT = "."`
- **Wrapper**: `SOURCE_ROOT = "[folder-name]"` (e.g., `client-project`)

If wrapper mode:
- Inform the user: "Wrapper mode activated. Source root: `[folder-name]/`. All Claude artifacts will live in the wrapper root. I'll scan the source code inside `[folder-name]/`."
- Never create a Claude artifact (`.claude/`, `specs/`, `docs/`, `constitution.md`, `CLAUDE.md`) inside SOURCE_ROOT
- Verify the inner folder exists and contains files

## STEP 0.5: Greenfield Detection

Check if the project is new/empty. **When scanning source files, use the SOURCE_ROOT path** (`.` for standalone, `[folder-name]/` for wrapper).

1. Count source files inside SOURCE_ROOT (exclude `node_modules`, `.git`, `dist`, `build`, config files at root)
2. If **0-5 source files** (or only scaffold boilerplate from `create-vite`, `create-next-app`, `npm init`, etc.), this is a **GREENFIELD PROJECT**
3. If **6+ meaningful source files**, this is an **EXISTING PROJECT**

**If greenfield:**
- Skip auto-detection of architecture patterns, error handling patterns, and state management (there's no code to scan)
- Still check for `package.json`, `tsconfig.json`, and config files (these exist even in scaffolds)
- In Step 2, ask MORE questions since there's less to auto-detect
- In Step 3, use framework best practices for defaults instead of extracted patterns
- When writing layers, use framework-idiomatic patterns instead of project-specific ones

Inform the user: "This appears to be a [new/existing] project. I'll [ask you about your intended stack / analyze your existing codebase] to set things up."

## STEP 1: Auto-Detect Project Structure

**All scanning in this step targets SOURCE_ROOT** (STEP 0.3). Resolve all file paths (`package.json`, `tsconfig.json`, etc.) relative to SOURCE_ROOT.

Silently scan the project to detect as much as possible before asking questions. For greenfield projects, only scan config files. For existing projects, scan everything. Look for:

**Package managers & monorepo:**
- `package.json` → npm/yarn/pnpm, check `workspaces` field
- `pnpm-workspace.yaml` → pnpm workspaces
- `turbo.json` → Turborepo
- `nx.json` → Nx
- `lerna.json` → Lerna

**Frameworks:**
- `vue` or `nuxt` in dependencies → Vue/Nuxt
- `react` or `next` in dependencies → React/Next.js
- `svelte` or `@sveltejs/kit` in dependencies → Svelte/SvelteKit
- `angular` in dependencies → Angular
- `astro` in dependencies → Astro
- `@remix-run/react` in dependencies → Remix
- `express` or `fastify` or `koa` or `hono` in dependencies → Node.js backend
- `nestjs` in dependencies → NestJS
- `django` or `flask` in `requirements.txt` / `pyproject.toml` → Python backend

**Mobile frameworks:**
- `react-native` in dependencies → React Native
- `expo` in dependencies → Expo (React Native)
- `flutter` in `pubspec.yaml` → Flutter
- `.xcodeproj` or `.xcworkspace` presence → iOS native (Swift)
- `build.gradle.kts` with `com.android.application` plugin → Android native (Kotlin)
- `ios/` + `android/` directories → cross-platform mobile

**TypeScript:**
- `tsconfig.json` presence and `strict` setting
- Check if `strict: true` or individual strict flags

**Testing:**
- `vitest` in dependencies → Vitest
- `jest` in dependencies → Jest
- `playwright` or `@playwright/test` → Playwright
- `cypress` → Cypress
- `pytest` in requirements → Pytest

**Linting:**
- `.eslintrc.*` or `eslint.config.*` → ESLint (note config style: flat vs legacy)
- `prettier` in dependencies → Prettier
- `.pylintrc` or `ruff.toml` → Python linting

**Styling:**
- `tailwindcss` in dependencies → Tailwind
- `sass` or `scss` in dependencies → SCSS
- `styled-components` or `@emotion` → CSS-in-JS

**State management:**
- `pinia` → Pinia
- `redux` or `@reduxjs/toolkit` → Redux
- `zustand` → Zustand
- `vuex` → Vuex (legacy)

**API layer:**
- `@apollo/client` or `graphql` → GraphQL
- `axios` or `@tanstack/react-query` → REST
- `trpc` → tRPC

**Build tools:**
- `vite` → Vite
- `webpack` → Webpack
- `esbuild` → esbuild
- `turbopack` → Turbopack

**Architecture patterns** (scan source code structure):
- `src/domain/`, `src/data/`, `src/presentation/` → Clean Architecture
- `src/bloc/` or `BLoC` in filenames → BLoC pattern
- `src/controllers/`, `src/models/`, `src/views/` → MVC
- `src/modules/` with self-contained folders → Modular/Feature-based
- `src/stores/` → Store-based state management
- `src/screens/` or `src/navigation/` → Mobile screen-based architecture

**Error handling patterns** (scan a few source files):
- `Either`, `Left`, `Right` imports → Either/Result pattern (purify-ts, fp-ts, neverthrow)
- Mostly `try/catch` → Traditional error handling

**Runtimes:**
- `deno.json` or `deno.jsonc` → Deno
- `bun.lockb` or `bunfig.toml` → Bun

**Other:**
- `Dockerfile` → Docker
- `.github/workflows/` → GitHub Actions CI/CD
- `Makefile` → Make-based build
- Python `pyproject.toml` / `setup.py` → Python project
- `go.mod` → Go project
- `Cargo.toml` → Rust project

## STEP 2: Present Findings & Ask Questions

Present what you detected in a clear summary, then ask the user to confirm and fill gaps.

Use AskUserQuestion for each category. Batch related questions. Example flow:

### Question 1: Project Type
"I detected [findings]. What type of project is this?"
- Frontend application
- Backend API/service
- Full-stack application
- Library/package
(let user pick or type custom)

### Question 2: Primary Framework & Language
"I found [framework] with [language]. Is this correct?"
- Confirm detected stack
- Correct if wrong
(show what you detected, let them adjust)

### Question 3: Architecture Pattern
**Existing**: "I see [pattern indicators]. Which architecture pattern does this project follow?"
**Greenfield**: "Which architecture pattern do you want to follow?"
- Clean Architecture (layers: data, domain, presentation)
- MVC/MVVM
- Feature-based/Modular
- Simple/Flat structure
- Other (describe)

### Question 4: Error Handling Strategy
**Existing**: "I found [pattern indicators]. How does this project handle errors?"
**Greenfield**: "How should this project handle errors?"
- Either/Result monads (purify-ts, fp-ts, neverthrow)
- Try/catch with custom error types
- Traditional try/catch
- HTTP error codes (backend)
- Mixed

### Question 5: Additional Context
"Anything else I should know about this project? (team conventions, external services, special patterns, deployment targets)"
- Free text input

### Question 6: AI Attribution in Commits
"Should commits created by Claude include AI co-author attribution (Co-Authored-By trailer)?"
- No — commits will have no AI/Claude mention (recommended, default)
- Yes — commits will include `Co-Authored-By: Claude <noreply@anthropic.com>`

(Default to "No" if the user skips or doesn't have a preference.)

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

Then ask: "Agents are grouped into three tiers based on the reasoning they require. Which model and which effort should each tier use?"

| Tier | Soliton's own | Agents | Purpose |
|------|---------------|--------|---------|
| **Think** | Opus, `high` | architect, security reviewer | Design decisions, interface contracts, security analysis — requires deep reasoning |
| **Do** | Sonnet, `medium` | engineer, runtime debugger, performance analyst | Building code following established patterns — benefits from speed |
| **Verify** | Sonnet, `medium` | code reviewer, test engineer, acceptance-criteria verifier | Code review, AC verification, test generation — needs to understand intent but not design from scratch |

- **Soliton's own** (default): every agent keeps the exact model version and the effort that Soliton ships
- **My own choice**: for each tier a model (`opus`, `sonnet`, `haiku`, `fable`), an effort (`low`, `medium`, `high`, `xhigh`, `max`), both or neither → `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY`, `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY`. Say with the question: such a model is an alias. When the session runs on a model of the same family, the agent takes the session's version. Otherwise Claude Code decides which version the alias stands for, and that can be an older one than Soliton's own; `ANTHROPIC_DEFAULT_SONNET_MODEL` and its siblings fix it

On a first run in a project whose `.claude/project-config.json` has such values already, offer first to keep those that are right. The writer of `/soliton:onboard` and the runners of `/soliton:conduct`, except the one for a wave, follow the model of Think or Do; the architect as a reviewer of plans follows the model of Do and the effort of Think. The writer of all other documents, the independent reviewers and the search agent keep Soliton's own.

Then ask, unless `env` in `.claude/settings.json` has a key that begins with `SOLITON_CONTEXT_`: "Which context window does your main session use?" — **200k** (default) or **1M**. The context guard asks to wind down and then to stop: at 150K and 170K tokens for 200k, at 200K and 250K for 1M (step 3.3). That is far below 1M on purpose: every turn reads the whole context again, so a smaller one costs less. With a wrong answer it stops a 1M session too early, or never speaks in a 200k session.

### Question 10: Issue Tracker
Used by `/soliton:research` (reads an issue the topic names).

"Which issue tracker does the team use?"
- **None** (default) — `ISSUE_TRACKER: "none"`.
- **Jira** — an MCP server with tools that read one issue by key, its reporter and its comments (the Atlassian server's `getJiraIssue`, `listJiraIssueComments`). Ask for the server name as it appears in its tool names `mcp__<server>__…` (default `atlassian`; propose a connected server with the read tool) → `JIRA_MCP_SERVER`, and for the site when the account has several (`acme.atlassian.net`) → `JIRA_SITE`. Key pattern default `[A-Z][A-Z0-9]+-[0-9]+`.
- **GitHub Issues** — read with `gh issue view`. Key pattern default `#[0-9]+`.

Show the key pattern default and let the user replace it → `ISSUE_KEY_PATTERN`.

## STEP 3: Write the Project's Part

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

### 3.1: Generate CLAUDE.md

Read `${CLAUDE_PLUGIN_ROOT}/templates/CLAUDE.project.md` and generate `CLAUDE.md` at project root.

Replace ALL placeholders:
- `{{PROJECT_NAME}}` — project name from package.json or user input
- `{{PROJECT_TYPE}}` — frontend/backend/fullstack/library
- `{{FRAMEWORK}}` — primary framework
- `{{LANGUAGE}}` — primary language
- `{{BUILD_TOOL}}` — build tool
- `{{BUILD_COMMAND}}` — actual build command. Detection: (1) `scripts.build` in package.json → `npm run build` / `yarn build` / `pnpm build` depending on lockfile, (2) `scripts["build:prod"]` → same pattern, (3) Makefile `build` target → `make build`, (4) Go project → `go build ./...`, (5) Rust project → `cargo build`, (6) None found → `N/A`. For wrapper mode, prefix with `cd SOURCE_ROOT &&`
- `{{TYPE_CHECK_COMMAND}}` — the project's own script (`typecheck`, `type-check`), else by stack: TypeScript `npx tsc --noEmit` (Vue: `npx vue-tsc --noEmit`), Python `mypy .` when mypy is configured, Go `go vet ./...`, Rust `cargo check`; none: `N/A`. The plain command, without `| head`: a pipe hides its exit code, and `gate.sh` shortens the output. Wrapper mode: the same prefix
- `{{LINT_COMMAND}}` — the project's lint command, in the same form
- `{{STATE_MANAGEMENT}}` — state management solution (or "N/A")
- `{{API_LAYER}}` — GraphQL/REST/tRPC
- `{{ARCHITECTURE}}` — architecture pattern
- `{{ERROR_HANDLING}}` — error handling strategy
- `{{STYLING}}` — CSS framework/approach
- `{{MONOREPO_TOOL}}` — monorepo tool (or "N/A")
- `{{SOURCE_ROOT}}` — `.` for standalone projects, or the inner folder name for wrapper mode (e.g., `client-project`)
- `{{PROJECT_STRUCTURE}}` — generate a tree of the actual project structure (scanning SOURCE_ROOT)
- `{{DEV_COMMANDS}}` — actual dev/build/test/lint commands from package.json scripts (from SOURCE_ROOT)
- `{{AGENT_LIST}}` — who works on this project's code, one line each: every layer of Question 7 (`` `soliton:engineer` (`Layer: frontend`) — pages, components and their styles ``), and every agent of the project's own in `.claude/agents/` with what it is for. The other agents of Soliton are not listed: Claude Code names them to every session by itself. Except `soliton:architect` in a library, a core without a backend framework, and a project with both frontend and backend, and `soliton:performance-analyst` in a frontend or API project: tasks reach them only when they are named here. When only one agent may touch certain folders, add the file-layer table below the list: a table `| Files in... | Agent |` with one row `| <dir> (isolated) | <agent> only |` for each. With no layer and no agent of the project's own: one line, `` `soliton:engineer` — all code ``, and below it the architect's and the performance analyst's where they are named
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

Fill the commands section with REAL commands from the project's `package.json` scripts (or `Makefile`, `pyproject.toml`, etc.). Do NOT use placeholder commands.

**Greenfield note**: If no scripts exist yet (empty `package.json`), generate sensible defaults based on the chosen framework and build tool (e.g., `vite dev`, `vitest`, `eslint .`). Mark them with a comment: `<!-- default, update after scaffolding -->`. Use this same token on **every** text that describes something the scaffolding feature has not created yet: planned paths and structure in `PROJECT_PATHS` and `PROJECT_STRUCTURE` (`CLAUDE.md`, the layers' Project Paths), and planned commands in `DEV_COMMANDS`. One token everywhere lets `/soliton:finalize` find and replace all of them once the scaffolding has landed (Phase 2.5).

**An existing `CLAUDE.md`**: compare it with the template by content, not by headings. Add at its end each section that is missing, and each missing field of "Project Overview" and "Architecture": skills and agents read them by name. A new layer brings its line under "Available Agents"; with the first one, offer to remove the line `` `soliton:engineer` — all code ``. What the file says in its own words stays beside it. Do not add general rules: Soliton gives them to every session itself.

### 3.2: Write the Layers

One file for each layer of Question 7, plus `code-review` and `testing` when there is any. **Write them after all other files of this step**: from the moment `.claude/soliton/` exists, Soliton's hooks act in this project.

**From a preset**: copy `${CLAUDE_PLUGIN_ROOT}/layers/<name>.md` to `.claude/soliton/agents/<name>.local.md` as it is, then edit the copy:
- **Preserve ALL preset content** — do NOT condense, simplify, or remove sections from the preset. Its words stay; choose each value so that the sentence holds with them (`{{FRAMEWORK}}` without a framework: what the code is really built with, such as "Plain HTML")
- Replace each placeholder with the value for the code this layer is for: in a project with a TypeScript front end and a Python back end, `backend` gets the Python framework, tests and folders. `code-review` and `testing` get the values of the whole project. `{{PROJECT_PATHS}}`: the project's actual source directories for this layer (greenfield: planned paths, marked as the Greenfield note says). `{{TESTING}}`: the test framework. `{{DEFAULT_BRANCH}}`: the branch that 3.8 finds, in wrapper mode the source's. A value the project does not have: `N/A` where it stands alone after a label, and inside a sentence words that say what the project does instead
- Replace `{{TYPE_SAFETY_RULES}}` with language-appropriate type safety rules. Generate 3-5 bullet points covering: escape-hatch types to avoid, null/optional safety patterns, unsafe cast/assertion patterns, and any language-specific type concerns. Base these on `{{LANGUAGE}}` — use your knowledge of the language's type system. Example for TypeScript: "No `any` types without justification, use optional chaining for nullable access, no unsafe type assertions." Example for Dart: "No `dynamic` without justification, proper null safety with `late`/`required`, avoid `as` casts." For unfamiliar languages, generate generic rules: "Avoid escape-hatch types, handle nullable values explicitly, no unsafe type casts."
- Add project-specific patterns you discovered during detection (existing projects) or framework best-practice patterns (greenfield) — add these as NEW sections or append to existing sections, never replace preset content

**The user's own text**: word for word, under a heading with the layer's name. An empty layer is refused at every launch: without a text write no file, and name the layer in the summary.

### 3.3: Generate settings.json

Read `${CLAUDE_PLUGIN_ROOT}/templates/settings.project.json` and write `.claude/settings.json`. An existing file is merged, object by object: inside `permissions`, `env`, `enabledPlugins` and `extraKnownMarketplaces` too, only the missing keys are added, and each missing rule goes to the end of `permissions.allow`. Ask the user only where the same key already has another value.

**Context window** (Question 7): write `"env": { "SOLITON_CONTEXT_WARN": "200000", "SOLITON_CONTEXT_STOP": "250000" }` for **1M**, with or without `/autocompact 1M` (merge into an existing `env` object). For 200k, add nothing. When `env` already has a key that begins with `SOLITON_CONTEXT_`, it stays as it is and none is added: that is the project's answer.

**Commit attribution** (Question 6): if the answer is **No**, also add this key to `settings.json`, so Claude Code itself stops adding attribution and no longer contradicts the CLAUDE.md rule:
```json
"attribution": { "commit": "", "pr": "", "sessionUrl": false }
```
Empty strings and `sessionUrl: false` work on every Claude Code version that knows `attribution`; do not use the older `includeCoAuthoredBy` key (deprecated). If the answer is **Yes**, leave `attribution` unset.

Claude Code may ask the user about this write or refuse it, because it widens permissions. When it is refused, do not try another way: show the user the whole text for the file, ask them to save it themselves, and go on when they say it is done.

### 3.4: Generate Memory

Read `${CLAUDE_PLUGIN_ROOT}/templates/MEMORY.project.md` and generate `.claude/memory/MEMORY.md`.

Pre-populate with:
- Project structure summary
- Key file paths
- Architecture pattern notes
- Any patterns you discovered during detection

Replace `{{WORKSPACE_MODE}}` with `standalone` or `wrapper`, and `{{SOURCE_ROOT}}` with `.` or the inner folder name.

### 3.5: Create constitution.md stub

Read `${CLAUDE_PLUGIN_ROOT}/templates/constitution.project.md` and copy it to `constitution.md` at project root. Replace header placeholders (`{{PROJECT_NAME}}`, `{{DATE}}`, `{{PROJECT_TYPE}}`, `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{ERROR_HANDLING}}`, `{{TESTING}}`) with actual values from detection and user answers. Leave all `_Run /soliton:constitute to populate_` sections and all `[universal]` sections intact — these are the sentinel strings that other commands check to verify the constitution has been populated.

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

If wrapper mode is active, perform these additional steps:

1. **Add inner folder to .gitignore**: Append `[SOURCE_ROOT]/` to the wrapper's `.gitignore` file (create `.gitignore` if it doesn't exist). This prevents the wrapper repo from tracking the inner project's files.
   ```
   # Inner project (separate git repo)
   [SOURCE_ROOT]/
   ```

2. **Check for inner project's .claude/**: If the inner project already has a `.claude/` directory, warn the user: "The inner project at `[SOURCE_ROOT]/` already has its own `.claude/` directory. This wrapper's `.claude/` will take precedence for Claude Code running in the wrapper root."

### 3.8: Write Project Config

Write `.claude/project-config.json` with the values that Soliton's skills and scripts read there. Every other value stands once, in `CLAUDE.md` or in a layer. Example:

```json
{
  "SOURCE_ROOT": ".",
  "DEFAULT_BRANCH": "main",
  "PROJECT_MODE": "existing",
  "MODEL_THINK": "", "MODEL_DO": "", "MODEL_VERIFY": "",
  "EFFORT_THINK": "", "EFFORT_DO": "", "EFFORT_VERIFY": "",
  "ISSUE_TRACKER": "none",
  "ISSUE_KEY_PATTERN": "",
  "JIRA_MCP_SERVER": "",
  "JIRA_SITE": ""
}
```

`PROJECT_MODE` is `greenfield` or `existing` (STEP 0.5). Every value is a JSON string; a key of Question 7 or 10 that is skipped or does not apply is `""`. The other keys of an existing file stay.

**Detecting DEFAULT_BRANCH**: Use this cascade during Step 1:
1. `git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null` → parse branch name
2. Check if `main` exists: `git show-ref --verify --quiet refs/heads/main`
3. Check if `master` exists: `git show-ref --verify --quiet refs/heads/master`
4. Check if `develop` exists: `git show-ref --verify --quiet refs/heads/develop`
5. If none found, default to `main`

### 3.9: Create the Project Binding

Create `.claude/quality-profile.json`, the per-project binding of the generic quality mechanisms: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/quality_profile.py" init --integration-ref <ref> --profile .claude/quality-profile.json` writes every key present and unset (an empty value; the mechanism then runs in its manual form), except `integrationRef` and `auditGate`, and in wrapper mode `sourceIntegrationRef`: when it prints that this one is unset, ask which branch the source's feature branches start from and write it (`origin/develop`, or `develop` when the source has no remote). `<ref>` is the integration branch that exists: `origin/<DEFAULT_BRANCH>` when `git rev-parse --verify --quiet origin/<DEFAULT_BRANCH>` finds it, else the local `<DEFAULT_BRANCH>`. When neither is there, take the branch for both, `<ref>` and `DEFAULT_BRANCH`, from the user ("Which branch is finished work merged into?"), in a repository without a commit from `git symbolic-ref --short HEAD`. In wrapper mode both are branches of the workspace's own repository, not of the inner one. In the file it has just written, set `auditGate` to `{}`: the audit it asks for is not in this version of Soliton. Then run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/quality_profile.py" validate --profile .claude/quality-profile.json`. Fill nothing else here: `/soliton:constitute` and `/soliton:onboard` fill most keys from the constitution and the codebase; `ratchets`, `baselineFile` and `semanticClones` are filled by hand when the project adopts a clone detector or a counted rule.

### 3.10: Ignore Lines and the MCP Server

- `.gitignore`: add each of these lines that it lacks (create the file if it doesn't exist): `.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`.
- `.mcp.json`: add this server beside the project's own, unless one of that name is there:
  ```json
  "context7": { "command": "npx", "args": ["-y", "@upstash/context7-mcp@latest"] }
  ```

Read back every generated file: no `{{…}}` may remain (the greenfield token is intended).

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

When this session does not have a skill that a step names, say beside the step that it is not in this version of Soliton yet.
