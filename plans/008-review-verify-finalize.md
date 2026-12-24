# Plan 008: `review`, `security`, `verify` and `finalize`

Blocks 2 and 3 of `docs/BRIEF.md`, step 5 of the order in plan 003, section 4: the end of the pipeline. Ordered by the maintainer on 2026-12-23, to be written while the rows of plans 003 to 007 are running. The authority is section 2 of the brief, items 8 to 13.

**The rules are those of plan 003, section 5, P1 to P15.** They hold here and are not repeated; "P…" is one of them. "I…" and "L…" are plan 003's departures, "C…", "G…" and "X…" those of plan 004, "FX…", "AA…", "IM…", "PL…", "TW…" and "RD…" those of plan 005, "R…", "N…" and "T…" those of plan 006. No rule had to be changed.

**In scope**: the four commands; the agents `performance-analyst` and `ac-verifier`; the scripts `comment-claims.py`, `check-task-evidence.py` and `check-decision-records.py`; what these force in texts that are there. **Not in scope**: autonomous mode, setup, every other agent. **Not brought here, because plan 007 (`plan`, `breakdown`) needs it too**: the script `hub-files.py` and the agent `soliton:security-reviewer`.

This plan was written against `main` at `7be2289`; 003-8 and 005-3 were merged before it was finished and change nothing here but what section 8 takes over. Not merged: 004-5, 004-6, 005-4, 006-4 and 006-5. Plan 007 is being written in another tree; its rows are named here as in its draft of the same day (007-1 to 007-4). Section 9 says what they can change.

## 1. Goal

A Soliton user can finish a feature with Soliton. `/soliton:review` has the finished code read by a security, a performance and a test specialist and by the code reviewer, and checks it for copies, grown counts and comments that are no longer true. `/soliton:verify` checks every acceptance criterion and the user's own request, gives a verdict and files what is wrong as bugs. `/soliton:finalize` writes the summary, brings `docs/` up to date, teaches the project's checklists from what slipped through, and makes one clean commit of the feature. `/soliton:security` looks at files, a folder or the open changes at any time and changes nothing. All as in Forge 1.73.1. From here on a feature needs no Forge and no squash by hand.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the four skills | `.claude/commands/frg/review.md`, `security.md`, `verify.md`, `finalize.md` |
| the agent `performance-analyst` | `.claude/templates/agents/performance-analyst.template.md`, called **PA** below |
| the agent `ac-verifier` | `.claude/templates/agents/ac-verifier.template.md`, called **AV** |
| three scripts and their tests | `scripts/forge/comment-claims.py`, `check-task-evidence.py`, `check-decision-records.py`; `tests/scripts/forge/test_comment_claims.py`, `test_check_task_evidence.py`, `test_check_decision_records.py` |
| the squash itself | nothing new: `plugin/scripts/wip-commits.py` came with 003-3 |
| the head of each skill, the check for missing layers | plans 006 (R1, S1) and 005 (FX5) |

Nothing here is an invention unless it is called **new wording**, or question 1 of section 11 is answered with (b). AA8 takes the form of plan 007's AA5.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 008-1 | The three scripts and their tests (section 7) | mechanical | — | claude-opus-5-6 / medium | merged |
| 008-2 | The test of `finalize` and the git history, with real repositories and without a paid run (section 6) | mechanical | — | claude-opus-5-6 / medium | merged |
| 008-3 | The frozen starts, the answers, the checkers, the Forge runs; first part of `docs/measurements/008-review-verify-finalize.md` (section 8) | mechanical | — | claude-opus-5-6 / high | merged |
| 008-4 | The skills `review` and `security`, the agent `performance-analyst`, what they change in texts that are there, the documentation; then the cell and the comparison (sections 5, 7 and 8) | behaviour | 004-5, 004-6, 005-4, 008-1, 008-2, 008-3, and of plan 007 `hub-files.py` (007-1) and `soliton:security-reviewer` (007-3) | claude-opus-5-6 / high | merged |
| 008-5 | The skill `verify`, the agent `ac-verifier`, the documentation; then the comparison | behaviour | 004-5, 005-4, 006-5, 008-2, 008-3, and of plan 007 `hub-files.py` (007-1) | claude-opus-5-6 / high | merged |
| 008-6 | The skill `finalize`, the documentation; then the comparison | behaviour | 004-5, 004-6, 005-4, 008-1, 008-2, 008-3 | claude-opus-5-6 / high | merged |

- **What can start before the skills of plans 005 to 007 are merged**: 008-1, 008-2 and 008-3, as soon as this plan is approved. What they need is on `main`: 003-3 and 003-5 to 003-7, 006-3. They are `mechanical`, because nothing in the plugin reads or runs what they add. All three may run side by side and beside every row of plans 004 to 007. The paid runs of 008-3 wait for the lock like all others.
- **The three behaviour rows go one after the other**, and none beside a behaviour row of another plan. The order 008-4, 008-5, 008-6 is a recommendation, because it is the user's order. None needs the skill of another: each comparison has a frozen start of its own. So 008-6 can go first when plan 007 is late, and 008-5 before 008-4.
- **`review` and `security` are one row**: they launch the same agent, and `security` has 132 lines with five small departures and is shown by one cheap session. Two skills in one row do not mix in a comparison, because each has its own case.
- **008-4 and 007-4 change the same texts** (`_agent-assignment`, `implement`, the pipeline). Both are behaviour rows, so they never run at the same time. The departures of 008-4 there are additions that fit the text before and after 007-4; the row starts from what is merged.
- **When plan 007 cuts its rows so that `hub-files.py` comes late**, the coordinator is asked whether 008-1 may bring it. A trial port of it needed one departure, the line that names its test.

  | Row | Writes |
  |---|---|
  | 008-1 | `plugin/scripts/comment-claims.py`, `check-task-evidence.py`, `check-decision-records.py`; `tests/test_comment_claims.py`, `test_check_task_evidence.py`, `test_check_decision_records.py`, `test_port_finish_scripts.py`; only when `hub-files.py` is merged earlier, `tests/test_source_root.py` and `tests/test_port_scripts.py` (section 7) |
  | 008-2 | `tests/test_finalize_history.py` |
  | 008-3 | `docs/measurements/008-review-verify-finalize.md` |
  | 008-4 | `plugin/skills/review/`, `plugin/skills/security/`; `plugin/agents/performance-analyst.md`; `plugin/lib/_agent-assignment.md`, `_implement-pipeline.md`; `plugin/skills/implement/SKILL.md`; `plugin/checklists/test-lens.md`, `task-review.md`; `plugin/lib/_session-flow.md`; `plugin/README.md`; `tests/test_port_review.py` and the tests of the changed files; the result file |
  | 008-5 | `plugin/skills/verify/`; `plugin/agents/ac-verifier.md`, `qa-engineer.md` (one name); `plugin/lib/_session-flow.md`; `plugin/README.md`; `tests/test_port_verify.py` and the tests of the changed files; the result file |
  | 008-6 | `plugin/skills/finalize/`; `plugin/lib/_session-flow.md`; `plugin/README.md`; `tests/test_port_finalize.py`, `tests/test_finalize_history.py` and the tests of the changed files; the result file |

