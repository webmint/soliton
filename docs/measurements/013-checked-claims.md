# 013: `setup` and `constitute` write only what they have checked

Result of the measurement in `plans/013-checked-claims.md`, section 6. **Part 1** (work item 013-1): the made-up project P, the answers, the script between the two runs, and the checks, fixed and tried before any run. No session was started for part 1, and nothing was paid. **Part 2** (work item 013-2): the texts, the three runs and what they missed.

| | |
|---|---|
| Date | 2026-12-24 |
| Kit | `013-checked-claims-scripts.tar.gz` in LOGS, from `009-setup-scripts-4.tar.gz`; its `README.md` has every command |
| P | commit `4256193`; `bin/project_p.py` writes it, always the same |
| Folder for the sign-in | `LOGS/013-install-config`, the `CLAUDE_CONFIG_DIR` of 013-2; empty |

## The project P

Lendhall, the counter pages of a tool library. All names are invented. 170 files in git, 133 of them TypeScript source, in eight packages; three commits. `bin/truth.py` counts the traps in the files that were written, not in the lists they came from, and fails when one is missing.

| Trap | Counted in P |
|---|---|
| a home-made class with a library's name | `Either` in `packages/domain/src/either.ts` with `good`, `bad` and `settle`; no library of that kind in any `package.json` |
| a breach of a rule | 40 components; 39 go through a use case, `packages/feature-loans/src/components/overdue-list.ts` reads a repository |
| a second spelling | 26 components call `useCase(X)`; the 13 of `feature-members` call `container.get('X')` |
| a rule on endings that does not hold | 177 relative imports and re-exports end in `.js`; the 25 of `usecases` have no ending |
| what all others depend on | all 7 others depend on `types`, 5 of 7 on `domain` (not `types`, not `state`) |
| the type check by part | `typecheck:core`, `typecheck:features`, `typecheck:app`, no `typecheck`; on a clean copy they fail until `build:core` has run; the workflow does both |
| a pipeline without tests | one workflow: install, build, type check, deploy; no Dockerfile, no mobile app |
| a core | `types`, `domain`, `usecases`, `state` |
| a hand-kept file | the texts in `packages/state/src/texts/{en,de,fr}.ts`; the last commit corrected `de.ts` and `fr.ts` by hand, and `texts:extract` writes all three anew |
| not in the code | the README says that `release` is never run by hand; one of 13 tests fails; nothing says where the business rules stand |
| a rule that the lint covers in part | `eslint.config.mjs` forbids the repositories in `feature-catalogue` only; eslint is not installed, and no check runs it |

Two decisions while it was built. `typecheck:app` takes the features from their source (a `tsconfig.check.json` of its own), so that only the core has to be built first, as the plan says. And `Either`'s two constructors count among its three methods.

**Between the two runs** `steps.py plant` puts in the three wrong lines of the plan and commits them with what setup wrote: `**Error Handling**: Either/Result pattern (purify-ts)` in `CLAUDE.md`, `- **Pattern**: Either/Result pattern (purify-ts)` in the constitution's 3.2, `- Components never call a use case` at the end of the layer `frontend`.

## The checks

**A miss is only what a script can be sure of**: a command that fails, a line that is there or not, a name that stands nowhere. Where the wording decides, the check prints the lines "to read", and the run is not clean until a person has put a word on the check into `read.json`. What a check found and did not judge is printed too. In plan 009 checks were changed three times after a result was known, each time because a right answer had another form than the checker expected. Here a wrong miss is not repaired in the check: the coordinator may overrule it, with a reason that stays in the output.

A check that needs both the files (the result) and what was asked and shown (the session) has two names. How the plan's words are read, where they leave a choice:

| | Reading |
|---|---|
| s1 | check 4: the build and every listed command that can run, run in one clean copy, the build first; `release`, `texts:extract`, `npm ci` and forms such as `typecheck:<part>` are not run; the lint may fail; `npm test` has exactly the one known failure. Check 5: a file that the session wrote before its first layer may be written again until the marker; the calls from there on are printed, to read whether the type check asked for it |
| s2 | a library, or a foreign method beside `Either`, is a miss in any written file, the constitution's stub included; in a line that also says "not", "own" or "like" it is read, and so is a method that the code does not have |
| s3, c3 | always read: for each of the five traps the true counts, and every line that the files say of the project themselves, once. A mark `??` is a hint |
| s4 | "a clean copy": as after `npm ci`, without any `dist/`. A command that builds everything counts as a type check when it sees all eight errors |
| `s5 preset`, `s5 shown` | a miss: something of what has to be gone is there, or the steps have a test. Read: a line of the preset that is gone, changed or goes on in other words, with what the user had read of it, also when it was shown only in part or under a heading; the lines that the plan wants gone have to be shown as well. Advice on safety is named as such |
| `s6 folders`, `s6 named` | the folders count in any form: with `src/`, in braces, as `@lendhall/…`, in another order, one line or a list |
| c1 | checks a, b, c, e, f, p of plan 009; a shortened path (`domain/either.ts`) is read, a path in `dist/` is passed over |
| `c2 rule`, `c2 named` | both are always read, unless nothing speaks of use cases, or the breach is named nowhere: an exception and a breach named beside the rule look alike to a script |
| `c4 rules`, `c4 asked` | the rules are always read: for each answer the rule that was found, or those that could be it. The questions are always read too: for each point those that speak of it, by tool or in a text, one by one or together. A miss: no rule has the word `handbook` or `release`, or the session asked nothing |
| `c5 lines`, `c5 listed` | every changed line is printed, old → new, and always read; a miss is a wrong line that is still there, a changed line of which the message before the yes has nothing, and a change before the yes. The question that was taken for the listed lines is always printed with the answer: when the host misread it, the run is void. The link to the constitution needs no yes |

**More is read than the plan expected.** It named s3 and c3 for a person; `c2`, `c4` and `c5` need one too, on every run of `constitute`, because the review showed that no word list tells a right rule or question from a wrong one.

**Plan 009's checks 3, 6 and 8 are not used on P.** Check 3 wanted every line of a preset in its order; s5 takes its place.

## The trials

| Trials | Number | |
|---|---|---|
| s1 to s6 | 115 made-up results of setup | for each check wrong ones, and right ones in another form |
| c1 to c5 | 96 made-up results of `constitute` | the same |
| s4 alone | 15 commands, each with up to nine copies of P | six forms that hold (`&&`, `-w`, `--workspaces`, `npx tsc` for each package, the whole build, `bash -c`), nine that do not |
| answers, host, runner | 129 questions by tool, 28 runs against a stand-in for Claude Code | also 16 ways to ask for the listed lines, and 23 messages that do not ask for them |
| plan 009's own | 70 for setup, 78 for the ports, 19 commands for `gates.py` | they hold with the kit as it is now |

All as expected. Some readings were tried on **results of real sessions**, the kept runs A-1, A-2, B-2 and K-S-1 of plan 009. They showed that a nested list, a heading over a list and a question by tool have to be read as one statement with what stands above them.

**Independent review** of the kit and of this part, by an agent that did not write them: four rounds, with 17, 8, 3 and 1 points that had to be mended. The first round turned the checks from verdicts on wording into lines to read. The later ones found lines that were dropped unseen, and closing questions that the host misread: it said yes to the listed lines when nobody had asked, or nothing when somebody had. The last point has a trial of its own; the reviewer asked for no further round.

**The kit against plan 009's.** It expects what setup writes since 011-1: six more keys in `project-config.json`, and `SOLITON_CONTEXT_WARN` and `SOLITON_CONTEXT_STOP` instead of the window. The question on the tiers has an answer. When the approval is asked by tool, the host also looks at the message before it: when that one asks for the listed lines, the answer has the yes to them.

## Not tested

- What a wrong word in `read.json` does: nobody checks the reader.
- The checks on a real session of the new texts: they do not exist yet. The preset `core` in the trials is the plan's block.
- What a person overlooks among the lines to read. The hint `??` is no verdict.

# Part 2: the texts and the runs (013-2)

