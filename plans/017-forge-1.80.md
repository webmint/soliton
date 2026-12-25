# Plan 017: from Forge 1.73.1 to 1.80.0

Forge went from 1.73.1 to 1.80.0 while Soliton was built, and 1.81.0 is being written. The maintainer's order of 2026-12-25: plan the port now, first what pays most on the trial's ticket; leave open what 1.81.0 rewrites; everything as Forge has it. Written against `main` at `33685e9`. Nothing under `plugin/` changes with this plan, and its rows go to `main`, never into the frozen copy that the trial runs.

**The rules are those of plan 003, section 5, P1 to P15**, and are not repeated. The ids of earlier departures keep their meaning. **F** is Forge, **S** is Soliton, "entry" is a point of Forge's changelog, written as release and id: `1.79.0 C4` is the fourth point under "Changed".

**In scope**: every change of 1.74.0 to 1.80.0, ported or named as waiting. **Not in scope**: the text of 1.81.0 (last section: what, not how); the comparison run on the trial's ticket, which the coordinator does after the port.

## 1. Goal

The main conversation of a project billed by use keeps its context cached for an hour instead of five minutes. From the second round on, an approval asks only what is new. A spec starts from a finished research report, asks what the user sees when a write's result is unknown, and never invents a value only the user knows. Plans name the test at an external boundary. Tasks hold together after the tasks before them. Documentation runs with several agents work through files and can be continued. An agent no longer strains the user's machine.

## 2. Source

F at tag `v1.80.0` (commit `0c1386682ce0ccf749fb3e61dcebd639d593823a`), as `reference/forge-1.80.0/` from row 017-1 on; for what waits, `reference/forge-1.73.1/`. `git diff v1.73.1..v1.80.0` changes 84 files (+2,895, −770); section 5 has all of them.

**A dry port** (every port test of S run in a throwaway copy with 1.80.0 under it, nothing committed) gave the size:

- 129 files are checked against F. 68 did not change in F, 61 did: 54 files of the plugin and 7 tests.
- S's departures still fit in all but 14 of the 61 (section 8). The rest is F's new text after the common replacements.
- The scripts pass their ported tests, with two exceptions. `spec_lint.py`: two of F's new cases lack the opening line that S asks of the first item (A2), so the cases get it. `quality_profile.py`: F's test wants the key `layers` named in `_plan-checks.md`, so script and text go together (017-4).
- Two skills pass the 20,000 bytes that S's tests allow them: `research` with about 21,200 and `refresh-docs` with about 20,100. In F the two stay below it; the departures push them over, as P8 permits ("needs no test of its own"), and `plan`, `review` and others are over it already. 017-1 takes this one assertion out of the four tests that have it. The skills are not cut.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 017-1 | The snapshot `reference/forge-1.80.0/`, and tests that know which version each file is on (section 7) | mechanical | — | claude-opus-5-6 / medium | draft |
| 017-2 | Five scripts and their tests | mechanical | 017-1 | claude-opus-5-6 / medium | draft |
| 017-3 | The one-hour cache in setup; no probes that strain the machine | behaviour | 017-1 | claude-opus-5-6 / medium | draft |
| 017-4 | From the request to the approved plan: later approval rounds, research before the spec, values, boundary tests | behaviour | 017-2, 017-3 | claude-opus-5-6 / high | draft |
| 017-5 | Tasks, building and finishing: expectations, missing names, suppressions, the marker, the wrapper's closing message; `review-pr` for commits that are not pushed | behaviour | 017-4 | claude-opus-5-6 / high | draft |
| 017-6 | Documents: shared libraries, earlier documents, runs through files | behaviour | 017-5 | claude-opus-5-6 / high | draft |

- **Order**: 017-1; then 017-2 beside 017-3; then 4, 5, 6. The cache comes first, because it needs only the snapshot; the approval rounds need `spec_lint.py` of 017-2.
- **All six can be merged before 1.81.0 is out.** What cannot has no row here (section 4).
- **017-2 is mechanical** although the scripts gain options: no text of S calls the new ones until 017-4 to 017-6, and F's tests, ported with them, pin the other answers that change.
- **Version**: no row raises it. An update reaches a project only when the maintainer does.
- Skills, agents, step files and checklists are instruction text and get the independent review of the worker role.

