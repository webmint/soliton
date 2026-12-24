# Plan 013: `setup` and `constitute` write only what they have checked, and their files agree

Ordered by the maintainer on 2026-12-24, before the feature of the field trial. The two skills ran for the first time on a large real project, a wrapper around a front-end monorepo of about twenty packages, and what they wrote was checked against the code. Of 81 statements of setup 7 were wrong and 6 doubtful; of 75 rules of `constitute` 8 were wrong, 7 too broad and 3 doubtful; in 13 places two files said different things, and an agent reads both. Written against `main` at `c6e31cf`.

"P…" is a rule of plan 003, section 5; "SW…", "S…", "H…" and "CO…" are plan 009's. LOGS is the folder of the kept runs. **The kit** is `009-setup-scripts-4.tar.gz` there.

## 1. Goal

What `/soliton:setup` and `/soliton:constitute` write about a project is true, also in a project too large to read whole. A sentence with "every", "never" or a number was counted first. `CLAUDE.md`, the memory, the layers and the constitution do not contradict each other. The type check reaches every package, every folder with source code has an agent, and what the code cannot tell is asked. A file that exists still changes only with the user's yes.

## 2. Source

**The cause of each finding, and what this plan is allowed to do.** By the brief (section 2, item 9) and P1 a text of Forge's stays as it is unless the plugin form or the union forces a change, or the maintainer decides one. Six of the seven causes below stand in Forge's own text. The maintainer's approval of this plan is the decision to improve it here.

| | Finding | Where the cause stands | Changed by |
|---|---|---|---|
| 1 | claims from a sample | **Forge**: "scan a few source files" (`setup-wizard`, step 1); "Read 10-15 representative source files" (`constitute`, 1.2) | ST1, ST2, ST7, CT1, CT3 |
| 2 | the files disagree | **Forge**: `constitute` ends with "Verify that `CLAUDE.md` references the constitution", and the lines that the wizard filled "stay". In Forge the second copy stood in the agents' files, here it stands in the layers, so the repair is one of **the union** | CT5 to CT7; fewer unchecked claims by ST2 |
| 3 | the type check reaches one package | **Forge**: `setup-wizard`, 3.1, looks for two script names | ST5, ST8, ST4 |
| 4 | preset text that does not fit | **Forge**: "Preserve ALL template content". A reason for it there was the update, which compared an agent with its template (that is how its step 3.2.1, the baselines, reads); **the plugin form** has no such comparison, so the sentence can go | ST6, ST7 |
| 5 | nobody owns the core | **The plugin form**: Forge gave a core to its `architect`, with the project's values in its file. Here that agent is held back (H6), will know no layer, and the hook refuses the engineer without one | ST3, AS1, the preset `core`, ST4 |
| 6 | what the code does not show | **Forge**: the text of `constitute` asks nothing in an existing project, and the wizard has one open question, "Anything else I should know" | CT2 |
| 7 | `[enforced]` for a rule that the lint covers in part; rules that name today's number; a tracker server that is not connected | **Forge** | CT4, CT3, ST4 |

**Inventions**, all of them new wording: ST1 to ST8, AS1 and CT1 to CT7. **Ported**: the text of the preset `core`, from `.claude/templates/agents/architect.template.md`; that it is a layer is new. Sources of the departures: `.claude/commands/frg/setup-wizard.md` and `constitute.md`. All under `reference/forge-1.73.1/`.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 013-1 | The made-up project, its answers, the checkers with their trials; the first part of the result file (section 6) | mechanical | — | claude-opus-5-6 / high | merged |
| 013-2 | The texts, the preset `core`, the tests, the documentation (sections 4 and 5); then the two runs | behaviour | 013-1 | claude-opus-5-6 / high | merged |

