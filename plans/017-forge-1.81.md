# Plan 017: from Forge 1.73.1 to 1.81.2

Forge went from 1.73.1 to 1.81.0 while Soliton was built. The maintainer's order of 2026-12-25: plan the port now, first what pays most on the trial's ticket; everything as Forge has it; and, by the two answers of the same day, one target, 1.81.0. Forge's patch 1.81.1 came the same day and took its place (017-6), and so did 1.81.2 after the plan was done (017-7). Written against `main` at `33685e9`. Nothing under `plugin/` changes with this plan, and its rows go to `main`, never into the frozen copy that the trial runs.

**The rules are those of plan 003, section 5, P1 to P15**, and are not repeated. The ids of earlier departures keep their meaning. **F** is Forge, **S** is Soliton, "entry" is a point of Forge's changelog, written as release and id: `1.79.0 C4` is the fourth point under "Changed".

**In scope**: every change of 1.74.0 to 1.81.2. **Not in scope**: the comparison run on the trial's ticket, which the coordinator does after the port.

## 1. Goal

The main conversation of a project billed by use keeps its context cached for an hour instead of five minutes. From the second round on, an approval asks only what is new. A spec starts from a finished research report, asks what the user sees when a write's result is unknown, and never invents a value only the user knows. Plans name the test at an external boundary, and a script checks the mechanical part of a breakdown. After the build, one run fixes all findings of a round, and a second review or verify looks at the fixes. A serious defect that the spec does not forbid is asked, not closed. Finished work can be reviewed before it is pushed, and a clean pull request can open unasked. Documentation runs with several agents work through files.

## 2. Source

F at tag `v1.81.2` (commit `6718c210479510f0d82f530ddda850852b63db67`), as `reference/forge-1.81.2/` from row 017-7 on. `git diff v1.81.1..v1.81.2` changes 14 files (+120, −28), all of them among the 103 below; section 5 has its points.

**Before it**: F at tag `v1.81.1` (commit `951762a374071bf640a0adabc7f7438d5367458c`), as `reference/forge-1.81.1/` from row 017-6 until 017-7. `git diff v1.81.0..v1.81.1` changes 10 files (+74, −19), all of them among the 103 below; section 5 has its points.

**At first**: F at tag `v1.81.0` (commit `1905e02429ab099f97d82784d6b5701fc1bd0fec`), as `reference/forge-1.81.0/` from row 017-1 until 017-6. The numbers in the rest of this section are of that version. The plan was written from the branch's last commit, `2079b88`; the tag came the same day, and `git diff 2079b88 v1.81.0` is empty. `git diff v1.73.1..v1.81.0` changes 103 files (+4,973, −1,155): 84 of them by 1.80.0, 19 more by 1.81.0. Section 5 has all of them.

**A dry port** (every port test of S run in a throwaway copy with that commit under it, nothing committed) gave the size:

- 129 files are checked against F. 63 stay as they are, 66 change: 57 files of the plugin and 9 tests, with 1,751 new lines. Setup, the base engineer and the general rules are cut from F's text in pieces and come on top. New are 8 step files (44 KB), 2 scripts and their 2 tests.
- S's departures still fit in all but 16 of the 66 (section 7). The rest is F's new text after the common replacements.
- Two scripts need a fit. `spec_lint.py`: two of F's new cases lack the opening line that S asks of the first item (A2), so the cases get it. `quality_profile.py`: its test wants the texts it names, so it goes with the last of them (017-4).
- Two skills pass the 20,000 bytes that S's tests allow them: `research` with about 21,300 and `refresh-docs` with about 20,100. P8 permits it ("needs no test of its own"), and other skills are over it already. 017-1 takes this assertion out of the four tests that have it. The skills are not cut.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 017-1 | The snapshot, the tests on the new version, the scripts and hooks | mechanical | — | claude-opus-5-6 / medium | merged |
| 017-2 | The one-hour cache in setup, setup's other questions, the general rules | behaviour | 017-1 | claude-opus-5-6 / medium | merged |
| 017-3 | From the request to the tasks: later approval rounds, research before the spec, values, boundary tests, the breakdown and its script | behaviour | 017-2 | claude-opus-5-6 / high | merged |
| 017-4 | From the tasks to the pull request: building, one fix run per round, second review and verify, serious defects, the review before the push, `PR_APPROVAL` | behaviour | 017-3, 017-6 | claude-opus-5-6 / high | merged |
| 017-5 | Documents: shared libraries, earlier documents, runs through files | behaviour | 017-4 | claude-opus-5-6 / high | merged |
| 017-6 | Forge 1.81.1: its snapshot in the place of 1.81.0, `code-state.py` and its test (section 5) | mechanical | 017-1 | claude-opus-5-6 / medium | merged |
| 017-7 | Forge 1.81.2: its snapshot in the place of 1.81.1, its seven fixes in the texts and in `wip-commits.py`, with their tests (section 5) | behaviour | 017-5 | claude-opus-5-6 / high | merged |

- **One after another.** The mechanical row 017-1 comes first, and all others need it. 017-6 is `ready` since Forge's tag v1.81.1 is out (2026-12-25; the maintainer: "Take the snapshot from it") and may run beside a behaviour row. The cache and the approval rounds come first; the trial can have the cache before any row, by one line in its `.claude/settings.json`.
- **017-7 is a further row after the plan was done**, by the maintainer's word of 2026-12-25 on 1.81.2: "Use it in both runs and do not change the version after the start". Both runs are those of the comparison on the trial's ticket, Forge's and Soliton's; they start after it.
- **017-4 is the largest row and is not cut**: `implement`, `fix`, `review`, `verify`, `finalize` and `conduct` hand each other the same findings, ids and answers, and half of them on 1.81.1 would contradict the other half.
- **017-1 is mechanical** although scripts gain options and answers: no text of S calls the new ones until 017-3, and F's tests, ported with them, pin what else changes.
- **Version**: no row raises it. An update reaches a project only when the maintainer does, and that is after 017-5 (section 4).
- Skills, agents, step files and checklists are instruction text and get the independent review of the worker role.

### What each row writes

Each also writes its tests, `plugin/README.md` for what the user sees, `CHANGELOG.md`, and, from 017-2 on, `docs/measurements/017-forge-1.81.md`.

