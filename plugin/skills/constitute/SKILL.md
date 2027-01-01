---
description: Generate Project Constitution
---

# /soliton:constitute — Generate Project Constitution

You write the project's constitution: its non-negotiable rules, architecture decisions, quality standards and product invariants, which every other command and agent follows.

When the project has no folder `.claude/soliton/`, stop and tell the user: "This project is not set up for Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:constitute` again."

`<PLUGIN>` in the step files, the checklists and the further parts of this skill is `${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of the project, a commit message or a report, write neither, only the file's name.

## Prerequisites

- `/soliton:setup` must have been run first
- `CLAUDE.md` must exist at project root

If any prerequisite is missing, inform the user and suggest running `/soliton:setup` first.

**A re-run**: when `constitution.md` exists with no `to populate_` line (an earlier run filled it), ask whether to update it; a no ends the run. Update it, never start over: a rule the user wrote or changed stays word for word, rule ids and appendices (the Enforcement Map) stay, a `[convention]` rule the code now shows becomes `[extracted]` (one it does not show stays `[convention]`), a rule the code contradicts is a question to the user, not a silent change, and so is a `[universal]` section that differs from `${CLAUDE_PLUGIN_ROOT}/templates/constitution.project.md`: show the difference and ask whether to take the template's text (4.2, 6.1 and 6.3 leave text to the "Key Rules" of `_session-rules.md`: offer them only when those hold it in full). Sections between which the new template moved or merged a rule are one question, so that no answer loses the rule. The review (PHASE 3) lists every rule added, changed and removed.

On a re-run also look for what the constitution should not hold (`${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → "Constitution and CLAUDE.md") and propose, one question per section, never done silently:
- **Amendment history** (dated notes, "amended by", a change log) leaves the file. A rule or a limit that stands only in such a note moves into its section first. An exception that stands only there ("X may import the data layer") is shown by itself: the user generalises it into the rule, drops it or keeps it. Git keeps the old text; the commit message names the last commit that holds it.
- **A list of files, functions, tables or types** becomes the principle that admits them. Show the principle beside the list, with each entry it would no longer admit: the user changes the principle, lets the entry go, or keeps the list.
- **Business rules of areas** (a chapter 5 called "Domain Rules"): they stay and stay in force, title and words. Move none, reword none, and do not count them as something to repair.

A no keeps the text as it is.

## ONLY THE PATHS

`/soliton:constitute applies-to`, or the user wants only this: `Applies to:` lines for an existing constitution in any form. No rule changes a word, nothing else is asked, and the phases below are left out.
1. Read the whole constitution and the tree (`git ls-files` in the Source Root). For each section without a line ask of every rule in it: which file could break it, also one that does not exist yet, and a test, a script, a migration, a configuration or a document? A section gets a line only when no file outside the patterns could break any of its rules. The patterns are the directories where such files belong, not today's files. Not certain, or one rule holds everywhere: no line; a rule too many costs tokens, a missing one a defect. `[universal]` sections get none.
2. `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/rules-for.py" scope '<number>=<pattern>,<pattern>' … --files <a real file of each kind, a test among them>` writes nothing. It says for each file what it would no longer get, and for each section which kinds of files of the project stay outside. Read the section once more against each of these kinds, single configuration files too: a rule that could hold for one widens the patterns or takes the line back.
3. **HARD GATE**: show each line with its reason, the sections that stay for every file and the rule that keeps them there, the kinds of files each line does not reach, and for each of these files the size before and after and what it no longer gets, in words. Little gain for the files most tasks change: say so, and which rules of the largest sections would have to move into a subsection of their own for a line; that is a normal re-run. Ask. Yes: the same command with `--write`; it adds the lines and proves that nothing else changed. The user commits.

## MODE DETECTION

Before starting, determine which mode to use:

1. **Read `CLAUDE.md`** to check the **Source Root** field. If it is not `.`, this is a wrapper project — scan the Source Root path instead of the workspace root for all source code operations.
2. **Check `.claude/project-config.json`** for a `PROJECT_MODE` field. `"existing"`: that mode; skip step 3. `"greenfield"`: that mode while the project is still small; with 20 or more source files (counted as in step 3) it has grown: use EXISTING CODEBASE MODE, write `"PROJECT_MODE": "existing"` and tell the user. Skip step 3.
3. **Fallback** (no config or missing field): Count source files in the Source Root (exclude `node_modules`, `.git`, `dist`, `build`, `__pycache__`, `.next`, `.nuxt`, `vendor`). If **0-5 source files** (or only scaffold boilerplate), use **GREENFIELD MODE**. If **6+ meaningful source files**, use **EXISTING CODEBASE MODE**.

Tell the user which mode it is and what the rules come from: their answers and best practices, or the code.

---

## GREENFIELD MODE (new project, no codebase yet)

### G-PHASE 1: Interview the User

Ask with AskUserQuestion, in rounds, while an answer still changes a rule.

#### Round 1: Architecture & Patterns

Ask these questions (adapt based on what `/soliton:setup` already captured):

**Question 1: Architecture Pattern**
"What architecture pattern do you want to follow?"
- Clean Architecture (layers: data → domain → presentation)
- Feature-based / Modular (self-contained feature folders)
- MVC / MVVM
- Simple / Flat (no formal architecture)
- Other