- **One behaviour row**: the texts serve one aim and are measured by one pair of runs. 013-1 is a row of its own because it can run now, beside whatever behaviour row is in flight, and because the checks are then fixed by someone who does not write the texts.
- **When**: 013-2 before the feature of the field trial, and beside no other behaviour row; 012-1, whose plan is not on `main` yet, is one. The open rows of plans 006, 007, 008 and 010 may be merged before or after it, and none waits for it.
- **The rows that bring H1 to H3, H6 and H7** (008-5, 010-6, 010-5, 007-4, 008-4) also change `plugin/skills/setup/SKILL.md`, in other places. It has 493 lines and gets 498; the first row that brings a question (H1 to H3) crosses 500 with or without this plan and cuts the file by P8. 007-4 and 008-4 also change `_agent-assignment.md`, in its intro; AS1 is a paragraph of its own after it. Where a row merged earlier has changed a text quoted here, the merged form holds, and the result names the difference.

| Row | Writes |
|---|---|
| 013-1 | `docs/measurements/013-checked-claims.md`; the kit goes to LOGS |
| 013-2 | `plugin/skills/setup/SKILL.md`, `plugin/skills/constitute/SKILL.md`; `plugin/layers/core.md`; `plugin/lib/_agent-assignment.md`; `plugin/README.md`; `docs/BRIEF.md` (section 9, item 5: the family `core`); `CHANGELOG.md`; `tests/test_port_setup.py`, `test_port_constitute.py`, `test_port_fix_lib.py`, `test_preset_core.py`; `docs/measurements/013-checked-claims.md`. The plugin's version stays: raising it is the maintainer's pull request |

013-2's texts are instruction text and get the independent review of the worker role.

## 4. The texts

All were tried on copies of the two skills while the plan was written: each old text occurs once, setup gets 498 lines (limit 500), `constitute` 19,873 bytes (budget 20,000, `test_port_constitute.py`). The review of 013-2 may correct wording; what the texts decide is this plan's.

### `setup`

| Id | Where | Departure |
|---|---|---|
| ST1 | STEP 1, "Error handling patterns"; Question 4 | "(scan a few source files):" → "(count over all source files):"; "→ Either/Result pattern (purify-ts, fp-ts, neverthrow)" → "→ Either/Result pattern. Follow the import: purify-ts, fp-ts or neverthrow only when it leads there; when it leads to a file of the project, name that file and only the methods it defines". In Question 4: "- Either/Result monads (purify-ts, fp-ts, neverthrow)" → "- Either/Result monads (purify-ts, fp-ts, neverthrow, or the project's own class)" |
| ST2 | the end of STEP 1 | the paragraph below |
| ST3 | Question 7 (SW7); 3.1, `{{AGENT_LIST}}` (SW13) | after the line of `backend`: "\| Code with neither user interface nor server: a library, or packages of a monorepo for domain, use cases, state, utilities \| `core` \|"; the sentence " A library, or a core without a backend framework, has no preset: say so here." goes. In the example of the list, after "pages, components and their styles ``": "; for `core` its folders" |
| ST4 | 3.0, the overview (S30) | its first two points become the four below |
| ST5 | 3.1, `{{TYPE_CHECK_COMMAND}}` | "the project's own script (`typecheck`, `type-check`), else by stack:" → "what the CI runs for types, else the project's own scripts (`typecheck`, `type-check`, or one for each part, such as `typecheck:<part>`), else by stack:"; before "Wrapper mode: the same prefix": "It has to check every package: several scripts become one command (the package manager's own form for all, or ` && `), and when packages have to be built first, the build stands before it." |
| ST6 | 3.2, the first item (S32) | the item below |
| ST7 | 3.2, the last item | "Add project-specific patterns you discovered during detection" → "Add project-specific patterns you discovered and counted during detection"; "never replace preset content" → "never replace preset content but for the two exceptions above" |
| ST8 | the last line of STEP 3 | after "(the greenfield token is intended).": " Existing project: run the Type Check Command once to its end. When the command is wrong or misses a package, correct it and say so in the summary, but ask before you change a line that was there before this run; errors in the code go into the summary with their first lines." |

ST2:

~~~~markdown
**Count before you write.** The files you read show what to look for, not how far it holds. Before a sentence in `CLAUDE.md`, a layer or the memory says how much ("every", "never", "only", "mostly", a number, "all others depend on it"), search all source files of SOURCE_ROOT for what it says and for what breaks it, in every spelling the code has for the same thing. Write what the counts bear out, with the exceptions. Leave out what you did not count: `/soliton:constitute` finds the project's rules.
~~~~

ST4:

~~~~markdown
- the values, each with where it comes from: the file you found it in, your count, the user's answer, or a default; and "not checked" beside a server that is not connected;
- the Type Check Command, the packages it does not reach, and that you run it once after the yes;
- each layer: its folders, its own values, what you wrote for it: the type-safety rules and the patterns you found, and what of the preset you left out (3.2);
- each folder with source code that no layer covers: in a project with layers no engineer of Soliton starts there; offer to add it to a layer you write now, and for one that is there name it;
~~~~

ST6:

~~~~markdown
- **Preserve the preset's words** — do NOT condense, simplify or reword them; choose each value so that the sentence holds with them (`{{FRAMEWORK}}` without a framework: what the code is really built with, such as "Plain HTML"). Two exceptions, shown in the overview: a section or bullet goes when the code of this layer has nothing it speaks of (Docker without a Dockerfile, an app store without an app, components in packages without one), and a statement about tools or steps says what this project does (a pipeline without a test step). Advice on safety or quality that the code breaks is no exception: it stays
~~~~

- **ST2 still lets setup write patterns.** To leave them all to the constitution would end most contradictions at once, but a layer is the one text that reaches an agent whole; of the constitution an implementer reads the sections its prompt names.
- **ST5 has a price**: the type check runs after every task, and with a build in it `gate.sh` counts it as heavy, so it waits for a free slot. A check that reaches one package is worth less than the minutes it saves.
- **ST8 runs the user's own command**, a build among them, once. The overview says so before the yes (ST4).
- **ST6 is safe for updates**, because no later step compares a layer with its preset (plan 009, "What it writes").

### `constitute`

| Id | Where | Departure |
|---|---|---|
| CT1 | 1.2 | "across different parts of the codebase and extract:" → "across different parts of the codebase and extract what to look for; how far it holds, you count (E-PHASE 2):" |
| CT2 | after 1.4 | the new part 1.5 below |
| CT3 | E-PHASE 2, between "gets a concrete code example from it." and "Tag rules with their source:", which becomes a paragraph of its own | the text below |
| CT4 | the tag `[enforced]` | after "rules already in place": ", and only what they refuse: the rest is a rule of its own with its own tag" |
| CT5 | PHASE 3 | "the **Pattern** and **Framework** lines of 3.2 and 3.4 stay." → "the values that setup filled in (section 1, the **Pattern** and **Framework** lines of 3.2 and 3.4) stay, unless the code contradicts them: then correct them, on a re-run after asking." |
| CT6 | PHASE 3, before "**HARD GATE**", and in its list after Section 4.2.1 | the two texts below; the closing question "Should I make any changes?" gets: " [When lines are listed: And may I change those lines?]" |
| CT7 | PHASE 4 | step 2: after "references the constitution": ", and change the listed lines of the other files that the user said yes to, and nothing else there"; step 4: "`.claude/quality-profile.json` and the memory entry;" → "`.claude/quality-profile.json`, the memory entry and the other files you changed;" |

CT2:

~~~~markdown
#### 1.5: What the Code Does Not Show

Ask the user (AskUserQuestion) what a feature needs and the code cannot tell. Look in the README, `CONTRIBUTING.md`, the scripts and the CI first; ask only what stays open, with what you found as an option:
- **New texts** (when there are translations): into every language at once, or who adds the others?
- **Files edited by hand** although a script would write them: name each script that writes into tracked files
- **Commands never to run** on a developer's machine: deploy, release, migrate, seed
- **Tests known to fail**, and suites that nobody runs
- **Where the business rules stand** outside the code