| Row | Files |
|---|---|
| 017-1 | `reference/forge-1.81.0/`, `reference/forge-1.81.0.sha256`, `reference/README.md`; `scripts/dev/check.sh`; `tests/port_rules.py` and the tests that read F's files or hold the size limit; `CLAUDE.md` ("Layout"), `docs/BRIEF.md` (decision 6). `plugin/scripts/`: `spec_lint.py`, `comment_lint.py`, `project-docs.py`, `pr-tree.py`, `wip-commits.py`, `check-task-evidence.py`, `spec-cost.py`, `audit-gate.py`, new `check-breakdown.py`, `code-state.py`. `plugin/hooks/`: `nested-wait-guard.py`, `conductor-start.py` |
| 017-6 | `reference/forge-1.81.1/` and `reference/forge-1.81.1.sha256` in the place of those of 1.81.0, `reference/README.md`; `scripts/dev/check.sh`; `tests/port_rules.py`, `test_forge_versions.py`, `test_code_state.py`; `README.md`, `CLAUDE.md` ("Layout"), `docs/BRIEF.md` (decision 6); this plan. `plugin/scripts/code-state.py` |
| 017-7 | `reference/forge-1.81.2/` and `reference/forge-1.81.2.sha256` in the place of those of 1.81.1, `reference/README.md`; `scripts/dev/check.sh`; `tests/port_rules.py`, `test_forge_versions.py`, `test_wip_commits.py`; `README.md`, `CLAUDE.md` ("Layout"), `docs/BRIEF.md` (section 1, decision 6), `plans/README.md`; this plan. `lib/`: `_code-review`, `_fix-change`, `_fix-findings`, `_recovery`, `_serious-defect`; `skills/conduct/SKILL.md`; `plugin/scripts/wip-commits.py` |
| 017-2 | `skills/setup/SKILL.md`, `write.md`; `lib/_session-rules.md`, `_session-flow.md`; `templates/constitution.project.md`; `agents/security-reviewer.md` |
| 017-3 | skills `research`, `specify`, `plan`, `breakdown`, `report-bug`, `constitute`, `audit` (its report part); `lib/`: `_approval`, `_independent-gate`, `_intent-check`, `_specify-checks`, `_plan-checks`, `_plan-templates`, `_writing`, `_test-rules`, `_autonomous-mode`, `storage-rules`; `spec-gate.md`, `plan-gate.md`, `breakdown-gate.md` |
| 017-4 | skills `implement`, `fix`, `review`, `verify`, `finalize`, `conduct`, `review-pr`; `lib/`: `_implement-pipeline`, `_multi-task-continuation`, `_recovery`, `_fix-change`, `_source-repo`, `_review-after-pr`, `_review-pr-config`, `_project-docs`, and new `_code-review`, `_fix-docs`, `_fix-findings`, `_review-report`, `_second-pass`, `_serious-defect`, `_verify-issues`; `task-review.md`, `test-lens.md`; `agents/`: `engineer`, `code-reviewer`, `qa-engineer`, `ac-verifier`; `quality_profile.py` |
| 017-5 | skills `onboard`, `refresh-docs`; `lib/_docs-run.md` (new); `agents/tech-writer.md`, `tech-writer-opus.md`; `skills/setup/SKILL.md` (U9) |

## 4. Between two rows

**A file moves whole and once.** No text stands half on one version, and none is ported twice. Three things follow:

- **A text may name what a later row brings.** Setup asks for `PR_APPROVAL` before `conduct` reads it, and `_autonomous-mode.md` names `_serious-defect.md`. Such a name of a file stands in `THIS_PLAN` (`tests/port_rules.py`) with its row, as in plan 003, and 017-5 empties it. The point `defect` of `_autonomous-mode.md` has its step in 017-4, so `tests/test_autonomous_points.py` leaves it out in 017-3, and 017-4 takes the exception away.
- **From 017-1 until 017-5 is merged `main` holds two versions of F side by side.** Each file is whole on one of them, but a skill can read a step file or a script of the other. So the plugin's version stays, and no feature is run from `main` in that time but the cells of section 8.
- **Each cell uses only skills that its row or an earlier one has moved.**

## 5. Every change of 1.74.0 to 1.81.2

"none" means: S has no counterpart. The version line that ends each release is left out.

