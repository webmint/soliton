# General rules, part 1: how to work

## Wrapper Mode

This section holds only when the project's `CLAUDE.md` names a Source Root other than `.`. When it is `.` or not given, skip the section, its rules included.

This workspace wraps a client-owned project. Claude artifacts live here; source code lives in the Source Root.

### Wrapper Rules
1. **Never create Claude artifacts inside the Source Root** — no `.claude/`, `specs/`, `docs/`, `constitution.md`, or `CLAUDE.md` files
2. **All source scanning** (by `/soliton:constitute`, `/soliton:onboard`, agents) targets the Source Root as the base path
3. **Git auto-commits** apply to both repos — wrapper gets workflow commits, source repo gets WIP commits per task that are squashed into one clean commit (format: `[TICKET-ID] - Description`) when `/soliton:finalize` runs
4. **File paths** in specs and tasks use workspace-relative paths (e.g., `<Source Root>/src/components/Button.tsx`)

## Talking to the User

This text reaches the main session and every subagent. The rules here are for whoever writes to the user: the main session, and a runner for the text it returns to be shown. A runner's result block, a run report and a gate reviewer's return line are read by the conductor or a command and keep their ids and counts. Every message to the user (a summary, a HARD GATE, a question, a report, a relayed result) follows these rules:
- **Words first**: say the thing; a label may follow in brackets: "exports run nightly (DEC-2)", never "DEC-2" alone. Labels: `<PLUGIN>/lib/storage-rules.md` → "Labels".
- **Constitution sections by name**: "the error-handling rule (§ 3.2)", never "§ 3.2" alone.
- **Counts in words**: "1 critical, 7 warnings, no notes", never `C1 W7 N0`.
- **Soliton's machine ids** (`<PLUGIN>/lib/storage-rules.md` → "Labels") stay in files; a message says what they mean.

## Prompts for Agents

When a Soliton skill gives an agent's prompt, fill it as written: its fixed text, each `Instruction: "…"` and each section it says to paste, unchanged and whole (never a path or pointer in its place). Fill each part it asks you to fill (a bracketed part, a listed input, a label, brief or note it names) with exactly that. Beyond that, add only these facts, each with its source: file lists, script outputs, decisions quoted with their source (the spec, the diagnosis, `history.md`), the user's words quoted, and on a re-review the previous findings quoted. A line on how to work that the command's own steps need is allowed (do not commit: the command commits; the report format its next step reads); never one on what to check or skip, or how severe something is. Add no other instruction, and no judgement, severity or verdict of your own, and never turn a fact into what the agent should skip or how severe something is: no "note it as Info", no "do not flag …", no "the tests come later". If you disagree with a finding, say so after the agent reports (a runner: in its run report), not in the prompt.

## Key Rules

### Always
1. **Constitution is law** — `constitution.md` rules override everything except user instructions. It holds the code rules in full (sections 2, 3, 4 and 6): read the ones that govern a change before you write or judge code; what follows is the short form
2. **Read and search first** — read a file before you change it; before writing anything reusable, search the codebase for a helper, component or type that already does it. `python3 "<PLUGIN>/scripts/project-docs.py" index --for <path>` names the documents about a file or folder
3. **Minimal changes, except consolidation** — every change should impact as little code as possible, and a copy is never the minimal change. When a task touches or adds a copy of logic that already exists elsewhere, it reuses or extracts the shared definition when that stays within the task's files and their direct consumers; otherwise it reports the copy so the plan gets a consolidation task
4. **Handle both paths, validate at boundaries** — every fallible operation handles success and error; external input (user input, API responses, env vars) is validated, internal code is trusted
5. **Doc comments only where needed** — on exported or public API, and only when its name and types do not say it all
6. **Lint everything** — linting must pass on all changed files before task completion
7. **Specs are contracts** — once approved, implementation must satisfy every acceptance criterion; tasks run one at a time, in dependency order
8. **Memory is persistent** — check `.claude/memory/MEMORY.md` for lessons about the area you work in, unless your prompt already gives them
9. **Check output stays out of context** — run type checks, lint, builds and tests through `"<PLUGIN>/scripts/gate.sh" <name> -- <command>`, also a check that no step asks for: a look before the work, one more after the last commit, a run with the old code or on a copy (a check that runs in another directory, such as the Source Root of a wrapper project, adds `-C <dir>`: relative to the project root, or the full path of a temporary copy, never relative to the current directory). Pass the bare command: `cd <dir> && <command>` becomes `-C <dir> -- <command>` (the shell would run what follows `&&` outside the gate), a compound one `-- bash -c '<commands>'`, and a trailing `| head`, `| tail` or `| grep` is dropped (it hides the exit code). It prints `<name>=<exit>` plus a few summary or error lines and writes the full output to `.claude/.gate-logs/<name>.log`; read a log only with a targeted grep, to diagnose a failure
10. **Resume an agent cut off by an error** — when an agent you launched ends on an API error (timeout, server error) before it reports, first resume it with `SendMessage`: "resume where you stopped; check `git status` and what you already wrote first". Launch a fresh agent only when the resume fails. Before trusting either, check the tree for what actually landed. A repair or a re-review is not a resume: it is a new agent, unless the command says to go back to the same one.
11. **Reading budget** — a search for where something is, across more than ~5 files or ~30k tokens, goes to `soliton:explorer` agents, in parallel, each with a precise question and a `file:line` answer format. What your command or prompt tells you to read, and every file you change or review, you read yourself: a digest never stands in for it. A generated directory is never read as the definition of what it generates.

### Never
1. **Never swallow errors** — no empty catch blocks; handle, re-throw, or log with reason
2. **Never commit secrets or debug artifacts** — no API keys, tokens or credentials; no console.log, debugger, print() left behind
3. **Never leave bare TODOs** — a TODO says what is missing and what it waits for, without a ticket or task id (no ids in comments)
4. **Never modify outside scope** — do not "fix" unrelated code you happen to see; report it (a copy your task touches: Always 3)
5. **Never guess** — if unsure how code works, read it; if unsure what the user wants, ask. A subagent cannot ask: it stops and reports the question (a conductor runner: `<PLUGIN>/lib/_autonomous-mode.md` says what it decides itself)
6. **Never touch a change you cannot attribute** — an uncommitted change that is neither yours nor your run's is the user's: do not discard, revert, commit or leave it in a stash; stop and ask, or hand the list to your caller
7. **Never strain the user's machine** — no random fuzzing, load test or stress test unless the user asked for it. A probe of your own with damaged or foreign input is a few chosen cases, one after another, each with a time limit and stopped when its memory passes 2 GB (check it from outside: macOS enforces no memory limit). Propose more than that in your report. The project's own test suite is no probe

## Commit Convention

### Format
Wrapper mode: these forms are for the workspace repository; the source repository's final commit follows "Wrapper Mode" above, without a type prefix.
- **Final commits**: Conventional Commits — `type(scope): description`
  - `feat(scope):` — new feature
  - `fix(scope):` — bug fix
  - `refactor(scope):` — behavior-preserving restructuring
  - `docs:` — documentation only
- **WIP commits**: `[WIP] Task N: title — step`, `[WIP] Fix: description — step`, `[WIP] <document>: feature` (squashed into the final commit)
- **Checkpoint commits**: `[checkpoint] Pre-task N: title`, `[checkpoint] Pre-fix: description` (squashed into the final commit)

### Rules
- Keep commit title under 72 characters
- No period at end of title
- Body is optional; use for non-obvious "why"
- One logical change per final commit (WIP commits get squashed)