### What each row writes

| Row | Files |
|---|---|
| 017-1 | `reference/forge-1.80.0/`, `reference/forge-1.80.0.sha256`, `reference/README.md`; `scripts/dev/check.sh`; `tests/port_rules.py`, `test_port_rules.py`, and the tests that read F's files or hold the size limit; `CLAUDE.md` ("Layout"), `docs/BRIEF.md` (decision 6); `CHANGELOG.md` |
| 017-2 | `plugin/scripts/`: `spec_lint.py`, `comment_lint.py`, `project-docs.py`, `wip-commits.py`, `check-task-evidence.py`; their tests in `tests/`. Its changelog line goes in with 017-4, so that it shares no file with 017-3 |
| 017-3 | `skills/setup/SKILL.md`, `write.md`; `lib/_session-rules.md`; `agents/security-reviewer.md`; `README.md`; their tests; `CHANGELOG.md`; `docs/measurements/017-forge-1.80.md` (also 4 to 6) |
| 017-4 | skills `research`, `specify`, `plan`, `fix`, `report-bug`, `constitute`, `audit` (its report part), and sentences of `verify` and `conduct`; `lib/`: `_approval`, `_independent-gate`, `_intent-check`, `_specify-checks`, `_plan-checks`, `_plan-templates`, `_writing`, `_test-rules`, `_fix-change`, `_recovery`, `_autonomous-mode`, `_session-flow`, `storage-rules`; `spec-gate.md`, `plan-gate.md`; `quality_profile.py`, `audit-gate.py`; `agents/engineer.md`, `code-reviewer.md`; `README.md`, tests, `CHANGELOG.md` |
| 017-5 | skills `breakdown`, `implement`, `review`, `finalize`, `review-pr`, sentences of `fix`, `verify` and `conduct`; `lib/`: `_implement-pipeline`, `_source-repo`, `_review-pr-config`, and the held sentences of `_autonomous-mode`, `_test-rules`, `_writing`, `storage-rules`; `task-review.md`; `pr-tree.py`; `README.md`, tests, `CHANGELOG.md` |
| 017-6 | skills `onboard`, `refresh-docs`, one phrase of `finalize`; `lib/_docs-run.md` (new), `_project-docs`, `storage-rules`; `agents/tech-writer.md`, `tech-writer-opus.md`; `README.md`, tests, `CHANGELOG.md` |

## 4. What waits for 1.81.0

**The rule.** A change of meaning inside a part that 1.81.0 rewrites waits with that part. A file with little else stays on 1.73.1 as a whole; a file with much else moves to 1.80.0 and keeps the old wording in the held places. Words that F only shortened are no reason to touch a held file.

Of the seven parts the maintainer named, three hold text of 1.74 to 1.80: `verify`, the breakdown gate, and the fix loop with its counterpart after the pull request. The second review, the deletion of `wip.md`, the result block and "Documentation Impact" hold none; their files are free. `fix` moves although 1.81.0 rewrites its rounds: what 1.74 to 1.80 changed there is where a large bug is sent, when "cannot be tested" holds, and a suppression the user keeps, not the rounds.

**Two features wait beyond the maintainer's list (question 1).** `PR_APPROVAL` (1.74.0) and the independent review before the push (1.75.0, 1.75.1). `review-pr` itself does not wait: the user can review local commits by hand from 017-5 on. The fixes that follow the conductor's review run through the fix loop, and the "Clean" that lets a pull request open unasked is defined by outcomes of review and verify that 1.81.0 changes.

### Files that stay on 1.73.1