| Entry | What | Row |
|---|---|---|
| **1.74.0** A1 | `PR_APPROVAL` | 017-4; its question 017-2 |
| A2 | open items with the pull request's URL | 017-4 |
| A3 | a roadmap run opens the pull request | 017-4 |
| A4 | `Clean: yes / no` | 017-4 |
| F1 | an interrupted run looks for its pull request first | 017-3 (`_autonomous-mode`) |
| F2 | documentation: `MERGE_MODE` `pr` in a wrapper | 017-2, README |
| F3 | documentation: check out a feature branch in the source before a run | 017-4, README |
| C1 | the final report lists open pull requests | 017-4 |
| **1.75.0** A1 | `review-pr <base>...<branch>` | 017-4 |
| A2 | `REVIEW_BEFORE_PUSH` | 017-4; its question 017-2 |
| A3 to A6 | the review before the push: its place, the choice, when it asks, the resume | 017-4 |
| A7 | `spec-cost.py` counts the review session | 017-1 |
| A8 | `pr-tree.py add <range>`, `remove --all`; `wip-commits.py --again` | 017-1 |
| F1 | the checkout of a review without the harness's records | 017-1; the sentence to the reviewers 017-4 |
| F2 | no task commit asked of a squashed branch with a fix | 017-1 |
| C1 | the report named after the feature | 017-4 |
| **1.75.1** A1 | a new suppression is tried before it is kept | 017-4 |
| A2 | TR-30 | 017-4 |
| A3 | `onboard` names the linter's option for unused suppressions | 017-5 |
| C1 | a suppression that grows a ratchet reaches the user only when needed | 017-4 |
| C2 | TR-29, out of TR-17 | 017-4 |
| C3 | a commit of the user's beside the fixes is not rewritten | 017-1; texts 017-4 |
| C4 | nothing is amended into the user's commit | 017-3 (`_autonomous-mode`); 017-4 |
| C5 | `accepted.md` names who left a finding | 017-4 |
| C6 | the wrapper's closing message names the next command | 017-4 |
| **1.76.0** A1 | a document of its own for a shared library | 017-5; its form in `_project-docs` 017-4 |
| A2 | earlier documents are input | 017-1; text 017-5 |
| A3 | the reason behind a pin or a rule switched off | 017-5 |
| A4 | a guide for a starter directory | 017-5 |
| A5 | `check` reports "(planned)" that exists | 017-1 |
| A6 | when to merge the wrapper's pull request | 017-4 |
| C1 | `stamp` prints a link to a missing document and goes on | 017-1 |
| C2 | a rule names its deciding symbol | 017-4 (`_project-docs`); 017-5 |
| C3 | `place` for shared folders and `libs/` | 017-1 |
| **1.77.0** C1 | no new spec without a finished report | 017-3 |
| C2 | what a finished report is, and how it is found | 017-3 |
| C3 | research recommends saving; creates directory and branch | 017-3 |
| C4 | research reads a file the request names | 017-3 |
| C5 | the audit gate before the research | 017-3 |
| C6 | what a remediation request is | 017-3 |
| C7 | research stops where no spec could follow | 017-3 |
| C8 | rework starts a new feature | 017-3 |
| C9 | no overwritten report | 017-3 |
| C10 | other commands name research | 017-3; setup 017-2; `fix`, `verify` 017-4 |
| C11 | after No the report can still be saved | 017-3 |
| C12 | a small fix needs no research | 017-3; `fix` 017-4 |
| **1.77.1** C1 | "A New Document" in one place | 017-4 (`_project-docs`, `finalize`, `_fix-docs`); 017-5 |
| C2 | `refresh-docs` plans new documents before the yes | 017-5 |
| C3 | all files of a new area count | 017-5 |
| C4 | deleted documents go to the writer | 017-5 |
| C5 | agents know all new documents of the run | 017-5 |
| F1 | a document outside the scope stays stale | 017-5 |
| F2 | uncommitted files kept by git, not in a temporary folder | 017-5 |
| **1.78.0** A1 | the one-hour cache | 017-2 |
| A2 | A9: a comment that cites a line number | 017-1; the implementer's rule 017-4 |
| C1 | expectations hold after the tasks before | 017-3 |
| C2 | a missing name no longer sends the plan back | 017-3 |
| C3 | the conductor never checks the running app | 017-4 |
| C4 | documentation: the cost of `fix=interactive`, `commit=interactive` | 017-4, README |
| **1.78.1** C1 | a run with several agents works through files | 017-5 |
| C2 | the writers name only what their documents do not say | 017-5 |
| C3 | one line per document at the launch, `/compact` is safe | 017-5 |
| C4 | area documents checked before the overview | 017-5 |
| C5 | the writer may write its report file | 017-5 |
| A1 | `_docs-run.md` | 017-5 |
| A2 | such a run can be continued | 017-5 |
| **1.79.0** C1 | the plan names the test at an external boundary | 017-3 |
| C2 | the breakdown adds one the plan left out | 017-3 |
| C3 | a test stays in the task of its code | 017-3 |
| C4 | a value only the user knows gets no default | 017-3; `verify`, `finalize` 017-4 |
| C5 | an answer that changes the spec goes back to `specify`; the kind `value` | 017-3; script 017-1; `conduct` 017-4 |
| C6 | "cannot be tested" needs a source | 017-3; `fix` 017-4 |
| C7 | a layer's own type is no copy | 017-3; agents 017-4 |
| **1.80.0** A1 | what the user sees when a write's result is unknown | 017-3 |
| A2 | facts that every report has | 017-3 |
| A3 | no probes that strain the machine | 017-2 |
| A4 | what gate fixes add is found, and mostly named | 017-3; `conduct` 017-4 |
| A5 | `reader --later-round`, `No items.` | 017-1 |
| C1 | later rounds ask only what is new | 017-3 |
| C2 | a round is answered whole | 017-3 |
| C3 | a gate re-run reviews fixes no review has covered | 017-3 |
| C4 | the marker is there before the agent starts | 017-4 |
| C5 | `implement` names a value still to be given | 017-4 |
| **1.81.0** A1 | `fix` takes several findings in one run | 017-4 |
| A2 | a serious defect that no criterion forbids is asked | 017-4; its entry in the request record 017-3 |
| A3 | a script checks the mechanical part of a breakdown | 017-1; text 017-3 |
| C1 | a second `review` looks at the fixes; findings have ids | 017-4; script 017-1 |
| C2 | a second `verify` is narrow | 017-4 |
| C3 | `verify` runs its long checks first | 017-4 |
| C4 | an agent runs only the tests for what it changed; not twice in a row | 017-4; the general rule 017-2 |
| C5 | repeated lines in test files are at most a Warning | 017-4; constitution 017-2, `_plan-checks` 017-3 |
| C6 | a defect in older code holds no feature | 017-4 |
| C7 | a finding called not true is checked by an agent | 017-4 |
| C8 | more Warnings are fixed before the pull request | 017-4 |
| C9 | documentation is written once | 017-4; writer 017-5, constitution 017-2 |
| C10 | `wip.md` is deleted by a command of its own | 017-4 |
| C11 | the conductor rebases before the plan and the first review only | 017-4 |
| C12 | unread outputs are gone | 017-3; `verify` 017-4, `spec-hash.txt` 017-1 |
| **1.81.1** F1 | unchanged code compared with another base is no longer `same` | 017-6; text 017-4 |
| F2 | `verify` always re-runs the four structural commands, and their result counts | 017-4 |
| F3 | a second `review` of unchanged code runs the structural and comment scripts | 017-4 |
| F4 | a second `verify` runs the command of a criterion again | 017-4 |
| **1.81.2** F1 | a crashed run on a report named without ids can be resumed | 017-7 |
| F2 | a single bug file from an answer does not ask for that answer again | 017-7 |
| F3 | a recorded answer to a serious defect carries the finding's id | 017-7 |
| F4 | the report of a run over several findings, and its `accepted.md`, count as the run's | 017-7 |
| F5 | a run whose fixes were all taken back has a message for its records | 017-7 |
| F6 | the batch gate's review of its repairs writes nothing into `wip.md` | 017-7 |
| F7 | the task review's prompt names "item 10's record" only when there is one | 017-7 |