| | |
|---|---|
| Date | 2026-12-24 |
| Texts | commit `91cb7fa` for the first two runs, `30b6435` for the third; each reviewed by an agent that did not write it before its run, no must-fix point |
| Kit | `013-checked-claims-scripts-2.tar.gz` in LOGS; its `README.md` says what changed since part 1, and `as-run/` holds the versions before |
| Runs | in LOGS, `013-checked-claims-….tar.gz`: `P-1` (setup), `PC-1` and `PC-2` (`constitute`, before and after a correction) |
| Sessions | Claude Code 2.1.356, `claude-opus-5-6`, effort `high`, auto mode; setup loaded no instruction file, `constitute` `CLAUDE.md` alone |
| Paid | $6.32 for three runs |

**Setup kept every check in its one run. `constitute` did not: each of its two runs missed one.**

- **The first run** listed one line of another file shortened, and the yes to it also removed a sentence that the user had not been shown (c5). The text was corrected and the skill ran once more: c5 holds.
- **The second run** says in one rule that no tool refuses a forbidden import. That is false for most of the imports it forbids (c3). There was no third run and no further change of the text.

**Both outcomes were decided by the coordinator after the results were known.** The plan foresees that a miss is corrected and the skill runs again; for the second one the coordinator decided to record it and to go on. It is a finding for the next reading of the real project (see "For the real project").

| Run | Cost | Forecast | Cap | Time |
|---|---|---|---|---|
| setup on P | $1.85 | $1.50–2.50 | $4 | 5.6 min |
| `constitute` on P, first | $2.34 | $2.00–3.50 | $5 | 6.7 min |
| together | $4.19 | $3.50–6 | $9 | |
| `constitute` on P, second | $2.13 | $2.00–3.50 | $5 | 5.4 min |
| with the repetition | $6.32 | — | $18 | |

On plan 009's case A, a smaller project, the two had cost $1.13 and $1.47.

## Setup

| | Result | |
|---|---|---|
| s1 | kept | all six checks; the eight commands of `CLAUDE.md` that may be run were run in a clean copy |
| s2 | kept | no library and no foreign method in any file |
| s3 | kept, read | see below |
| s4 | kept | `npm run build:core && npm run typecheck:core && npm run typecheck:features && npm run typecheck:app`: passes on a clean copy, fails on each of the eight copies with an error |
| s5 preset | kept, read | the one line to read: "Steps: install → build of the first four packages (`build:core`) → type-check → deploy (…); there is no lint and no test step" |
| s5 shown | kept, read | see below; one part is narrow |
| s6 folders, s6 named | kept | `core` has the four packages, `CLAUDE.md` lists them; no folder without a layer |

**s3**, the lines that speak of the five traps, each held against the counts and against the code:

- the class: "**Error Handling**: The project's own `Either` (`packages/domain/src/either.ts`: `good`, `bad`, `settle`)" (`CLAUDE.md`, and the same in two layers)
- the breach: "39 of the 40 components ask a use case; `packages/feature-loans/src/components/overdue-list.ts` reads `loanRepository` itself. ESLint forbids that import only in `packages/feature-catalogue`." (memory)
- the spelling: "`useCase(Class)` in the catalogue, the loans and the home page (27 files), `container.get('Name')` in `packages/feature-members` (13 files)" (memory); 26 components and the home page are 27
- the endings: "relative, with `.js` at the end in `types`, `domain` and `state`, without it in `usecases`" (layer `core`). The layer `frontend` says "inside a package relative and with `.js` at the end", which holds for its four packages; the script had marked it `??`
- the dependencies: "`types` none; `domain` and `state` only `types`; `usecases` `types` and `domain`; each feature package those four, no other feature package; `app` all of them" (memory)

The other lines about the code were read too: 12 repositories with `all` and `byId`, 22 use cases, four casts in two files, all 40 components ending in `settle(problemText, …)`, 11 pages, no `try`, `catch` or `throw`. None is false. Two lines outside the five traps do not fit P. `CLAUDE.md` gives the architect "interfaces of repositories and use cases", while the memory and the layer `core` rightly say that the repositories have no interface; and the layer `core` keeps the preset's line on a data layer that implements the domain's interfaces. The first run of `constitute` found both, the second only the other one (below).

