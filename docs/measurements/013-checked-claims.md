# 013: `setup` and `constitute` write only what they have checked

Result of the measurement in `plans/013-checked-claims.md`, section 6. **Part 1** (work item 013-1): the made-up project P, the answers, the script between the two runs, and the checks, fixed and tried before any run. The runs are 013-2's and will be part 2. No session was started for part 1, and nothing was paid.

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