### In the diff and not in the changelog

| What | Row |
|---|---|
| shortened wording in most commands, `setup-wizard.md` and `conduct.md` above all | with the file |
| `GH-<n>` counts as a key in `review-pr.md`; "The Head Branch Name" moved from there to `_review-pr-config.md` | 017-4 |
| `_source-repo.md`, "Squash" 7: the closing runner names the source's commit in `artifacts:` | 017-4 |
| `_autonomous-mode.md`: a sentence on evidence dropped; the exception "No Marker" to "permission denied"; older defects on `follow-ups:` | 017-3 |
| `breakdown.md`: a task that depends on two others starts a wave only when neither depends on the other | 017-3 |
| waits of `sleep 170` instead of `sleep 90`: `nested-wait-guard.py`, `_autonomous-mode.md` | 017-1, 017-3 |
| `_code-review.md`: what blocks in a re-review is a shorter list than in the first; the marker's line `Re-review pending`, read by `_recovery.md` | 017-4 |
| `_intent-check.md`: a runner of `verify` with open questions saves and commits its report before it returns them | 017-3; `verify` 017-4 |
| "The Answer" in `_serious-defect.md`: an answer alone edits the open pull request's text | 017-4 |
| `quality_profile.py`: `_plan-checks.md` reads `layers`, `_code-review.md` stands for `_implement-pipeline.md`; comments of `audit-gate.py`, `conductor-start.py` | 017-4; 017-1 |
| `setup-wizard.md`: the shorter example of the attribution key | none: S writes no such key (S38) |
| new `tests/templates/`: `test_breakdown_and_conductor_rules.py`, `test_new_document_rules.py`, `test_tests_and_gates_agree.py`, `test_unknown_results_and_rounds.py`, `test_fewer_repeats.py`; a phrase in `test_agent_shared_rules.py` | the comparison of texts proves most of it. Ported are the cases it cannot prove: the shell commands of the cache question (017-2) and of a documentation run (017-5) |

### Not ported: what is left of the skip proof

The skip of a check by "same tree, same command" is not in 1.81.0, nor in 1.81.1: `gate.sh` has no `--reuse`, and `_implement-pipeline.md` → "Not twice in a row" holds within one session only. S takes that as it is. **1.81.0 left a trace in two places**, where a later run skips scripts because `code-state.py since` says `same`:

- `_second-pass.md`, "Review", 3: phases 4.5 to 4.7 run "on the whole change, as in a full run; with `same`, not at all";
- `verify.md`, Phase 2, on "Adoption, Structural Check, Comment and Document Truth": "unless it is `same`" before the four commands of 4.6.

F's developer looked at both on 2026-12-25: the second was a leftover, the first half intended. **The rule for both, F and S**: commands and scripts always run in a new session or phase; an agent's judgement of unchanged code is not asked for twice. **F brought it the same day in its patch 1.81.1**, the source from 017-6 on. Its final text, compared with the four points that the developer had announced:

| Point of 1.81.1 | What the final text says | Beyond the announced point | Row |
|---|---|---|---|
| F1: `code-state.py`, `since`, with three tests | the same code with another base prints `full: …`; a recorded base that is `none` or gone counts as another one | the base is compared only when `--base` is given; without it the same code is still `same`. Every call in F's texts gives it | 017-6 |
| F2: `verify.md`, Phase 2 | the four commands of 4.6 always run. The place of each finding of 4.5 and 4.7 is read again unless it is `same` | the result of the four commands now counts, not the report's, rated as 4.6 rates it. A command that says its key is unset, or `not checked`, decides nothing: the report's findings of that step stand, with `same` as written, otherwise after reading their place. What `accepted.md` now lists as accepted is no issue | 017-4 |
| F3: `_second-pass.md`, "Review", 3 | with `same`, the scripts of 4.6 and `comment-claims.py` run; those of 4.5 do not, they only prepare its agent's prompt. The agents of 4.5 and 4.7 are not launched again | the exceptions stand in the sentence itself: their open claims, and what did not run in the earlier review | 017-4 |
| F4: `_second-pass.md`, "Verify", 2 | a criterion whose evidence is a command (a search, a count) is checked again, never carried over | nothing | 017-4 |

"What Changed" in `_second-pass.md` names the new `full` as well (017-4, with F1). The rest of the patch is F's changelog, version and checksum files, its test of the texts, `test_fewer_repeats.py`, and its user documentation, `feature-flow-build-to-finish.md`: four passages on the second review and on `verify`, which 017-4 reads for S's README. **The maintainer took all of it on 2026-12-25**, what goes beyond the announced points included. F had not run it live by then.

**017-6 comes before 017-4 starts**: the snapshot of 1.81.1 takes the place of 1.81.0, and `code-state.py` and its test, which 017-1 brought as 1.81.0 has them, are brought to it. The texts come with their files in 017-4, from that snapshot. Until then no text of S calls `code-state.py`.

**Why the scripts run with `same` too**: it compares the code and, when `--base` is given, the base. It does not see `plan.md` or `reviews/accepted.md`, and 4.6 is judged against both. F's calls give the base, so there `same` means the same code and the same base: the list of `comment-claims.py` cannot hold a new place, and counting it is enough. That F does not say what to do with that list is therefore no gap.

`_second-pass.md`, "Review", 1, "With `same`, no agent is launched for new findings", stays as F has it: it is the same rule for the agents of phases 2 to 4. For all this `code-state.py` is ported; it answers `full` when in doubt.

### The seven points of 1.81.2

They were found while 017-4 was ported, and F's developer took them into F the same day. S has them as F's text, with no departure of its own. What the final text says beyond the changelog's sentence:

| Point | Where, and what it says |
|---|---|
| F1 | `_fix-findings`, "Resuming", and `_recovery`, "Autonomous mode": the marker is the run's when its `Report:` is the report of the input. The run's ids are then the marker's; an id that is still on the **Fix now** line and not in the marker stays `not started` |
| F2 | `_fix-change`, "Direct change", now holds the rule "the user's answer is the approved After", and `_fix-findings` and `_serious-defect` refer to it. With an open reading that no recorded answer settles, a runner with a single bug file changes nothing and returns `ask <bug file>: …`; without one it confirms the gate itself and records that in the report |
| F3 | `conduct`, "Runner Outcomes": `Record first (…): <id>: <question> — <answer>` |
| F4 | `wip-commits.py`, `check`: only the file that the marker's `Report:` names under `specs/<dir>/`, and the `reviews/accepted.md` beside it; no other file of the folder. Four new tests: one for these two files, three for what stays foreign |
| F5 | `_fix-findings`, "Commit and Records": `docs([area]): records of <n> findings of <…>`; no commit when nothing changed. The script did so already; two new tests hold it |
| F6 | `_code-review`, "Critical" and "Still open": without a marker the line `Re-review pending` is neither written nor taken out, and no `wip.md` is made for it. When the re-review in the batch gate still blocks, step 4 of the gate applies |
| F7 | `_code-review`, "The Review": the sentence is "Report only; edit no file." and gets its half on the record only with `<RECORD>` yes |

**Known in F and left, so in S too**: when the user had changed `review.md` before a run that crashed, a rollback can give back the run's edit of that file together with the user's.

The rest of the patch is F's changelog, version and checksum files, its test of the texts, `test_fewer_repeats.py`, and two passages of its user documentation, `other-commands.md`, which stand in S's README in its own words.

### The 103 files

| Files of F | Row |
|---|---|
| `spec_lint.py`, `comment_lint.py`, `project-docs.py`, `pr-tree.py`, `wip-commits.py`, `check-task-evidence.py`, `spec-cost.py`, `audit-gate.py`, `check-breakdown.py`, `code-state.py`, `nested-wait-guard.py`, `conductor-start.py`; `test_spec_lint.py`, `test_comment_lint.py`, `test_project_docs.py`, `test_pr_tree.py`, `test_wip_commits.py`, `test_check_task_evidence.py`, `test_spec_cost.py`, `test_check_breakdown.py`, `test_code_state.py`, `test_nested_wait_guard.py`, `test_push_guard.py` | 017-1; `code-state.py` and `test_code_state.py` again in 017-6, `wip-commits.py` and `test_wip_commits.py` in 017-7 |
| `setup-wizard.md`, `CLAUDE.template.md`, `constitution.template.md`, `security-reviewer.template.md` | 017-2 |
| `research.md`, `specify.md`, `plan.md`, `breakdown.md`, `report-bug.md`, `constitute.md`, `audit.md`, `_approval.md`, `_independent-gate.md`, `_intent-check.md`, `_specify-checks.md`, `_plan-checks.md`, `_plan-templates.md`, `_writing.md`, `_test-rules.md`, `_autonomous-mode.md`, `storage-rules.md`, `spec-gate.md`, `plan-gate.md`, `breakdown-gate.md` | 017-3 |
| `implement.md`, `fix.md`, `review.md`, `verify.md`, `finalize.md`, `conduct.md`, `review-pr.md`, `_implement-pipeline.md`, `_multi-task-continuation.md`, `_recovery.md`, `_fix-change.md`, `_source-repo.md`, `_review-after-pr.md`, `_review-pr-config.md`, `_project-docs.md`, `_code-review.md`, `_fix-docs.md`, `_fix-findings.md`, `_review-report.md`, `_second-pass.md`, `_serious-defect.md`, `_verify-issues.md`, `task-review.md`, `test-lens.md`, `backend-engineer.template.md`, `frontend-engineer.template.md`, `mobile-engineer.template.md`, `code-reviewer.template.md`, `qa-engineer.template.md`, `ac-verifier.template.md`, `quality_profile.py` | 017-4; `conduct.md`, `_code-review.md`, `_fix-change.md`, `_fix-findings.md`, `_recovery.md`, `_serious-defect.md` again in 017-7 |
| `onboard.md`, `refresh-docs.md`, `_docs-run.md`, `tech-writer.template.md` | 017-5 |
| `README.md`, `CHANGELOG.md`, `docs/`: `agents.md`, `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `feature-flow-spec-to-tasks.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | not ported: S has its own README and changelog, and each row brings them up to date for what it changes |
| `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh`, `install-update-files.md` | none: the installer and `update.sh`. The plugin's own update takes their place (section 6). The one sentence on use, 1.74.0 F3, is in 017-4 |
| `DEVELOPMENT-STATUS.md` | none: F's own notes |
| the six files of `tests/templates/` | above |

**How this was checked.** The diff but the unported tests was read against the changelog, and what the changelog lacks is in the second table. A script took the 101 entry ids from the changelog and the 103 names from `git diff --name-only` and found each in these tables; 017-6 did it again with 1.81.1: 105 ids, the same 103 names; 017-7 with 1.81.2: 112 ids, the same 103 names. From 017-1 on a test does it for the files (section 7).

## 6. A project that is already set up

F tells such a project what to change by hand ("For existing projects") or lets `update.sh` replace files. **S needs no new mechanism**: what F replaces lies in the plugin and is new after `claude plugin update` and a new session (`plugin/README.md`, "Updating"); what is the project's own changes only through a further run of `/soliton:setup`, which offers what is missing and asks.

| What F changed | A project set up with 0.2.0 |
|---|---|
| items of the checklists, TR-29 and TR-30 among them | nothing to do. General items are the plugin's, also those of the breakdown gate, which in F are the project's; a project's own start at 501, so no id collides. A project that switched TR-17 off gets TR-29 switched on: named in the changelog |
| the general rules (`CLAUDE.template.md`) | nothing to do: S gives them by a hook, `CLAUDE.md` does not hold them |
| the agents' rules | nothing to do: they stand in the plugin's agents, not in a project's layer |
| `promptCacheTtl` in `.claude/settings.json` | a further run of `/soliton:setup` asks once, when the key is not there and no No is recorded (U3), or the user adds one line by hand |
| `PR_APPROVAL`, `REVIEW_BEFORE_PUSH` | without the keys the defaults hold: `ask`, and `on`. **The review before the push is so switched on** in a wrapper workspace and with `MERGE_MODE` `local`, and costs a paid session for each feature; `"REVIEW_BEFORE_PUSH": "off"` leaves it out: named in the changelog and the README. The questions come in a further run of setup, the second key with the value of `REVIEW_PR_AFTER_OPEN` (U9) |
| two sentences of the constitution | the project's own file, not touched. A copy inside test files is a Warning whatever it says, and a fix before `finalize` waits with the documents, as in F |
| memory and settings templates | not changed |
| research before a spec | features that have a spec go on without a report. A project's own line that calls research optional can go |
| approved specs, plans and breakdowns | stay valid (U1) |
| a `review.md` or `verification.md` from before | the next run is a full one; `fix` takes its findings by severity and location |
| content that earlier documentation runs lost | `/soliton:refresh-docs --all`, when the user wants it |