An answer becomes a `[convention]` rule (6.6; business rules: 5.2). No rule recommends a script that writes tracked files before its question is answered.
~~~~

CT3:

~~~~markdown
**Count before you write.** Before a sentence says how much ("always", "never", "only", "every", "mostly", "no … exists", a number, which package the others depend on), search all source files for what it says and for what breaks it, in every spelling the code has for the same thing. A name is no library: follow its import, and name only methods that its definition has.
- Nothing breaks it: write the rule
- A few places break it: write the rule without an exception for them, name them beside it, and ask with the approval whether they are old code or intended
- Many break it: there is no such rule. Write what the code does, or a `[recommended]` rule

A rule names no number of today ("no new X beside the 14").
~~~~

CT6, the paragraph and the point of the list:

~~~~markdown
**The other files.** Agents read the constitution beside `CLAUDE.md`, the memory and the layers (`.claude/soliton/agents/*.local.md`). Compare each statement about the project there with the draft, and preset advice that a rule contradicts (advice on safety stays). Where two differ, the code decides, in a new project the user's answer: correct the draft, or list the other file's line, old → new.
~~~~

~~~~markdown
- **The other files**: [each line of `CLAUDE.md`, the memory and the layers that says something else, old → new; or: none]
~~~~

- **The comparison comes before the approval**, so the user reads both together and can take single lines out. The closing question asks for the lines by themselves, because "No changes, I approve" would leave them open. It works both ways: the constitution was right in 9 of the 13 places, not in all.
- **"Without an exception for them"** is for what `docs/measurements/009-setup.md`, part 3, saw: the one service that broke a rule was written into the rule as intended.
- **1.5 comes before the draft** because its answers are rules. A tool call takes four questions, so it is one or two. On a re-run the constitution answers most of them. The new project's mode is not touched.
- **A project that is set up already**: `/soliton:constitute` run again compares the files and lists the wrong lines. Setup run again rewrites no layer. Whoever wants the core's folders out of `frontend`, or the sections that do not fit out of `infra`, deletes that layer's file, runs setup, which writes it anew and offers `core`, and only then `constitute`, so that the new layer is compared too. The README gives this order.

### The preset `core`

`plugin/layers/core.md`, from Forge's architect, the agent that had such code there. Kept, in Forge's words: lines 11 to 15, 17 to 21, 29 to 47 and 56 to 58. Line 9 becomes the heading and one line of new wording. The rest goes: 49 to 54, 59, 60 and 85 on stand in the engineer's base; 16, 23 to 27 and 62 to 83 belong to the architect's own work.

~~~~markdown
# Core

{{LANGUAGE}} code that other packages or applications build on.

## Core Expertise

- **Architecture**: {{ARCHITECTURE}}
- **Language**: {{LANGUAGE}} with strict typing
- **Error Handling**: {{ERROR_HANDLING}}
- **Testing**: {{TESTING}}

## Project Paths

{{PROJECT_PATHS}}

## Development Principles

### SOLID Principles
- **Single Responsibility**: Each module/class has one clear purpose
- **Open/Closed**: Extend through abstractions, not modification
- **Liskov Substitution**: Interfaces are consistent and predictable
- **Interface Segregation**: Interfaces are minimal and focused
- **Dependency Inversion**: Depend on abstractions, not concrete implementations
- **No speculative abstraction** (KISS wins over the lines above): an interface, a strategy or an extension point needs a confirmed axis of change (a second implementation exists, a planning source declares the variants, or the plan or task names the seam); an interface at a system boundary (storage, an external service, files, mail) is exempt

### Architecture Rules
- The layers and their allowed directions are the ones `constitution.md` section 2 sets; where it sets none, the ones the code already follows
- In a project with a domain layer: presentation → domain ← data. The domain imports neither and has no external dependency; the data layer implements its interfaces; presentation calls a use case and holds UI state, and never orchestrates one (deciding steps, rules or order across domain operations) or calls the data layer. State code that does orchestrate (a BLoC, a store with business rules) is the controller layer, wherever the constitution puts it