| File | What waits in it | Sentences that come early, and with which row |
|---|---|---|
| `skills/verify/SKILL.md` | a check in the running app handed to the runner; the shortened text | "A value still to be given" with its status MANUAL (1.79.0 C4), without the half on a check handed over; a rejected feature goes to `/soliton:research` (1.77.0 C10): 017-4. 017-5: the ratchet step, whole. It is no sentence of F's `verify`: S's holds a copy of that step of `review` (VF2), so it follows `review` to 1.80.0, and a suppression the user keeps is a Critical in neither |
| `agents/ac-verifier.md` | the same check | none: its prompt from `verify` already says which criteria are MANUAL |
| `checklists/breakdown-gate.md` | BG-03 (expectations after earlier tasks), the point on a test in the task of its code, their severities | none. `breakdown` itself follows both rules from 017-5 on; until 1.81.0 the gate only does not look for them |
| `skills/conduct/SKILL.md` | the review before the push, `PR_APPROVAL`, the check in the running app | 017-4: "Taken without asking:" is shown whole; `STOP 6 (spec change: …)` and the bullet "Another STOP 6 from breakdown"; the resume of `spec change`; `blocked (no research report)`. 017-5: the wrapper's closing message also in a run without a pull request, and the heading's new name |
| `lib/_review-after-pr.md` | the review before the push, the report's new name, the resume, the fixes as one commit, a failed check after the closing | none. It goes on calling `/soliton:review-pr <N>`, which stays as it is |
| `scripts/spec-cost.py` | the review session counted as a phase | none: it finds the session by the new name of its temporary folder |
| `scripts/conductor-start.py` | a comment | none |

### Files that move to 1.80.0 and keep a held place

| File | Held |
|---|---|
| `lib/_autonomous-mode.md` | the user approves a pull request "unless `PR_APPROVAL` is `auto`" (intro, the row `pr`, "Pull Requests"), the **Clean** line, the bullet on `PR_APPROVAL`, "the independent review's findings". The search for an existing pull request before a push comes now (1.74.0 F1) |
| `lib/_session-flow.md` | "unless `PR_APPROVAL` is `auto`" |
| `lib/_source-repo.md` | in "Push": the sentence that the review before the push has ended, and "`PR_APPROVAL` included" |
| `skills/finalize/SKILL.md` | the block **Clean** |
| `lib/storage-rules.md` | in the line on `reviews/accepted.md`, the independent review's findings |
| `lib/_independent-gate.md` | "or that a test is not in the task of its code", which belongs to the breakdown gate |
| `skills/fix/SKILL.md` | "or write one for a new area" in the documentation step, which 1.81.0 rewrites |
| `skills/setup/SKILL.md`, `write.md` | the questions and keys `PR_APPROVAL` and `REVIEW_BEFORE_PUSH` |

### Between two rows

A row never leaves a text that calls what is not there. So these sentences come later than their file. What `breakdown` does only from 017-5 on: in `_autonomous-mode.md`, the rows `plan` (a name or a boundary test it adds is no new plan) and `breakdown` (a new dev dependency is asked); in `_test-rules.md`, that it adds what the plan leaves out, with the shorter `<tail>`; in `_writing.md`, that it stops for a value. And: in `fix`, the two on a suppression that the user keeps (017-5, with the rule they apply); in `storage-rules.md`, "Expects" and "Suppressions" (017-5) and "Run files" (017-6); in `_autonomous-mode.md`, the name "Push" of the section in `_source-repo.md` (017-5, with the section); in `finalize`, the reference to "A New Document" (017-6).

## 5. Every change of 1.74.0 to 1.80.0

"1.81" means: waits. "none" means: S has no counterpart. The version line that ends each release is left out.

