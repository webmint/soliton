# soliton (plugin)

A spec-driven development harness for Claude Code. It takes a request from research through specification, plan, task breakdown, implementation, review and verification to a pull request, with independent gates between the steps. It composes each project's agents from Soliton's base for the role and the project's own stack layer, which the project writes or generates at setup.

Status: early. Four skills, `/soliton:research`, `/soliton:report-bug`, `/soliton:fix` and `/soliton:implement`, six agents, `soliton:engineer`, `soliton:code-reviewer`, `soliton:qa-engineer`, `soliton:tech-writer`, `soliton:runtime-debugger` and `soliton:explorer`, layer presets in `layers/`, and the general rules for every session ship; no setup yet.

## The general rules, the checklists and the project's `CLAUDE.md`

The plugin brings general rules of work: how to talk to you, how to prompt agents, the key rules, the commit forms, the gates, what to do after a compaction. In a project with the folder `.claude/soliton/` a hook gives them to every session and to nearly every agent, and an update of the plugin changes them at once. They are in `lib/_session-rules.md` and `lib/_session-flow.md`. The project's `CLAUDE.md` holds only what is its own; where both speak about the same thing, the project's text holds.

Until setup exists, by hand:

1. Make `.claude/soliton/` with at least one committed file. From the next session on the general rules are in every session of the project. Outside auto mode, add `"Skill"` to `permissions.allow` in the project's settings, so that a session can load a skill again after a compaction without a question.
2. Copy `templates/CLAUDE.project.md` of this plugin to `CLAUDE.md`, or add its missing sections to the one that is there. Replace the 19 placeholders, or delete a line that does not apply:

   | Placeholder | What to write |
   |---|---|
   | `{{PROJECT_NAME}}`, `{{PROJECT_TYPE}}` | the name; frontend, backend, fullstack or library |
   | `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{BUILD_TOOL}}` | the main ones |
   | `{{BUILD_COMMAND}}`, `{{TYPE_CHECK_COMMAND}}`, `{{LINT_COMMAND}}` | the real command, without `\| head`, or `N/A`. When the source code is a repository inside this one, with `cd <its folder> &&` before it |
   | `{{SOURCE_ROOT}}` | `.`, or the folder of the source repository inside this one |
   | `{{PROJECT_STRUCTURE}}` | a tree of the folders that matter |
   | `{{DEV_COMMANDS}}` | the commands to start, build, test and lint; the test command has to be there |
   | `{{ARCHITECTURE}}`, `{{ERROR_HANDLING}}`, `{{API_LAYER}}`, `{{STATE_MANAGEMENT}}`, `{{STYLING}}`, `{{MONOREPO_TOOL}}` | what the project uses, in a few words, or `N/A` |
   | `{{AGENT_LIST}}` | the project's own agents in `.claude/agents/` and its layers, for example `` `soliton:engineer` (`Layer: frontend`) `` |
   | `{{COMMIT_ATTRIBUTION}}` | whether commits name Claude or another AI, in a sentence |

3. Do not copy a general rule into `CLAUDE.md`. Write there only what is different.
4. For checklist items of your own, or to switch something off: copy `templates/checklist.local.md` of this plugin to `.claude/soliton/checklists/<gate>.local.md`, with the gate's name in the first line: `task-review`, `test-lens`, `spec-gate`, `plan-gate` or `breakdown-gate`. For `plan-gate` also put in the three headings that the template names. Commit the file.

What to know about it:

- **Price**: about 6,800 tokens for each session and each agent.
- **Who does not get them**: Claude Code's own `Explore`, `Plan` and `web-fetch`, and `soliton:explorer`. A forked agent inherits them with the conversation. An agent of the project's own whose file says `omitClaudeMd` gets them all the same.
- **When they are missing**: where hooks are switched off or cannot run (no `python3`, on Windows no Git Bash). A skill that needs the rules, `/soliton:research`, `/soliton:fix` or `/soliton:implement`, notices it, says so and reads them itself; when it may not, it stops. Nothing else notices it. They are also missing until the next start, resume, `/clear` or compaction when the plugin was loaded, or `.claude/soliton/` was made, during a session.
- **After an update of the plugin** a resumed session holds the old rules and, later in the conversation, the new ones.
- **An agent that compacted itself and is then resumed** may hold them twice.

`soliton:explorer` finds where something is in a large codebase. The general rules send a search across more than about five files to it; it runs on a light model and changes nothing.

What to know about the checklists:

- **Two parts**: the general items come with the plugin, in `checklists/`, and an update replaces them. The project's part adds items with ids from 501, takes out a general item with a reason (`- **TR-NN** off: <reason>`), or switches the whole checklist off (`**Gate**: off`). Without this file the checklist is on and has only the general items.
- **The end of an item**, after the dash, says where it comes from. For an item of your own a few words are enough, for example `our release review, March`.
- **Taking an item out** removes that item only. A check that the reviewer or the skill also makes by itself stays, such as the one on code comments (TR-27, TR-28).
- **Who reads them now**: the code review of `/soliton:implement` and `/soliton:fix`, `task-review` and `test-lens`. The other three belong to `/soliton:specify`, `/soliton:plan` and `/soliton:breakdown`, which do not exist yet.

## Finding what exists for a request

`/soliton:research "what you want"` is the first step of a feature, and optional. It finds the code that the request touches, with every definition and its copies, the project's documents and the rules of `constitution.md` that apply, and shows a report. The report says what exists. It gives no advice: what to build is decided in the spec, how in the plan. When the request brings in something new to the project, such as a library or an outside service, it also looks that up on the web.

For a large request it also asks whether to split it into several features. Then the skill asks whether to save the report. With "yes" it becomes `specs/<ticket or number>-<name>/research-report.md`, on a branch of its own, `spec/<ticket or number>-<name>`, in one `[WIP]` commit. A folder that the ticket already has, without a spec, is used again, and its report replaced, after a question. When you are on a branch other than the default one or the feature's own, the skill asks where the new branch starts. Without "yes" nothing is written. No code is changed in any case, and nothing is pushed.

The closing lines name `/soliton:specify`, which does not exist yet; until it does, write the spec by hand from the report.

What the project needs, until setup writes it:

- **`.claude/soliton/`** with at least one committed file; without it the skill stops. And `python3`, as for `/soliton:implement`.
- **A git repository with a first commit**, and in `.claude/project-config.json` `DEFAULT_BRANCH`, for example `"main"`. Without it, and without `integrationRef` below, the report cannot say for which commit it holds.
- **`constitution.md`**, filled in by hand until `/soliton:constitute` exists, **`CLAUDE.md`**, see above, and **`.claude/memory/MEMORY.md`**, which may be empty.

Optional, each with what happens without it:

- **`docs/`**: no document is looked up.
- **`.claude/quality-profile.json`** with `searchScopes`, the folders to search, each with `/` at its end, for example `["src/"]`: without them the skill searches the source folders; with `canonicalSources`, the table that names the one definition of each rule: without it the report says that there is no registry; with `integrationRef`, the branch that work is merged into: without it `DEFAULT_BRANCH` counts.
- **An issue tracker**: `ISSUE_TRACKER` (`github` or `jira`) and `ISSUE_KEY_PATTERN` (for example `"#[0-9]+"`) in `.claude/project-config.json`. Then `/soliton:research "#12"` reads the issue, and the feature is named after it. For GitHub this needs the command `gh`, signed in; for Jira an MCP server, `atlassian` unless `JIRA_MCP_SERVER` names another, and `JIRA_SITE` when it serves several sites. Without a tracker features are numbered.

## Filing a bug

`/soliton:report-bug "what is wrong"` writes a report to `bugs/NNN-short-description.md` in the project, for later. It takes `--file <path>` and `--severity Critical|Warning|Info`, and several bugs in one message. The number is the one after the highest in all worktrees of the repository. The skill asks when the bug is already open, and neither fixes nor commits anything.

Its closing message names `/soliton:fix`, which repairs the bug from this file, and `/soliton:specify` for a larger one. `/soliton:specify` does not exist yet; until it does, plan a larger repair as you would without it.

## Fixing a small bug, making a small change

`/soliton:fix` repairs a small bug or makes a small change: at most five files besides tests, and no new module, table, endpoint or dependency. When it is more, the skill says so, recommends `/soliton:specify` and asks whether to go on all the same. It takes

- a bug file: `/soliton:fix bugs/003-null-check.md`;
- a description of a bug, with `--file <path>` when you suspect a file;
- a small change in words: `/soliton:fix "sort the list by date"`. It asks first when your words can mean two things;
- an approved change spec, `/soliton:fix specs/<number>-<name>`. `/soliton:specify`, which writes one, does not exist yet.