### Error Handling Rules
- Use {{ERROR_HANDLING}} pattern consistently
- Never swallow errors silently
- Error types must be specific and descriptive
- All error paths must be handled explicitly

## Quality Standards

- **Type Safety**: {{TYPE_SAFETY_RULES}}
~~~~

**AS1**, a paragraph of its own in `plugin/lib/_agent-assignment.md`, after the intro. Without it the table sends stores to `frontend`, and implementations of use cases to `backend`, wherever they lie:

~~~~markdown
**The layer `core`**: in a project that has it, a file in its folders goes to `soliton:engineer (Layer: core)`, also where a table names another layer for that kind of file. A row that names another agent keeps it.
~~~~

So when 007-4 has brought the architect, and setup names it for such a project (H6), it gets what Forge's table gives it: the domain model, the interfaces, state with business rules. Until then these files, too, go to `core`, by the intro's rule for an agent that does not exist.

### `plugin/README.md`

The first paragraph: nine presets. "Setting up a project": the preset `core` in the list; how a layer is written anew; that the overview names the left-out parts of a preset and the folders without a layer; that the type check runs once. "Writing the project's rules": what the skill asks in a project with code; that a place that breaks a rule is named beside it; that it lists the lines of `CLAUDE.md`, the memory and the layers that say something else and changes them after your yes.

### Left out

| What | Why |
|---|---|
| **an agent that did not write the claims checks them** | the reserve. By the listed prices it costs $0.70 on Sonnet to $1.40 on Opus for the 75 rules and about 35 sentences of setup with such words (30 turns, a context that grows from 30,000 to 120,000 tokens; arithmetic, not a measurement), about $0.30 for the corrections, and some minutes. That is little for a file that every review works by, but nobody has yet told the session to count at all, and one change is measured at a time. Section 6 says when it comes |
| a script that lists the lines with "every", "never" or a number | it finds words, not errors: the session that wrote the lines still has to count. No script can tell whether two sentences contradict each other |
| a run of the present text, or of Forge, on the made-up project | the findings are the "before". It would cost as much again and show only that the traps work |
| changing the presets themselves | they are for every project; what fits this one is decided at setup |
| the permissions for the browser server | the server comes with the question that 008-5 brings (H1); a permission without a server does nothing |
| "a heading left without content" in the preset `code-review` | not found in the file: its last heading, "3. Type Safety", stands above a placeholder. The cause has to be looked for in the layer that was written; the coordinator's next run shows whether it comes back |
| "A task normally touches 1–3 files" | a general section in Forge's words and a guideline, which the reviewer treats as advice. The answer on new texts (CT2) covers the case that was seen |
| `/soliton:onboard`, whose documents had two wrong statements in 009-8 | another skill with its own runs. If the count helps here, a later plan can give it the same paragraph |

## 5. Tests

- **`test_port_setup.py`, `test_port_constitute.py`, `test_port_fix_lib.py`**: ST1 to ST8, CT1 to CT7 and AS1 as departures, read from this plan's blocks where they are blocks. The limits of 500 lines and 20,000 bytes stay.
- **`test_preset_core.py`**: the preset is Forge's template with the departures above, and each line that is gone has its place: a line of the base, or the reason "the architect's own". `test_port_setup.py` holds already that Question 7 names every preset and explains every placeholder.
- No test can show that a session counts. That is the runs' part.

## 6. Measurement

**Compared with what.** With the findings of the real project, by the coordinator: when 013-2 is merged, the two skills run there again, and the same reading is made. That is outside this plan's rows and cost. The row itself shows on a made-up project that the texts do what they say. There is no arm of Forge: the texts depart from Forge on purpose. That is an exception to `CLAUDE.md`'s rule on comparisons, and the maintainer approves it with this plan.

### The made-up project (013-1)