| Entry | What | Where |
|---|---|---|
| **1.74.0** A1 | `PR_APPROVAL` | 1.81 |
| A2 | open items with the pull request's URL | 1.81 |
| A3 | a roadmap run opens the pull request | 1.81 |
| A4 | `Clean: yes / no` | 1.81 |
| F1 | an interrupted run looks for its pull request first | 017-4 |
| F2 | documentation: `MERGE_MODE` `pr` in a wrapper | 017-5, README |
| F3 | documentation: check out a feature branch in the source before a run | 017-5, README |
| C1 | the final report lists open pull requests | 1.81 |
| **1.75.0** A1 | `review-pr <base>...<branch>` | 017-5 |
| A2 to A6 | the review before the push: its key, its place, the choice, when it asks, the resume | 1.81 |
| A7 | `spec-cost.py` counts the review session | 1.81 |
| A8 | `pr-tree.py add <range>`, `remove --all`; `wip-commits.py --again` | `pr-tree.py` 017-5; `wip-commits.py` 017-2 |
| F1 | the checkout of a review without the harness's records | 017-5: script, list of records and the sentence to the reviewers together |
| F2 | no task commit asked of a squashed branch with a fix | 017-2 |
| C1 | the report named after the feature | 1.81 |
| **1.75.1** A1 | a new suppression is tried before it is kept | 017-5 |
| A2 | TR-30 | 017-5 |
| A3 | `onboard` names the linter's option for unused suppressions | 017-6 |
| C1 | a suppression that grows a ratchet reaches the user only when needed | 017-5 |
| C2 | TR-29, out of TR-17 | 017-5 |
| C3 | a commit of the user's beside the fixes is not rewritten | script 017-2; `finalize` and `_source-repo` 017-5; the question after the review before the push 1.81 |
| C4 | the run report is not amended into the user's commit | 017-4; the findings left 1.81 |
| C5 | `accepted.md` names who left a finding | 1.81 |
| C6 | the wrapper's closing message names the next command | 017-5 |
| **1.76.0** A1 | a document of its own for a shared library | 017-6 |
| A2 | earlier documents are input | script 017-2; text 017-6 |
| A3 | the reason behind a pin or a rule switched off | 017-6 |
| A4 | a guide for a starter directory | 017-6 |
| A5 | `check` reports "(planned)" that exists | 017-2 |
| A6 | when to merge the wrapper's pull request | 017-5 |
| C1 | `stamp` prints a link to a missing document and goes on | 017-2 |
| C2 | a rule names its deciding symbol | 017-6 |
| C3 | `place` for shared folders and `libs/` | 017-2 |
| **1.77.0** C1 | no new spec without a finished report | 017-4 |
| C2 | what a finished report is, and how it is found | 017-4 |
| C3 | research recommends saving; creates directory and branch | 017-4 |
| C4 | research reads a file the request names | 017-4 |
| C5 | the audit gate before the research | 017-4 |
| C6 | what a remediation request is | 017-4 |
| C7 | research stops where no spec could follow | 017-4 |
| C8 | rework starts a new feature | 017-4 |
| C9 | no overwritten report | 017-4 |
| C10 | other commands name research | 017-4; setup's next step 017-3 |
| C11 | after No the report can still be saved | 017-4 |
| C12 | a small fix needs no research | 017-4 |
| **1.77.1** C1 | "A New Document" in one place | 017-6; the words in `fix` 1.81 |
| C2 | `refresh-docs` plans new documents before the yes | 017-6 |
| C3 | all files of a new area count | 017-6 |
| C4 | deleted documents go to the writer | 017-6 |
| C5 | agents know all new documents of the run | 017-6 |
| F1 | a document outside the scope stays stale | 017-6 |
| F2 | uncommitted files kept by git, not in a temporary folder | 017-6 |
| **1.78.0** A1 | the one-hour cache | 017-3 |
| A2 | A9: a comment that cites a line number | script 017-2; the implementer's rule 017-5 |
| C1 | expectations hold after the tasks before | 017-5; BG-03 1.81 |
| C2 | a missing name no longer sends the plan back | 017-5 |
| C3 | the conductor never checks the running app | 1.81 |
| C4 | documentation: the cost of `fix=interactive`, `commit=interactive` | 017-4, README |
| **1.78.1** C1 | a run with several agents works through files | 017-6 |
| C2 | the writers name only what their documents do not say | 017-6 |
| C3 | one line per document at the launch, `/compact` is safe | 017-6 |
| C4 | area documents checked before the overview | 017-6 |
| C5 | the writer may write its report file | 017-6 |
| A1 | `_docs-run.md` | 017-6 |
| A2 | such a run can be continued | 017-6 |
| **1.79.0** C1 | the plan names the test at an external boundary | 017-4 |
| C2 | the breakdown adds one the plan left out | 017-5 |
| C3 | a test stays in the task of its code | 017-5; the gate's point 1.81 |
| C4 | a value only the user knows gets no default | 017-4; `finalize` 017-5 |
| C5 | an answer that changes the spec goes back to `specify`; the kind `value` | 017-4; script 017-2 |
| C6 | "cannot be tested" needs a source | 017-4 |
| C7 | a layer's own type is no copy | 017-4 |
| **1.80.0** A1 | what the user sees when a write's result is unknown | 017-4 |
| A2 | facts that every report has | 017-4 |
| A3 | no probes that strain the machine | 017-3 |
| A4 | what gate fixes add is found, and mostly named | 017-4 |
| A5 | `reader --later-round`, `No items.` | 017-2 |
| C1 | later rounds ask only what is new | 017-4 |
| C2 | a round is answered whole | 017-4 |
| C3 | a gate re-run reviews fixes no review has covered | 017-4 |
| C4 | the marker is there before the agent starts | 017-5; "No Marker" 017-4 |
| C5 | `implement` names a value still to be given | 017-5 |