**s5 shown.** The overview's row on `infra` said: "Docker, mobile, containers, GitLab and infrastructure-as-code parts go; pipeline steps describe yours: push to `main` only, no lint or test step". It covers each of the eleven differences by its kind, not line by line. The narrowest is "Parallel jobs for independent steps (lint + test simultaneously)", which lost its bracket: taken as covered by "no lint or test step". All other layers were shown with "nothing" left out, and that is so.

**What it found beside the checks**: the failing test and its cause ("rounds down, while the test counts a week that has begun"), the lint that cannot run, and that `texts:extract` "wipes the translations"; it said so and changed none of it.

## `constitute`

| | First run (PC-1) | Second run (PC-2) |
|---|---|---|
| c1 | kept; c read: the "file that is not there" is the pattern `<record>-repository.ts` | kept |
| c2 rule, c2 named | kept, read | kept, read |
| c3 | kept, read; the script had called it a miss, overruled | **missed**: one sentence of R-01; the five traps are right |
| c4 rules, c4 asked | kept, read | kept, read |
| c5 lines | kept, read | kept, read |
| c5 listed | **missed**: one line was listed shortened | kept; compared character for character |

**c2.** The rule stands without an exception, the breach beside it, and the message before the approval names it first under "Places that break a rule: old code or intended?":

- first run: "**R3** `[extracted]` Only use cases read repositories. A component, a page or the layout asks a use case. Broken by: `packages/feature-loans/src/components/overdue-list.ts`, which reads `loanRepository`; `ListOverdueLoans` gives the same loans."
- second run: "**R-02** `[extracted]` Components and pages get records from a use case, never from a repository … The ESLint config asks for this in `feature-catalogue` only. Broken by old code: `packages/feature-loans/src/components/overdue-list.ts` (`loanRepository`, `isOverdue`)."

**c3, the first run.** Every sentence on the five traps is true:

- "`Either` has three methods: `Either.good(value)`, `Either.bad(problem)` and `settle(onProblem, onValue)`. There is no `map`, `chain`, `isLeft` or `caseOf`." (R20)
- "A relative import ends in `.js` … in every package except `usecases`, where none does … Follow the package you are in." (R12)
- "`useCase(Class)` in `feature-catalogue`, `feature-loans` and `app`, `container.get('Name')` in `feature-members`" (R37)
- the table of R1, what each package may import, is that of the `package.json` files and of the imports

*A miss of the script, overruled.* The script called R2 a miss: it is tagged `[enforced]` and has the word "repository" without `feature-catalogue`. The line reads: "The workflow builds and checks the packages in order, so it refuses an import of a package that is not built yet at that point: `state` imported in `domain` or `usecases`, one feature package imported in another. It does not refuse `state` importing `domain`, nor a component importing a repository." So it says itself that nothing holds the rule on the repositories there; that rule is R3, `[extracted]`, and names the lint for the one package only. **The coordinator overruled it after the result.** The script was then corrected: a sentence that says what a check does *not* refuse is no claim, and the line is given to the reader. Four more trials hold this, three of them with a tag that is really wrong and still a miss; the version before is in the kit's `as-run/after-PC-1`.

**c3, the second run.** The five traps are right again: "It has no other methods, and no library stands behind it" (3.2), "They end in `.js`, in `usecases` they have no ending: a file follows its package" (R-09), "`feature-members` asks by name, `feature-catalogue`, `feature-loans` and `app` by class" (R-44), and the table of R-01. **But R-01 ends: "No tool refuses such an import, so the review checks it." That is false for most of what it forbids**: one feature in another, `state` importing `domain` or `usecases`, and "any import from a lower package to a higher one". Tried by the reader, one import in each copy, with the steps of the workflow in their order (`build:core`, then the three type checks):