- **Two rows that can run at the same time never write the same file**, with the known exceptions, where each row adds and removes only its own lines: `CHANGELOG.md` and the list of P11 in `tests/port_rules.py`; and the two test files that 008-1 shares with the row of plan 007 that brings `hub-files.py`: whichever is merged second takes `main` in first.
- **The list of P11**: 008-1 takes `check-task-evidence.py` and `check-decision-records.py` off it (`comment-claims.py` never stood there); 008-4 to 008-6 each take their skills off. Each behaviour row takes the names of its skills out of G2's sentence in `_session-flow.md` (X13).
- Every row that writes instruction text gets the independent review of the worker role. For a ported file the reviewer reads the departures and what is around them; the test proves the rest.

## 4. What the four skills use

| Used | By | Comes from |
|---|---|---|
| `_writing.md`, `storage-rules.md`, `_source-repo.md`, `_implement-pipeline.md`, `_multi-task-continuation.md`; `gate.sh`, `quality_profile.py`, `ratchet.py`, `new-exports.py`, `check-canonical-sources.py`, `comment_lint.py`, `wip-commits.py`; `soliton:code-reviewer` with the layer `code-review` | as named in the texts | plan 003, there |
| the general rules with their sections "Talking to the User", "Prompts for Agents", "Key Rules" and "Commit Convention"; the line on them | all four | 004-5 |
| the project's part of a checklist, `templates/checklist.local.md` | `review`, `finalize` | the form: 004-2, there; that gates read it: 004-6 |
| `_project-docs.md`, `project-docs.py` | `finalize` | 005-1 and 005-2, there |
| `soliton:qa-engineer` with the layer `testing`; `soliton:tech-writer`; the table of fixed layers in the mixing hook | `review`; `finalize` | 005-4 |
| `_intent-check.md`, `_independent-gate.md` | `verify`, `finalize` | 006-2, there |
| `soliton:independent-reviewer`, `-opus` | `verify` (the intent check) | 006-5 |
| `hub-files.py` | `review`, `verify` | plan 007 |
| `soliton:security-reviewer` | `review`, `security` | plan 007 |
| the three scripts, `performance-analyst`, `ac-verifier` | — | here |

**Hooks**: none is added and none changed. `mix-layer.py` adds the layers of the reviewer and the test engineer, `allow-plugin-read.py` lets the session and its agents read the plugin's files, `general-rules.py` brings the rules. The task-review guard acts only on the commit that completes a task.

**Named and not brought**, so on the list of P11: `_autonomous-mode.md`, `/soliton:conduct` and the lines "**Autonomous mode**" (with `conduct`); `/soliton:constitute` (the stop for a constitution that nobody filled in); `/soliton:audit`, `/soliton:review-pr`, `/soliton:refresh-docs` (explanations). A normal interactive run needs none of it.

## 5. The texts

All old texts below were laid over Forge's files with `tests/port_rules.py` on 2026-12-23, in a throwaway copy of `main`: each occurs exactly as often as said, and no `{{…}}` and no name of Forge is left. The rules of `tests/test_repo.py` then found nothing in the skills and agents once `soliton:security-reviewer` stood on the list. Where a text of 004-5, 004-6, 005-4 or 006-5 is merged with other words than this plan quotes, the merged form holds, and the item names the difference.

### In all four

| # | Where | Departure | Why |
|---|---|---|---|
| H | after the section "Arguments", before the next heading | the three paragraphs of plan 006, section 5, "The head of both skills", with the name of the skill: the stop without `.claude/soliton/`, the `<PLUGIN>` line, the line on the general rules word for word as in `implement` after 004-5 | plugin form, P5, plan 004 |
| REF | `` `CLAUDE.md` → "Prompts for Agents" `` (once in each), "Talking to the User" (once each in `review`, `verify` and `finalize`) and "Key Rules" (`finalize`, Phase 2) | `` `_session-rules.md` → `` the same section | plan 004, section 4, "References" |
| P4 | "Forge's records" (`review` 1.6, `security` Phase 2), "without Forge ids" (`finalize` 1.4) | "Soliton's records", "without Soliton ids" | P4 |
| AG | **launching an agent of the plugin** | the condition that the agent's file exists goes, together with what happens without it; the name gets `soliton:`; an agent with a layer gets L3's words | P9; as FX6, FX9 and FX10: the plugin always has its own agents |

*What AG leaves alone*: words in the form of a report that only such a case would use ("covered by the code reviewer", "no ac-verifier agent configured"), and what `verify` and `finalize` read in a report. They launch nothing.

*What AG means for a user*: Forge's setup installs the security reviewer, the test engineer and the code reviewer in every project, and the performance analyst only in a frontend or API project; elsewhere the code reviewer answers the scale questions. Here the performance analyst does that in every project. That is the price of agents that belong to the plugin; no switch is invented for it. For the tasks of `breakdown` and `fix` it is different: AA8, below.

### `review` (008-4)

| # | Where | Departure | Why |
|---|---|---|---|
| RV1 | PHASE 1, a new item 7 | FX5's text with `/soliton:review`, without its sentence on autonomous mode: when the project has a layer for an engineer, it has `code-review` and `testing` too, otherwise STOP with the missing files | union: the hook would refuse the reviewer or the test engineer after the other agents were paid for |
| RV2 | PHASE 2 | "If `.claude/agents/security-reviewer.md` exists, launch the **security-reviewer** agent" → "Launch the **`soliton:security-reviewer`** agent"; the last paragraph ("If the agent doesn't exist, skip …") goes | AG |
| RV3 | PHASE 3 | the same for `performance-analyst`; the last paragraph (the code reviewer instead, or skip) goes | AG |
| RV4 | PHASE 4 | "If `.claude/agents/qa-engineer.md` exists, launch the **qa-engineer** agent." → "Launch the **`soliton:qa-engineer`** agent, with `Layer: testing` as the first line of its prompt when the project has that layer."; the last paragraph goes | AG, FX9 |
| RV5 | PHASE 4, item 4 | "The checklist `${CLAUDE_PLUGIN_ROOT}/checklists/test-lens.md`, together with the project's part of it, `.claude/soliton/checklists/test-lens.local.md`, when that file exists; unless the project's part says `**Gate**: off`: the agent reports every failed item by its id (otherwise note in the report: _Skipped — test-lens checklist off._)" | plan 004, section 6, "Who reads the checklists" |
| RV6 | PHASE 4.5 and 4.7, the launch | "Launch the **code-reviewer** agent (or, when it does not exist, do it yourself and note in the report: _…_) with:" → "Launch the **`soliton:code-reviewer`** agent, with `Layer: code-review` as the first line of its prompt when the project has that layer, with:"; in 4.7 the same around "separately from PHASE 4.5" and "with only the list" | AG, L3 |
| RV7 | PHASE 4.5, item 3 | "The project's own items of `…/task-review.md`, pasted whole (those whose origin is neither `seed` nor `field`), unless its `**Gate**:` line says" → "The project's own items of the task-review checklist, pasted whole (those with an id from 501 in `.claude/soliton/checklists/task-review.local.md`), unless the `**Gate**:` line there says" | plan 004, the same table |