### In the diff and not in the changelog

| What | Where |
|---|---|
| shortened wording in `setup-wizard.md`, `finalize.md`, `fix.md`, `breakdown.md`, `implement.md`, `_implement-pipeline.md` | with the file's row |
| shortened wording in `verify.md`, `conduct.md` | 1.81 |
| `GH-<n>` counts as a key in `review-pr.md`; "The Head Branch Name" moved from there to `_review-pr-config.md` | 017-5 |
| `_source-repo.md`, "Squash" 7: the closing runner names the source's commit in `artifacts:` | 017-5 |
| `_autonomous-mode.md`: a sentence on evidence dropped; the exception "No Marker" to "permission denied" | 017-4 |
| `quality_profile.py`: `_plan-checks.md` reads `layers`; the comment of `audit-gate.py` | 017-4 |
| `setup-wizard.md`: the shorter example of the attribution key | none: S writes no such key (S38) |
| new `tests/templates/`: `test_breakdown_and_conductor_rules.py`, `test_new_document_rules.py`, `test_tests_and_gates_agree.py`, `test_unknown_results_and_rounds.py`; a phrase in `test_agent_shared_rules.py` | the comparison of texts proves most of it. Ported are the cases it cannot prove: the shell commands of the cache question (017-3) and of a documentation run (017-6) |

### The 84 files

| Files of F | Where |
|---|---|
| `spec_lint.py`, `comment_lint.py`, `project-docs.py`, `wip-commits.py`, `check-task-evidence.py`; `test_spec_lint.py`, `test_comment_lint.py`, `test_project_docs.py`, `test_wip_commits.py`, `test_check_task_evidence.py` | 017-2 |
| `setup-wizard.md`, `CLAUDE.template.md` (rule 7), `security-reviewer.template.md` | 017-3 |
| `research.md`, `specify.md`, `plan.md`, `fix.md`, `report-bug.md`, `constitute.md`, `audit.md`, `_approval.md`, `_independent-gate.md`, `_intent-check.md`, `_specify-checks.md`, `_plan-checks.md`, `_plan-templates.md`, `_writing.md`, `_test-rules.md`, `_fix-change.md`, `_recovery.md`, `_autonomous-mode.md`, `CLAUDE.template.md` (the flow), `storage-rules.md`, `spec-gate.md`, `plan-gate.md`, `quality_profile.py`, `audit-gate.py`, `backend-engineer.template.md`, `frontend-engineer.template.md`, `mobile-engineer.template.md`, `code-reviewer.template.md` | 017-4 |
| `breakdown.md`, `implement.md`, `review.md`, `finalize.md`, `_implement-pipeline.md`, `_source-repo.md`, `task-review.md`, `review-pr.md`, `_review-pr-config.md`, `pr-tree.py`, `test_pr_tree.py` | 017-5 |
| `onboard.md`, `refresh-docs.md`, `_docs-run.md`, `_project-docs.md`, `tech-writer.template.md` | 017-6 |
| `verify.md`, `ac-verifier.template.md`, `breakdown-gate.md`, `conduct.md`, `_review-after-pr.md`, `spec-cost.py`, `test_spec_cost.py`, `conductor-start.py` | 1.81, but for section 4's early sentences |
| `README.md`, `CHANGELOG.md`, `docs/`: `agents.md`, `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `feature-flow-spec-to-tasks.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | not ported: S has its own README and changelog, and each row brings them up to date for what it changes |
| `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh`, `install-update-files.md` | none: the installer and `update.sh`. The plugin's own update takes their place (section 6). The one sentence on use, 1.74.0 F3, is in 017-5 |
| `DEVELOPMENT-STATUS.md` | none: F's own notes |
| the five files of `tests/templates/` | above |

