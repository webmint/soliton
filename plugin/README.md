# soliton (plugin)

A spec-driven development harness for Claude Code. It takes a request from research through specification, plan, task breakdown, implementation, review and verification to a pull request, with independent gates between the steps. It composes each project's agents from Soliton's base for the role and the project's own stack layer, which the project writes or generates at setup.

Status: early. Two skills, `/soliton:report-bug` and `/soliton:implement`, two agents, `soliton:engineer` and `soliton:code-reviewer`, and two layer presets, `frontend` and `code-review`, ship; no setup yet.

## Filing a bug

`/soliton:report-bug "what is wrong"` writes a report to `bugs/NNN-short-description.md` in the project, for later. It takes `--file <path>` and `--severity Critical|Warning|Info`, and several bugs in one message. The number is the one after the highest in all worktrees of the repository. The skill asks when the bug is already open, and neither fixes nor commits anything.

Its closing message names `/soliton:fix` and `/soliton:specify`. These two skills do not exist yet; until they do, fix the bug as you would without them.

## Building an approved breakdown

`/soliton:implement` builds the tasks of a feature: `/soliton:implement 3` one task, `1-5`, `1,3,5` or `W2` several, `all` every pending one. Each task goes to the agent it names, is checked, is reviewed by `soliton:code-reviewer` and is committed as `[WIP]`; when a check fails, a new agent repairs it; when the review finds something, you are asked first. With several tasks, the build and all tests run at the end of each wave.

The skills around it do not exist yet, so two things are done by hand:

- The spec, the plan and the breakdown have to be there, approved, as `spec.md`, `plan.md` and `tasks/` in `specs/<number>-<name>/`. The form of `tasks/` and of the status lines is in `lib/storage-rules.md`; how to write a spec and a plan is in `lib/_writing.md`. The full templates come with the skills that write them.
- The report at the end names `/soliton:review`, `/soliton:verify` and `/soliton:finalize`. Until they exist, squash the `[WIP]` and `[checkpoint]` commits yourself.

What the project needs, until setup writes it:

- **`python3`** (3.9 or newer) on the machine. The checks and the review record run on it, not only the hooks.
- **The folder `.claude/soliton/`** with at least one committed file. It says that the repository uses Soliton: without it the skill stops, and the hooks for tasks, layers and context do nothing.
- **An agent for each task.** The task's Agent field is `soliton:engineer (Layer: frontend)`, or the name of an agent file of the project's own in `.claude/agents/`, without a layer.
- **Layers**: each one the tasks name, and `code-review` for the reviewer. Or no layer at all: then both agents work with their general rules. The next section says how to make them.
- **`constitution.md`**, filled in, and **`.claude/memory/MEMORY.md`**, which may be empty.
- **`CLAUDE.md`** with the Source Root (`.` when the code is in this repository) and the commands for type check, lint, build and tests.
- **`.claude/project-config.json`** with `SOURCE_ROOT`, only when the source code is a repository of its own inside this one.
- **Three lines in `.gitignore`**: `.claude/session-state.md`, `.claude/wip.md`, `.claude/.gate-logs/`. The record of a review covers untracked files too, so a log that is not ignored would make it out of date.
- **Settings** in `.claude/settings.json`:

  ```json
  {
    "env": { "SOLITON_CONTEXT_WINDOW": "400000" },
    "permissions": { "allow": ["Edit", "Write", "Bash", "Agent"] }
  }
  ```

  The permissions keep the skill from asking at every step. In the default permission mode Claude Code still asks for each write under `.claude/`; auto mode does not. The number is for a model with a window of 1M tokens, which Claude Code compacts by itself near 400K: the plugin then asks for a pause at 300K and stops at 340K. Without it the plugin assumes a window of 200,000 tokens and pauses much earlier. Only after `/autocompact 1M` is `1000000` right.

Start the session in the project's folder. The hooks look for the project from the folder the session was started in: from a folder above it, no layer is added and no pause is asked for.

## The engineer, the reviewer and the project's layers

`soliton:engineer` and `soliton:code-reviewer` hold the general rules. What is particular to a project stands in its layers, the files `.claude/soliton/agents/<name>.local.md`. When the first line of the agent's prompt is `Layer: <name>`, a hook of the plugin appends that layer to the prompt, and an update of the plugin never touches the file.

Until setup exists, make a layer by hand:

1. Copy `layers/frontend.md` of this plugin to `.claude/soliton/agents/frontend.local.md` in the project.
2. Replace the eight placeholders with the project's values, wherever they stand: `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}`, `{{BUILD_TOOL}}`, `{{PROJECT_PATHS}}` (the project's source folders) and `{{TYPE_SAFETY_RULES}}` (3–5 rules for the project's language, for example "no `any` without justification"). The hook does not look for placeholders: one that is left reaches the agent as it stands.
3. Do the same with `layers/code-review.md` as `.claude/soliton/agents/code-review.local.md`, for the reviewer. It has two placeholders more, `{{ARCHITECTURE}}` and `{{ERROR_HANDLING}}`, and lacks `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}` and `{{BUILD_TOOL}}`.
4. Change or add whatever is the project's own, and commit the files, so that the team shares them.

A project may have any number of layers. A layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a digit. The name `code-review` belongs to the reviewer; every other layer is the engineer's.

`/soliton:implement` names the layers by itself. You can also ask for either agent directly. When an agent has layers in the project, every launch of it names one; a launch without a name is refused, and the refusal lists the agent's layers. When the engineer has layers and `code-review` is missing, the reviewer is refused too. A project without layers gets the general agents.

- **Trust.** The hook approves the launch of `soliton:engineer` and `soliton:code-reviewer` when it adds a layer. In auto mode nothing then checks the agent's task. Whoever can change a layer steers the agent, as with the project's `CLAUDE.md`.
- **Requirements.** The hook needs `python3` (3.9 or newer), and on Windows also Git Bash. Where it cannot run, the layer is not added: an agent launched with `Layer: <name>` stops and says so, and one launched without that line works without the project's conventions.

## The hooks

| Hook | When | What it does |
|---|---|---|
| `mix-layer.py` | an agent is launched | adds the project's layer to Soliton's own two agents, see above |
| `task-review-guard.py` | a Bash command | refuses the commit that completes a task when no code review covers its code. `SOLITON_REVIEW_GUARD=0` in the settings' `env` switches it off |
| `context-guard.py` | after every tool call | asks for a pause, and later for a stop, when the session's context is nearly full |
| `allow-plugin-read.py` | a file is read | allows reading the plugin's own files without a question |

The first three do nothing in a repository without `.claude/soliton/`. The last one acts in every repository where the plugin is enabled, because the plugin's files lie outside the project and Claude Code would otherwise ask for each, or refuse them in a session that cannot ask. It opens nothing but the plugin's own folder. Claude Code may warn about it at the install.

All four need `python3`. Where hooks are switched off, or there is no `python3`, add `"Read"` to `permissions.allow` in the project's settings, so that the plugin's files can still be read. That rule opens every file of the machine to reading, and it restores nothing but reading: without `python3`, and in a project with layers also without hooks, `/soliton:implement` cannot finish a task. A deny or ask rule of your own for these files always wins over the hook, and the hook does not cover reading with a Bash command.

Development: see the repository's `README.md` and `docs/BRIEF.md`.