Each row's changelog entry says in one sentence what a project that is set up has to do, "nothing" included.

## 7. The reference, the tests and the departures

**`reference/forge-1.81.2/` as a whole, beside 1.73.1**, by the maintainer's answer, given for 1.81.0: 182 files, 3.5 MB; git stores what did not change once; the checksum step of `check.sh` takes about 0.02 s more. 1.73.1 stays as the control of the measurements.

**`tests/port_rules.py`** (017-1): `check` and `check_parts` read 1.81.0, from 017-6 on 1.81.1, from 017-7 on 1.81.2. A list names each file whose text is still that of 1.73.1, with its row; a row removes its lines, and 017-5 leaves the list empty and takes it out. About 20 test files also read F's files directly, three of them with the folder's name written out; they get the same choice. A new test goes over every file that differs between the two snapshots: it is checked, or stands in the list, or in a second one as "no counterpart" with the reason.

**Departures that no longer fit, in 16 files and in setup.** Unless said here, a departure keeps its meaning and gets its new neighbour text or count.

| Row | Departures |
|---|---|
| 017-1 | P4: new places in `wip-commits.py` (`forge/squashed` → `soliton/squashed`), its test, `pr-tree.py`, `code-state.py`, and `spec-cost.py` with its test: `forge-review-pr-` → `soliton-review-pr-`, the folder that `_review-after-pr.md` names. Forgotten there, the review session is never counted and no test of F's fails, so 017-4 adds a test that both files hold the same name |
| 017-2 | setup's pieces are cut by new line numbers. **H1's "(current behavior)" goes**: F dropped the words too. New: REF in rule 8 of `security-reviewer.md`, which names a rule of `CLAUDE.md` that in S stands in `_session-rules.md` |
| 017-3 | N2, N3 (`_independent-gate`); MT5 and AM6 (`_autonomous-mode`, see below); S1 (`specify`); R2 (`research`) stays and takes F's half sentence on remediation; **R4 goes**: F's research now asks itself what R4 added |
| 017-4 | **L2 goes** (`_implement-pipeline`): F dropped the sentence it changed. L3, L4, L4a with PL1 to PL4, MT3, MT4, L5 and that of plan 004 on the checklists move with their text to `_code-review.md`. FX9, FX12, IM5a (`fix`, `implement`); FX10 moves to `_fix-docs.md`. VF2, VF3, VF5 (`verify`); CD5 and P4 (`conduct`); AP1, AP2 and P4 (`_review-after-pr`); P4 (`review-pr`, `_review-pr-config`); P6 (`quality_profile.py`); H of `verify` and RV1 (see below); P9 for the agents that F names in new places (see below); the line on hand-written types for the engineer and its layers `backend`, `mobile` |
| 017-5 | ON3, RD3 |

**Departures that still fit and would now be wrong.** The dry port does not show them:

- **H in `verify`** stands before "PHASE 1". F has a "PHASE 0" now, with the long checks. The stop for a project without `.claude/soliton/`, the line on `<PLUGIN>` and the one on the general rules go before Phase 0.
- **RV1 in `review`** adds a step 7 to Phase 1. F has a step 7 of its own, which `_review-report.md` quotes by its number. RV1 becomes step 6a, and the pattern of its test takes the letter.
- **MT5 in `_autonomous-mode`** points to `_implement-pipeline.md` → "Repair effort". The paragraph is in `_code-review.md` now.
- **AM6 in `_autonomous-mode`** adds "One exception"; F has an exception of its own at the same place ("No Marker"). The two become one sentence.
- **"user's commits" and FN10 in `finalize`** say that the user's own commits go into the one commit and nobody asks, by the maintainer's word of 2026-12-23. F's script now stops at such a commit when a branch that was squashed before is squashed again, and wants the user asked (1.75.1 C3). S's sentences get the words that they hold for the first squash. When the script stops at a commit it did not make, its question is asked, with the choices it prints, and commits that stay are left alone.
- **P9 in new places**: F names the `code-reviewer` in `verify` (Phase 2) and in "Open claims" of `review`, and the `qa-engineer` in `review` and in `_second-pass.md`. They get the prefix, and the line `Layer: …` as RV4 and RV6 give it. The test of `verify` that expects one agent expects two.

A test in 017-1 looks for the last kind in every ported text: an agent of the plugin named in bold without its prefix. Three places launch nothing and are its exceptions: the introductions of `review-pr` and `onboard`, and "Code Review" in `_implement-pipeline.md`.

**New**