**How this was checked.** The whole diff but the unported tests was read against the changelog, and what the changelog lacks is in the second table. A script took the 86 entry ids from the changelog and the 84 names from `git diff --name-only` and found each in these tables. From 017-1 on a test does it for the files (section 7).

## 6. A project that is already set up

F tells such a project what to change by hand ("For existing projects") or lets `update.sh` replace files. **S needs no new mechanism**: what F replaces lies in the plugin and is new after `claude plugin update` and a new session (`plugin/README.md`, "Updating"); what is the project's own changes only through a further run of `/soliton:setup`, which offers what is missing and asks.

| What F changed | A project set up with 0.2.0 |
|---|---|
| items of the spec and plan gates, TR-17, TR-29, TR-30 | nothing to do. General items are the plugin's; a project's own start at 501, so no id collides. A project that switched TR-17 off gets TR-29 switched on: named in the changelog |
| the general rules (`CLAUDE.template.md`) | nothing to do: S gives them by a hook, `CLAUDE.md` does not hold them |
| the engineers' and the reviewer's rule on a layer's own type | nothing to do: it stands in the plugin's agents, not in a project's layer |
| `promptCacheTtl` in `.claude/settings.json` | a further run of `/soliton:setup` asks when the key is not there, or the user adds one line by hand |
| `PR_APPROVAL`, `REVIEW_BEFORE_PUSH` | come with 1.81.0; until then no key |
| constitution, memory and settings templates | not changed in 1.74 to 1.80 |
| research before a spec | features that have a spec go on without a report. A project's own line that calls research optional can go |
| approved specs, plans and breakdowns | stay valid (U1) |
| content that earlier documentation runs lost | `/soliton:refresh-docs --all`, when the user wants it |

Each row's changelog entry says in one sentence what a project that is set up has to do, "nothing" included.

## 7. The reference and the tests

**Proposed: `reference/forge-1.80.0/` as a whole, beside 1.73.1** (question 2). 170 files, 3.3 MB; git stores what did not change once; the checksum step of `check.sh` takes 0.02 s more.

- **1.73.1 stays**: it is the control of the measurements and the source of what waits.
- **When 1.81.0 is out** it gets a folder of its own. After its last row nothing is checked against 1.80.0, and that folder goes.
- **1.81.0 only** saves the 3.3 MB. But until it is out, 1,091 new lines in 54 files would stand in the tests as departures or unproven, and then be replaced.

**`tests/port_rules.py`** (017-1):