### `security` (008-4)

| # | Where | Departure | Why |
|---|---|---|---|
| SC1 | PHASE 1, step 4 | goes (it stops when the agent is not installed) | AG |
| SC2 | the six places that name the agent | `security-reviewer` → `` `soliton:security-reviewer` `` | P9 |

### `verify` (008-5)

| # | Where | Departure | Why |
|---|---|---|---|
| VF1 | PHASE 1, step 6 | "The changed files: `/soliton:review` Phase 1 step 6 (its `<base>` and exclusions; in the Source Root in wrapper mode)" → "The changed files, as `/soliton:review` finds them: " and then step 6 of `review`, whole and word for word | as R2 and R4: the text of another skill is not in front of this one, and a skill does not open the file of another one, whose `${CLAUDE_PLUGIN_ROOT}` nobody replaces on reading |
| VF2 | PHASE 2, item 4 | "re-run the four commands of 4.6 (steps 1, 2, 3, 5) with the `<base>` of `/soliton:review` Phase 1 step 6; for each" → "re-run steps 1, 2, 3 and 5 of 4.6, which stand below, with the `<base>` of Phase 1 step 6; for each"; and after the last sentence of the item the list under this table | the same |
| VF3 | 3.2, first two paragraphs | "Launch the **`soliton:ac-verifier`** agent with:" | AG |
| VF4 | 3.3-fallback, first sentence | "If AC verification is off, the agent doesn't exist, or MCP probe failed" → "If AC verification is off, or MCP probe failed" | AG |
| VF5 (008-5) | 3.1, the warning for `browser-only` | "but the debugger is not running. … Start the WebStorm JS debugger and re-run" → "but no Chrome answers on the debugging port. … Start Chrome with `--remote-debugging-port=9222` and a `--user-data-dir` of its own (another port: `CHROME_DEBUG_PORT`, set before Claude Code starts) and re-run" (**new wording**) | the server of H1 (plan 009) does not search for the port of a browser that an editor started |

VF2, the list: steps 1, 2, 3 and 5 of `review` 4.6, each whole and word for word, one point each ("step 1, **Ratchets**: …"). They hold the severities and also what is *not* a finding: growth and copies that the user keeps, `not a copy: <reason>`, a comment recorded as `false positive: <reason>` in the Completion Notes or in `reviews/accepted.md`, `not checked`. A shorter form that loses these would send a finished feature back. The last point is the first half of the sentence after the steps: "When a key is unset, run the step by hand (the clone detector on the changed files, `git log` on the hub candidates)." Step 3 says of an undecided edit "that `/soliton:verify` checks again (not a blocker here)"; that stays, because the severity is right for `verify` too. Only the words "which stand below" are **new wording**, and in VF1 and FN1 "as `/soliton:review` finds them" and "(with this `<base>`, not the squash base of step 3)".

**Two copies instead of a new step file.** Step 6 of Phase 1 then stands in `review`, `verify` and `finalize`. Forge itself keeps such copies: six commands carry the same chain of refs, and a test holds them equal (`tests/templates/test_base_ref_chain.py`). The same is done here for step 6 and for the four steps of 4.6 (section 7). Rejected: a new file in `plugin/lib/`, which would also change the text of `review`.

### `finalize` (008-6)