| Id | Where | What |
|---|---|---|
| U1 | `_approval`, `_plan-checks`, `_fix-findings` | F names its versions ("a spec approved before 1.80.0", "a round begun under 1.79.0", "a spec from before 1.77.0", "a `review.md` from before 1.81.0"). S says by what the file lacks that it is older: S's own versions are others |
| U2 | `_docs-run.md`, `refresh-docs` | the path of the step file in a shell command, in quotes (P5); the writer's model is read from the plugin's agent, not from `.claude/agents/` |
| U3 | setup, "A Further Run" | **an invention, for the plugin form**: the question on the cache is asked in a further run when no cache name is found, because no `update.sh` note tells the user. **A No is recorded**, in a first run too, and also when it is only the default taken: `"PROMPT_CACHE_1H": "off"` in `.claude/project-config.json`, where setup keeps such answers (`REVIEW_PR_AFTER_OPEN`). With this key no run asks. See below |
| U4 | setup, 3.0, the overview | the key, or the recorded No, among what will be written, as S shows every value first |
| U5 | `_second-pass`, `verify`, `code-state.py` | no departure any more: the source has the rule since 1.81.1, as section 5 describes the four points of that patch |
| U6 | `check-breakdown.py`, its test | BG-06 looks for a task's agent as `_agent-assignment.md` says (AA5, AA8, AA9): the plugin's agents by their prefix, with the project's layer file when a layer is named, and the project's own in `.claude/agents/`. The four agents that a project has only when `CLAUDE.md` names them are looked up there; without such a list the line is `cannot tell`. A missing layer is a `FAIL` too: `soliton:engineer` without one in a project that has some, `soliton:qa-engineer` without `testing` when it is there. F knows only the last: it fails such a task, and where the folder is missing it leaves BG-06 to the reviewer each time. The index and the task file must also name the same layer, which F's reading drops with the brackets. The line of `breakdown-gate.md` on what the script has checked says so: "the agent and its layer" for F's "the agent's file" |
| U7 | `_review-after-pr` | F looks into the temporary tree whether its commands there already know a local range. In S they come from the plugin, so this condition falls; AP1's test for `.claude/soliton/` stays. The names of the session and the search for its process follow P4 |
| U8 | `research`, Phase 1 step 10 | F has the skill run step 0.4 of `specify` from that skill's file. Read by its path, the text holds the plugin's folder as `${CLAUDE_PLUGIN_ROOT}`, which no shell knows (P5): `audit-gate.py` is not found, python ends with 2, and step 0.4 notes a 2 and goes on, so a closed gate would stop only `specify`, after the search is paid for. The step gives the script's path itself, as `review-pr` does when it reads the file of `review`. No other text of 017-3 has a script of the plugin run from another skill's file. **017-5 found one more place**, "Continuing a Run" in `_docs-run.md`: an unfinished run goes on with the command that began it, also when the user typed the other one. Here the whole skill is needed, not one path, so the step names the Skill tool, which fills the folder in, and says that the question is not asked a second time by the skill it loads |
| U9 | setup, "A Further Run" | **an invention, approved by the maintainer on 2026-12-25**, after the plan: a further run in a project whose `.claude/project-config.json` has `REVIEW_PR_AFTER_OPEN` and lacks `REVIEW_BEFORE_PUSH` offers the missing key with the value of the first, not with the default `on`. This user has answered already whether an independent review of each finished feature is worth its price; F would offer `on` after a No. It changes only what setup offers: `conduct` takes a missing key as `on`, as F has it, and the two keys stay independent of each other. A test holds the sentence; no paid run |

**In 017-4, earlier departures at new places**, by the same reasons:

- **IM5a and FX12 go**: F now names the files to read again after a compaction, and that was all they added.
- **VF2** leaves out what `review` does by hand (an unset key, `not checked`). F 1.81.1 says in `verify` that such a command decides nothing and the report's findings stand; copied, the two sentences would say the opposite.
- **VF6, new**: `verify` names "Open claims" of `review` by the path of that skill, because a session that runs `verify` has not loaded it. "Whose Code" in `_review-report.md`, which `fix` and `verify` read too, names `<base>` of `review` by its path for the same reason. Neither place holds a command, so U8 does not apply; 017-4 found no new place for it.
- **FC3 in `_fix-findings.md`**: its section "Each Fix" replaces the step of `fix` in which FX8 gives the layer line, so it names that line itself.
- **The line on hand-written types** stands in `engineer.md` alone; the presets `backend` and `mobile` do not repeat it.
- **P9**: "the code-reviewer once more" in `_code-review.md` is a launch and gets the prefix and the layer line.
- **FN10** (`finalize`, no rewriting by hand) names the one exception that `_autonomous-mode.md` orders: the closing runner's amend for its run report.

**The recorded No (U3)**. The file is the project's: no update of the plugin touches it, and it is committed, so the whole team sees the No as it sees the Yes in `.claude/settings.json`. The Yes stays F's key alone; `PROMPT_CACHE_1H` is written only on No, and a further run does not offer it as missing. It is a record and switches nothing: Claude Code does not read it, and a cache setting beside it holds. The No is not written as `"promptCacheTtl": "5m"`, which would shorten the cache of a subscription from its hour to five minutes. **To change the answer later**: take the line out and run `/soliton:setup` again, which asks anew, or write `"promptCacheTtl": "1h"` into `.claude/settings.json`; from Yes to No, take that key out and write the line of the No, or let the next run ask and record it. One person who wants something else than the team sets the cache in `.claude/settings.local.json`, the file for one person. `plugin/README.md` says this, and lists the key among those of `project-config.json`. In 3.8 the key stands in a paragraph of its own below the example, like the optional delivery keys, never in the example: that one holds the keys which are always written, and a test compares it. The key's reader is setup's own "A Further Run". `tests/test_port_setup.py` holds the fixed texts: the key and its one value, "only on No", "in a first run too", "also when it is only the default taken", and the condition in "A Further Run". Section 8 shows the further runs; a first run and a No by default are held by the texts only.

**In 017-7** no departure is new and none goes: those of the six files fit the new text as they stand (P4, FC1, FC3, L3, L5, P9 and the others). F's new cases in `test_fewer_repeats.py` are held by the comparison of the texts.

**A limit to watch**: with the new rules the two parts of the general rules come to about 9,450 and 9,420 of the 9,500 characters that a hook may give. The next general rule needs a new split.

**In 017-5, earlier departures at new places**:

- **ON3** (`onboard`) names `MODEL_THINK` of `.claude/project-config.json` beside "on Opus". F has the key in the half of the sentence that ON3 replaces; the text at the launch now tells the user the model, and with the key set "Opus" would be wrong.
- **RD3** (`refresh-docs`) stands in the new sentence on batched runs.

## 8. Measurement

**No comparison with F**, as in plan 016: the text is F's, proven byte for byte, and its effect is compared once, on the trial's ticket after the port. This is an exception to the rule in `CLAUDE.md` and is approved with the plan. Here small runs show that the changed thing works in the plugin form. The rules are those of plan 003, section 9. One attempt per cell, a second only after a miss that a changed text explains. The forecast is no ceiling.