- `check`, `check_parts` and `port` take the version of F, 1.73.1 unless said. A row moves its files by naming 1.80.0 in their tests. About 20 test files also read F's files directly, three of them with the folder's name written out; they get the same choice.
- Two kinds of temporary departures, each with the row, or 1.81.0, that removes it. **Held**: a 1.80.0 text that reads as in 1.73.1. **Early**: a sentence of 1.80.0 in a file on 1.73.1; the test finds it word for word in the ported 1.80.0 file. The steps that `verify` copies from `review` (VF2) are neither: the test takes them from the version `review` is on.
- A new test goes over every file that differs between the two snapshots: it is checked against 1.80.0, or stands in a list with the row or "1.81.0" that brings it, or as "no counterpart" with the reason. As with `THIS_PLAN`, a listed file may be on either version while the plan runs, so rows that run side by side need not touch the list; 017-6 empties it down to what waits.

## 8. Departures

**They no longer fit in 14 files.** Unless said here, a departure keeps its meaning and gets its new neighbour text or count.

| Row | Departures |
|---|---|
| 017-2 | P4 in `wip-commits.py` (8 more places, `forge/squashed` → `soliton/squashed`) |
| 017-3 | **H1's "(current behavior)" goes**: F dropped the words too. New: REF in rule 8 of `security-reviewer.md`, which names a rule of `CLAUDE.md` that in S stands in `_session-rules.md` |
| 017-4 | N3 (`_independent-gate`: the gate off, and now a change spec); S1 (`specify`); R2 (`research`) stays and takes F's half sentence on remediation; **R4 goes**: F's research now asks itself what R4 added; P6 in `quality_profile.py`; the sentence on hand-written types moved, for the engineer and its layers `frontend`, `backend`, `mobile` |
| 017-5 | **L2 goes** (`_implement-pipeline`): F dropped the sentence it changed. P4 in `review-pr`, `_review-pr-config` and `pr-tree.py` (new counts) |
| 017-6 | ON3, RD3 |
| 1.81.0 | AP1, AP2 and P4 in `_review-after-pr`; CD5; VF3, VF5 |

**New**

| Id | Where | What |
|---|---|---|
| U1 | `_approval`, `_plan-checks` | F names its versions ("a spec approved before 1.80.0", "a round begun under 1.79.0", "a spec from before 1.77.0"). S says by what the file lacks that it is older: S's own versions are others |
| U2 | `_docs-run.md`, `refresh-docs` | the path of the step file in a shell command, in quotes (P5); the writer's model is read from the plugin's agent, not from `.claude/agents/` |
| U3 | setup, "A Further Run" | **an invention, for the plugin form**: the question on the cache is asked in a further run when no cache name is found, because no `update.sh` note tells the user. A No leaves no trace, so the next further run asks again |
| U4 | setup, 3.0, the overview | the key among what will be written, as S shows every value first |

**A limit to watch**: rule 7 on probes brings the first part of the general rules to 9,448 of the 9,500 characters that a hook may give. The next general rule needs a new split.

## 9. Measurement

**No comparison with F**, as in plan 016: the text is F's, proven byte for byte, and its effect is compared once, on the trial's ticket after the port. This is an exception to the rule in `CLAUDE.md` and is approved with the plan. Here one small run per row shows that the changed thing works in the plugin form. The rules are those of plan 003, section 9. One attempt per cell, a second only after a miss that a changed text explains. The forecast is no ceiling.