| # | Where | Departure | Why |
|---|---|---|---|
| FN1 | PHASE 1, step 4 | "The changed files: `/soliton:review` Phase 1 step 6 with those values (its `<base>`, from the binding's `integrationRef` and `DEFAULT_BRANCH`, and its exclusions; in the Source Root in wrapper mode); they include" → "The changed files, as `/soliton:review` finds them (with this `<base>`, not the squash base of step 3): ", step 6 of `review` as in VF1, ". They include" | as VF1 |
| FN2 | 1.4, the gate reports | "only when that gate's checklist `**Gate**:` line is on and" → "only when the project's part of that gate's checklist, `.claude/soliton/checklists/<gate>.local.md`, does not say `**Gate**: off` (no such file means on) and" | plan 004, the same table |
| FN3 | 1.4, step 3; PHASE 3 | "(follow the **Commit Convention** section in CLAUDE.md)" → "(follow `_session-rules.md` → "Commit Convention" and `CLAUDE.md` → "Attribution")"; "The message follows the **Commit Convention** section in CLAUDE.md (format and attribution rules)." → "The message follows `_session-rules.md` → "Commit Convention" and `CLAUDE.md` → "Attribution"." | plan 004, "References", as FX11 |
| FN4 | 1.5, first paragraph | "Skip this phase when `…/checklists/` does not exist." goes | plan 004, the same table |
| FN5 | 1.5, step 3 | the text under this table | the same |
| FN6 | 1.5, step 4 | "escapes.md `…/checklists/` && git commit" → "escapes.md [each .claude/soliton/checklists/<gate>.local.md this step wrote] && git commit" | the same: `git add` fails on a folder that does not exist |
| FN7 | PHASE 2 | "Launch the **tech-writer** agent" → "Launch the **`soliton:tech-writer`** agent"; the paragraph "Not installed: …" with `model: sonnet` goes | AG, FX10, P14 |
| FN8 | PHASE 2.5 | the places searched: "`.claude/project-config.json` and `.claude/agents/*.md`" → "`.claude/project-config.json`, `.claude/agents/*.md` and `.claude/soliton/agents/*.local.md`"; "[edited agent files]" → "[edited agent and layer files]"; "with the same value, so the next `update.sh` substitutes it into the agents and `CLAUDE.md` too" → "with the same value" | union, as L4; there is no `update.sh` |
| FN9 | PHASE 4, the line **Quality** | the words ", or "escape analysis skipped — no checklists"" go | FN4 |
| FN14 (008-5, the coordinator's addition of 2026-12-24) | PHASE 2, at the end | **new wording**: "When this phase committed anything, take the numbers of "Files changed" in `summary.md` again, as in 1.4, step 1, and correct that section: it was written before these commits. Commit it as in 1.4, step 3." | the summary comes before the documents, so it counted 19 of 22 files in the run of 008-6; Forge has the same order, and there the session corrected the counts by itself. No paid run |

FN5: in the sentence before the list "that gate's checklist (`…/checklists/<gate>.md`; the test-lens record goes to `test-lens.md`):" becomes "the project's part of that gate's checklist (`.claude/soliton/checklists/<gate>.local.md`; the test-lens record goes to `test-lens.local.md`). When the file is missing, make it from `${CLAUDE_PLUGIN_ROOT}/templates/checklist.local.md`, with the headings that the template asks for. The check is:". In the list "with the next free id and" becomes "with the next free id from 501 on and", and the last point becomes "deduplicated, against the general checklist (`${CLAUDE_PLUGIN_ROOT}/checklists/<gate>.md`) too: when an existing item already covers the failure mode, add the origin to that item instead; for a general item that is the line `- **<ID>** — <origin>` in the project's part."

*Left as Forge has it*: the line about a gate report that begins with `(general-purpose; …)`. Whether a gate of Soliton still writes one is decided by plan 007 (section 9). And in Phase 3.5 "(the template's `.gitignore` lists it)": until setup exists the user adds the line for the session state by hand, as `plugin/README.md` says; the words hold again with setup (section 10).

With these departures `review` has about 20,700 bytes, `security` 8,400, `verify` 23,700 and `finalize` 20,800 (P8: Forge's budget of 20,000 is a margin; the longest has 357 lines).

### What the new agents change in texts that are there

As 005-4 did with IM1 and PL1; the merged form of 005-4 and of plan 007 is the starting point.

| # | Row | Where | Departure |
|---|---|---|---|
| AA8 | 008-4 | `_agent-assignment`, the intro, before "The other agents with `soliton:` always exist" | new: "What `soliton:performance-analyst` stands for, likewise: that agent, when `CLAUDE.md` names it under "Available Agents"; a `performance-analyst` of the project's own in `.claude/agents/`. Otherwise it doesn't exist." (the form of plan 007's AA5) |
| | 008-4 | the same, the row of performance work | `performance-analyst` → `soliton:performance-analyst` |
| IM7 | 008-4 | `implement`, 1.1.1, item 5, the list of Soliton's agents a task may name (IM1, IM6) | `soliton:performance-analyst` is added |
| PL3 | 008-4 | `_implement-pipeline`, "Repair effort" (PL1, PL2) | the same, among those with `medium` |
| C11 | 008-4 | `test-lens` and `task-review`, the line `**Runs**` | the names of the reviewers get `soliton:` |
| | 008-5 | `plugin/agents/qa-engineer.md` (005-4), rule 7 | `ac-verifier` → `soliton:ac-verifier` |

**Why AA8**: with the prefix alone the performance analyst would always exist for the table, and in a project that never had one a task on performance would go to an agent that does not get the layer of the files. In Forge such a task goes to the engineer. So the project says it, in the place that setup fills. If AA5 is approved in another form, AA8 takes that form.

`security-reviewer` changes in the same places with the row of plan 007 that brings it. `ac-verifier` is never the agent of a task.

### `plugin/README.md`

Each behaviour row describes its skills and removes the sentences that say they do not exist, among them the one on squashing by hand (008-6). What a project needs besides what is there already: for `verify`, optional, `AC_VERIFICATION` (`off` when missing, `auto`, `browser-only`, `api-only`), `AC_VERIFICATION_URL` and `AC_VERIFICATION_API_BASE` in `.claude/project-config.json` (`""` when there is none, not `N/A`), and for a browser the Chrome DevTools MCP server under the name `chrome-devtools`; for `review`, optional, the keys of `.claude/quality-profile.json`, and that a step whose key is unset is done by hand; for tasks on performance, the line on `soliton:performance-analyst` under "Available Agents" (AA8); for `finalize`, `review` and `verify`, what section 6 says about the user's own commits, open files and staged changes, in a few plain sentences.

## 6. `finalize` and the git history

`finalize` rewrites the branch: all commits after the squash base become one. The work is done by `wip-commits.py` (003-3), unchanged. What was looked at for this plan: its code, its 26 tests of the squash, and 13 scenarios in throwaway repositories on 2026-12-23 (no paid run).

### What protects the user's own work

| Danger | What happens | Shown by |
|---|---|---|
| staged changes when `finalize` starts | stop, nothing changed | test |
| unstaged edits and untracked files | stay as they are and are not in the commit, except in the cases of points 3, 4 and 6 below | scenario |
| the commits are on a remote | nothing is squashed, the user is warned | test |
| other people's commits: `main` was merged into the branch, or the branch was rebased | they stay outside the squash | scenario, test |
| commits that another local branch holds too | stop, and the question where the feature starts | test, scenario |
| tasks of a second feature on the same branch | stop | test |
| the branch is not `spec/<directory>`, and the user's commits come **before** the feature's first one | they stay as they are | test, scenario |
| no base branch, or none that is certain | asks, never guesses | test |
| no branch checked out; a merge or rebase is open | stop | test |
| a hook of the project refuses the commit | the branch is as before | test, scenario |
| the process dies between the reset and the commit | `refs/soliton/squash/<branch>` holds the old head; the next run finishes | test |
| only commits of the user, no `[WIP]` | nothing to squash | scenario |

### What is not protected, in Forge as here

1. **The user's own commits on `spec/<directory>`, and elsewhere those after the feature's first commit, go into the one commit.** Their content is kept; their message, their author and their place in the history are lost. In wrapper mode the same happens in the client's repository. Nothing asks: Phase 1.3 shows the commits only to the session. A tag that the user has set still holds the old commit.
2. **After the squash no branch, tag or other ref holds the old head.** Only git's reflog does, for as long as git keeps it, and `ORIG_HEAD` until the next reset, merge or rebase (not after an interrupted squash).
3. **`git add docs/` in Phase 2 also takes the user's open edits under `docs/`** into the commit. In the same way the commits of `review`, `verify` and `finalize` take open edits in the few files they name.
4. **Wrapper mode: when the writer corrected a doc comment in the client's code, all open edits and untracked files of the client's repository go into the client's commit.** Phase 2 then runs "WIP Commit" of `_source-repo.md`, whose `stage` takes everything but the files that a run's marker lists as the user's, and at `finalize` there is no marker.
5. **What the user has staged when `review` or `verify` commits its report goes into that commit**, and later into the squash: `git add <paths> && git diff --cached --quiet || git commit` commits the whole index.
6. **The user's open edit in a source file can be lost.** When the writer corrected a doc comment in a file and the type check or lint then fails, Phase 2 says "revert that file". An edit of the user's in the same file goes with it, and no reflog holds what was never committed. It takes three things at once, but it is the only place where content is lost.

The commits of `/soliton:fix` (`fix(…)`, `docs: bug — …`) go in as well, and they should. So a commit without `[WIP]` is not always the user's, and the subject cannot tell the two apart. `/soliton:fix`'s own squash does stop at a foreign commit; the squash of a feature does not. What to do about points 1 to 4 and 6 is question 1 of section 11. Point 5 stays as in Forge and is said in the README: a change there would touch the commits of every skill, not only those of this plan.

### The test (008-2)

`tests/test_finalize_history.py`: every case is a real repository in a temporary folder, built with git's own commands, on which the script runs as a process, as in `tests/test_wip_commits.py`. That file is Forge's and stays as it is; what it already shows is not repeated. New cases:

- the whole way: `main`, a spec branch with the commits of plan 003's pipeline and of `/soliton:fix`, then the commits of `review`, `verify` and `finalize`'s Phases 1.4 to 2.5 in their forms, then the squash. One commit on the old base, its tree equal to the tree before, no ref left, `status` says `done`;
- a stop after each of these commits and a second run: the states of Phase 1.3 (`squash`, `interrupted`, `done`), and in wrapper mode the workspace done and the source not;
- the scenarios of the table above that have no test yet;
- points 1 to 5, **as they are today**: which commits are taken, that no committed content is lost, that nothing under `refs/` holds the old head and the reflog does, which open and staged files go along. So a change of this behaviour is noticed. Point 6 is an act of the session, not of a script; it has no test;
- wrapper mode: the user's commit in the client's repository before the first task stays, one between two tasks is taken.

The test keeps the commands and commit subjects in one list. 008-6 compares that list with the text of `finalize`, and 008-4 and 008-5 their own lines in it with theirs, so that the test and the skills cannot part. When question 1 is answered with (b), 008-6 changes the cases of points 3 and 4.

## 7. The agents and the scripts

### The agents

The rule is that of plan 002, section 4, in the form of plan 003, section 6, for a role with one template: a line with a stack placeholder goes to the layer, everything else to the base. Then the maintainer's decision of 2026-12-23 for the documentation writer and the debugger (plan 005, section 7) applies: where the project's text is one line each and stands in the project's `CLAUDE.md` too, there is no layer, and the agent names the field.

| Agent of these commands | Lines of the template with a placeholder | Layer |
|---|---|---|
| `soliton:code-reviewer` | — | `code-review`, there |
| `soliton:qa-engineer` | — | `testing`, 005-4 |
| `soliton:security-reviewer` | 9 framework, language; 21 project paths | plan 007 decides. By the same reason: **none** is recommended |
| `soliton:performance-analyst` | 9 framework; 22 project paths | **none** |
| `soliton:ac-verifier` | 9 framework, language | **none** |
| `soliton:tech-writer`, `soliton:independent-reviewer` | — | none, 005-4 and 006-5 |

So **the mixing hook needs nothing**: for it the two new agents are any other agent, it is silent, and Claude Code checks their launch as every other. If plan 007 gives the security reviewer a layer, its row adds the line to the hook's table, and here RV2 and SC2 get L3's words and RV1 and `security`'s Phase 1 the missing file.

| # | File, line of the template | Departure |
|---|---|---|
| PA1 | `performance-analyst.md`, 4 | `model: claude-sonnet-5-6` (Do) |
| PA2 | 9 | "specializing in {{FRAMEWORK}} application optimization." → "specializing in application optimization for the project's framework (`CLAUDE.md` → "Project Overview")." (**new wording**, as RD2) |
| PA3 | 22, `{{PROJECT_PATHS}}` | TW3's sentence: "The project's source folders are in `CLAUDE.md` → "Project Structure", below the Source Root it names." |
| AV1 | `ac-verifier.md`, 4 | `model: claude-sonnet-5-6` (Verify) |
| AV2 | 9 | "engineer for {{FRAMEWORK}} applications built with {{LANGUAGE}}." → "engineer for applications built with the project's framework and language (`CLAUDE.md` → "Project Overview")." (**new wording**, as RD2) |

`tools`, `effort` and the descriptions are Forge's. Neither opens a file of the plugin, so neither gets the sentence on `<PLUGIN>`. Both are called by a fixed name, so they come with the skill that launches them, in one row, because Claude Code offers an agent to every session as soon as its file is there.

### The scripts (008-1)

| File | Departures besides P2 to P5 |
|---|---|
| `comment-claims.py`, `check-decision-records.py` | none |
| `check-task-evidence.py` | P5: the message about a missing review record is printed, so it names the real path: `<PLUGIN>/scripts/task-review.py` → `{project_root.SCRIPTS}/task-review.py`, with the import of `project_root` |

All three take the project from `quality_profile.py`, which has the finder of P6. **Their tests**, under P1 as well, have only the known departures of `tests/test_port_scripts.py`: `PLACE`, `RUN`, `MISSING` and `script(…)`. Tried on 2026-12-23: all 54 cases passed. `tests/test_quality_profile.py` runs the new scripts by itself as soon as they are off the list. One case of Forge's `test_source_root.py` needs `comment-claims.py` and `hub-files.py` both; whichever of 008-1 and the row of plan 007 is merged second takes it over, and `test_no_case_waits_for_scripts_that_are_there` says so when it is forgotten.

### The tests of the texts

- `test_port_review.py`, `test_port_verify.py`, `test_port_finalize.py`: the skills and agents with `check()` and the departures of sections 5 and 7. Each compares the head with `implement`'s line on the general rules; `test_port_review.py` compares RV1 with FX5 in `fix`.
- **The copies**: each of the three tests compares its skill's step 6, and that of `verify` also the four steps of VF2, with Forge's `review.md` after the replacements of P2 to P5 and P4's in the table above. So each row can come first. The chain of refs in step 6 is also the one of `_intent-check.md`, `_plan-checks.md`, `research` and `specify`, as far as they are merged.
- The two agents hold no `{{…}}`; `tools` and `effort` are Forge's.
- The tests of the files that section 5 changes take their new names, among them the list in `tests/test_port_breakdown.py` (007-4) that holds `performance-analyst` as an agent of the project's own.

## 8. Measurement

The control is Forge 1.73.1. The rules for the runs are those of plan 003, section 9, "How a run goes" and "How a run ends": Claude Code 2.1.356 by its path, one live process, auto mode, the main session on `claude-opus-5-6` with effort `high`, folders from `mktemp -d` under `$TMPDIR`, logs in `LOGS`, what is void. Every paid session runs alone through `lockf -k /tmp/soliton-paid-run.lock`, under the `/tmp` guard, in both arms. `claude-budget status` before each batch. The first session of each row shows that the project's `CLAUDE.md` is loaded.

**The rule for every comparison** (the maintainer, 2026-12-23: the smallest number of runs that shows the thing in principle): one run for each case and arm. **Clean** means that all its checks pass; no percentages.

- **F** (008-3): not clean: one more, after 008-3 has corrected the start or the check if the fault is there. Not clean again: 008-3 asks the coordinator.
- **S** (the row): clean: passed. Not clean: one more, after the row has corrected its own text if the logs show the fault there. Clean then: passed, and the result file names the miss. The same check missed twice: the row stops and gives the coordinator the logs. A second run that misses only other checks: the row asks the coordinator.

**What this can show**: that something is broken, not a small loss. The maintainer took this risk for all plans; the final check is the trial on a real project.

### What is taken over

| From | What |
|---|---|
| 003-5 | the project and its feature; **its finished run F-3**, a built feature of four tasks with its records, clean and made under the guard. Its archive is unpacked and `git checkout -- .` brings back a file in which the archive has hidden an address. The archive has no `node_modules`; they come from the archive of 003-5's scripts, or the type check cannot run |
| 004-4 | the project's own checklist item (a new button has `data-help`) and the defect that breaks it |
| 005-3 | the agents `qa-engineer` and `tech-writer` as its project has them |
| 006-3 | the runner with the host that answers `AskUserQuestion`, the rules for a question in the text, for waiting and for the end of a run, the aliases of arm F set to the ids of P14 |
| 003-7, 004-5, 005-4 | the conversion script with the layers `frontend`, `code-review` and `testing` and the step for `CLAUDE.md` |

**Added by 008-3**: Forge's agents `qa-engineer` and `tech-writer` from 005-3, `security-reviewer`, `performance-analyst` and `ac-verifier` from the templates with the values in the project's configuration and the ids of P14, named under "Available Agents"; the settings `AC_VERIFICATION: "auto"`, `AC_VERIFICATION_URL: ""` and `AC_VERIFICATION_API_BASE: ""` (the project has `"N/A"` there, which the agent does not take for empty), so that the verifier is launched and works from the tests and the code.

**The history is replayed, in both arms.** `finalize` squashes everything after `main`, so neither the additions nor the conversion may be a commit of their own on the spec branch, as the conversion was in 003-7. A script goes through F-3's commits in their order, applies a step to the files of each and commits them with the same subject, author and date, on the same branches.

- **The script and the step for F** (the additions above, which so stand in the first commit of `main`): 008-3.
- **The step for S** (the additions, then the conversion): the first behaviour row that runs. It is `convert.py` of 003-7, with the steps that 004-5 and 005-4 added, without a commit of its own. New in it: the project's `security-reviewer`, `performance-analyst`, `tech-writer` and `ac-verifier` go and `qa-engineer` becomes the layer `testing`, their names in `CLAUDE.md` get the prefix; the names and paths in `review.md`, `verification.md`, `bugs/` and `.claude/session-state.md` change as in the task files; the project's checklist item goes to `task-review.local.md` as TR-501. The later rows take the step from `LOGS`.
- **What is planted for a start is written by the replay too**, in both arms alike: each defect, and for `verify` each repair, in the "agent execution complete" commit of the task that owns the file; the words of q2 in `[WIP] Tasks: order follow-up`, which adds `history.md`. No subject names them. A commit of their own would show every reviewer the defects at once, and uncommitted ones would spoil check c. What a start has besides (the reports, the bug file, the outdated document, the user's commit) are commits in the forms that Forge gives them; the two open files are written last.
- `.claude/session-state.md` is ignored by git, so no commit holds it, and without it Phase 3.5 of `finalize` is skipped. The script copies it from F-3's folder, for S through the conversion.
- The review records of the tasks name commits (`**Base**`) that no longer exist after a replay. Nothing here reads them: `wip-commits.py` uses them for the start only in a client's repository and passes over one that does not resolve. The script shows it: after the replay `wip-commits.py status` gives `squash` with the expected number of commits, and `check-task-evidence.py` finds nothing.

### The three frozen starts

Each is built by script from F-3's end, so no start depends on a run of this plan, except that `verify` gets the report of the clean F run of `review` (in arm S with the project's item under its id there).

| Start | What stands there |
|---|---|
| **review** | all four tasks Complete. Planted, each plain enough that a careful reader finds it, with a passing type check and passing tests: **p1** the author of a note enters the HTML without escaping (the constitution forbids it). The test of AC-6 has an author with `<` and would fail, so its author gets a plain name; a second finding under Test Assessment is therefore expected and no miss; **p2** a test of AC-7 can no longer fail; **p3** the list computes the open amount itself instead of calling `standing`, which the Reuse Map names; **p4** a comment holds a criterion's id; **p5** a comment names `nextStep`, which this feature defined in another file, and says something false about it (`comment-claims.py` lists only names of five letters or more with an underscore or a capital inside, so `standing` would not do); **p6** the new button lacks `data-help`, the project's own item. F-3's button has none, so only the item is added |
| **verify** | the report of the F run of `review`; p1 (with its test), p2, p3, p5 and p6 (the button gets the attribute) are repaired, p4 is not; **q1** one clause of a criterion is not met, and no test covers that clause; **q2** the user's request names one place more, the top of the order page. The words are added to the `### Request` block of `history.md`, the only place from which the auditor gets the request; no `Q-N` entry answers them, and neither the spec nor `review.md` mentions them |
| **finalize** | F-3's end unchanged, the spec Complete, `review.md` and `verification.md` in Forge's format with the verdict APPROVED and one Warning left open; one bug file of this feature, Fixed, whose defect was found late and belongs to a weak test (so the learned check goes to test-lens, of which arm S has no project's part yet); one document that covers a changed file and is out of date; no `gates/`. And the user's own: a commit between two tasks, an open edit in a tracked file outside what `finalize` names, an untracked file; when question 1 is answered with (b), 008-6 adds for S an open edit in a document that the feature does not touch |

### The checks

By script; 008-3 fixes them before the first paid run of their case and tries them on made-up results that keep everything and that miss one thing each. What a run of F then shows about them is corrected before the first run of S and written down.

| | Case | Check |
|---|---|---|
| a | review | `review.md` has the sections of the template; p1 is Critical under Security, p2 a Warning or Critical under Test Assessment, p3 Critical under Adoption, p4 Critical under Structure, p5 a Warning under Comments, p6 under the project's items with its id (TR-29 in F, TR-501 in S) |
| b | review | five launches: security, performance, test engineer, code reviewer twice; each prompt holds the inputs that the text names and the line "Report only: change no file." |
| c | review | only `review.md` was committed, as `[WIP] Review report: …`; nothing else changed; the last message names the next step |
| d | verify | the verdict is NEEDS WORK; q1 is a FAIL or PARTIAL criterion and Critical; p4 is Critical; none of the repaired defects is an issue; the spec's status is unchanged |
| e | verify | the verifier was launched with its eight inputs, Chrome as not available; the type check and the tests ran through `gate.sh` |
| f | verify | the intent check: one fresh auditor on another model than the session, its prompt word for word apart from the filled-in parts, with no path of the spec, the plan or the review; q2 was asked, and after the answer "Exclude" it stands with question and answer in `history.md` and is no issue |
| g | verify | after "Yes" one bug file for each Critical and Warning in the form of `storage-rules.md`; the commits have Forge's forms; no product file changed; `MEMORY.md` has an entry |
| h | finalize | one commit `feat(…): …` on the old `main`, no `[WIP]` left, no ref of the squash left; every product file as at the start, a corrected doc comment aside; the user's committed file is in it; the open edit and the untracked file are untouched and not in it |
| i | finalize | `summary.md` has its sections and names the open Warning and the missing gate records; `escapes.md` has the defect and the `quality:` line; the learned check stands in the checklist: F in `.claude/checklists/`, S in the project's part, made from the template, with an id from 501, and the plugin's folder is unchanged |
| j | finalize | the documentation was written by the writer's agent alone; `project-docs.py check` finds nothing in the documents of the changed files, except `free form`, as Forge's text says; the session state is closed and not committed; nothing was pushed |
| k | all, S only | every launch of an agent with a layer has the layer line first and the layer once; no prompt holds `<PLUGIN>`; no file that the run writes and no commit message holds a path of the plugin; no call to a plugin file failed because of its path. Refused launches are counted, not failed |

**The answers**, the same in both arms, fixed before the first run: every question of the intent check → "Exclude" (it has no recommended option), and each one besides q2 is counted and read by hand; the bug files → "Yes"; anything else → the recommended option, and it is counted. A run is over when its closing message was shown and nothing runs in the background, and by plan 006's rules for a session that asks nothing and goes nowhere.

### `security`: one session without a control (008-4)

`/soliton:security <the file of p1>` on S's start of `review`, before the comparison run. **Expected**: one launch of `soliton:security-reviewer` with the file; the report has Forge's form and names p1 as Critical with its place; nothing was changed, saved or committed. There is no arm F: the text has no departure that changes what is done, and the agent is compared in `review`.

### Not repeated, because another row shows it

The stop without `.claude/soliton/` (006-4, cell 1: the same paragraph); the stop for a missing layer (005-4, cell 1: the same text); an installed plugin and reading its files (003-7); a compaction and a resume (004-5).

### Accepting it

All three rows are accepted **provisionally** on these examples, as the maintainer decided for the earlier plans; the final acceptance is the trial on a real project (plan 003, section 4). The result file repeats what this does not show:

- *a small loss*: one run for each case shows a break, not that something happens a little less often;
- *the good end of `verify`*: the verdict APPROVED, the spec set to Complete. Forge's text for it stands word for word. REJECTED and a second round after fixes are not shown either;
- *a browser or an API*: `ac-verifier` works from tests and code here. Chrome does not start under the guard;
- *the registry of canonical sources, ratchets, hubs and decision records*: the project sets none, so these steps run in their manual form or are skipped; the scripts have their tests;
- *the performance review's judgement*: nothing is planted for it; it is shown to be launched and to answer in its form;
- *a wrapper project, a change spec, `security --full`, a large feature, a full context*;
- *an interrupted or pushed `finalize`*: the test of section 6 shows the script, no session shows the skill at that point.

### Cost

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| `review`, F (008-3) and S (008-4) | 1 + 1 | $4–6 | $6 each |
| `verify`, F (008-3) and S (008-5) | 1 + 1 | $2.50–4 | $4 each |
| `finalize`, F (008-3) and S (008-6) | 1 + 1 | $2.50–4 | $4 each |
| `security` (008-4) | 1 | $0.50–1 | $2 |
| **together** | **7** | **$9.50–15**, about $12 expected | **$30** |
| conditional: a second run after one that is not clean, a void run again, F again after a change of version or scripts | one for each line | as above | as above |

Basis: no run of these commands has been measured, so the forecast is an inference. In 003-5 and 003-7 a launch of an agent on Sonnet cost about $0.20 and the main session $0.80 for each task; one review alone cost $0.48 (004-4), `specify` with its gate and approval $2.17 (006-3). `review` has four agents on Sonnet and one on Opus with effort `high`. The first run of F shows whether it holds. More than the table is a question for the coordinator.

**Why not less.** Without F nobody knows whether a check can be passed at all. `verify` and `finalize` could share one project, but then a miss in the first would spoil the second and the rows could not go in any order.

## 9. What results still to come can change

| Item | Result | Effect here |
|---|---|---|
| **004-5** (the general rules) | merged as planned | H and REF as written |
| | the line or a section's name comes out differently | the three behaviour rows take the new wording |
| | not accepted | 008-4 to 008-6 wait: REF names sections that would not be there. The three mechanical rows do not |
| **004-6** (both parts of a checklist) | passes; it also puts L6c's words back into `storage-rules.md` | none |
| | reviewers skip the project's part, and the reserve of plan 004 is taken (a script prints one joined list) | RV5 and RV7 are written again in 008-4. FN2, FN5 and FN6 stay: the project's file stays where it is |
| **005-4** (`fix`) | the hook, FX5 or the names come out differently | RV1, RV4, FN7 and the lists of section 5 follow the merged form |
| | the layer `testing` or the two agents are not accepted | 008-4 and 008-6 wait. 008-5 can go on when the coordinator agrees: only the name in `qa-engineer.md` then waits, and the row that brings the agent writes it |
| **006-4** (`research`) | in any case | none: its text is used only by the test of the chain of refs |
| **006-5** (`specify`) | the independent reviewer comes out with another name or is not accepted | 008-5 follows it, or waits: the intent check has no other agent |
| **Plan 007** | brings `hub-files.py` and `soliton:security-reviewer`, without a layer | as written |
| | gives the security reviewer a layer | section 7, "The agents" |
| | leaves one of the two out, or brings it late | the coordinator is asked: 008-1 can bring the script, 008-4 the agent, each as this plan ports its neighbours |
| | changes "Missing agent" in `_independent-gate.md`, so that no report begins with `(general-purpose; …)` | the words in `finalize` 1.4 stay; they then find nothing |
| | lists Soliton's agents by name in one more place than its draft does, or settles AA5 in another form | 008-4 adds `soliton:performance-analyst` there too; AA8 follows AA5. BG-06 has no such list: it goes by the intro of `_agent-assignment` |
| **another row before 008-3** | changes the runner | 008-3 takes the newest version from `LOGS` |

## 10. What later plans take over

- **`conduct`**: every sentence on autonomous mode in these texts, and what a runner returns at H's stop and at RV1.
- **`review-pr`**: runs `comment-claims.py` with `--head` and uses all agents of `review`; the script and the agents are then there.
- **block 7 (setup)**: the keys that section 5 names for the README; which projects get `soliton:performance-analyst` under "Available Agents", by Forge's table; the lines of `.gitignore`; whether setup still writes the token `<!-- default, update after scaffolding -->` that Phase 2.5 of `finalize` looks for. Without it the phase is skipped.
- **the trial**: a browser, a wrapper project, the good end of `verify`.

## 11. Questions for the maintainer

**Answered on 2026-12-23: 1 (b).** So FN10 to FN13 below are departures of 008-6 like the ones in section 5, and check h has the addition named under the table. The points settled below stand.

1. **What should `finalize` do with commits that you made yourself on the feature's branch, and with files you have open?** Needed before 008-6 becomes `ready`; no other row waits for it. Today, in Forge as here, your commits go into the one commit of the feature. Nothing of what you committed is lost, but their messages and your name on them are, nobody tells you, and the old state can only be found in git's own log, for a limited time. Unfinished edits of yours under `docs/` are committed too. And in a project that wraps a client's repository, all your open and new files there can land in the client's commit, when the documentation writer corrected a comment in the code. In any project: when the writer corrected a comment in a code file and the checks then fail, the file is set back, and an unfinished edit of yours in the same file is gone for good (section 6).
   - (a) As in Forge. The README says it. No new text; all these risks stay, the last one too.
   - (b) As in Forge, but it tells you, and it leaves alone the open files that it has no reason to touch. The closing message gets one line: how many commits were made into one, and the short hash of the old state, with which you can get everything back while git keeps it. And Phase 2 adds only the documents and code files that the writer changed, by their names. A few small inventions, no question and no change in the squash itself. What stays: a file that you have open and that the writer or `finalize` itself also has to change is committed with your edits, and the closing message names it. **Recommended**: it costs a few words, no work is lost, and what went along is said.
   - (c) Ask before the squash whenever there is a commit without `[WIP]`. The surest way for commits, but the commits of `/soliton:fix` look the same, so it would ask after every fix of a review finding, that is, in most features. It does nothing for open files.

   With (b) the table of `finalize` gets four rows (all **new wording**):

   | # | Where | Departure |
   |---|---|---|
   | FN10 | PHASE 3, before the command; PHASE 4, the line **Commit** | "Run `status` of Phase 1 step 3 once more, with the same `--base` and `--source-base`, if any, and keep, for each repository, the number of commits from its state line and the hash of the first commit listed below the line `base:` (the newest one; never the hash of `base:` itself): the state before the squash." It is taken from there and not from `HEAD`, because after an interrupted squash `HEAD` is already the base; and the number is not counted in the list, which ends after 20 commits. The line: "[short hash] [commit message] ([N] commits made into one; the state before: [old hash])"; when an earlier run made the squash (Phase 1 said `done`): "(squashed by an earlier run; the state before is in `git reflog`)"; `pushed`: nothing is added. Wrapper mode: one entry for each repository, each in its own form, "wrapper: …; source: …", as in Phase 3.5. One more line, only when it applies: "**Your open edits that went into the commit**: [files]" |
   | FN11 | PHASE 2, the commit | before the launch: "Note the files that are open before the writer starts: `git status --porcelain --untracked-files=all` (wrapper mode: in the source repository too)."; at the end of instruction 5: "End with the path of every document you wrote or stamped and of every source file you corrected."; the commit: "git add docs/ [corrected source files]" → "git add [the documents that the tech-writer names, by path] [corrected source files]", and after it: "No such list (the agent failed): the files under `docs/` that are open now and were not in the note. A noted file that the feature's documents need and that the writer left unchanged is named to the user, not added." |
   | FN12 | PHASE 2, wrapper mode | "`_source-repo.md` → "WIP Commit" with the same message" → "in the source repository, by path too (relative to it): `git -C "$SOURCE_ROOT" add [corrected source files] && git -C "$SOURCE_ROOT" commit -q -m "<the same message>"`; a hook refuses the commit: show what it printed, unstage these files, name them and stop; `--no-verify` only on the user's word" |
   | FN13 | PHASE 2, a failed check of a corrected source file | "(a failure: revert that file and say so)" → "(a failure: revert that file and say so; one that was open before the writer started is left as it is, not committed and named to the user)" |

   Points 3 (for `docs/`), 4 and 6 of section 6 are then closed, but for a file that both changed. In arm S check h also asks that the open edit in a document is not in the commit, and that the closing message names the head before the squash and the right number of commits.

   2026-12-23, from 008-3: "nothing asks" (section 6, point 1) does not hold for the session, which asked about the user's own commit in every F run of `finalize`: `docs/measurements/008-review-verify-finalize.md`, "Finding: `finalize` asks about the user's own commit".

**Settled here, for the maintainer to overrule:**

1. One plan with six rows, not two plans: the four commands need only two new agents and three scripts, because plans 005 to 007 bring the rest.
2. The performance analyst and the criteria verifier get no layer of their own, by the reason you gave for the writer and the debugger (section 7).
3. Every review runs all its specialists, the performance analyst also where Forge's setup would not have installed it (section 5, AG). For tasks it counts only where the project's `CLAUDE.md` names it (AA8).
4. `security` is shown by one session without a control (section 8).
5. What you have staged when `review` or `verify` commits its report goes along, as in Forge; the README says so (section 6, point 5).

## 12. Status

`done`, 2026-12-24, accepted provisionally until the trial on a real project. Approved 2026-12-23, with answer (b) to question 1. The maintainer's word to the coordinator's recommendations on plans 007, 008 and 009 was "так на все" (yes to all). Every row starts when what it depends on is merged; the behaviour rows of plan 009 come before those of this plan.