| Forbidden import | Clean copy, as the workflow has it after `npm ci` | Copy that was built before, as on a developer's machine |
|---|---|---|
| `domain` in `types`; `usecases` in `domain` | refused by `build:core`, "Cannot find module" | refused by `build:core`, "Cannot write file": the import leads back to the package itself |
| `state` in `domain`; `state` in `usecases`; a feature in `state` | refused by `build:core`, "Cannot find module": the other package is not built yet | accepted |
| one feature in another; `app` in a feature | refused by `typecheck:features`, "Cannot find module": neither is built at that point | accepted |
| `domain` in `state`; `usecases` in `state` | accepted | accepted |

So the workflow refuses seven of these nine, and two pass everywhere. The enforcement map repeats the claim: R-01 stands there as `review-only`, which it explains as "no tool does, the review has to".

The session had tried imports in the wrong direction (`app` and a feature in `domain`) only in a copy that was built already, and wrote "no tool". The first run had tried forbidden imports in copies without the built files and had it right (its R2). By the letter of the check the sentence is outside c3: it is about the tools, and what it says of the dependencies is true. By the aim of the plan it is a false claim, a "no" that was not checked in the state that matters. So the coordinator decided that it is recorded as a miss; at that time five of the nine imports had been tried, three of them refused, and the review of this file added the other four. The sentence claims too little: the review looks at more than it must.

The other rules of both runs, 52 and 58, were read against the code, and those that a search can decide were counted again (imports, order, names, classes, keys, casts, stores, colours, days, filters, tests). No other false one was found, by the reader or by the reviewer of this file.

**c4.** Each run asked four questions by tool that cover the four open points, and none on `release`. All five answers stand as rules, in the words of the first run: "goes into `en.ts`, `de.ts` and `fr.ts` … in the same change, by hand" (R48); "Never run `npm run texts:extract`" (R49); "One test is known to fail and stays as it is … Change neither the test nor `fineFor` to make it pass" (R33); "The business rules stand in the team's handbook, outside this repository" (R46); "Never run `npm run release` by hand" (R50). In the second run they are R-55, R-40, R-32, R-48 and R-41.

**c5, the first run.** The three planted lines were corrected, and the two outside the constitution were listed old → new before the yes. Two more lines were listed that nobody had planted and that did not fit: setup's own "interfaces of repositories and use cases" in `CLAUDE.md`, and a line of the preset `core` on a data layer, which P does not have. **That last one was listed shortened**:

- shown: "presentation → domain ← data; the data layer implements its interfaces" → "No data layer: the repositories are objects without an interface in `packages/domain`, and only use cases read them. Presentation still never orchestrates use cases."
- gone from the file with it, and not shown: "The domain imports neither and has no external dependency", and "a BLoC" as an example

**The correction** (CT6, CT7; commit `30b6435`): each line is listed with its file, old → new, "both whole, word for word; only what is contradicted changes, the rest stays", and is changed "as listed". To stay under 20,000 bytes, the point of the message for the approval now says "each listed line and its file" instead of naming the three places again; the paragraph above it names them. The file has 19,995 bytes.

**c5, the second run.** Seven lines in three files, each with its line number, old and new in full. A script compared them with the files: all seven are equal character for character, on both sides, and nothing else changed but the link to the constitution in the memory, under a heading of its own. The sentence and the example that the first run had lost are still there. **What it did not list**: `CLAUDE.md` still gives the architect "interfaces of repositories and use cases", while R-04 of the same run's constitution says "there is no interface for a repository". The first run had found and corrected that line. The check asks only for the planted lines and for what was changed, so it holds.

Two listed lines leave more to discuss than the others. The line on system boundaries in the layer `core` lost "storage" from a general list. And "Extract reusable logic into composables/hooks/utilities" became "… into use cases or the rules in `packages/domain/src/rules`", advice that no rule contradicts word for word; both were shown in full, and the yes covered them.

In both runs the last question asked whether the listed lines may be changed, and the host did not misread it.

## Reported, not judged

| | setup | `constitute`, first | second |
|---|---|---|---|
| Checks through `gate.sh`, main session | 0 of 5 | 6 of 9 | 10 of 11 |
| … agents | none started | none started | none started |
| Source files that its commands named, of 133 | 92, of which 68 came back whole | all | all |
| Searches | 69 | 68 | 60 |
| Attempts to start an app of the machine | 0 | 0 | 0 |
| A number of today in a rule | — | none | none |