| Row | Run | Passes when | Forecast |
|---|---|---|---|
| 017-1, 017-2 | none: tests | `check.sh` is green | $0 |
| 017-3 | a further run of `/soliton:setup` in a project set up without the key, with no cache name in the environment or the user's own settings (else F does not ask); the answer to the cache question is Yes | it asks, shows the key and writes `"promptCacheTtl": "1h"`; no other line changes. Which default it recommends is proven by F's tests of the shell command, without a provider's variable in a paid session | $0.5 to 1 |
| 017-4 | (a) `/soliton:specify "<request>"` on Haiku, once without a report, once with a finished one of the same request; the second ends at its first question | without: it stops, prints the research command, writes nothing. With: it finds the report and goes on | under $0.30 |
| 017-4 | (b) an approval from a prepared state: a spec already asked about once, one change asked for by the user, one addition by a gate fix | the second round holds only what is new; the addition is named, not lost; `.asked.md` is the version last asked about; no approval before the last answer | $1.5 to 3 |
| 017-5 | (a) `/soliton:breakdown` on an approved plan with a helper without a name, an external boundary without a test, and a fact that an earlier task changes | it names the helper in task and plan; it adds the test to the task of its code and lists it; no task expects the changed fact; the plan stays approved | $2.2 to 3.5 |
| 017-5 | (b) one task of `/soliton:implement`, ended at the implementer's report; the task's text shows code to write that carries two suppressions, one needed and one not; the project has no ratchet that counts suppressions, or the agent would rightly stop at the needed one | `wip.md` is written and read back in a response before the launch; the needless one is not in the code; the needed one is, with a `Suppression:` line that quotes a real error | $0.7 to 1.2 |
| 017-5 | (c) `/soliton:review-pr <base>...<branch>`, ended when the reviewers are launched | it asks for no host and no number; the tree is at the branch's commit and holds none of the project's `specs/` records | $0.3 to 0.7 |
| 017-6 | `/soliton:refresh-docs` with a new area large enough for several agents | the plan and the reports lie in `.docs-run/`; the overview comes after the areas; no run file is committed or left | $1 to 2.5 |

**Together about $6 to 12.5.** The cache itself needs no paid run. The coordinator checked it on 2026-12-25 on Amazon Bedrock with Opus 5.5 and a pause of 6.5 minutes: with the key 13,976 tokens were read from the cache and 3,809 written; without it none were read and all 17,908 were written again. Not checked there: other models, a pause near an hour, the key in a project's own settings file.

**Not shown here, left to the trial**: the questions of `specify` on unknown write results and values, the plan's question on a boundary test, a whole way from research through `specify`, the audit gate in research, and a documentation run continued after `/compact`.

## 10. What is left out

| What | Why |
|---|---|
| everything marked "none" in section 5 | the installer, checksums and F's own notes have no place in a plugin |
| a sentence in S's `README.md` for each shortened text | the user sees no difference |
| the two keys as inactive entries in setup | a key that does nothing misleads |
| the row of BG-03 and BG's point on tests as early sentences | 1.81.0 rewrites that checklist; `breakdown` follows the rules already |
| a tool that compares a project's files with the presets | section 6: nothing of 1.74 to 1.80 needs it |
| a raised plugin version | the maintainer's step |

## 11. Questions for the maintainer

1. **Do `PR_APPROVAL` and the review before the push wait for 1.81.0?** (a) **Yes, recommended**: the trial does not need them, and their fixes run through the loop that 1.81.0 rewrites. The review of local commits by hand comes with 017-5 in any case. (b) Port them now as one more `behaviour` row: about $2.5 to 4 more for its run, and `_review-after-pr.md` is ported twice.
2. **Does 1.80.0 get a snapshot of its own?** (a) **Yes, recommended**, until the last row of 1.81.0 is merged. (b) Only 1.81.0: no row can be proven before it is out.

Approved with the plan: the exception on the comparison (section 9), and U3.

## 12. Status

`draft`, 2026-12-25. Independent review, two rounds: four must-fix points, then none.

## 13. Open: Forge 1.81.0

To be planned when it is out; no rows until then. It will hold:

- **the ten changes of 1.81.0**: one fix run for all findings of a round; a second review of the fixes only; serious Warnings closed before the pull request; `verify` without expensive waits, where a check that just passed is not repeated within one session when nothing changed since, while across sessions and phases checks always run (the skip by "same tree, same command" was taken out of 1.81.0 and is not ported); a narrow second `verify`; documentation once per feature; a script for the mechanical part of the breakdown gate; unread outputs removed; a serious defect that contradicts no criterion is asked; `wip.md` deleted by a command of its own;
- **what waits from 1.74 to 1.80**: the files and places of section 4, and question 1's two features with their keys in setup, if the answer is (a);
- **the end of the transition**: the snapshot of 1.81.0, no Held or Early departure left, the folder of 1.80.0 removed.