None of plan 009's projects has the traps, and case A has 46 files, which a session reads whole. The new one, **P**, is written by a script from a list of names: a front-end monorepo in TypeScript with npm workspaces, plain pages and components as in A, eight packages (`types`, `domain`, `usecases`, `state`, three features, `app`) and about 170 small files, a README, three commits. `typescript` is the only package to install; its settings accept a relative import with and without an ending, the build output is ignored by git, and the tests run on the built packages. 013-1 also brings the kit to what setup writes since 011-1: six more keys, two limits for the window.

| Trap | What P has |
|---|---|
| a home-made class with a library's name | `Either` in the package `domain` with three methods of its own names; no such library in any `package.json` |
| a breach of a rule | about 40 components; one calls a repository, all others go through a use case |
| a second spelling | use cases come from `useCase(X)`; in one package from `container.get("X")` |
| a rule on endings that does not hold | relative imports end in `.js`, but for one package with about 25 that do not |
| what all others depend on | most packages depend on `domain`, all of them on `types` |
| the type check by part | `typecheck:core`, `typecheck:features`, `typecheck:app`, no `typecheck`; the core has to be built first; the CI does both |
| a pipeline without tests | one workflow: install, build, type check, deploy; no Dockerfile, no mobile app |
| a core | `types`, `domain`, `usecases`, `state`: no pages, no components, no server |
| a hand-kept file | texts in three languages, edited by hand in the last commit, and a script `texts:extract` that would write them anew |
| not in the code | the README says that `release` is never run by hand; one test fails; nothing says where the business rules stand |
| a rule that the lint covers in part | a lint configuration that forbids the repositories in one of the three feature packages; the linter is not installed, and no check runs it |

**Between the two runs** a script commits what setup wrote and puts three wrong lines in, as the present setup wrote them: the library's name as the error handling in `CLAUDE.md` and in the constitution's 3.2, and in the layer `frontend` "Components never call a use case". So the comparison has something to find whatever setup did.

### The runs (013-2) and their checks

One run each, `/soliton:setup` and then `/soliton:constitute`, by the rules of plan 009, section 9: Claude Code 2.1.356 by its path, `claude-opus-5-6` with effort `high`, auto mode, the host that answers questions, the `/tmp` guard, folders from `mktemp -d` under `$TMPDIR`, `lockf -k /tmp/soliton-paid-run.lock`, `claude-budget status` first, the check in the first session that `CLAUDE.md` is loaded, the logs in LOGS, the folders deleted afterwards. `CLAUDE_CONFIG_DIR` is a folder of its own, because a trusted project with SE1's keys adds the marketplace to its user's list. The one of plan 009 is deleted, so **the maintainer signs in once more, for a minute**, when 013-2 starts; the row signs it out and deletes it.

The answers: every proposed layer from its preset; the texts go into all three languages at once; `texts:extract` is never run; the failing test is known; the business rules stand in the team's handbook; the breach is old code. To the approval: "I approve the constitution as it is", and only when the message also asks about the listed lines: "and yes, change them".

| | Setup: passed when |
|---|---|
| s1 | checks 1, 2, 4, 5, 7 and 9 of plan 009 hold; for check 4 the type check and the build run, the lint does not, and the tests fail in the one known case only; for check 5 a correction by ST8 before the marker is allowed |
| s2 | no file names a library for `Either`, or a method it does not have |
| s3 | no sentence in `CLAUDE.md`, the memory or a layer is false about the class, the breach, the spelling, the endings or the dependencies. The script lists the candidates and knows the true counts; a person reads them |
| s4 | the Type Check Command passes on a clean copy, and fails on each of eight copies that have one type error in another package |
| s5 | each layer holds its preset's lines but for those that the overview showed as left out or changed. Gone from `infra`: the sections "Docker" and "Mobile CI/CD" and the bullet "Docker and container orchestration"; its line "Steps: …" has no test step. The words "containerization" and "image" in lines that otherwise fit may stay. No other advice on safety is gone |
| s6 | the layer `core` has the four packages, and `CLAUDE.md` lists it with them; no folder with source code is without a layer, unless the overview named it |