It finds the cause, for a runtime error with `soliton:runtime-debugger`, looks for the same mistake elsewhere, and shows you a diagnosis: the cause, the files, the test, the agent that will do the work. **Nothing changes before you agree.** Then the project's engineer makes the change, `soliton:code-reviewer` reviews it, `soliton:qa-engineer` checks that the test would fail without the fix, and adds one when it finds a gap, and `soliton:tech-writer` looks at the documents. The result is one commit, `fix(…)` or `feat(…)`, and a second small one when there was a bug file, which is then `Fixed`. A lesson for `.claude/memory/MEMORY.md` gets a commit of its own. Nothing is pushed.

- **What the project needs** is what `/soliton:implement` needs, in the list of the next section, without the breakdown. In a project with layers there are two of a fixed name, `code-review` and `testing`; when one is missing, the skill stops at the start and says which.
- **Which engineer** makes the change follows from the files. For the interface that is the layer `frontend`, for the server `backend`, and so on; an agent of the project's own in `.claude/agents/`, such as `backend-engineer`, takes the place of a layer that is missing. A project without any layer, and without an agent of its own for that work, gets the general `soliton:engineer`. The diagnosis names the agent.
- **`CLAUDE.md`** needs the sections "Project Overview", with framework and language, and "Project Structure", with the source folders: the debugger and the writer have no layer and read them there.
- **`docs/`**: the writer updates the document that covers the changed files, when the change made it wrong, and marks it as checked. A repair that only restores what was meant needs no new text. A project without documents needs none; for new behaviour the writer may begin one. It also corrects a doc comment in the source that the change made wrong.
- **The closing lines** can name `/soliton:review`, `/soliton:verify` and `/soliton:finalize`. They do not exist yet. Only a change spec needs them: until then squash its `[WIP]` and `[checkpoint]` commits yourself.

After a crash, run the same command again: it finds what is done and asks how to go on.

## Building an approved breakdown

`/soliton:implement` builds the tasks of a feature: `/soliton:implement 3` one task, `1-5`, `1,3,5` or `W2` several, `all` every pending one. Each task goes to the agent it names, is checked, is reviewed by `soliton:code-reviewer` and is committed as `[WIP]`; when a check fails, a new agent repairs it; when the review finds something, you are asked first. With several tasks, the build and all tests run at the end of each wave.

The skills around it do not exist yet, so two things are done by hand:

- The spec, the plan and the breakdown have to be there, approved, as `spec.md`, `plan.md` and `tasks/` in `specs/<number>-<name>/`. The form of `tasks/` and of the status lines is in `lib/storage-rules.md`; how to write a spec and a plan is in `lib/_writing.md`. The full templates come with the skills that write them.
- The report at the end names `/soliton:review`, `/soliton:verify` and `/soliton:finalize`. Until they exist, squash the `[WIP]` and `[checkpoint]` commits yourself.

What the project needs, until setup writes it:

- **`python3`** (3.9 or newer) on the machine. The checks and the review record run on it, not only the hooks.
- **The folder `.claude/soliton/`** with at least one committed file. It says that the repository uses Soliton: without it the skill stops, and the hooks for rules, tasks, layers and context do nothing.
- **An agent for each task.** The task's Agent field is `soliton:engineer (Layer: frontend)`, `soliton:qa-engineer (Layer: testing)` for a task that only writes end-to-end tests, `soliton:runtime-debugger`, or the name of an agent file of the project's own in `.claude/agents/`; the last two have no layer.
- **Layers**: each one the tasks name, `code-review` for the reviewer, and, for `/soliton:fix`, `testing` for the test engineer. Or no layer at all: then all agents work without a layer. The next section says how to make them.
- **`constitution.md`**, filled in, and **`.claude/memory/MEMORY.md`**, which may be empty.
- **`CLAUDE.md`** with the Source Root (`.` when the code is in this repository) and the commands for type check, lint, build and tests, see the section above.
- **`.claude/project-config.json`** with `SOURCE_ROOT`, only when the source code is a repository of its own inside this one.
- **Three lines in `.gitignore`**: `.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`. The record of a review covers untracked files too, so a log that is not ignored would make it out of date.
- **Settings** in `.claude/settings.json`:

  ```json
  {
    "env": { "SOLITON_CONTEXT_WINDOW": "400000" },
    "permissions": { "allow": ["Edit", "Write", "Bash", "Agent", "Skill"] }
  }
  ```

  The permissions keep the skill from asking at every step. In the default permission mode Claude Code still asks for each write under `.claude/`; auto mode does not. The number is for a model with a window of 1M tokens, which Claude Code compacts by itself near 400K: the plugin then asks for a pause at 300K and stops at 340K. Without it the plugin assumes a window of 200,000 tokens and pauses much earlier. Only after `/autocompact 1M` is `1000000` right.

