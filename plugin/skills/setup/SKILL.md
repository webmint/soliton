---
description: Project Initialization Wizard
---

# /soliton:setup — Project Initialization Wizard

You are running the initial setup wizard for Soliton. Your job is to analyze the current project, ask the user targeted questions, and write the project's own part. Never guess: a value you cannot detect is asked, except the defaults and generated text this skill names (`N/A`, greenfield defaults).

`<PLUGIN>` in the step files, the checklists and the further parts of this skill is `${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of the project, a commit message or a report, write neither, only the file's name.

Check first, in this order, and STOP at the first that fails. Before that, ask and write nothing:

1. `python3 --version` prints 3.9 or newer, and this session has the Bash tool. Otherwise: "Soliton's checks and hooks run on `python3` 3.9 or newer, on Windows also on Git Bash. Install it, then run `/soliton:setup` again."
2. No other branch has Soliton already. Look in this folder (in a workspace around another repository only the workspace's own branches count):
   ```bash
   [ -e .claude/soliton ] || git check-ignore -q .claude/soliton/setup-complete 2>/dev/null || git for-each-ref --sort=-committerdate --format='%(refname):./.claude/soliton %(refname:lstrip=2)' refs/heads refs/remotes 2>/dev/null | git cat-file --batch-check='%(objecttype) %(rest)' 2>/dev/null | sed -n -e '/\/HEAD$/d' -e 's/^tree //p'
   ```
   Nothing printed: say nothing. Otherwise `[branch]` is the default branch when it is among them, else the first: "Soliton is set up in this project already, on the branch `[branch]`, but not on `[the current one]`, where you are. A setup here would make a second one beside it. Merge `[branch]` into `[the current one]`, or check it out, and go on with the setup that is there. Nothing was changed. Or do you want a new setup here all the same?" End the turn with it. Go on only when the user wants the new one. Fetch, check out and merge nothing yourself.
3. There is no `.claude/template-version`. Otherwise run `git grep -lE --untracked 'scripts.{1,4}forge|hooks/forge|commands/frg' -- . ':!scripts/forge' ':!.claude/hooks/forge' ':!.claude/commands/frg' ':!.claude/commands/_*' ':!specs'`, in an inner repository too, leave out of the hits what Forge itself installed, and look which scripts that `.claude/quality-profile.json` runs are in `${CLAUDE_PLUGIN_ROOT}/scripts/` too. Then say: "This project runs AIDevTeamForge [version]. Soliton does not convert such a project, and both at once would give every session two sets of rules and hooks. Nothing was changed. Before you delete anything, settle what refers to Forge's folders, because a check, a test or a CI step of your own may need a script there: [each file found, or: I found none]. Then, to move the project by hand, remove what Forge installed, `scripts/forge/` and `.claude/template-version` included, its hooks in `.claude/settings.json` and its general rules in `CLAUDE.md` or `.claude/rules/forge.md`, and keep what is yours: `specs/`, `bugs/`, `docs/`, `constitution.md`, `.claude/memory/`, `.claude/project-config.json`, `.claude/quality-profile.json` (in it, rewrite each ratchet's command whose script Soliton has too, as `python3 "$CLAUDE_PLUGIN_ROOT/scripts/<name>" …`: [their names]; remove every other command that runs a script of Forge: [their names, or none]) and agents of your own. Then run `/soliton:setup` again."
4. The session was started in the project's folder. When this folder lies below the top of its git repository, ask which of the two is the project (the top is recommended). When it is the other one: "Start a session in [folder] and run `/soliton:setup` there."

Then, on every run, `bash "${CLAUDE_PLUGIN_ROOT}/scripts/claude-version.sh"`. It prints a line when Claude Code is older than Soliton supports: show it to the user and go on. No line: say nothing.

## A Further Run

When `.claude/soliton/` exists, setup ran before, was cut off, or the folder was made by hand. What the project has is then the answer to its question: read the values from `CLAUDE.md`, the layers, `.claude/project-config.json` and `.claude/settings.json`, and ask nothing they answer. Go through the steps below and offer only:

- a layer for a kind of code that STEP 1 finds and that has neither a layer nor an agent of the project's own (Question 7);
- a file, section, field, key or line that STEP 3 writes and that is missing, but never `promptCacheTtl` or `PROMPT_CACHE_1H`: the next point decides on them. Nor `REVIEW_BEFORE_PUSH` beside a `REVIEW_PR_AFTER_OPEN`: its point in the second list decides on it. Nor `autoCompactWindow`: the point on the context there decides on it. Nor `countFrom` of the audit gate once `.claude/soliton/setup-complete` is there (3.9);
- a question of STEP 2 that no earlier run asked. The one on the prompt cache (Question 7) is asked when its commands find no cache name and `.claude/project-config.json` has no key `PROMPT_CACHE_1H`; otherwise it is answered;
- a value that the code now contradicts (a command that is gone, another framework): show what the file says and what you found. In a layer only name it: the user changes it.

Then what is there and older than what STEP 3 writes now. Name each point that applies, with the old text, the new one and what changes, and ask about each by itself. A no changes nothing and is not recorded: the next further run names it again.

- `.mcp.json`: the package of `context7` or `chrome-devtools` ends in `@latest` or in an older version than step 3.10 or Question 8 names. That version takes its place; nothing else of the entry changes;
- `.claude/settings.json`: `"enableAllProjectMcpServers": true`. `enabledMcpjsonServers` takes its place, with the template's servers and all that `.mcp.json` names, so that one added later is asked about. On a no do not add the new key beside it;
- the context, in `.claude/settings.json`; a value in `.claude/settings.local.json` counts too, but there only name it. With a compaction window (`autoCompactWindow`, a number from `100000` on, or `CLAUDE_CODE_AUTO_COMPACT_WINDOW` in `env`) Claude Code compacts a session by itself, and the context guard stops nothing. A window in the user's own `~/.claude/settings.json` does the same for this user: name it, and that the stop is gone for this user already. Never change that file. Below only a window in the project's two files counts: without one the project is offered its own, which holds for everybody who works on it. Where compaction is switched off (`autoCompactEnabled` `false`, or `DISABLE_COMPACT` or `DISABLE_AUTO_COMPACT` in `env`), pause and stop hold with a window too: say so, and offer nothing of this point:
  - no window: offer `"autoCompactWindow": 285000`, also beside a `SOLITON_CONTEXT_*` value of the project's (a `SOLITON_CONTEXT_WINDOW` of `200000`: the next point). Say what it brings: long work goes on without a stop, and Claude Code compacts near 250k tokens, in this project only. Beside any `SOLITON_CONTEXT_*` value say also what it takes away: the stop that this value sets, for every session but a light task, which has none and without a window can grow far beyond it. Who wants to keep the stop says no;
  - `SOLITON_CONTEXT_WINDOW` `200000`, without a window or beside a larger one: it stands for a model with a window of 200k. Offer `"autoCompactWindow": 200000` in the place of both: Claude Code then compacts near 167k. Without a window say also what it brings and takes away, as above. With a larger one the note to write the state down comes too late for such a model; one in `.claude/settings.local.json` goes before the project's, so the user has to change it there;
  - a `SOLITON_CONTEXT_WINDOW` above `250000`, which an earlier setup wrote for a larger session: offer to take it out. Without a window the context guard then has its own limits, 187k and 212k; beside one the note comes from 212k on again;
  - `SOLITON_CONTEXT_WARN` or `SOLITON_CONTEXT_STOP` beside a window, also one that the user has just accepted: they stop nothing any more, the stop value only says from where on Claude is told to write its state down. Offer to take them out; who wants the stop back takes the window out instead;
- `.claude/quality-profile.json`: `ratchets` without a `locationsCommand`. Name each. A count above its baseline is held against a task when a counted place lies on a line that the task added, which only this command can show, or when the baseline was measured where the work began. Otherwise it is only a warning to look. The command prints one `<file>:<line>` for each counted place, for example the tool of the ratchet's `countCommand` with its list as the output. Write only a command that the user gives or confirms;
- `REVIEW_PR_AFTER_OPEN` in `.claude/project-config.json`: one key, `REVIEW_BEFORE_PUSH`, now says whether each finished feature gets an independent review. The user has answered that already, so settle the new key by the old one first, and then take the old one out. `REVIEW_BEFORE_PUSH` is missing: it gets the value of the old key, not `on`. It is `on` and the old one `off`: it becomes `off` in a standalone project with `MERGE_MODE` `pr`, where that `off` alone means no review, and stays `on` everywhere else. One pair stays and is not named: `off` with the old key `on`, in a standalone project with `MERGE_MODE` `pr`. It asks for the review after the pull request is open;
- `MODEL_VERIFY` `sonnet` in `.claude/project-config.json`: the offer to empty it, as Question 7 describes it;
- an `AGENTS.md` that no session reads (3.8.1);
- a line of the project's own in `CLAUDE.md`, `.claude/rules/` or a layer that sends work the old way: every task to the full path (`/soliton:research`, `/soliton:conduct`), or a small change to `/soliton:fix`. A named task now goes to `/soliton:light`, and `/soliton:fix` takes bugs only. In a layer only name it.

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

**All scanning in this step targets SOURCE_ROOT** (STEP 0.3): every file path is relative to it.

Silently scan the project before asking questions: a greenfield project only its config files, an existing one everything. Look for:

**Package managers & monorepo:**
- `package.json` → npm/yarn/pnpm, check `workspaces` field
- `pnpm-workspace.yaml` → pnpm workspaces
- `turbo.json` → Turborepo
- `nx.json` → Nx
- `lerna.json` → Lerna

**Frameworks** (dependencies, unless a file is named):
- `vue` or `nuxt` → Vue/Nuxt
- `react` or `next` → React/Next.js
- `svelte` or `@sveltejs/kit` → Svelte/SvelteKit
- `angular` → Angular
- `astro` → Astro
- `@remix-run/react` → Remix
- `express` or `fastify` or `koa` or `hono` → Node.js backend
- `nestjs` → NestJS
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

**Testing** (dependencies):
- `vitest` → Vitest
- `jest` → Jest
- `playwright` or `@playwright/test` → Playwright
- `cypress` → Cypress
- `pytest` in requirements → Pytest

**Linting:**
- `.eslintrc.*` or `eslint.config.*` → ESLint (note config style: flat vs legacy)
- `prettier` in dependencies → Prettier
- `.pylintrc` or `ruff.toml` → Python linting

**Styling** (dependencies):
- `tailwindcss` → Tailwind
- `sass` or `scss` → SCSS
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

**Error handling patterns** (count over all source files):
- `Either`, `Left`, `Right` imports → Either/Result pattern. Follow the import: purify-ts, fp-ts or neverthrow only when it leads there; when it leads to a file of the project, name that file and only the methods it defines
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

**Count before you write.** The files you read show what to look for, not how far it holds. Before a sentence in `CLAUDE.md`, a layer or the memory says how much ("every", "never", "only", "mostly", a number, "all others depend on it"), search all source files of SOURCE_ROOT for what it says and for what breaks it, in every spelling the code has for the same thing. Write what the counts bear out, with the exceptions. Leave out what you did not count: `/soliton:constitute` finds the project's rules.

**Local services with a fixed name or port** (compose files, scripts, committed settings, `.env.example`; never `.env`): a database, a cache or a server on the developer's machine whose port, container, volume or database name stands there as a constant. Another copy of the project on this machine, a clone or a worktree, then uses the same one, and a reset there wipes this copy's data. Say so in the summary of STEP 2, with the file of each, and change nothing.

## STEP 2: Present Findings & Ask Questions

Present what you detected in a clear summary and ask the user to confirm and fill gaps. The summary is the last text of its turn, with the question of the first category at its end, in words. No tool call follows it: of a text before one the user may get only a short summary. This holds for everything in this skill that the user's answer accepts, the overview of 3.0 among it.

Use AskUserQuestion for each further category, with what you detected for it in the question itself. Batch related questions. Example flow:

### Question 1: Project Type
"I detected [findings]. What type of project is this?"
- Frontend application
- Backend API/service
- Full-stack application
- Library/package
(or custom)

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
- Either/Result monads (purify-ts, fp-ts, neverthrow, or the project's own class)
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

(Default: No.)

### Question 7: Layers
A layer is a file of this project, `.claude/soliton/agents/<name>.local.md`, with its conventions for one kind of code. Soliton adds it to its general agent when that agent works on such code. Propose the ones whose condition holds:

| Condition | Layer |
|-----------|-------|
| Frontend detected (web — has `react-dom`, `vue`, `svelte`, `angular`, etc., or its own pages and components) | `frontend` |
| Mobile framework detected (React Native, Expo, Flutter, Swift/Xcode, Kotlin/Android); without a web frontend it takes the place of `frontend` | `mobile` |
| Backend framework detected (Express, NestJS, FastAPI, etc.) | `backend` |
| Code with neither user interface nor server: a library, or packages of a monorepo for domain, use cases, state, utilities | `core` |
| Database detected (prisma, typeorm, sequelize, mongoose, knex, drizzle, SQLAlchemy, etc.) | `db` |
| Docker/CI detected (Dockerfile, .github/workflows/, .gitlab-ci.yml) | `infra` |
| Existing codebase with deprecated code or migration keywords in recent commits | `migration` |

For each: "How should the layer `[name]` ([the folders it is for]) be made?"
- **From the preset** (recommended): Soliton's starting text for this kind of code, with the values of this project
- **My own text**: ask for it, or for a file that holds it
- **No layer**

Then:
- "Does another kind of code need a layer of its own?" (default: no). Its name has only lower-case letters, digits and hyphens and starts with a letter or a digit; its text is the user's.
- When `.claude/agents/` holds an agent of the project's own for one of these kinds of code, ask instead: keep that agent and write no layer (recommended), or write the layer, which then goes before the agent. The agent's file stays as it is either way.
- `code-review` (for the reviewer) and `testing` (for the test engineer) are not asked for. With at least one layer from above both are written, from their presets: Soliton refuses these two agents in a project that has layers but not theirs. With none, no layer is written at all, and every agent works with the general rules and `CLAUDE.md`.

Then ask: "Agents are grouped into three tiers based on the reasoning they require. Which model and which effort should each tier use?"

| Tier | Soliton's own | Agents | Purpose |
|------|---------------|--------|---------|
| **Think** | Opus, `high` | architect, security reviewer, API designer | Design decisions, interface contracts, security analysis — requires deep reasoning |
| **Do** | Sonnet, `medium` | engineer, runtime debugger, performance analyst, design auditor | Building code following established patterns — benefits from speed |
| **Verify** | Sonnet, `medium`; the code reviewer Opus, `medium`, since what it rates too low stays in the code | code reviewer, test engineer, acceptance-criteria verifier | Code review, AC verification, test generation — needs to understand intent but not design from scratch |

- **Soliton's own** (default): every agent keeps the exact model version and the effort that Soliton ships
- **My own choice**: for each tier a model (`opus`, `sonnet`, `haiku`, `fable`), an effort (`low`, `medium`, `high`, `xhigh`, `max`), both or neither → `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY`, `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY`. Say with the question: such a model is an alias. When the session runs on a model of the same family, the agent takes the session's version. Otherwise Claude Code decides which version the alias stands for, and that can be an older one than Soliton's own; `ANTHROPIC_DEFAULT_SONNET_MODEL` and its siblings fix it

On a first run in a project whose `.claude/project-config.json` has such values already, offer first to keep those that are right. `MODEL_VERIFY` `sonnet` is asked about by itself before this question: Forge writes it as its own default, and it also keeps the code reviewer on Sonnet, which Soliton runs on Opus, since what it rates too low stays in the code. Offer to empty the key (recommended): the other two agents of the tier stay on Sonnet, which is Soliton's own for them. A no keeps it. The writer of `/soliton:onboard` and the runners of `/soliton:conduct`, except the one for a wave, follow the model of Think or Do; the architect as a reviewer of plans follows the model of Do and the effort of Think. The writer of all other documents, the independent reviewers and the search agent keep Soliton's own.

Then ask (recorded in `settings.json`, step 3.3; a No in `project-config.json`, step 3.8):
- Unless `.claude/project-config.json` has the key `PROMPT_CACHE_1H`, an earlier No: "Keep the main session's prompt cache for one hour instead of five minutes?" — **Yes** when Claude Code is billed by use: you signed in with an Anthropic Console account, your company gave you a key or a gateway, or you use a cloud provider or usage credits. An agent often runs longer than five minutes, and the main session then pays for its whole context again (a one-hour write costs more; on Bedrock some models lack it). **No** on a Claude subscription (Pro, Max, Team) within its plan: it has the hour already. Find the default (print names, never values):
  ```bash
  env | grep -viE '^[^=]*=(0|false|no|off)?$' | sed -nE 's/^(CLAUDE_CODE_USE_(BEDROCK|VERTEX|FOUNDRY|MANTLE|ANTHROPIC_[A-Z_]+)|ANTHROPIC_(API_KEY|AUTH_TOKEN)|CLAUDE_CODE_PROMPT_CACHE_TTL|ENABLE_PROMPT_CACHING_1H|FORCE_PROMPT_CACHING_5M)=.*/\1/p'
  grep -hosE '"(promptCacheTtl|apiKeyHelper)"' .claude/settings.json .claude/settings.local.json ~/.claude/settings.json
  ```
  A cache name: the user has chosen; do not ask, change nothing, record nothing. Another name: Yes. Nothing: No, and say that a Console sign-in leaves no trace here.

### Question 8: Acceptance Criteria Verification
"How should acceptance criteria be verified during `/soliton:verify`?"
- **Auto** (recommended for frontend/fullstack) — Verify AC against the running app when Chrome DevTools MCP is available; fall back to code reading when not. Backend AC items verified via API calls when possible.
- **Browser only** — Always verify frontend AC via Chrome MCP. Warns if MCP is not available.
- **API only** — Verify AC via API calls and test runner only. No browser interaction. (recommended for backend-only projects)
- **Off** — Verify AC by reading code only. (recommended for libraries, CLI tools, Figma plugins)

**Suggestion**, also the default when the user skips, by detected project type:
- Frontend or fullstack project → suggest **Auto**
- Backend-only project with API endpoints detected → suggest **API only**
- Library/package, CLI tool → suggest **Off**
- Figma plugin (`@figma/plugin-typings` in dependencies) → suggest **Off**

**Conditional follow-up (if Auto or Browser only):**
"What URL does your dev server serve the app on?"
- Auto-detect from `package.json` scripts: look for `--port`, `PORT=`, Vite default `5173`, Next.js default `3000`, webpack-dev-server default `8080`, Angular default `4200`
- Present detected URL and let user confirm or change
- Store in `AC_VERIFICATION_URL`

**Conditional follow-up (if Auto or API only, and backend detected):**
"What is the base URL for API endpoints? (Leave empty if not applicable)"
- Auto-detect from backend framework defaults: Express/NestJS `3000`, FastAPI `8000`, Django `8000`
- Store in `AC_VERIFICATION_API_BASE`

**Conditional: Chrome DevTools MCP** (if Auto or Browser only):
Step 3.10 (in `write.md`) adds this server to `.mcp.json`:
```json
"chrome-devtools": {
  "command": "npx",
  "args": ["-y", "chrome-devtools-mcp@1.17.0", "--browserUrl", "http://127.0.0.1:${CHROME_DEBUG_PORT:-9222}"]
}
```
If AC_VERIFICATION is "off" or "api-only", do NOT add chrome-devtools to `.mcp.json` — it would be useless for these projects. When you add it, say: the server finds a Chrome that was started with `--remote-debugging-port=9222` and a `--user-data-dir` of its own; another port goes into the environment variable `CHROME_DEBUG_PORT`.

### Question 9: Delivery Mode
"How should features be delivered?"
- **Conductor** (recommended, default) — the full path (on request, and for a roadmap) runs by itself (`/soliton:conduct`, one subagent per phase). You approve each spec, plan and pull request before it opens; a breakdown self-approves after a clean independent gate; otherwise you are asked only at STOP conditions (`${CLAUDE_PLUGIN_ROOT}/lib/_autonomous-mode.md`). The push guard hook then limits pushes to feature branches and denies force pushes, merges and settings writes. Writes `DELIVERY_MODE: "autonomous"`.
- **Manual** — you run each command of the full path by hand; each stops at its gates and questions, and you approve each spec, plan and breakdown. Writes `DELIVERY_MODE: "interactive"`.

**Conditional follow-ups (if Conductor):**
- "Which points stay interactive?" (multi-select, default none; offer **All** first): `breakdown`, `fix`, the other point ids of `_autonomous-mode.md` → "Interactive Points". Store as `DELIVERY_GATES`, space-separated `<point>=interactive` pairs (empty string for none), or `all` when the user picks **All** (every point except `context`).
- "How does a finished feature reach the default branch?" — **Pull request** (the branch is pushed and a PR opened after your yes, or, on the full path, unasked when clean: `PR_APPROVAL` `auto`; you merge; needs a signed-in `gh`) or **Local** (squashed on its branch; you merge). Default: **Pull request** when `git remote get-url origin` is a `github.com` URL and `gh auth status` succeeds, else **Local** (pull requests are GitHub-only). Store as `MERGE_MODE` (`pr` | `local`).
- "Run an independent /soliton:review-pr on each finished feature?" — **Yes** (default; extra cost) or **No**. Store as `REVIEW_BEFORE_PUSH` (`on` | `off`); asked now, this answer holds, and an older `REVIEW_PR_AFTER_OPEN` is taken out with it (the overview says so). A further run that finds the older key does not ask: "A Further Run".
- "Is there a roadmap file listing the features in order?" (optional): a markdown table with `ID`, `Title`, `Depends on` columns. Store its path as `ROADMAP_FILE`, or an empty string.
- `PUSH_REMOTE` (default `origin`) and `PUSH_BRANCH_PREFIXES` (default `spec/ fix/ refactor/ chore/`) are written with their defaults; mention that they can be edited.

(Default to "Conductor" if the user skips. Manual writes `DELIVERY_MODE: "interactive"` and leaves the other delivery keys out.)

### Question 10: Pull Requests and Issue Tracker
Used by `/soliton:review-pr`, `/soliton:research` (reads an issue the topic names) and `/soliton:decompose`. In wrapper mode, run its git commands inside the Source Root. Detect the host from `git remote get-url origin` and propose the matching preset from `${CLAUDE_PLUGIN_ROOT}/lib/_review-pr-config.md`:
- `github.com` in the URL → the GitHub (`gh`) preset; `gitlab` in the URL → the GitLab (`glab`) preset.
- Any other host, or no remote → ask for the commands (`<N>` = PR number, `<KEY>` = issue key), or skip them (`/soliton:review-pr` then stops with the keys to set). A host without PR refs uses `refs/heads/<HEAD>` as `PR_HEAD_REF` (`<HEAD>`: the head branch in the view output). Credentials (an API token) stay in the environment, referenced as `$VAR`, never in `project-config.json`.

"Which commands show a pull request?" — show the proposed `PR_VIEW_COMMAND`, `PR_DIFF_COMMAND`, `PR_SEARCH_COMMAND` and `PR_HEAD_REF`; the user accepts, edits any of them, or skips them.

"Which remote holds the pull requests?" — only when `git remote` lists more than `origin` (a fork workflow usually has `upstream`): propose `upstream` when it exists → `PR_REMOTE`; with the GitHub preset, also suggest `gh repo set-default <upstream repo>` so `gh` reads the PRs from the same repository. Otherwise skip it (the default is `PUSH_REMOTE`, else `origin`).

"Which issue tracker does the team use?"
- **None** (default) — `ISSUE_TRACKER: "none"`.
- **Jira** — an MCP server with tools that read one issue by key, its reporter and its comments (Atlassian: `getJiraIssue`, `listJiraIssueComments`) and, for `/soliton:decompose`, tools that create an issue, list a project's issue types, search issues (an epic's children), create an issue link and list link types. Ask for the server name as it appears in its tool names `mcp__<server>__…` (default `atlassian`; propose a connected server with the read tool) → `JIRA_MCP_SERVER`, and for the site when the account has several (`acme.atlassian.net`) → `JIRA_SITE`. Key pattern default `[A-Z][A-Z0-9]+-[0-9]+`.
- **GitHub Issues** — read and, by `/soliton:decompose`, created with `gh`. Key pattern default `#[0-9]+`; with the GitHub preset, propose `in:title,body` in `PR_SEARCH_COMMAND` (PRs name issues in the description: `Closes #123`).

Show the key pattern default and let the user replace it → `ISSUE_KEY_PATTERN`.

### Question 11: Other Repositories
Used by `/soliton:decompose`. "Does work in this workspace span other repositories (a separate front end or back end)?"
- **No** (default) — `RELATED_WORKSPACES: ""`.
- **Yes** — ask for this workspace's role, what it delivers (one or more, for a repository with several), then for each other part its role and its workspace path (the directory that holds its `CLAUDE.md`, absolute or relative to this workspace). Each role is in English, without `=` or `;`, and used once. A part whose workspace is not installed yet gets an empty path. A non-empty path that holds no `CLAUDE.md` is not written: ask again, or take an empty path. Write one string, parts separated by `;`, each `<role>=<path>`, this workspace's roles at `.` → `RELATED_WORKSPACES` (`"backend API=.; web front end=../web-ws; mobile app="`).

Read `${CLAUDE_PLUGIN_ROOT}/skills/setup/write.md` whole now, before you write anything, and on a further run before you say that there is nothing to offer, and follow it: STEP 3 writes the project's part, STEP 4 the mark of a finished setup and the summary.