**Question 2: Strictness Level**
"How strict should the code rules be?"
- Maximum strictness (no `any`, no exceptions swallowed, strict linting, tests required for all logic)
- High strictness (occasional `any` with justification, tests for business logic)
- Moderate (pragmatic — strict where it matters, relaxed where it doesn't)

#### Round 2: Conventions

**Question 3: File Organization**
"How do you want files organized?"
- By layer (src/data/, src/domain/, src/presentation/)
- By feature (src/features/auth/, src/features/cart/)
- By type (src/components/, src/hooks/, src/utils/)
- Flat (everything in src/)

**Question 4: Error Handling**
"How should errors be handled?"
- Either/Result monads (functional, explicit error paths)
- Try/catch with typed error classes
- Traditional try/catch
- Framework default (let the framework handle it)

#### Round 3: Preferences (optional, only if needed)

**Question 5: Naming Conventions**
"Any specific naming preferences?"
- Framework defaults (e.g., PascalCase components for React/Vue, camelCase for functions)
- Custom (describe)

**Question 6: Testing Strategy**
"What's your testing plan?"
- TDD (tests first, always)
- Test business logic, skip UI tests
- Test everything (unit + integration + e2e)
- No tests initially (add later)

### G-PHASE 2: Research Framework Best Practices

Based on the framework detected by `/soliton:setup`, use WebSearch to find current best practices for:
- The specific framework's recommended project structure
- TypeScript/language configuration recommendations
- Recommended linting rules
- Common anti-patterns to avoid
- Official style guide (if one exists)

Combine these with the user's answers to build a best-practices-informed constitution.

### G-PHASE 3: Generate Starter Directory Structure

From the chosen architecture and the framework's own conventions, propose a directory tree, with a few words on what each directory holds.

**Ask the user**: "Here's the proposed directory structure based on your choices. Should I adjust anything?"

### G-PHASE 4: Draft Constitution

Draft the constitution (PHASE 3 says when the file is written) using:
- User's answers from the interview
- Framework best practices from research
- Proposed directory structure
- Strictness level preferences

No rule without one of these sources. A business rule that the user names goes into the planning source, or waits for the spec of its feature: say which.

Where a rule needs an example, it is one in the framework's own style. A rule that comes from a choice or a best practice gets the tag `[convention]`: a chosen standard, not an observed pattern.

### G-PHASE 5: Include Scaffolding Guidance

Section 7 of the greenfield constitution:

```markdown
## 7. Scaffolding Guide [greenfield-only]

This section applies while the project is being built. Once the codebase matures (20+ source files), run `/soliton:constitute` again to replace convention-based rules with evidence-based rules extracted from actual code.

### 7.1 First Files to Create
[Based on architecture, list the foundational files to create first]
[Example: "1. Domain entities/interfaces → 2. Data layer stubs → 3. First use case → 4. First UI component"]

### 7.2 Pattern Reference
[For each pattern the user chose, include a concrete starter example]
[These serve as "copy this pattern" templates for the first implementations]

### 7.3 When to Re-Constitute
Run `/soliton:constitute` again when:
- The project reaches 20+ source files
- A layer, a technology or a structural decision is replaced
- The team changes a core convention
```

Now proceed to **PHASE 3** (User Review) below.

---

## EXISTING CODEBASE MODE (project with code)

### E-PHASE 1: Deep Codebase Analysis

Perform a thorough analysis of the entire codebase. This is the most important step — the constitution's quality depends on how well you understand the project.

#### 1.1: Architecture Mapping

**Source Root awareness**: If `CLAUDE.md` specifies a Source Root other than `.`, all source scanning paths are relative to that Source Root. Claude artifacts (`specs/`, `docs/`, `constitution.md`) remain at the workspace root, not inside the Source Root.

Scan the full source tree and identify:
- **Layer boundaries**: Where does data access live? Business logic? Presentation?
- **Dependency direction**: Which modules import from which? Are there circular dependencies?
- **Entry points**: Main application entry, route definitions, API endpoints
- **Shared code**: Utilities, helpers, shared types/interfaces
- **Configuration**: Environment variables, feature flags, build config

#### 1.2: Pattern Extraction

Read representative source files across different parts of the codebase, in each layer and kind of file until a further one shows no new pattern, and extract what to look for; how far it holds, you count (E-PHASE 2):
- **Naming conventions**: camelCase vs snake_case, file naming, component naming
- **Import patterns**: Barrel exports, path aliases, relative vs absolute imports
- **Error handling style**: How are errors created, propagated, and displayed?
- **State management patterns**: How is state structured, updated, and consumed?
- **API patterns**: How are API calls structured? Request/response typing?
- **Testing patterns**: Test file location, naming, setup/teardown patterns
- **Component patterns**: How are UI components structured? Props, events, slots?

#### 1.3: Product Invariants

What the code keeps in every area: between its main things, towards outside services, in who may do anything at all. Business rules of one area are not collected here: `/soliton:onboard` writes them into the documents. Two places that decide the same case in two ways, or a document that says otherwise: ask the user which holds, with both sources.

#### 1.4: Existing Rules

Check for existing code quality rules:
- ESLint/Prettier configuration (read the actual config files)
- TypeScript strict settings
- Pre-commit hooks (`.husky/`, `.githooks/`)
- CI/CD checks (`.github/workflows/`)
- Existing `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` and every `AGENTS.md` (in subfolders too): the team wrote these rules down. Take those on how code is built, tagged `[extracted]` with the file; one that the code or another rule contradicts is a question to the user

#### 1.5: What the Code Does Not Show

Ask the user (AskUserQuestion) what a feature needs and the code cannot tell. Look in the README, `CONTRIBUTING.md`, the scripts and the CI first; ask only what stays open, with what you found as an option:
- **New texts** (when there are translations): into every language at once, or who adds the others?
- **Generated files**, also without a header that says so: for each kind, which command makes it. Search the scripts and the CI for what writes into tracked files before you ask; name each such script whose files are edited by hand all the same
- **Commands never to run** on a developer's machine: deploy, release, migrate, seed
- **Tests known to fail**, and suites that nobody runs
- **Where the business rules stand** outside the code

An answer becomes a `[convention]` rule (6.6), also where the business rules stand, and a command that makes files, found in a script or the CI, an `[extracted]` one; a business rule itself goes where `${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → "Where a Rule Goes" says. No rule recommends a script that writes tracked files before its question is answered.

### E-PHASE 2: Draft Constitution

Draft `constitution.md` for the project root (PHASE 3 says when it is written). Every rule must be backed by evidence from the codebase; an example comes from it too.

**Count before you write.** Before a sentence says how much ("always", "never", "only", "every", "mostly", "no … exists", a number, which package the others depend on), search all source files for what it says and for what breaks it, in every spelling the code has for the same thing. A name is no library: follow its import, and name only methods that its definition has.
- Nothing breaks it: write the rule
- A few places break it: write the rule without an exception for them, and ask with the approval, which names them, whether they are old code or intended; what is intended becomes a part of the rule by what admits it, not by its name
- Many break it: there is no such rule. Write what the code does, or a `[recommended]` rule

A rule names no number of today ("no new X beside the 14").

Tag rules with their source:

- `[extracted]` — observed pattern from existing code (include file reference). A principle that lint, compiler or CI already enforce is one of these: one rule, not one per lint rule
- `[recommended]` — not currently in code but should be, based on near-misses or inconsistencies you found

Now proceed to **PHASE 3** (User Review) below.

---

## PHASE 3: User Review (both modes)

The draft starts from the current `constitution.md` (the stub `/soliton:setup` wrote, or on a re-run the filled file). Only when it is missing, or still an older stub (a `to populate_` line, and no `**Format**: 2`): from `${CLAUDE_PLUGIN_ROOT}/templates/constitution.project.md`, with each `{{…}}` filled from `CLAUDE.md` (`{{TESTING}}`: from the layer `testing`, else from the code; `{{DATE}}`: today); from an older stub take the values and what the user added: in a `[project-specific]` section, each line that is neither a `to populate_` line, a comment nor a value, its words unchanged, in the form below. Its `[universal]` sections and "Rule Tags" are an earlier template's text and stay behind. A line there that speaks of this project, and a business rule of one area, are shown with the approval: ask where each goes. Headings, numbers and order stay as they are, since the other commands cite them, and so does every `[universal]` section, **verbatim**. The section's rules replace each `_…populate…_` line and `<!-- -->` comment; the values that setup filled in (section 1, and the **Pattern** and **Framework** lines, the opening of 3.2 and 3.4) stay, unless the code contradicts them: then correct them, on a re-run after asking. In the header, add `Mode: Greenfield | Existing Codebase`; on a re-run keep `Generated:` and drop a `Last updated:` line (git has the date).

First run: write the file, then ask for approval. Re-run: show the added, changed and removed rules first, and write the file only after approval.

Fill the `[project-specific]` sections from your analysis and the interview answers. In each, every rule is specific enough to hold against a diff, the most impactful first, tagged with its source.

**The form**: "Rule Tags" at the end of the file shows it; its ids begin with `R-1`. An example, a table or a directory tree is indented below the rule it belongs to, and written only when the rule is unclear without it. A section that holds for some folders only gets its line ``Applies to: `<pattern>`, …`` directly under the heading (paths from the Source Root), by step 1 of ONLY THE PATHS; rules for some folders that share a section with others get a numbered subsection (`#### 4.1.1.1 <title>`) with such a line. A constitution without `**Format**: 2` keeps its own form: a new rule there looks like those around it, and no change of the form is offered.

Write principles, not inventories: a rule tells the reader what to do with code that does not exist yet. "A module moves to `shared/` when a second feature uses it" is a rule; "`shared/` holds `dates.ts` and `money.ts`" is not (the code and `docs/` hold that). One file may stand as the example of a rule, never as its subject.

| Section | What it holds |
|---------|---------------|
| 1 | Add `**Domain**:` (one line) and `**Stack**:` (the key technologies besides framework and language) |
| 2 | Title it `## 2. Architecture Rules (NON-NEGOTIABLE)`, opening: "These rules MUST be followed in every code change. Violating them requires explicit user approval." |
| 2.1 | The layers, what belongs in each, the allowed dependency directions, what is FORBIDDEN |
| 2.2 | Where a new file of each type goes, by the property that decides it; names of files, directories, components; the structure inside a module |
| 2.3 | Dependencies between modules or packages; adding an external one; import order and style |
| 3.1–3.3 | Type strictness and its rules; how errors are created, propagated and shown; every naming rule |
| 3.4 | What must be tested, where tests live, the patterns |
| 4.1.1, 4.2.1, 4.3.1 | The project's own ALWAYS, NEVER and PREFER rules |
| 5 | By `${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → "Where a Rule Goes": what always holds between the main things of the product, what a law or a contract asks of every area, what every connection to the outside keeps. No business rule of one area, no glossary, no list. "None found." is a good content |
| 6.5, 6.6 | How deprecated code is marked, what new code uses instead and when it is removed, not a list of every deprecated item; the project's own workflow rules |

A section with nothing to say reads "None found." No `to populate_` line may remain: the other commands refuse to run while one does.

Greenfield mode also fills **Section 7: Scaffolding Guide** (G-PHASE 5); existing mode leaves the section out on a first run and keeps it as it is on a re-run.

**The other files.** Agents read the constitution beside `CLAUDE.md`, the memory and the layers (`.claude/soliton/agents/*.local.md`). Compare each statement about the project there with the draft, and preset advice that a rule contradicts (advice on safety stays). Where two differ, the code decides, in a new project the user's answer: correct the draft, or list the other file's line, old → new, both whole, word for word; only what is contradicted changes, the rest stays.

**HARD GATE**: Present the draft to the user and explicitly ask for approval:

"I've drafted the project constitution (`constitution.md`; on a re-run: the changes to it, below). Please review it, especially:
- **Section 2**: NON-NEGOTIABLE architecture rules
- **Section 4.2.1**: the project's own NEVER DO list
- **The other files**: [each listed line and its file, old → new, both whole; or: none]
- **[When places break a rule]**: each place: old code or intended?
- **[From an older stub]**: each line that has no place yet: where does it go?
- **The `Applies to:` lines**: no file outside them gets that section
- **Section 5**: the product invariants: does each hold in every area, and in the next one too?
- **[Re-run only]**: the rules added, changed and removed, listed below
- **[Greenfield only] Section 7**: Scaffolding guide and directory structure

These will be enforced in all future tasks. Should I make any changes? [When lines are listed: And may I change those lines?]"

## PHASE 4: Integrate (both modes)

After approval:
0. **Rules delivery** (`${CLAUDE_PLUGIN_ROOT}/scripts/rules-for.py` hands each agent the sections for its files): run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/rules-for.py" sizes` and show the user each `code block` line (a missing end or a heading inside: its rules reach no agent; offer the repair) and each pattern over the limit, with what is left out and the largest sections; offer what to move out (decision history, inventories) or to split by folder. Change nothing without the user's yes.
1. Update `.claude/memory/MEMORY.md` with a link to the constitution
2. Verify that `CLAUDE.md` references the constitution, and change the listed lines of the other files that the user said yes to, as listed, and nothing else there
3. **Fill the project binding** `.claude/quality-profile.json` (written by `/soliton:setup`; when missing, create it with `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/quality_profile.py" init`). Fill only what the constitution and the codebase answer; leave the rest unset (an empty value) and name the unset keys in the summary:
   - `searchScopes`: the source, test, script and docs directories agents may search (each ending in `/`).
   - `generatedDirs`: optional; generated directories strictly inside a `searchScopes` entry that searches skip (each ending in `/`).
   - `layers`: from "Layer Boundaries": `scope` (the module glob), each layer's `name`, `dirs` and `mayImport`, and `sharedDirs`. Only when the module-boundary lint can enforce them.
   - `planningSources`: the documents that declare future variations (roadmap, brief, open questions).
   - `enforcementMap`: add an "Enforcement Map" appendix to the constitution, one row per rule with its tags (`lint:<rule id>`, `test:<path>`, `gate:<item>`, `ratchet:<name>` or `review-only`), and point the key at it (`doc`, `heading`, `rulePattern`, `lintConfigs`, `gateFiles`, for Soliton's checklists in the form that the example in `check-enforcement-map.py` shows; with `**Format**: 2` the pattern is `^- \*\*([A-Z]{1,4}-\d+)\.\*\*`). When the map outgrows the constitution, move it to a document of its own and set `rulesDoc` to the constitution, which still declares the rule ids.

   Then run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/quality_profile.py" validate` (and, when `enforcementMap` is set, `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check-enforcement-map.py"`) and `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/rules-for.py" check`, and fix every problem they print.
4. Tell the user the next steps: commit `constitution.md` (on a re-run the message says why each rule changed), `.claude/quality-profile.json`, the memory entry and the other files you changed; then, in an existing project, `/soliton:onboard` (the documentation all agents read; on a re-run `/soliton:refresh-docs`), in a greenfield one the first task, named in a new session. Last: before the first task all of this, with what setup wrote, has to be committed on `DEFAULT_BRANCH` (wrapper mode: of the workspace), merged there when it is on another branch now: a task's branch starts there