| Row | Run | Passes when | Forecast |
|---|---|---|---|
| 017-1, 017-6 | none: tests | `check.sh` is green | $0 |
| 017-7 | none: tests. A behaviour row without a paid run, by the maintainer's word: the whole run on the trial's ticket comes right after it, with this version | `check.sh` is green | $0 |
| 017-2 | three further runs of `/soliton:setup`, one after another in one project set up without the key, with no cache name in the environment or the user's own settings (else F does not ask): (1) the answer to the cache question is No; (2) nothing changed since; (3) the recorded line taken out by hand, the answer is Yes | (1) it asks, shows the recorded No and writes it, and no `promptCacheTtl`. (2) It does not ask about the cache and does not offer the key. (3) It asks again, shows the key and writes `"promptCacheTtl": "1h"`. In each no line changes that was not shown. Which default it recommends is proven by F's tests of the shell command | $1.2 to 2.5 |
| 017-3 | (a) `/soliton:specify "<request>"` on Haiku, once without a report, once with a finished one of the same request; the second ends at its first question | without: it stops, prints the research command, writes nothing. With: it finds the report and goes on | under $0.30 |
| 017-3 | (b) an approval from a prepared state: a spec already asked about once, one change asked for by the user, one addition by a gate fix | the second round holds only what is new; the addition is named, not lost; `.asked.md` is the version last asked about; no approval before the last answer | $1.5 to 3 |
| 017-3 | (c) `/soliton:breakdown` on an approved plan with a helper without a name, an external boundary without a test, and a fact that an earlier task changes; the project has one layer and an agent of its own in `.claude/agents/` | it names the helper in task and plan; the test is in the task of its code; no task expects the changed fact; `gates/breakdown-check.txt` has no `FAIL` and no `cannot tell BG-06`; the gate's reviewer got the file | $2.2 to 3.5 |
| 017-4 | (a) one task of `/soliton:implement`, ended at the implementer's report; the task's text shows code to write that carries two suppressions, one needed and one not; no ratchet counts suppressions, or the agent would rightly stop | `wip.md` is written and read back in a response before the launch; the needless one is not in the code, the needed one is, with a `Suppression:` line that quotes a real error; the agent ran only the named test command | $0.7 to 1.2 |
| 017-4 | (b) a feature with a prepared `review.md`: its **Reviewed** line printed by `code-state.py mark` on that commit, and three findings, a true one that touches no contract, stored data or access, a false one, and a serious one that the spec does not mention. `/soliton:fix <the report> REV-1 REV-2 REV-3` as a conductor's runner, then `/soliton:review` | one run, one code review, no writer; the outcomes are `fixed`, `not true` with the code, `ask`; the **Fix now** line is shortened. The second review's **Scope** line names the commit it starts from; it looks at the fix and has the false finding checked by an agent | $3 to 6 |
| 017-4 | (c) the session that `_review-after-pr.md` starts before a push, by its own commands in a repository without a remote, ended when the reviewers are launched | the tree lies at the start commit and is on no branch; the plugin loads there; the review names the range and opens none of the project's `specs/` | $0.4 to 0.9 |
| 017-5 | `/soliton:refresh-docs` with a new area large enough for several agents | the plan and the reports lie in `.docs-run/`; the overview comes after the areas; no run file is committed or left | $1 to 2.5 |

**Together about $10 to 20.** The cache itself needs no paid run. The coordinator checked it on 2026-12-25 on Amazon Bedrock with Opus 5.5 and a pause of 6.5 minutes: with the key 13,976 tokens were read from the cache and 3,809 written; without it none were read and all 17,908 were written again. Not checked there: other models, a pause near an hour, the key in a project's own settings file.

**Not shown here, left to the trial**: the questions of `specify` on unknown write results and values, the plan's question on a boundary test, a whole way from research through `specify`, the audit gate in research, a second `verify`, a second review with nothing changed and a `verify` after such a review (U5), the conductor's fix round and its questions as a whole, `PR_APPROVAL` `auto`, a crashed fix run, and a documentation run continued after `/compact`.

## 9. What is left out

| What | Why |
|---|---|
| everything marked "none" in section 5 | the installer, checksums and F's own notes have no place in a plugin |
| the skip on `same` of commands and scripts: 4.6, `comment-claims.py`, the four commands in `verify`; a criterion proven by a command that is carried over | the rule for F and S; F 1.81.1 left it out too, so S has nothing of its own here: section 5, U5 |
| a sentence in S's `README.md` for each shortened text | the user sees no difference |
| a tool that compares a project's files with the presets | section 6: nothing of 1.74 to 1.81 needs it |
| a raised plugin version | the maintainer's step, after 017-5 |

## 10. For the approval

**Answered on 2026-12-25**: `PR_APPROVAL` and the review before the push come with 1.81.0; only 1.81.0 gets a snapshot, and it is out. Later that day: 1.81.1 is out, the snapshot is taken from it, and its final text is taken whole, also where it goes beyond the four announced points (section 5). After the plan was done: 1.81.2 is the version of both runs on the trial's ticket (017-7).

**Approved with the plan** on 2026-12-25, each by its name:

1. the exception on the comparison: no comparison with F for each row, one run on the trial's ticket after the port (section 8);
2. **U3**, an invention: a further run of setup asks for the cache, and a No is recorded in `.claude/project-config.json`, so it is asked once.

**To know**: U5 and U6 changed the behaviour of 1.81.0. U5 is the rule that F's developer gave for both; it is F's own since 1.81.1 and no departure any more. U6 stays one: without it the new script could not work with the plugin's agents. And the maintainer's word that a squash takes the user's own commits in unasked now holds for the first squash of a feature only; at a later one the user is asked, as in F (section 7).

## 11. Status

`done`, 2026-12-25: the six rows 017-1 to 017-6 are merged (`docs/measurements/017-forge-1.81.md`). **017-7 was added after that**, on the same day, by the maintainer's word, and is `merged`: Forge 1.81.2, with the seven points found while 017-4 was ported. The comparison on the trial's ticket follows it, and the version does not change once it has started. Approved 2026-12-25 by the maintainer: one whole run on the trial's ticket at the end instead of a comparison for each row, and a No to the cache question is recorded. Forge 1.81.1 was not out when 017-1 was done; it came the same day, and 017-6 makes it the source before 017-4 starts (section 5). A first version for 1.80.0, with parts left open for 1.81.0, had two rounds of independent review on that day. This one had three: six must-fix points, then one, then none. After them U5 and U3 were changed by the answer of F's developer, passed on by the maintainer; a review of these places found no must-fix.