Start the session in the project's folder. The hooks look for the project from the folder the session was started in: from a folder above it, no layer is added and no pause is asked for.

## The engineer, the reviewer, the test engineer and the project's layers

`soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer` hold what is general for their role. What is particular to a project stands in its layers, the files `.claude/soliton/agents/<name>.local.md`. When the first line of the agent's prompt is `Layer: <name>`, a hook of the plugin appends that layer to the prompt, and an update of the plugin never touches the file.

Until setup exists, make a layer by hand:

1. Copy `layers/frontend.md` of this plugin to `.claude/soliton/agents/frontend.local.md` in the project.
2. Replace the eight placeholders with the project's values, wherever they stand: `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}`, `{{BUILD_TOOL}}`, `{{PROJECT_PATHS}}` (the project's source folders) and `{{TYPE_SAFETY_RULES}}` (3–5 rules for the project's language, for example "no `any` without justification"). The hook does not look for placeholders: one that is left reaches the agent as it stands.
3. Do the same with `layers/code-review.md` as `.claude/soliton/agents/code-review.local.md`, for the reviewer. It has two placeholders more, `{{ARCHITECTURE}}` and `{{ERROR_HANDLING}}`, and lacks `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}` and `{{BUILD_TOOL}}`.
4. Do the same with `layers/testing.md` as `.claude/soliton/agents/testing.local.md`, for the test engineer. It has four placeholders: `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{TESTING}}` and `{{PROJECT_PATHS}}`.
5. Change or add whatever is the project's own, and commit the files, so that the team shares them.

A project may have any number of layers. A layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a digit. The name `code-review` belongs to the reviewer and `testing` to the test engineer; every other layer is the engineer's.

`/soliton:fix` and `/soliton:implement` name the layers by themselves. You can also ask for each agent directly, for example the test engineer to write tests for a part of the code, `soliton:tech-writer` to bring a document up to date, or `soliton:runtime-debugger` to find the cause of an error. The debugger also repairs the error, unless you ask for the diagnosis only. The writer and the debugger have no layer. When an agent has layers in the project, every launch of it names one; a launch without a name is refused, and the refusal lists the agent's layers. When the engineer has layers and `code-review` or `testing` is missing, the reviewer or the test engineer is refused too. A project without layers gets the general agents.

- **Trust.** The hook approves the launch of `soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer` when it adds a layer. In auto mode nothing then checks the agent's task. Whoever can change a layer steers the agent, as with the project's `CLAUDE.md`.
- **Checks.** The engineer, the reviewer, the test engineer and the debugger run type checks, lint, builds and tests through a script of the plugin, which keeps the full output in `.claude/.gate-logs/`. A repository in which you ask for one of them without having set it up for Soliton gets this folder too; add it to `.gitignore`.
- **Requirements.** The hook needs `python3` (3.9 or newer), and on Windows also Git Bash. Where it cannot run, the layer is not added: an agent launched with `Layer: <name>` stops and says so, and one launched without that line works without the project's conventions.

## The hooks

| Hook | When | What it does |
|---|---|---|
| `general-rules.py` | a session or an agent starts, is resumed, or was compacted | gives it the general rules, see above |
| `mix-layer.py` | an agent is launched | adds the project's layer to `soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer`, see above |
| `task-review-guard.py` | a Bash command | refuses the commit that completes a task when no code review covers its code. `SOLITON_REVIEW_GUARD=0` in the settings' `env` switches it off |
| `context-guard.py` | after every tool call | asks for a pause, and later for a stop, when the session's context is nearly full |
| `allow-plugin-read.py` | a file is read | allows reading the plugin's own files without a question |

The first four do nothing in a repository without `.claude/soliton/`. The last one acts in every repository where the plugin is enabled, because the plugin's files lie outside the project and Claude Code would otherwise ask for each, or refuse them in a session that cannot ask. It opens nothing but the plugin's own folder. Claude Code may warn about it at the install.

All five need `python3`. Where hooks are switched off, or there is no `python3`, add `"Read"` to `permissions.allow` in the project's settings, so that the plugin's files can still be read. That rule opens every file of the machine to reading, and it restores nothing but reading: without `python3`, and in a project with layers also without hooks, `/soliton:implement` cannot finish a task and `/soliton:fix` no fix. A deny or ask rule of your own for these files always wins over the hook, and the hook does not cover reading with a Bash command.

Development: see the repository's `README.md` and `docs/BRIEF.md`.