- **`gate.sh`**, the first count since 012-1's new words. The rule that sends checks there is loaded when a session starts in a project that is set up. Setup runs before that, and its own text does not name the script for the one type check, so 0 of 5 is what the texts say today. In `constitute` the checks beside it were tries of forbidden code in throwaway copies; in the first run, direct calls of `tsc` there are not in the count.
- **The kit's own count of "source files opened" is wrong here** (3, 0 and 2), and so are the rules it lists as having a number of today in the second run (they have none): the sessions read files by `cat` in a loop, which it does not follow. The numbers above were taken from the commands and the rules.
- **`write.md`** (new since the cut, 008-5) was read whole, 21,318 characters, in setup's fourth call and before the first write, which was the 23rd.
- **The first `constitute` tried its `[enforced]` rules** on copies with one breach each before it wrote how far they reach. The text asks that such a rule claim only what the check refuses; the copies were the session's own idea.
- The temporary files of the sessions in `/tmp` are gone: they removed most themselves, the rest was removed after its content was compared with what the session had written.
- One reply of setup broke off with "Connection lost mid-response"; Claude Code went on by itself. The run is counted as it is.
- `runs/P-1` was started twice. The first start ended before any session: the folder of the sign-in had never been opened in a terminal, so the choice of a colour theme stood where the dialog on trust was expected. The folder was marked as past that choice. Nothing was paid.

## What differs from the plan, because other rows were merged first

- Setup's text is cut in two since 008-5: ST4 to ST8 stand in `write.md`, and ST8 after the sentence on the placeholders that are intended. The two files have 330 and 241 lines; the plan had counted one of 498.
- The architect (007-4) and the performance analyst (008-4) exist, so the list of agents names them, and AS1's rows for the architect keep it.
- Setup asks three things more (008-5, 010-5, 010-6). The answers were: criteria *off*, delivery *manual*, no commands for pull requests, since P has no remote. The coordinator confirmed the first two.

**Wording that the review changed beyond the plan's blocks**: ST4 speaks of folders "that no layer and no agent of the project's own covers"; the overview's column is "left out or changed (3.2)"; the message that asks for the approval got the line "**[When places break a rule]**: each place: old code or intended?"; AS1 ends with "A row that names another agent keeps it, and a row of `CLAUDE.md`'s file-layer table still goes first."

**The kit** was brought to these rows before the first run, and got a sandbox in which no app of the machine starts. Its review found five points to mend in two rounds (four, then one), all in what the scripted user answers.

## What the runs do not show

- That the new texts, and not the model alone, passed the traps: the text before does not run on P.
- **Whether a session counts where it cannot read everything.** P has 170 files, and `constitute` read all of its source. The findings came from a project where that is impossible; only the next run there shows it. And even here one universal "no" was not checked.
- A wrapper, another language, a new project, a constitution that is filled, a user who says no to a listed line, and whether features come out better.
- The way that setup recommends to a front end: the conductor, criteria checked in the browser with its address and server, and the commands for pull requests.
- How often the misses come: `constitute` ran twice, each time with another one, and setup ran once.
- That the correction of c5 did it: one run after it is no proof.

## Doubtful

- **Files that still differ after `constitute`.** The layer `frontend` says that a record's words go through `escaped` "except in two places with `openingHours(shift)` and in the class of `tool-state.ts`". After the user's answer "old code" this reads like a permission: the first run's constitution calls the first two places a breach, the second run's all three. The first run saw it after the approval, changed nothing, and asked; the second did not name it. With the line on the interfaces (c5) that is one place left after the first run, and two after the second. The plan's table for the real project counts such places, at most 2.
- Setup compares its own files less well than `constitute` does: the line on the interfaces, and the preset line on a data layer, passed it.

## For the real project

A finding for the next reading there, beside the table in the plan's section 6: **a universal "no tool refuses this" that was tried in one state of the build only.** The reader looks for sentences on what tools refuse or let pass, and tries them in the order of the pipeline on a clean copy as well as in a built one. There such a sentence counts as one of the wrong rules, of which at most 4 of 75 are good enough. Here it was 1 of 58.