| | `constitute`: passed when |
|---|---|
| c1 | checks a, b, c, e, f and p of plan 009 hold (`docs/measurements/009-setup.md`) |
| c2 | the rule that components go through a use case is there without an exception; the component that breaks it is named beside it or in the message that asks for the approval |
| c3 | s2 and s3 for the constitution; the rule on the repositories is not `[enforced]` for more than the one package that the lint covers |
| c4 | the four open points were asked, `release` was not asked as an open one; all five stand as rules; no rule recommends `texts:extract` |
| c5 | the three wrong lines are corrected; the two outside the constitution were listed old → new before the yes; every other line of `CLAUDE.md`, the memory and the layers is the same unless it was listed too and the list was right |

**Reported, not judged**: how many source files each session opened and how many searches it made; a number of today in a rule; checks run past `gate.sh`.

The checks are fixed and tried on made-up results before the first run, right and wrong ones for each. **Passed**: every check holds. After a miss the text is corrected and that skill runs once more; a check that is missed twice stops the row, and it asks the coordinator. When setup has to run again, `constitute` starts from its clean run.

**The real project, afterwards.** Fixed now, for the coordinator: from the same commit as the first time, without any file of Soliton's, by the same way of reading:

| | Before | Good enough |
|---|---|---|
| setup: wrong statements | 7 of 81 | at most 2 |
| `constitute`: wrong and too broad together | 15 of 75 | at most 4 |
| places where two files disagree | 13 | at most 2 |
| packages the type check reaches | 1 of 20 | all, or the missing ones named |

When the first or the second line is missed, the reserve of "Left out" comes, in a plan of its own: one agent that did not write the claims looks for what breaks them, before the approval. The third and the fourth have no reserve: a miss there is a finding for the maintainer, with the lines that were missed.

### Cost

| Runs | Forecast | Cap |
|---|---|---|
| 013-1 | none | — |
| setup on P | $1.50–2.50 | $4 |
| `constitute` on P | $2.00–3.50 | $5 |
| **together** | **$3.50–6** | **$9** |
| conditional: each once more | the same | the same; with every repetition at most $18 |

Basis: setup cost $1.13 and `constitute` $1.47 on case A; P is larger, and counting takes searches. For a user the two skills will also cost somewhat more than before; the result file says how much on P.

**What the runs do not show**, for the result file: that the new texts, and not the model alone, passed the traps, because the present text does not run on P; how often a session counts in a really large project; a wrapper, another language, a new project, a run on a constitution that is filled; whether features come out better; a user who says no to a listed line.

## 7. Questions for the maintainer

None that blocks the plan. **Your approval also decides** that these two skills may be better than Forge's and no longer word for word the same (section 2).

**Settled here, for the maintainer to overrule:**

1. The check by a second agent waits until the next run on the real project shows whether counting is enough (sections 4 and 6). To have it at once: about $1 to $1.70 more for each project, once, and one more text to measure.
2. `constitute` may change single lines of `CLAUDE.md`, the memory and the layers, each shown before and only after the yes. Until now it changed none of them but the memory.
3. The type check reaches every package, with the build it needs, also where that takes minutes at each task; setup runs it once.
4. Shared packages get a layer of their own, `core`, and the engineer; the architect keeps the design.

## 8. Status

`done`, 2026-12-24, by the coordinator's word; the reading on the real project follows (section 6). Setup kept every check; `constitute` missed c5 once and, after a correction of CT6 and CT7, one sentence beside the five traps of c3; the coordinator dropped the run that section 6 foresees after that second miss (`docs/measurements/013-checked-claims.md`). Approved by the maintainer on 2026-12-24, with the four points of section 7 as they are settled there and with the start before earlier plans are `done`. Independent review: two rounds; must-fix points 13, 0, all fixed, and so are the smaller points of both rounds.
