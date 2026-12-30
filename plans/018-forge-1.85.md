# Plan 018: from Forge 1.81.2 to 1.88.0

Forge has gone from 1.81.2 to 1.85.0, and most of it is one thing: a light path that takes a task from the request to the close in one session. The maintainer's order of 2026-12-28: port now, straight to 1.85.0, everything as Forge has it, first what pays most. The aim of the harness stays a senior's quality for reasonable time and money, not a system that catches everything. Forge 1.86.0 came out the same day; by his second order rows 018-1 to 018-4 stay on 1.85.0 and only the last row, 018-5, goes further. 1.86.1, 1.87.0 and 1.88.0 followed within a day; by the maintainer's word of 2026-12-30 018-5 takes 1.88.0, that is all four together, with one snapshot. Written against `main` at `35fbf96`, the text of 018-5 at `a3d8096`, its part on 1.86.1 to 1.88.0 at `eaf0caa`. Nothing under `plugin/` changes with this plan.

**The rules are those of plan 003, section 5, P1 to P15**, and are not repeated. The ids of earlier departures keep their meaning. **F** is Forge, **S** is Soliton. An **entry** is a point of Forge's changelog, written as release and id: `1.82.0 A1` is the first point under "Added". The letters: A Added, C Changed, F Fixed, E For existing projects; in 1.83.0 D the changed default, Q questions, B business rules, T test code, P pull requests; in 1.84.0 W the words, S where a rule stands.

**In scope**: every change of 1.82.0 to 1.85.0 (rows 018-1 to 018-4) and of 1.86.0 to 1.88.0 (row 018-5). Where a section speaks of both, the part on 018-5 names it. **Not in scope**: a release of Forge after 1.88.0.

## 1. Goal

Whoever names a task in words gets it done in one session: Soliton reads the code, forms the task with the user, shows a one-page plan, writes no code before the yes, reviews the whole change once and closes only with evidence. The full path stays for very large work and for whoever wants it. Agents that write or review code start with the project's own rules for their files. A business rule is confirmed by the user word for word, stands in the document of its area, and is compared at the close. Tests go where a break would lose something, and the independent review comes before the pull request opens.

With 018-5 a fix, too, closes only with its code review and its checks, or with the reason in the report; long work is no longer stopped for the context where Claude Code compacts by itself; and in autonomous mode a push guard that cannot check lets nothing through. A hook that does not work says so. The independent review also looks for bugs, knows what the user has already answered, and blocks only for a proven defect. A light task is no longer blamed for what was there before, closes only when each finding of its review has an outcome, and says so when nothing limits its size.

## 2. Source

F at tag `v1.85.0` (commit `ae5851c641fac0521ed0a5987d90a8fecf3c13f1`), as `reference/forge-1.85.0/` from row 018-1 on: 237 files, about 4.4 MB. `git diff v1.81.2..v1.85.0` changes 173 files (+14,961, −2,217), 55 of them new, none deleted; 108 lie under `.claude/` and `scripts/`. Section 5 has all of them. Read through git; the versions between matter only for the changelog.

**A dry port** (every port test of S run in a throwaway copy with 1.85.0 under it, nothing committed) gave the size:

- 134 files are checked against F. 52 stay as they are, 82 change, with 3,077 new lines. Setup, the base engineer and the general rules are cut from F's text in pieces and come on top.
- New for S are 8 step files, 2 skills, 2 agents (one of them in two models), 4 hook files and 6 scripts, with their tests.
- In 42 of the 82 every departure still fits. In the others most breaks have one cause: F's general rules have moved from `CLAUDE.md` to `.claude/rules/forge.md`, and every reference to them changed (V1).
- F's scripts were run on throwaway repositories in wrapper form, from the plan to the squash of both repositories. Section 6 has what does not work there.

**For 018-5**: F at tag `v1.88.0` (commit `546b2159dcc1a26227465cf1110f0609447444c8`), as `reference/forge-1.88.0/`: 247 files, about 4.5 MB. `git diff v1.85.0..v1.88.0` changes 94 files (+4,198, −962), 10 of them new, none deleted; 53 lie under `.claude/` and `scripts/`. 71 are ported (+3,554, −810; 2,121 of the new lines are tests). 1.86.0 (`c06ffd2`) changes 54 of the 94, 1.86.1 (`a4be789`) and 1.87.0 (`c81332f`) together 29, 1.88.0 57; many files are changed more than once, and each is ported once, from 1.88.0. Read through git, as above, each release by itself.

- S's departures of `eaf0caa` were laid over 1.88.0, in the 55 files that a test compares and that stand on 1.85.0 already (`quality_profile.py` and setup wait for 018-3, `conduct` and `_autonomous-mode` for 018-4). 29 in 18 files do not fit:
  - by 1.86.0 eight: `context-guard.py`, `push-guard.py`, `light-step.py`, and the tests of the two hooks;
  - by 1.86.1 ten: `conductor-start.py`, `rules-check.py`, `context-guard.py`, and four tests of hook entries (`test_conductor_start`, `test_context_guard`, `test_nested_wait_guard`, `test_rules_inject`);
  - by 1.87.0 none;
  - by 1.88.0 eleven: `_review-after-pr`, `_review-pr-config`, `review-pr`, `light-step.py`, and the tests of `light-step.py` (two), `pr-tree.py`, `spec-cost.py` and `gate.sh`.
- New for S from 1.86.1 to 1.88.0 are two scripts with their tests, `run-hook.sh` and `review-request.py`, one step file, `_review-pr-verdict`, and one test that runs the commands of a text, `test_review_after_pr.py`. F's own tests of these were run on F's files and are green. `run-hook.sh` was tried in S's form with S's hooks of today (section 6, g).
- New for S from 1.86.0 are one small script with its test, and the test of the close of a fix. F's own test of it (49 cases, 21 of them in wrapper form) was run and is green.
- `push-guard.py` of 1.86.0 was run with S's departures and with the hook entry of V15 in a throwaway workspace; section 6 (f) has the cases.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 018-1 | The snapshot, the tests on the new version, the scripts and hooks that no present text contradicts | mechanical | — | claude-opus-5-6 / medium | merged |
| 018-2 | The light path as the normal way, with all it shares with building, fixing, reviewing and closing, and the division of what is too large; the project's rules reach the agents; the general rules | behaviour | 018-1 | claude-opus-5-6 / high | merged |
| 018-3 | The project's ground: constitution and `applies-to`, documents, setup with `AGENTS.md` and safer settings; `evaluate`, `audit`, `security` | behaviour | 018-2 | claude-opus-5-6 / high | merged |
| 018-4 | The full path: `research`, `specify`, `plan`, `breakdown`, `conduct`, their gates and scripts | behaviour | 018-3 | claude-opus-5-6 / high | merged |
| 018-5 | Forge 1.88.0, that is 1.86.0, 1.86.1, 1.87.0 and 1.88.0 together: the close of a fix asks for its review and its checks; no stop for the context where Claude Code compacts by itself, and a light task without a compaction window says so; a push guard that fails refuses, any other hook that fails says so; the hand-back guard keeps its watch over agents (V18); `review-pr` looks for bugs, checks its findings, blocks only for a proven defect and knows the user's answers; growth is held against the change itself | behaviour | 018-4 | claude-opus-5-6 / high | merged |

- **The order is the maintainer's**, with one shift. The business rules cannot come after the light path: the light plan, `fix`, the close, `_writing.md` and `_project-docs.md` of 1.85.0 already hold them. So 018-2 brings the confirmed words, their place and the check at the close; 018-3 brings the documents and the constitution around them.
- **018-2 is the largest row and is not cut.** `light` works through step files that `fix`, `implement`, `review`, `verify` and `finalize` share, and nearly all of them changed: the final review, the tests, the fix runs, the documents, the wording, the source repository. `review` has given its body to `_final-review.md`, which `verify` and `review-pr` read; the implementer's rules have new numbers, which `fix` and `implement` quote; `fix` builds no change specs any more and sends them to `light`; the door, the forming of the task and "Feature Size" hand very large work to `decompose` by its new rules. Any cut through this leaves a skill that contradicts its step file. The worker takes it in two steps, each with a commit and an independent review of its own: first the shared files and the skills that exist, then `light`, the door, `decompose`, the general rules and the hooks.
- **Only 018-1 is mechanical.** All else changes what a session does, so the rows run one after another. Nothing else could run beside them without writing `port_rules.py`, the README or the same skills.
- **018-5** brings 1.86.0 to 1.88.0 whole, in one row with one snapshot (the maintainer, 2026-12-30). The text gets three independent reviews: the hooks, the context and the close of a fix; `review-pr` with its step files and scripts; the light path, the final review and the ratchets. The commit is one, because the tests compare with one snapshot. Until then no row reshapes `nested-wait-guard.py`, `push-guard.py`, `context-guard.py` or the report of `fix` beyond F's 1.85.0 text: 1.86.0 changes all four (section 6, f).
- **1.86.0 to 1.88.0 change nothing that 018-1 to 018-4 have to do.** Some of their text is written twice, above all, from 018-2, `context-guard.py`, the entries in `hooks.json`, `review-pr` with its step files, `light` and `_final-review`, and the README on the context; that is the price of the order, and it is small.
- **Version**: no row raises it. An update reaches a project only when the maintainer raises it, after 018-5 (question 8).
- Skills, agents, step files, checklists and templates are instruction text and get the independent review of the worker role.

### What each row writes

Each also writes its tests, `plugin/README.md` for what the user sees, `CHANGELOG.md`, and, from 018-2 on, `docs/measurements/018-forge-1.85.md`.

| Row | Files |
|---|---|
| 018-1 | `reference/forge-1.85.0/` and `.sha256` **beside** 1.81.2, `reference/README.md`; `scripts/dev/check.sh`; `tests/port_rules.py`, `test_forge_versions.py`; `CLAUDE.md` ("Layout"), `README.md`, `docs/BRIEF.md`, `plans/README.md`. `plugin/scripts/`: `audit-gate.py`, `code-state.py`, `comment_lint.py`, `gate.sh`, `model-prices.json`, `pr-tree.py`, `project-docs.py`, `wip-commits.py`; new `agents-md.py`, `delivered-sizes.py`, `light-step.py`, `rule_text.py`, `rules-arrived.py`, `rules-for.py`. `plugin/hooks/`: `nested-wait-guard.py`, `task-review-guard.py`; new and not yet in `hooks.json`: `light_task.py`, `runner-guard.py`, `rules-inject.py`, `rules-check.py` |
| 018-2 | skills `light` (new), `fix`, `implement`, `review`, `verify`, `finalize`, `review-pr`, `report-bug`, `decompose`; the bridges of section 4 (V10); the line on the general rules in every skill that has it, and two references to the commit forms (V2). `lib/`: new `_door`, `_task-forming`, `_scout`, `_research-report`, `_light-plan`, `_light-close`, `_final-review`; `_agent-assignment`, `_code-review`, `_context-maintenance`, `_decompose-parts`, new `_decompose-tracker`, `_fix-change`, `_fix-docs`, `_fix-findings`, `_implement-pipeline`, `_multi-task-continuation`, `_project-docs`, `_recovery`, `_review-after-pr`, `_review-pr-config`, `_review-report`, `_second-pass`, `_serious-defect`, `_source-repo`, `_test-rules`, `_writing`, `storage-rules`, `_session-rules`, `_session-flow`, new `_session-state`. `task-review.md`, `test-lens.md`. `agents/`: new `scout`, `spec-reviewer`, `spec-reviewer-opus`; the three `phase-runner`, `code-reviewer`, `qa-engineer`, `security-reviewer`, `tech-writer`, `tech-writer-opus`. `hooks/`: `hooks.json`, `general-rules.py`, `mix-layer.py` (its table), `conductor-start.py`, `context-guard.py` |
| 018-3 | skills `constitute`, `onboard`, `refresh-docs`, `setup` (`SKILL.md`, `write.md`), `evaluate` (new), `audit` (with its report part), `security`. `lib/_docs-run`. All templates but `checklist.local.md`. `scripts/`: `check-enforcement-map.py`, `quality_profile.py` |
| 018-4 | skills `research`, `specify`, `plan`, `breakdown`, `conduct`. `lib/`: `_approval`, `_autonomous-mode`, `_independent-gate`, `_intent-check`, `_plan-checks`, `_plan-templates`, `_specify-checks`, and item 3a of `_writing` (section 4). `spec-gate.md`, `plan-gate.md`, `breakdown-gate.md`. `scripts/`: `check-breakdown.py`, `spec_lint.py`. Takes `reference/forge-1.81.2/` out |
| 018-5 | `reference/forge-1.88.0/` and `.sha256` **in the place of** 1.85.0, `reference/README.md`; `.claude/settings.json` (the folder in `claudeMdExcludes`); `scripts/dev/check.sh`; `tests/port_rules.py`, `test_forge_versions.py`, `test_mix_layer.py` (the registered hooks); `CLAUDE.md` ("Layout"), `README.md`, `docs/BRIEF.md`, `plans/README.md`. Skills `fix`, `implement`, `finalize`, `verify`, `light`, `review-pr`, `conduct`, `setup` (`SKILL.md`, `write.md`). `lib/`: `_autonomous-mode`, `_code-review`, `_context-maintenance`, `_final-review`, `_fix-docs`, `_fix-findings`, `_implement-pipeline`, `_light-close`, `_light-plan`, `_multi-task-continuation`, `_recovery`, `_review-after-pr`, `_review-pr-config`, `_review-report`, new `_review-pr-verdict`, `_source-repo`, `_test-rules`, `_session-rules`, `_session-flow`, `_session-state`. `task-review.md`. `agents/`: `code-reviewer`, `independent-reviewer-opus` (its description). `hooks/`: `hooks.json`, new `run-hook.sh`, `conductor-start.py`, `context-guard.py`, `push-guard.py`, `rules-check.py`, `rules-inject.py` (a comment), `task-review-guard.py`. `scripts/`: `code-state.py`, `comment-claims.py`, `gate.sh`, `light-step.py`, `pr-tree.py`, `project-docs.py`, `quality_profile.py`, `ratchet.py`, `spec-cost.py`, `task-review.py`, `wip-commits.py`; new `claude-version.sh`, `review-request.py` |

## 4. Between two rows

As in plan 017: **a file moves whole and once**, a text may name what a later row brings, and the name then stands in `THIS_PLAN` with its row.

- **The cut was looked for by script**: for every reference of the form "file → section", whether the section is there when one side is on 1.81.2 and the other on 1.85.0. Three groups hang together by it, and each lies in one row: `_fix-change` with `_fix-findings` and `_serious-defect`, `review` with `verify`, `_specify-checks` with `specify` and `_autonomous-mode`.
- **Where the content would contradict, a bridge** (V10): 018-2 gives a text that stays behind F's new words for that one place, as a departure from 1.81.2. The row that ports the file takes the bridge out.

| Text that stays behind | What it says, against 018-2 | Bridge | Gone with |
|---|---|---|---|
| `conduct`, "Merge" | a standalone project is reviewed after the pull request opens | F's new sentence: by `_review-after-pr.md`, before | 018-4 |
| `conduct` (the row of `fix`), `specify` (two places), `plan`, `breakdown`, `_specify-checks` ("Small Change") | `/soliton:fix specs/<directory>` builds a change spec | `/soliton:light specs/<directory>`; in `conduct` the user runs it, as F says there | 018-4 |
| `research` and `specify`, "Size Check"; the report's `**This part**` and `## Split` | the request is cut into a first part and a rest, by options that "Feature Size" no longer has | `research` loses its Size Check, as in F, and gets F's stop for a divided report or spec ("Existing spec"). `specify` gets the two answers of the new "Feature Size", divide or keep whole, its line `**Scope**`, and F's stop for a directory that is already divided | 018-4 |
| `conduct`, "Runner Outcomes", its list of what the conductor may load and write, and the next roadmap item under "Park and Continue" | it knows a split, not a division; it may not load `decompose`, nor write what that writes | F's line on a division; F's words in the list, `decompose` and `_task-forming.md` both, because `decompose` reads that file; F's "a `divided:` one: its parts" | 018-4 |
| `_autonomous-mode`, the two lines on `follow-ups` and the point `scope` | they know a split; `scope` names the Size Check of `research` | `follow-ups` holds older defects only; `scope` names "Feature Size" and `specify`, and F's `_task-forming.md` there comes with 018-4 | 018-4 |
| `_autonomous-mode`, "Rebase Runner", "Permission denied", the points `fix-scope` and `fix`, the 250k at a phase boundary (also in `conduct`) | the runner resolves conflicts in source files itself; a larger repair goes to `research`; the guard's old limit | F's words in these lines | 018-4 |
| `_intent-check`, "The Request Record" | does not know the light plan, to which `_serious-defect` and `_fix-change` send their reader | F's item on it | 018-4 |
| `research`, "Existing spec" and its commit; `conduct`, the `research` runner's **Branch** (named by the review of 018-2) | a light page stays `Open` when its task goes on on the full path, and the guards then refuse all code of the feature | F's sentence on the unfinished `light-plan.md`, with two additions: also in the directory of the branch when there is no ticket, and the **Status** changes with the commit of the report | 018-4 |
| `_specify-checks`, "Small Change", its skip line (the same review) | it offers a change spec to a task that came from the light path, which the door and `plan` then send to each other | not asked when the page says `Full path`; F has no such check any more | 018-4 |
| `_autonomous-mode`, the first paragraph and "Sources of Truth"; `_intent-check`, "A split" (the reviews of 018-2) | the main session conducts whenever the user asks for work; no `[confirmed]` rules among the sources; a split as something that still happens | F's words, the release by V13 | 018-4 |
| `setup` (the two delivery modes, the closing lines), `onboard` and `constitute` (closing lines) (the same review) | the first task goes to `research`, and the conductor takes every task | F's words: a named task, `/soliton:light`, the full path on request | 018-3 |
| setup, Question 7, "A Further Run" (no key: 200k) and the values in `write.md` | the guard stops at 170K for a 200k window, and setup asks which window | the question goes; F's sentence that only a 200k model needs a value | 018-3 |

  One bridge goes the other way: `_writing.md` leaves out item 3a of "Specs", the business rules of a spec, until 018-4. Before that `specify` does not show them to the user, and the close would mark words as confirmed that nobody has confirmed.

  A bridge changes no other line of its file. The worker of 018-2 looks once more for places of this kind before the review, with one question: what does a text that stays say about a file that moves?
- **`_autonomous-mode.md` has no line for the point `task`** until 018-4; `tests/test_autonomous_points.py` leaves the point out for that time. `research` takes over a light plan's request, task and answers from 018-2 on, by a bridge.
- **`spec_lint.py`, `check-breakdown.py`** answer in F's new words, which only the new `_approval.md`, `breakdown` and breakdown gate read, so they wait for 018-4. `quality_profile.py` names texts of 018-2 and 018-3 and goes with the last of them.
- **From 018-1 until 018-4 is merged `main` holds two versions side by side.** No feature is run from it in that time but the cells of section 9, and each cell uses only what its row or an earlier one has moved.

- **018-5 needs no bridge and no list**: every file that 1.86.0 to 1.88.0 change moves in that row, so `main` never holds 1.85.0 and 1.88.0 side by side.

## 5. Every change of 1.82.0 to 1.88.0

"none" means: S has no counterpart. The version line that ends each release is left out.

| Entry | What | Row |
|---|---|---|
| **1.82.0** A1 | the light path | 018-2 |
| A2 | one door for named work | 018-2: general rules, `_door`, `conductor-start.py` |
| A3 | the task is formed with the user | 018-2; `research` 018-4 |
| A4 | one scale, by product files | 018-2; `evaluate` 018-3 |
| A5 | `evaluate` | 018-3; its script 018-1 |
| A6 | the constitution's rules reach the agents | script and hook 018-1, switched on 018-2 (V3); `Applies to:` in a new constitution 018-3 |
| A7 | three agents of F's own | 018-2: `scout` and `spec-reviewer` new (V8), `runner` is S's `phase-runner` (V4); used by the gates and `conduct` 018-4 |
| A8 | library documentation once per task | 018-2; in a plan 018-4 |
| A9 | two new questions for reviewers | TR-31 018-2; PG-A19, PG-A20 018-4 |
| A10 | agents add nothing nobody needs | 018-2 |
| C1 | tests by what would be lost | 018-2; `plan`, `breakdown` 018-4 |
| C2 | `fix` by one cause, not five files; no new change specs | 018-2; `specify` 018-4 |
| C3 | `research`: the scout, the task, always a report | 018-4; the report's form 018-2 |
| C4 | `specify`, `plan` ask by the cost of a wrong choice | 018-4 |
| C5 | the user's own choice is no finding | 018-4 |
| C6 | too large work is divided or kept whole | 018-2; `research`, `specify` 018-4 |
| C7 | `decompose` started by the session; GitHub issues | 018-2; in a conductor run 018-4 |
| C8 | the constitution and `CLAUDE.md` change rarely | 018-2 (`storage-rules`, `finalize`); `constitute`, `audit` 018-3; gates 018-4 |
| C9 | the context guard has one limit, 250k | 018-2; `autoCompactWindow` and setup's question 018-3 |
| C10 | `update.sh` compares with the shipped text | none: section 7 |
| C11 | new checklist items get ids from 900 | none: a project's items stand in a file of its own, from 501, so no id collides |
| C12 | prices of Opus 5.6 and Sonnet 5.6 | already there (P14); F's note in the file 018-1 |
| F1 | a rule that moved into a shared part is found | 018-3 (V11) |
| E1 | a larger `FORGE_CONTEXT_WINDOW` stays | section 7 |
| E2 | F's rules leave `CLAUDE.md` | already there: S never wrote them into it |
| E3 | the constitution is not touched | section 7 |
| E4 | a change spec that is not built goes on with `light` | 018-2 |
| E5 | instructions of the user's own that name the old way | section 7 |
| E6 | an enforcement map that points at rules in `CLAUDE.md` | section 7 |
| **1.83.0** D1 to D3 | the review before the push in every project; the two keys | 018-2 (`_review-after-pr`, V10); setup 018-3, `conduct` 018-4 |
| D4 | `PR_APPROVAL` `auto` waits for the findings | 018-2; `conduct`, `_autonomous-mode` 018-4 |
| Q1 to Q6 | questions: one in a message, size and way last, the design first, options compared, places that stay, confirmed only after the answer | 018-2 (`_task-forming`, `_writing`, general rules); `specify`, `_approval` 018-4 |
| B1 | the Rules section holds the business rules | 018-2 (`_project-docs`); 018-3 |
| B2 | agents get them, about 20,000 tokens in all | 018-1, 018-2 |
| B3 | each agreed rule gets an answer at the close | 018-2; in conductor mode 018-4 |
| B4 | `refresh-docs` passes over no changed file | script 018-1; 018-3 |
| T1 | a project's rule on test code may be stricter | 018-2; `_plan-checks` 018-4 |
| T2 | repeated test code that raised a count | 018-2 |
| P1 to P3 | fixes go into the open pull request; the default branch first; an edited description stays | 018-4 (`_autonomous-mode`); `_review-after-pr` 018-2 |
| P4 | a second independent review reads the fixes | 018-2 |
| E1, E2 | only structured documents give rules; read them once | section 7 |
| **1.84.0** W1 | the section "Business Rules" | light plan, `fix` 018-2; spec 018-4 |
| W2 | a confirmed rule changes only by a question of its own | 018-2; 018-4 |
| W3 | a script checks the entries before the question | script 018-1; 018-2, 018-4 |
| W4 | no rule is confirmed for the user | 018-2; conductor mode 018-4 |
| S1 | a new rule goes into its area's document, `[confirmed]` | 018-2; `onboard`, `refresh-docs` 018-3 |
| S2 | such a line binds like the constitution | 018-2; 018-4 |
| S3 | what the constitution is for; "Where a Rule Goes" | 018-2 (`storage-rules`); `constitute` and template 018-3 |
| S4 | agents get the rules just approved | 018-1, 018-2 |
| S5 | `review-pr` lists the confirmed rules a pull request changes | 018-2 |
| E1 to E3 | rules in the constitution stay; lines have no mark yet; free form | section 7 |
| **1.84.1** A1 | setup brings in `AGENTS.md` | 018-3 |
| A2 | `constitute` reads it | 018-3 |
| A3 | `agents-md.py` | 018-1 |
| C1 | fixed versions of the two MCP servers | 018-3 |
| F1, F2 | a rule in constitution and document; part of a line | 018-1; texts 018-2 |
| F3 | `update.sh` and a changed MCP entry | none: `update.sh`. S's setup already changes no entry that is there |
| E1 | the old Context7 entry gets the fixed version | section 7 |
| E2 | an edit in `chrome-devtools-mcp.sh` | none: S writes the arguments into `.mcp.json` and has no such script |
| **1.85.0** A1 | the squash of a light task asks for evidence | 018-1; text 018-2 |
| A2 | `constitute applies-to` | script 018-1; 018-3 |
| A3 | one form for a rule | script 018-1; 018-3 |
| C1 | `.env` not read, a force push asks, MCP servers by name | 018-3 |
| C2 | the spec reviewer has no tool to edit or to start agents | 018-2 |
| C3 | `light`: checks in one command, no timer | 018-2 |
| C4 | no code example for every rule | 018-3 |
| F1 | when a background command stops | `nested-wait-guard.py` 018-1; texts 018-2, 018-4 |
| E1 | `settings.json` keeps its servers and permissions | section 7 |
| E2 | a light task begun before | none: S has no light task from before |
| **1.86.0** A1 | the squash of a fix asks for its code review, its checks and committed code | 018-5: `wip-commits.py`, `task-review.py`, `light-step.py`; `fix`, `_code-review`, `_fix-docs`, `_source-repo` |
| A2 | what did not run passes with a reason, which the report repeats; `claim --user` | 018-5: `wip-commits.py`; `fix`, `_fix-findings` |
| A3 | a minimum version of Claude Code, 2.1.352 | 018-5: `claude-version.sh`, called by setup (V16); README |
| C1 | long work is not stopped where the project has a compaction window | 018-5: `context-guard.py`; `_multi-task-continuation`, `_context-maintenance`, `conduct`, `_autonomous-mode`, `_session-state`; setup's text |
| C2 | a batch keeps its argument and what its next full check covers | 018-5: `implement`, `_context-maintenance`, `_session-state` |
| C3 | the context guard speaks once per turn, with a window once per 10,000 tokens | 018-5: `context-guard.py`, `hooks.json` |
| C4 | in autonomous mode a push guard that fails or is missing refuses | 018-5: `push-guard.py`, `hooks.json` (V15); `_autonomous-mode` |
| C5 | the hand-back guard watches background commands only | not taken: V18; section 6 (f) |
| C6 | a new test that has to fail first runs as `red`; a check keeps its name | 018-5: `_session-rules`, `light-step.py` |
| F1 | a light task is not closed while its code is not committed | 018-5: `light-step.py`, `code-state.py` |
| F2 | a file after the final review is named also when the default branch holds the work | 018-5: `code-state.py` |
| F3 | in an interactive project a missing push guard blocks nothing | already so: S's entry tests for the file first. V15 keeps it |
| E1 | a stop or warn value beside `autoCompactWindow` no longer stops | section 7; named by setup (V14) |
| E2 | a fix begun before the update can be closed | 018-5; section 7 |
| **1.86.1** A1 | one message when a hook fails: which, why, what is not checked now, how to repair it | 018-5: `run-hook.sh` (V17), `hooks.json`; `context-guard.py` runs at the start of a session too, so that a broken one is named there; README |
| F1 | the hooks no longer hide their own errors | 018-5: `context-guard.py`, `rules-check.py`, `conductor-start.py`, `task-review-guard.py`; the launch part of `rules-inject.py` by its entry alone |
| F2 | a missing `task-review-guard.py` or `nested-wait-guard.py` blocks nothing | already so: S's entries test for the file first. New in 018-5: the message names it |
| E1 | `update.sh` replaces the hook entries | none: they stand in the plugin |
| **1.87.0** A1 | a bug pass in `review-pr`, by the built-in `/code-review` | 018-5: `_review-pr-verdict`, `review-pr`; section 6 (g) |
| A2 | a fresh agent tries to refute each finding that claims a defect | 018-5: `_review-pr-verdict`, `review-pr`; section 6 (g) |
| A3 | the ticket can be handed in | 018-5: `review-pr`, `_review-pr-config` |
| A4 | sections "Bugs" and "Pre-existing"; an older defect does not count | 018-5: `review-pr`, `_review-pr-verdict`, `_review-after-pr` |
| A5 | under a BLOCK the fact that would lift it | 018-5: `_review-pr-verdict`, `review-pr`, `_review-after-pr` |
| C1 | the severity follows the effect and is set once | 018-5: `_review-pr-verdict`, `review-pr` |
| C2 | a part that a related ticket takes over is no defect; an unread ticket gives an open question | 018-5: `_review-pr-verdict`, `review-pr` |
| C3 | the independent review starts its session on Sonnet | 018-5: `_review-after-pr`; section 6 (g) |
| C4 | TR-18 asks of every guard, check or filter whether each way is covered | 018-5: `task-review.md` |
| E1 | `update.sh` brings the new TR-18 | none: the checklist is the plugin's |
| **1.88.0** A1 | growth is held against the change, not against an old number | 018-5: `ratchet.py`; `_final-review`, `_review-report`, `_implement-pipeline`, `_light-close`, `_review-pr-config`, `finalize`, `verify`, `task-review.md` (TR-22), general rules |
| A2 | the independent review gets the user's answers and the kept copies | 018-5: `review-request.py`; `_review-after-pr`, `_review-pr-config`, `_review-pr-verdict`, `_light-plan` |
| A3 | no finding of a light task's final review without an outcome | 018-5: `light-step.py`; `light` |
| A4 | `update.sh` names the ratchets without a `locationsCommand` | 018-5: a further run of setup names them (V14); section 7 |
| C1 | the context guard tells the truth without a compaction window | 018-5: `context-guard.py`; `light`, general rules; README; section 6 (h) |
| C2 | a check that cannot run says `NOT MEASURED` | 018-5: `ratchet.py`; `_final-review`, `_review-report` |
| C3 | when the plan of a light task is checked again | 018-5: `light` |
| C4 | on the light path new exports and copy groups are checked in one place | 018-5: `_final-review`, `code-reviewer` |
| C5 | the rules file of a light task holds only what building needs of the source repository's steps | 018-5: `light-step.py`; `light`, `_light-close` |
| C6 | no test on the exact wording of text that comes out differently each time | 018-5: `_test-rules` |
| C7 | a refused squash names all its reasons at once | 018-5: `wip-commits.py`; `_light-close`, `_source-repo` |
| F1 | `gate.sh` always prints what `ratchet.py` says that is not `ok` | 018-5: `gate.sh` |
| F2 | "No check has passed" names the log folder it read | 018-5: `light-step.py` |
| F3 | in a wrapper project a commit of the source is taken as the base of the documents, and changed documents are counted | 018-5: `project-docs.py`, `light-step.py`, `quality_profile.py`; section 6 |
| F4 | `light-step.py` before the plan has its files | 018-5: `light-step.py` |
| F5 | commits that a merge of the integration branch brought in are not the task's | 018-5: `wip-commits.py` |
| F6 | the independent review in a project that is a folder of its repository | 018-5: `pr-tree.py`, `spec-cost.py`; `_review-after-pr`, `review-pr`, `_review-pr-config`, `_review-pr-verdict` |
| E1 | add `autoCompactWindow` to a project's settings | setup 018-3; offered to older projects by V14; section 7 |
| E2 | give each ratchet a `locationsCommand` | section 7; setup's text 018-5 |
| E3 | `constitute applies-to` when the rules file is large | 018-3; section 7 |

### In the diff and not in the changelog

| What | Row |
|---|---|
| fixed numbers ("2 or 3 statements", "up to eight symbols") are gone from most texts; shorter wording everywhere | with the file |
| the checklists name each other's items in words, not by id; `check-breakdown.py` names its results `criteria`, `dependencies`, `waves`, `agents`; `comment_lint.py` drops the ids from its comments | 018-1, 018-2, 018-4 |
| `spec_lint.py reader`: a first round needs an item, no longer two statements; `R-57` counts as a rule id | 018-4 |
| `review` keeps only its frame; its phases 2 to 4.7 stand in `_final-review.md` | 018-2 |
| the implementer's rules are now 2 to 11, and the session that leads a build changes no source file itself | 018-2 |
| `gate.sh` writes the state of the code beside each result; `code-state.py snapshot` | 018-1 |
| `audit-gate.py` counts light tasks as features and lets no light plan pass a closed gate | 018-1 |
| `pr-tree.py` leaves `.claude/rules/` out of a review's tree | 018-1 |
| `task-review-guard.py` refuses the commit of code written by a shell command before the yes | 018-1 |
| a runner that rebases gives conflicts in source files to the specialist | 018-4 |
| `conduct` looks at the ticket again when a run is resumed, and starts no phase above the guard's `phase boundary` | 018-4; the number 018-2 |
| `audit`: at most 30 findings, the rest counted under `# Left out:` | 018-3 |
| `decompose`: a restructuring intent is divided too; an earlier decomposition of the same source is asked about | 018-2 |
| `_docs-run.md`: the report has a section on files, and a stray run folder is deleted | 018-3 |
| `security`: the callers and the code that data goes on to are read | 018-3 |
| the memory template proposes a rule instead of writing it | 018-3 |
| `setup-wizard.md` asks for the GitHub issues of `decompose` too | 018-3 |
| `CLAUDE.template.md` points at `.claude/rules/forge.md` | none: a hook delivers the rules |
| `own_agent.py`, and the marker `# Forge-owned` in the three agents | none: a plugin's agents carry its prefix, so a project's agent cannot take their name |
| `.claude/settings.json` of F's repository, `release.md` | none: F's own development |

**1.86.0**, all in 018-5:

| What | Where |
|---|---|
| the count "Tasks completed this session" and the advice to compact after six tasks are gone; only the guard's message pauses a run | `_context-maintenance`, `_multi-task-continuation`, `finalize` |
| the conductor writes the working runner's id and the answers no runner has yet into its ledger; an id lost in a compaction is left out of the check before a phase | `conduct` |
| after a compaction a batch reads `session-state.md`, a conductor its ledger | `_session-state` |
| `context-guard.py --report` says whether there is a stop at all; a `phase boundary` only where there is one | `context-guard.py`, `conduct`, `_autonomous-mode` |
| a fix without a marker writes no review record | `_recovery`, `fix` |
| a fix that was taken back leaves its failed check and its blocked review to be named | `_fix-findings` |
| `task-review.py check` and `hash` refuse for a fix | `task-review.py` |
| a push guard that takes longer than 8 seconds has failed; a damaged config that still says `autonomous` is a failure, no longer "interactive" | `push-guard.py` |

**1.86.1 to 1.88.0**, all in 018-5:

| What | Where |
|---|---|
| every hook that `run-hook.sh` starts runs without site packages (`python3 -S`), as only `runner-guard.py` did | `run-hook.sh` |
| an error in the check of a light task is told, and the check of the task review still judges the commit | `task-review-guard.py` |
| a bug pass or a verification that did not run is a gap of the report: before a push the user is asked whether to go on or to run the review again | `_review-after-pr` |
| a report that says "no code changed" is whole without its sections | `_review-after-pr`, `review-pr` |
| older defects are shown apart, after the findings, and not offered for the fix | `_review-after-pr` |
| the section on the output's form is gone; its rules stand at the report | `review-pr` |
| the agents of the final review run only the scripts that their prompt gives them | `_final-review` |
| in a wrapper project the check of comments also reads the changed documents of the workspace | `comment-claims.py` |
| where the work started in the workspace is found by its branch, no longer by the date of the source's commit | `quality_profile.py` |
| a clone detector that cannot run no longer hides what the others found | `ratchet.py` |
| a kept copy has one form in the plan, `copy kept (<count>): <reason>`, because a script reads it | `_light-plan`, `_final-review` |
| setup says that a counting ratchet also gets a `locationsCommand` | setup |

### The 173 files of 1.82.0 to 1.85.0

| Files of F | Row |
|---|---|
| `agents-md.py`, `audit-gate.py`, `code-state.py`, `comment_lint.py`, `delivered-sizes.py`, `gate.sh`, `light-step.py`, `model-prices.json`, `pr-tree.py`, `project-docs.py`, `rule_text.py`, `rules-arrived.py`, `rules-for.py`, `wip-commits.py`; `light_task.py`, `nested-wait-guard.py`, `rules-check.py`, `rules-inject.py`, `runner-guard.py`, `task-review-guard.py`; `test_agents_md.py`, `test_audit_gate.py`, `test_delivered_sizes.py`, `test_gate.sh`, `test_light_close.py`, `test_light_step.py`, `test_pr_tree.py`, `test_project_docs.py`, `test_rule_form.py`, `test_rules_for.py`, `test_spec_cost.py`, `test_rules_check.py`, `test_rules_inject.py`, `test_runner_guard.py` | 018-1 |
| `light.md`, `fix.md`, `implement.md`, `review.md`, `verify.md`, `finalize.md`, `review-pr.md`, `report-bug.md`, `decompose.md`, `_decompose-parts.md`, `_decompose-tracker.md`, `_door.md`, `_task-forming.md`, `_scout.md`, `_research-report.md`, `_light-plan.md`, `_light-close.md`, `_final-review.md`, `_agent-assignment.md`, `_code-review.md`, `_context-maintenance.md`, `_fix-change.md`, `_fix-docs.md`, `_fix-findings.md`, `_implement-pipeline.md`, `_multi-task-continuation.md`, `_project-docs.md`, `_recovery.md`, `_review-after-pr.md`, `_review-pr-config.md`, `_review-report.md`, `_second-pass.md`, `_serious-defect.md`, `_source-repo.md`, `_test-rules.md`, `_writing.md`, `storage-rules.md`, `forge.md`, `task-review.md`, `test-lens.md`, `runner.md`, `scout.md`, `spec-reviewer.md`, `code-reviewer.template.md`, `qa-engineer.template.md`, `security-reviewer.template.md`, `tech-writer.template.md`, `settings-hooks.json`, `conductor-start.py`, `context-guard.py`, `test_conductor_start.py`, `test_context_guard.py` | 018-2 |
| `constitute.md`, `onboard.md`, `refresh-docs.md`, `setup-wizard.md`, `evaluate.md`, `audit.md`, `security.md`, `_docs-run.md`, `constitution.template.md`, `CLAUDE.template.md` (its general rules went with 018-2), `memory.template.md`, `settings.template.json`, `.mcp.json`, `chrome-devtools-mcp.sh` (its version number only), `check-enforcement-map.py`, `quality_profile.py`, `test_check_enforcement_map.py` | 018-3 |
| `research.md`, `specify.md`, `plan.md`, `breakdown.md`, `conduct.md`, `_approval.md`, `_autonomous-mode.md`, `_independent-gate.md`, `_intent-check.md`, `_plan-checks.md`, `_plan-templates.md`, `_specify-checks.md`, `spec-gate.md`, `plan-gate.md`, `breakdown-gate.md`, `check-breakdown.py`, `spec_lint.py`, `test_check_breakdown.py`, `test_spec_lint.py` | 018-4 |
| `tests/templates/`: `test_agent_shared_rules.py`, `test_base_ref_chain.py`, `test_checklist_ids.py`, `test_decompose.py`, `test_evaluate.py`, `test_fewer_repeats.py`, `test_final_review.py`, `test_forge_rules.py`, `test_gate_rules.py`, `test_light.py`, `test_new_document_rules.py`, `test_no_quotas.py`, `test_project_templates.py`, `test_rules_home.py`, `test_runner_agent.py`, `test_spec_reviewer_agent.py`, `test_tests_and_gates_agree.py`, `test_unknown_results_and_rounds.py` | the comparison of texts proves most of it. Each row ports the cases it cannot prove for its files: those that run a command or a script on the text (the form of "Business Rules" that `project-docs.py` reads; the plan's files that `rules-for.py` reads from a reviewer's prompt; the settings) |
| `README.md`, `CHANGELOG.md`, `docs/`: `README.md`, `agents.md`, `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `feature-flow-spec-to-tasks.md`, `light-path.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | not ported: S has its own README and changelog, and each row brings them up to date. `light-path.md` is read for the README in 018-2 |
| `install.sh`, `update.sh`, `install-update-files.md`, `template-checksums`, `template-manifest.json`, `template-version`, `finish_update.py`, `mcp_answers.py`, `merge_checklists.py`, `merge_derived.py`, `move_forge_rules.py`, and their tests `test_install_update.sh`, `test_finish_update.py`, `test_mcp_answers.py`, `test_merge_checklists.py`, `test_merge_derived.py`, `test_move_forge_rules.py` | none: a plugin's update replaces them. What they do for a project beyond that is in section 7 |
| `own_agent.py`, `test_own_agent.py`, `.claude/settings.json`, `release.md`, `DEVELOPMENT-STATUS.md` | none: above, or F's own notes |

### The 54 files of 1.86.0

| Files of F | Row |
|---|---|
| `_autonomous-mode.md`, `_code-review.md`, `_context-maintenance.md`, `_fix-docs.md`, `_fix-findings.md`, `_implement-pipeline.md`, `_multi-task-continuation.md`, `_recovery.md`, `_source-repo.md`, `conduct.md`, `finalize.md`, `fix.md`, `implement.md`, `setup-wizard.md`, `forge.md`; `context-guard.py`, `nested-wait-guard.py`, `push-guard.py`, `settings-hooks.json`; `code-state.py`, `gate.sh` (a comment), `light-step.py`, `nested-pending.py`, `task-review.py`, `wave-preflight.py` (its words), `wip-commits.py`; `claude-version.sh`; `test_context_guard.py`, `test_nested_wait_guard.py`, `test_push_guard.py`, `test_fix_close.py`, `test_light_close.py`, `test_nested_pending.py`, `test_wip_commits.py`, `test_claude_version.py` | 018-5; `nested-wait-guard.py`, `nested-pending.py` with their tests and the words of `wave-preflight.py` are not taken (V18) |
| `tests/templates/`: `test_tests_and_gates_agree.py`, `test_unknown_results_and_rounds.py` | 018-5, by the comparison of texts, as above; their new cases read texts only |
| `README.md`, `CHANGELOG.md`, `docs/`: `agents.md`, `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `light-path.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | not ported, as above. `machine-checks.md` is read for S's README on the hooks, the context and the close of a fix |
| `install.sh`, `update.sh`, `install-update-files.md`, `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh` | none: a plugin's update replaces them. What `update.sh` says about the context and the version is in section 7 |
| `DEVELOPMENT-STATUS.md` | none: F's own notes |

### The 29 files of 1.86.1 and 1.87.0

16 of them stand in the table above too, because 1.86.0 changes them as well.

| Files of F | Row |
|---|---|
| `review-pr.md`, `_review-after-pr.md`, `_review-pr-config.md`, `_review-pr-verdict.md`, `task-review.md`; `conductor-start.py`, `context-guard.py`, `rules-check.py`, `task-review-guard.py`, `run-hook.sh`, `settings-hooks.json`; `test_conductor_start.py`, `test_context_guard.py`, `test_nested_wait_guard.py`, `test_rules_inject.py`, `test_run_hook.py` | 018-5 |
| `tests/templates/`: `test_review_pr.py`, `test_tests_and_gates_agree.py` | 018-5, by the comparison of texts, as above; their cases read texts only |
| `CHANGELOG.md`, `docs/`: `agents.md`, `autonomous-mode.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | not ported, as above. For S's README are read "When a hook does not work" of `machine-checks.md` and "Verification and severity" of `other-commands.md` |
| `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh` | none: a plugin's update replaces them |
| `DEVELOPMENT-STATUS.md` | none: F's own notes |

### The 57 files of 1.88.0

30 of them stand in one of the two tables above too.

| Files of F | Row |
|---|---|
| `light.md`, `finalize.md`, `verify.md`, `review-pr.md`, `setup-wizard.md`, `_final-review.md`, `_implement-pipeline.md`, `_light-close.md`, `_light-plan.md`, `_review-after-pr.md`, `_review-pr-config.md`, `_review-pr-verdict.md`, `_review-report.md`, `_source-repo.md`, `_test-rules.md`, `forge.md`, `task-review.md`, `code-reviewer.template.md`; `context-guard.py`; `comment-claims.py`, `gate.sh`, `light-step.py`, `pr-tree.py`, `project-docs.py`, `quality_profile.py`, `ratchet.py`, `review-request.py`, `spec-cost.py`, `wip-commits.py`; `test_context_guard.py`, `test_light_close.py`, `test_light_step.py`, `test_pr_tree.py`, `test_project_docs.py`, `test_ratchet.py`, `test_review_request.py`, `test_source_root.py`, `test_spec_cost.py`, `test_wip_commits.py`, `test_gate.sh` | 018-5 |
| `tests/templates/`: `test_review_after_pr.py` | 018-5, ported: it runs the commands that stand in `_review-after-pr` |
| `tests/templates/`: `test_fewer_repeats.py`, `test_final_review.py`, `test_light.py` | 018-5, by the comparison of texts, as above; their new cases read texts only |
| `README.md`, `CHANGELOG.md`, `docs/`: `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `light-path.md`, `machine-checks.md`, `setup-and-configuration.md` | not ported, as above. For S's README are read the parts on the ratchets, the context and the settings of the independent review |
| `update.sh`, `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh` | none: a plugin's update replaces them. What `update.sh` says about ratchets and the window is in section 7 |
| `DEVELOPMENT-STATUS.md` | none: F's own notes |

**How this was checked.** The diff but the unported tests was read against the changelog, and what the changelog lacks is in the second table. A script took the 82 entry ids from the changelog and the 173 names from `git diff --name-only` and found each in these tables. The same was done for 1.86.0: its whole diff was read, and the script found its 14 entry ids and its 54 names; and once more for 1.86.1 and 1.87.0, with 14 entry ids and 29 names, and for 1.88.0, with 20 entry ids and 57 names. From 018-1 on `tests/test_forge_versions.py` does it for the files.

## 6. Where the plugin form differs

**(a) The runner's guard.** The question whether a plugin's agent may bring a hook in its own file does not arise: Claude Code ignores `hooks` there for plugins, and F's 1.85.0 does not use it either. F's hook stands in the settings under `Edit|Write|NotebookEdit`; S's stands in `hooks/hooks.json` at the same event and looks for S's runners by their full names (V4). It also holds the light task's "no code before the yes", so it is switched on in 018-2.

**(b) The project's rules at `SubagentStart`** (V3).

- *Limits*: Claude Code measures each hook's text on its own, 10,000 characters each, and keeps the whole of each. F's 15 parts and S's parts of the general rules so do not take room from each other.
- *Order*: hooks of one event run at the same time, and in S's own runs the two parts came in either order (`docs/spike/S7.md`). Nothing may depend on it. F's parts say "part i of N" and repeat a cut heading; S's parts stand alone already.
- *Total*: an agent that writes or reviews starts with S's general rules (about 6,800 tokens, `plugin/README.md`), the project's `CLAUDE.md`, its layer, and at most about 20,000 tokens of rules. Only the last is new. `SOLITON_RULES_TOKENS` sets it, `SOLITON_RULES_INJECT=0` switches it off.
- *Nothing twice*: the general rules quote no constitution, and the two hooks give different texts. A business rule that the constitution states may stand in a document's Rules too, in the words of the code; F gives both and says which binds. A layer is the project's own text and repeats a rule only when the project wrote it so.
- *The files*: `rules-inject.py record` reads the launch before `mix-layer.py`'s addition, because each hook gets the original input. The example paths in a layer so never count as files of the task.
- *Which agents*: S's own by a table in the hook: `engineer`, `architect`, `architect-lens`, `api-designer`, `qa-engineer`, `code-reviewer`, `security-reviewer`, `performance-analyst`, `design-auditor`, `runtime-debugger`, `spec-reviewer` and its `-opus`. Not `tech-writer`, the runners, `scout`, `explorer`, `ac-verifier`, nor `independent-reviewer`, which judges by the request alone (V8). A test applies F's rule (may write, or is a reviewer) to the agents' files and compares. A project's own agents in `.claude/agents/`: F's rule as it is.
- *A limit to know*: F tells agents that start together apart by their type. S's implementers are all `soliton:engineer`, so two started at once each get the rules for the files of both. That is more than needed, never less.

**(c) The general rules.** All of F's `forge.md` goes into the hook's parts, and nothing is written into the project. The text has grown to 17,434 characters, and with S's two sections that F keeps elsewhere (Wrapper Mode, Commit Convention) it no longer fits two parts. So there are three (V2). F's warning for a missing `forge.md` has no counterpart: the hook brings the text, and the skills already say what to do when it did not run.

**(d) `AGENTS.md`.** As F: beside a `CLAUDE.md` Claude Code does not read it, so setup writes the import `@AGENTS.md` into the project's `CLAUDE.md`, and small files for those in folders. An imported text reaches agents with `CLAUDE.md`, so all of S's agents but `explorer` get it. A contradiction with the general rules is listed for the user, who decides; the introduction that S's hook puts before the general rules already says that the project's text holds.

**(e) Settings of a new project.** A plugin can bring hooks and MCP servers, but no permission rules and no settings. Setup writes F's rules (`.env` files not read, a force push asks) and `autoCompactWindow`. The servers stay in the project's `.mcp.json` too, by name and with fixed versions: brought by the plugin they would start in every project with the plugin on, and their tools would get other names than those that S's agents and permission rules use.

**The light path in wrapper form.** Every step was read against a workspace with a separate source repository, and the scripts were run on one. The guards, the rules for a step, the borders, the recorded checks, the evidence and the squash of both repositories work. Four things in F's texts do not:

| What | What happens | In S |
|---|---|---|
| no step makes a branch in the source repository | `[WIP]` commits land on the branch that is checked out there. On the default branch without a remote the close stops ("no base branch resolves"); with a remote it squashes onto the client's default branch without a word | V5 |
| the close says "`<base>`, the one step 1 prints", and in wrapper form step 1 prints two | with the source's base `project-docs.py rules` ends with 2 | V6: the workspace's |
| "Going on" runs `git diff --stat` with the page's **Base**, a commit of the source, in the workspace | git: bad object | V6: `git -C <Source Root>` |
| `_source-repo.md` names `$SOURCE_CHECKPOINT` and the marker `wip.md`, which a light task does not have | the session has to work out that **Base** is meant | V6: one sentence says so |

They are F's own, so they go to F's developer as well; when F has them, S's words fall. **1.86.0 to 1.87.0 answer none of the four, 1.88.0 two in part.** The second: `project-docs.py rules` now takes a commit of the source repository and finds the workspace's commit itself. The fourth: the rules file of a light task says that `$SOURCE_CHECKPOINT` is the page's **Base**. So in 018-5 V6 loses its words on `$SOURCE_CHECKPOINT` in `_source-repo.md`; its words on the marker there and those on the two bases in `_light-close.md` stay, because `git diff --stat <base>` still needs the right one. The first and the third are as before: V5 stays, and so does V6 at "Going on".

**(f) What 1.86.0 does to the files that section 3 holds back**, and where the plugin form differs there.

| File | 1.86.0 | In S |
|---|---|---|
| `push-guard.py` | a failure ends with 1 and a line; the hook entry in the settings turns every failure into a refusal, but only when the project's config says `autonomous`, which the shell looks up before it starts Python | the entry has to find the project without Python: V15 |
| `nested-wait-guard.py`, and with it `nested-pending.py` | 152 lines shorter: it no longer looks for agents that are still at work, only for background commands | not taken (V18): the probe showed that S needs the watch over agents. Had it been taken, AM5 would have got two new places. What S had to look at is below |
| `context-guard.py` | runs at `PostToolBatch`; with a compaction window it says "write and work on", never "stop" | its handler moves to the group that 018-2 makes there for `rules-inject.py`. It finds its last note in the session's transcript; a plugin's hook stands there in the same form (looked at in 16 notes of S's own guard). By 1.86.1 both its entries, there and at the start of a session, go through `run-hook.sh` (V17). By 1.88.0 it speaks differently without a window: (h) |
| the report of `fix` | one line, **Not checked** | as F |

- **The push guard's entry.** F's reads `$CLAUDE_PROJECT_DIR/.claude/project-config.json`. S's guard also works when the session was started in a folder below the project or in the source repository of a workspace, and F's entry would switch it off there. So the shell goes up from the real path of `$CLAUDE_PROJECT_DIR` (links resolved, as `project_root.py` does) to the first folder with `.claude/soliton/` and reads the config there. What the project really is, `project_root.py` still decides; but from the source repository it finds the workspace only by a config that can be parsed. So the entry gives the guard the folder it found, and the guard looks there whether the config is damaged.
  - *Tried*, each from the workspace, from the source repository, from a folder in it and through a link to that folder: a push is refused with its rule, `ls` passes, and with a damaged config or with the script gone `ls` is refused. An interactive project, and a repository beside the project, notice nothing.
  - *Limits*: a foreign repository that lies inside an autonomous project is refused too when the guard cannot run or the config is damaged. As in F, a command passes when the config is gone, may not be read or no longer says `autonomous`, and when Claude Code stops the hook after 10 seconds.
  - `onFailure` stays `continue`. F leaves it out, because `block` would also stop an interactive project when the hook runs out of time.
- **The hand-back in a terminal.** F watches agents no longer because a runner starts them in the foreground and so waits. In a terminal that is not so: every nested agent runs in the background (`docs/measurements/010-review-pr-conduct.md`, AM5), and there, on 2.1.356, S's guard did refuse a hand-back while two agents were at work. The docs say that in a terminal Claude Code itself holds such a subagent until its agents are done (`sub-agents`, "Let subagents spawn their own subagents", read 2026-12-28); S has never seen it, because the guard refused first. The second check falls as well: `nested-pending.py`, which `wave-preflight.py --runner` asks before the next phase, no longer names an agent that is still at work, and only the conductor's own look at the list of agents stays (`conduct`, "Pre-Wave Check").
  - So **018-5 begins with a probe** (section 9, a). When Claude Code does not hold the runner, the worker asks. Recommended is then to keep 1.85.0's watch over agents as a departure: in `nested-wait-guard.py` and `nested-pending.py` with their tests, in the words of `wave-preflight.py`, and in the lines on it in `conduct` and `_autonomous-mode`. **The probe of 2026-12-30 shows that it does not hold the runner, and the maintainer took the recommendation: V18.**
- **A fix in wrapper form** F has only tested, not used. Its tests run the whole close there too, and S's run of `fix` is in that form (section 9, c).

**(g) What 1.86.1 to 1.88.0 change in files that 018-2 has ported from 1.85.0.**

| File | What F changes | In S |
|---|---|---|
| `review-pr` | 1.87.0: its agents, checklists and scripts only propose a severity; the bug pass runs beside them, the verification after them; the report begins with "Bugs" and has "Pre-existing"; the request may follow a number or a key too and may hold the ticket. 1.88.0: a project in a folder of its repository | RP3 is fitted to the new folder; the other 15 departures fit |
| `_review-pr-verdict`, new | the bug pass, the verification, the only place for the severity, the verdict. Critical is only a confirmed defect, new or worse than before, a claimed result that is not reached, or failed tests of `PR_CHECK_COMMAND`; a breach of the constitution alone is a Warning. 1.88.0: a finding that only wants otherwise what the user has settled is none | F's two `general-purpose` agents with `model: opus` become `soliton:independent-reviewer-opus`, by P14: the Agent tool takes only an alias as a model. That agent has every tool, so it can call the Skill tool, and `/code-review` can start its own agents. Its description names the use |
| `_review-after-pr` | 1.87.0: the review session starts on Sonnet; the new gaps; older defects apart; a blocking finding is shown with the fact that lifts it. 1.88.0: `review-request.py` writes the request in place of the two `awk` commands, with the user's answers. `light` reads this file too, so all of it holds at the end of a light task in autonomous mode | the model by its full id, `claude-sonnet-5-6` (P14). F's rule when to leave the option out falls: each agent that this review launches is the plugin's and names its model, and without the layers for the reviewers it has already stopped (RP1). Every sentence on a tree of an older version falls too (AP1, written anew): S's review and its scripts come from the plugin (AP2). So a feature begun before the update is reviewed by the new text; in F it is reviewed by the old one, or in a subfolder not at all, which F names as limits |
| `_review-pr-config` | "A Ticket Handed In"; what stands under the request's own "Answers" and "Copies" is settled, a sentence of the ticket never | PC1 is fitted to the longer example |
| `light`, `_light-plan`, `_light-close` | the two readers check the plan again when a criterion, a limit, access or stored data changes, not for looks alone; every finding of the final review but Info, Low and Suggestion needs its line, or the squash refuses; the steps of the source repository are read one by one where they are needed; the message on the window goes to the user once | all departures fit. V5 names "Base Branch" of `_source-repo` at its own place, as F now does with the other steps |
| `_final-review`, `_review-report`, `code-reviewer` | `GREW` on lines of the change is Critical, `ABOVE BASELINE` a Warning that is settled at once, `NOT MEASURED` no finding; the code review leaves listed exports, copy groups and comment lines to the phase that has them; agents run only scripts they are given | all departures fit, and one place would be wrong: section 8 |
| `_implement-pipeline`, `_test-rules`, `_source-repo`, `finalize`, `verify`, `_session-flow`, `_session-state`, `task-review.md` | the same words on growth; TR-18 and TR-22; text that differs each time is not tested word for word | as F, but V6 in `_source-repo` (above) |
| `light-step.py`, `ratchet.py`, `wip-commits.py`, `gate.sh`, `project-docs.py`, `comment-claims.py`, `pr-tree.py`, `spec-cost.py` | the entries A1 to F6 of 1.88.0 in section 5 | V12 in `light-step.py` in two new places: the head of the source repository's part names `_source-repo.md` by its real path, and F's own folder leaves the list of what is not counted. The others fit |
| `conductor-start.py`, `rules-check.py`, `task-review-guard.py`, `context-guard.py` | an error ends the hook with its message | HK4, V9 and the departures of `context-guard.py` are fitted to their new neighbours; those of `task-review-guard.py` fit. A project without `.claude/soliton/` is still found first and stays silent |

- **Which hooks go through `run-hook.sh`** (V17). The eight that F sends through it: `context-guard.py` twice, `conductor-start.py`, `rules-check.py`, `task-review-guard.py`, `rules-inject.py record`, `runner-guard.py`, `nested-wait-guard.py`. In the sentence on `rules-check.py` the half on F's rules file falls (V9), and the one on `conductor-start.py` names `_door.md` by its real path (P5). S's own three hooks stay as they are, because their failure is already noticed: `general-rules.py` names its error, and each skill that needs the rules looks for them; an agent with a `Layer:` line stops when `mix-layer.py` added nothing; without `allow-plugin-read.py` Claude Code asks. One failure stays unnoticed, as today and as the README says: that the project's choice of model and effort does not reach an agent without a layer.
  - *Tried*, in a throwaway copy of the plugin with S's hooks of today, each entry from the workspace, the source repository, a folder in it, a link to that folder, and a repository beside the project. Whole: silent everywhere. Every hook damaged or gone: each entry says so in the first four and nothing beside. `run-hook.sh` gone, damaged, or the whole plugin gone: one message, at the start. No `python3`: only the context guard speaks, for all. No failure refused a call, and `task-review-guard.py` still refuses its commit.
  - *Limit*: a repository of another project inside one of S gets the message too.
- **The price of the bug pass and the verification, by F's own report**: its two live runs cost $4.33 and $5.09 at list price and took 9 and 11 minutes; the version before cost about $2 on such changes. S's two reviews on the old text cost $2.20 and $1.63, the second one started by the conductor (`docs/measurements/010-review-pr-conduct.md`). What is new are two more agents on Opus and those that `/code-review` starts itself. In a project with `DELIVERY_MODE` `autonomous` the review runs once for every finished feature, for a light task as well, unless `REVIEW_BEFORE_PUSH` is `off`; in manual mode only when somebody calls `/soliton:review-pr`. The small light task of 018-2, in manual mode, cost $5.16; in autonomous mode one like it costs about twice as much. The README names the price and the key. `/soliton:review`, `/soliton:light` and `/soliton:fix` themselves have no bug pass, as in F.
- **Not run live by F**: a review of a pull request by its number, one outside print mode, and one that the conductor or the light path starts by itself. The last is what every light task in autonomous mode does: section 9 (e).

**(h) The size of a light task** (section 12: 172,000 tokens in the smallest kind of task). **1.88.0 settles what the guard says about it, not the size.**

- *What stays*: where Claude Code compacts by itself, neither limit stops a light task, and at 172k it hears nothing. From 212k on it is told to bring its page up to date and to go on. That is meant: its state stands in the page, so a compaction costs it little.
- *What was wrong*: the guard also said "Claude Code compacts it by itself soon". That is true near a compaction window only. Without one, on a model with a window of 1M, Claude Code compacts near 400k by default; F has seen sessions of 400k to 880k. Until then every turn pays for the whole conversation.
- *What 1.88.0 does*: without a window the session is told that it may grow far beyond its present size, and the user gets, once, the line that sets one, `"autoCompactWindow": 285000` in the project's settings; with it the compaction comes near 250k. "Soon" is said only near the window. Setup writes the key into a new project from 018-3 on, and a further run offers it to an older one (V14).
- *What makes it smaller*: little. In a workspace the rules file now holds about 2,600 of the 10,300 characters of `_source-repo.md`. What filled the 172,000 the worker reads from the kept log of that run, without a new one, and writes it into the measurement file, for F's developer; section 9 (e) gives a second figure for the same task. Nothing is cut in S: the texts are F's.

## 7. A project that is already set up

As in plan 017 there is no mechanism of its own for updates: what is the plugin's comes with `claude plugin update` and a new session; what is the project's own changes only through a further run of `/soliton:setup`, which offers what is missing, now also what is older (V14), and asks. Work begun on the full path goes on: specs, plans, breakdowns and tasks keep their form.

| What changed | A project set up with 0.2.0 |
|---|---|
| a task named in words now takes the light path | nothing to do; the full path when the user asks for it. A line of the project's own that sends every task to the full path, or small changes to `fix`, needs a look: named in the changelog, and setup's further run lists such lines |
| a change spec that is not built | `/soliton:light specs/<directory>`; one that is built goes on to `review` |
| checklists, general rules, agents | the plugin's; the project's parts have ids from 501 and are not touched |
| the constitution | not touched, works in its old form. Without `Applies to:` every section counts for every file, and one that is too long for the limit is cut, which the agent is told. `/soliton:constitute applies-to` proposes the lines |
| business rules in the constitution or in documents | stay and bind as before; a rule gets the mark when a task changes it or the user confirms it |
| documents | those in S's structure give their rules to agents at once, so read their Rules sections once. Those in free form give none until `/soliton:refresh-docs --convert` |
| `REVIEW_BEFORE_PUSH`, `REVIEW_PR_AFTER_OPEN` | both `on`: one review, now before the push. Both `off`: none, as before. **Only the second `off`**, with the first `on` or missing (setup of 2026-12-24 wrote the second alone, and S's README names this way): a standalone project with pull requests still gets no review and is told so; in every other project the first key decides, as today. A further run takes the second key out, and first settles the first: a missing one gets the value of the second (U9), and in a standalone project with pull requests it becomes `off` when the second is `off`. So a No stays a No. **First `off`, second `on`**, standalone with pull requests: the review after the opening, now F's way to ask for it; both keys stay, and a further run does not name the second as older. **First `off`, the second not there**, standalone with pull requests: setup never wrote this pair. Today the missing key counts as `on` and the review runs after the opening; in F it counts as `off`, so there is none: named in the changelog |
| the context limit in `settings.json`: `SOLITON_CONTEXT_WINDOW` 400000 or 1000000 from the first 0.2.0, `WARN` 200000 and `STOP` 250000 from later | stays and wins over the new 187k and 212k. A further run names it and offers to take it out |
| no context limit there, and a model with a window of 200k | the new stop at 212k never comes; Claude Code compacts before it. `SOLITON_CONTEXT_WINDOW` `200000` brings the old limits back: in the changelog and the README |
| `settings.json`: permission rules, servers by name, `autoCompactWindow`; `.mcp.json`: `@latest` | a further run offers each; an entry the user changed stays. `autoCompactWindow` is not offered beside a `SOLITON_CONTEXT_*` value, as in F; from 018-5 on it is (V14) |
| an `AGENTS.md` | a further run offers the import line |
| an enforcement map | setup has never written one that points at general rules in `CLAUDE.md`. `constitute` and `audit` run the check |

**With 018-5** comes:

| What changed | A project set up before |
|---|---|
| a stop where there is a compaction window | the window is `autoCompactWindow` in the project's or the user's settings, or `CLAUDE_CODE_AUTO_COMPACT_WINDOW`. Without one nothing changes: the stop stays, at 212k or at the project's own values. So a project of 0.2.0 with its 200k and 250k goes on as before, until a further run takes them out and offers the window |
| `SOLITON_CONTEXT_WARN` or `STOP` beside such a window | stops nothing any more; the stop value says from where on the state is written down. In the changelog, and a further run names it (V14); who wants the stop takes the window out |
| a model with a window of 200k | `autoCompactWindow` `200000` instead of the `SOLITON_CONTEXT_WINDOW` above: the note then comes from 150k on, and nothing stops |
| a fix that is not closed | its review runs once more, and a check when none saw this code |
| a Claude Code older than 2.1.352 | works on; the README names the version, and setup says it at each run (V16). `claude plugin update` cannot say it |
| autonomous mode with a damaged config, or without `python3` | every command is refused, with the reason, until it is repaired. Before, the guard let all through |
| a hook that does not work | is named, to the user and to the session, and the work goes on. Nothing to do before |
| what the independent review and `/soliton:review-pr` call Critical | a breach of the constitution alone no longer blocks, a proven defect does. It costs more (section 6, g); in autonomous mode `REVIEW_BEFORE_PUSH` `off` does without it |
| a light task in a project without a compaction window | it grows as before, but the user gets, once, the line that sets a window for this project. A further run offers the window also beside a `SOLITON_CONTEXT_*` value, and says that it takes away the stop there for every other session (V14) |
| ratchets in `.claude/quality-profile.json` without a `locationsCommand` | go on counting. Growth is then only a Warning to look at, unless the baseline was measured where the work began. The command prints one `<file>:<line>` for each counted place; a further run of setup names the ratchets that lack it |
| a light task that is not closed | the squash asks for a line under the page's Findings for each finding of the final review but Info, Low and Suggestion |
| a large rules file of a light task | `/soliton:constitute applies-to`, as above |

F's own limits of the new close and of the guards (the "Known limits" of its changelog) go into the README where they touch a user: above all that a source file changed by the user between the two squashes of a fix cannot be claimed, and that a window set with `/autocompact` is not seen; that a hook which Claude Code stops at its time limit is not named, and that with `claude -p` the message stands only in the stream; that the bug pass needs Claude Code's bundled `/code-review`, that a skill of the project with that name takes its place, and that outside print mode it brings no more than the usual number of findings; that the independent review gets the user's answers but not the findings that were left, so it may name one again.

**What `update.sh` and the installer do besides replacing files**, looked at one by one:

| What | In S |
|---|---|
| merging `CLAUDE.md`, agents and checklists; backups; continuing a stopped update | not needed: S writes none of its text into these files |
| offering new permission rules and naming servers that differ; raising the fixed versions with a release | a further run of setup |
| naming an `AGENTS.md` nobody reads; naming a larger context limit, and from 1.86.0 on a stop beside a compaction window; from 1.88.0 on naming ratchets without a `locationsCommand`, and offering the window also beside a stop of the project's own; naming texts of the project that use old command names | a further run of setup |
| the check of the enforcement map before and after | the user runs `constitute` or `audit`; section 5, E6 |
| stopping without `python3`; "close open sessions" | setup's first step and the README have both |
| from 1.86.0 on: naming an old Claude Code | setup's first step (V16) and the README |

## 8. The reference, the tests and the departures

**The snapshots.** 018-1 puts 1.85.0 beside 1.81.2, because files that wait for a later row are still compared with 1.81.2. `port_rules.py` gets back the list of plan 017: each file still on the old version, with its row. 018-4 leaves it empty, takes it out, and deletes `reference/forge-1.81.2/`. 1.73.1 stays as the control. `test_forge_versions.py` goes over every file that differs; from 018-4 on it compares with 1.73.1, so it holds what plans 017 and 018 brought. 018-5 puts 1.88.0 in the place of 1.85.0, as 017-6 and 017-7 did with their versions; the three versions between get no snapshot of their own.

**Beside the files of the row** (the maintainer, 2026-12-28), 018-1 also changes two files of the development setup. `claudeMdExcludes` in `.claude/settings.json` keeps F's `.claude/rules/forge.md` of the snapshot out of the sessions that develop S: Claude Code would read it into every session that opens a file of the snapshot. The entry holds the snapshot's folder name, so 018-5 changes it together with the snapshot. `scripts/dev/run_tests.py` runs `test_light_close` class by class, because it is one of the longest.

**Departures that fall away.** Everything not named here and in the next table keeps its meaning and gets its new neighbour text or count.

| Row | Departures |
|---|---|
| 018-1 | P14 in `model-prices.json` and its test: F has the two models |
| 018-2 | the many references to sections of `CLAUDE.md` (REF, L5, T2, N6, N9, BR8, FX4, I6, ON4 and those of plan 004) become one common replacement (V1), each in the row of its file. P9 and RV2 to RV7 move from `review` to `_final-review.md`. 003-8 in `context-guard.py`: F now reads a compaction itself; its cases stay as tests, and what they still need stays too. MT9 and MT10 (two limits for two windows): F has one limit. VF2 falls, because `verify` no longer has the line; VF6 names the path of `_final-review.md` instead of that of `review`. RV1, the stop for a missing `code-review` or `testing`, stands in `review` as before and also in `light`, whose final review needs both; so the project of section 9 has these two layers beside its own |
| 018-2 | the question on the context window, by a bridge; 018-3 ports the rest |
| 018-3 | U9 stays and also covers a first key that is `on`, and the pair where the second key stays, which F's setup would take out (section 7). CT3 and CT6 are fitted to F's new "a list is an example" and to its own yes for exact words: the places that break a rule are named with the approval, no longer beside the rule. CT4 falls with the tag `[enforced]`, ON4 becomes V1, MT8 is F's own text now. CT2: where the business rules stand is still asked, but there is no 5.2 any more, so a rule itself goes where "Where a Rule Goes" says. EM1 keeps its reading of the two parts of a checklist beside V11 |
| 018-4 | The bridges (V10), but those of `setup`, `onboard` and `constitute`, which go with 018-3. BR8, N6, N9, T2 and the REF places of `conduct` and `_autonomous-mode` become V1. R1 to R3 stay in `research`, with their new neighbours: how an issue is read did not move to `_scout.md` or `_task-forming.md`. In A2 the words on the spec of a small change go, because there is none any more. The bridge in `research` leaves one clause (R5, below). V4 and V8 in new places: the scout of `research` (AG), and the runners and reviewers that Forge replaces when they are not installed (CD5, N12), are named as the plugin's, without that way out |
| 018-5 | none falls whole. HK2 in `push-guard.py` is written anew for the changed import and for the damaged config, which it looks for in the folder that the entry found (V15); AM5 gets no new place, because the two files stay on 1.85.0's text (V18); the first line of `context-guard.py` names the new event; three commands that `wip-commits.py` prints get the plugin's real path (P5). HK4 in `conductor-start.py` and V9 in `rules-check.py` lose the lines that caught every error; what they add stays, also that input which cannot be read counts as the main session's. AP1 is written anew, AP2 gets the model, RP3, PC1 and V12 new neighbours, V6 loses half a sentence (section 6). Setup's sentence that beside a `SOLITON_CONTEXT_*` value the key `autoCompactWindow` is not added gets a departure: not unasked, but a further run offers it (V14). Setup's list of missing keys leaves `autoCompactWindow` out for the same reason. `wip-commits.py` gets one import for the plugin's real path. `claude-version.sh` names in its first lines who calls it here (V16). In `_review-after-pr` the bullet on when to leave `--model` out becomes one line that says which model the session has and that each agent names its own (AP2) |

**Departures that would fit and be wrong**: the general rules say that `conduct` and `decompose` are not loaded by the Skill tool (G9). F lets the session start `decompose` now, so 018-2 writes `conduct` and `evaluate` there. In 018-5, `_final-review`: "Of `scripts/forge` run only what this prompt gives you" names F's folder without the slash that the common replacement looks for; S says "Of Soliton's scripts".

**New**

| Id | Where | What |
|---|---|---|
| V1 | `port_rules.py`, common | "`.claude/rules/forge.md` → section" becomes the name of the part that holds the section. "Key Rules", "Prompts for Agents" and "Talking to the User" stay in `_session-rules.md`, so the many references to them hold in texts of either version |
| V2 | `general-rules.py`, `hooks.json`, `_session-state.md`, the line in the skills | three parts instead of two: rules; commands and gates; records, compaction, commit forms, wrapper mode. The line that names the parts names three. "Commit Convention" so leaves `_session-rules.md`; the references to it in `research` and `refresh-docs`, which wait for later rows, change with it in 018-2. The test on 9,500 characters holds each |
| V3 | `rules-inject.py` | the table of S's agents (section 6); `.claude/soliton/` has to be there beside `constitution.md`; names by P4 |
| V4 | `runner-guard.py`, the runners | the types are `soliton:phase-runner`, `-opus`, `-haiku`. All three get the text of F's `runner`. No `own_agent.py` |
| V5 | `light`, Steps 3 and 4 | **an invention, for the wrapper form**. On the source's integration branch, or with no branch checked out, the approval message names under "What the user decides" the branch that will be made there: the ticket's key and a short name (`PROJ-12-discount`; without a key the name alone), without a prefix or a number of S's, because the client sees it and "Squash" reads the key from it. The yes covers it, and the user may give another name. On any other branch the message names that one as the branch the work goes on. The name stands in the page, under Choices, before the question, so that a new session finds it. Step 4 makes the branch before the first edit, and looks at each start of a session whether it is checked out; it starts at the commit that **Base** names since Step 1. The integration branch is `sourceIntegrationRef`, else what "Base Branch" of `_source-repo.md` puts in its place, without its question and without writing the profile; when nothing resolves there, every branch counts as one, and a new one is named. No question of its own. Section 10 |
| V6 | `light`, `_light-close`, `_source-repo` | the three corrections of section 6 |
| V7 | `_light-plan`, the page's line **Before code** | the page is a file of the project, so it names `light-step.py` without a path (P5). The skill, the reviewer's agent and the message after a compaction know the plugin's folder |
| V8 | `spec-reviewer`, `spec-reviewer-opus`; `independent-reviewer`, `-opus` | F's new agent comes under F's name, one per model (P14), with F's text and `disallowedTools`; `light` launches it from 018-2, the two gates from 018-4. S's `independent-reviewer` keeps its text and the one task that stays `general-purpose` in F: the auditor of the intent check, who sees nothing but the request and the code. `_intent-check.md` then names it itself, not by way of `_independent-gate.md`. From 018-5 on `independent-reviewer-opus` also runs the bug pass and the verification of `review-pr` (section 6, g), and its description says so; its text stays. F's way out for a project's own `spec-reviewer` falls |
| V9 | `rules-check.py` | only its second half: after a compaction a light task is told to read its page and its rules again. **New** (018-1): it is silent when the input has an `agent_id`, as HK4 in `conductor-start.py` (plan 010): a subagent that has compacted itself does not carry on the light task of the main session |
| V10 | the bridges of section 4 | F's new words for one place in a text that is still on 1.81.2, each until its row; and item 3a of `_writing.md` left out until 018-4 |
| V11 | `check-enforcement-map.py` (EM1) | F adds the shared parts when the map names a command. In S: `$CLAUDE_PLUGIN_ROOT/lib/_*.md` when it names a skill of the plugin |
| V12 | `light-step.py`, `rules-for.py`, `delivered-sizes.py`, `code-state.py`, `project-docs.py` | the lists of F's own folders lose `scripts/forge/`; commands they print carry the plugin's real path. `light-step.py` reads its step files from the plugin and fills `<PLUGIN>` in; `renamed()` of `rules-for.py` reads the plugin's `templates/constitution.project.md`, or it would silently check nothing. **New** (018-1): `rules-for.py` takes no path of the plugin in a prompt for a file of the project, because a prompt names the plugin's files by their real path; F's files lie in `.claude/` and `scripts/forge/`, which F's list of its own folders leaves out |
| V13 | texts that name a release of F ("before 1.82.0") | as U1: S says by what the file lacks that it is older |
| U8, new places | `light` (step 0.4 of `specify`), `_light-close` (steps of `finalize`) | they run a step from another skill's file, where the plugin's folder stands as `${CLAUDE_PLUGIN_ROOT}`: each names the script's path itself, as in plan 017 |
| SW26 | setup, 3.0 and 3.1.2; "What is there stays" | **New** (018-3). F's step for `AGENTS.md`, with S's names for the general rules, and with F's sentence on a `CLAUDE.md` and an `AGENTS.md` that are one file. It runs when `CLAUDE.md` **and the project config** are written: `agents-md.py` knows the inner repository of a workspace by `SOURCE_ROOT`, which F writes only later, so on F's first run in wrapper form the line is missed (tried; a point for F's developer). The overview names what loads each file before the yes. It gets `--root .`: on a first run there is no `.claude/soliton/` yet, and the script would take the top of the git repository for the project |
| SW2, S33, new parts | setup, "Check first", 3.3 | **New** (018-3). Who moves a project from F by hand also removes `.claude/rules/forge.md`, F's general rules since 1.82.0. The rules on `.env` and on a force push are added only where the project has none of its own on either: F's `update.sh` offers them so, and S's merge would otherwise bring back what the user took out. `settings.local.json` is read for this and for the context limit, as F's script does |
| CO4, U8, new places | `constitute`, PHASE 3; `evaluate`, the agent's prompt | **New** (018-3). CO4: a constitution that is still the stub of an earlier setup is written from today's template, with its values and the lines that the user added to a project section; the older general sections stay behind. F's setup replaces such a stub; S's touches no constitution, so without this the old form would stay for good. U8: the agent that sizes tickets reads the skill's file itself, and its prompt says where the plugin's folder is |
| U6, new part | `check-breakdown.py` | **New** (018-4). F refuses a task for one of its own agents, `runner`, `scout` and `spec-reviewer`, which it knows by the mark in the file. S's agents carry no mark, so a list in the script names them with their `-opus` and `-haiku` forms, as the intro of `_agent-assignment.md` does |
| R5 | `research`, "Existing spec" | **New** (018-4; the maintainer, 2026-12-30). Of the bridge there one clause stays until F has it: an unfinished `light-plan.md` is also taken from the directory of the branch `spec/<directory>` when it is the same request. By F's words it is found by the ticket only. A light task without one that goes on on the full path would keep its page `Open`, and the guards would refuse all its code |
| V8, new part | `independent-reviewer`, `-opus` | **New** (018-4; the maintainer, 2026-12-30). The description alone says what is true from this row on: `verify` launches it, and it reviews no spec and no breakdown. The body stays word for word. 018-5 changes that of `-opus` once more, when `review-pr` launches it too |
| P5, new places | the constitution's template | a file of the project: "Soliton's `storage-rules.md`", "Soliton's `_session-rules.md`", "Soliton's `rules-for.py check`", without a path |
| V14 | setup, "A Further Run" | **an invention, for the plugin form**: it takes the place of the list that F's `update.sh` prints at its end. Besides what is missing it names what is older than S now writes: a server in `@latest` or an older version, all MCP servers switched on, the second review key (but where section 7 keeps it), an old context limit, an `AGENTS.md` nobody reads, and lines of the project's own that send work the old way. Each is asked, nothing is changed unasked. A No is not recorded: the next further run, which the user starts, names it again. **From 018-5 on** also a `SOLITON_CONTEXT_WARN` or `STOP` beside a compaction window, and the offer of `autoCompactWindow` says what it brings; it then also comes beside a `SOLITON_CONTEXT_*` value of the project's: beside `WARN` or `STOP` with the word on the stop that goes, in the place of a `SOLITON_CONTEXT_WINDOW` `200000` as `200000`, and with the offer to take out an old large limit. The ratchets without a `locationsCommand` are named. By the review of 018-5 it also names a window in the user's own settings, which it never changes, offers `200000` beside a larger window too, and offers nothing where compaction is switched off, because the stop holds there. Otherwise both are what F's `update.sh` says since 1.88.0, but for the `200000`: F suggests 285000 there too, which its own docs call too large for such a model. Section 10, question 10 |
| V15 | `hooks.json`, the entry of `push-guard.py` (018-5) | **an invention, for the plugin form**: F's entry, with S's switch and the plugin's path, and before it the way up to the folder with `.claude/soliton/`, which the guard gets in `SOLITON_PUSH_GUARD_PROJECT` (section 6, f). It takes the place of `test ! -f … \|\|`, which stays in the entries that do not go through `run-hook.sh` (V17). Its message names what S needs: `python3`, the plugin's files (a new session after an update finds them) and a config that is whole. F's `HookEntryTest` is ported onto it, and its cases also run from the source repository, from a folder in it, through a link to that folder, and from a repository beside the project |
| V16 | `scripts/claude-version.sh`; setup, "Check first" (018-5) | F's script `tools/claude-version.sh`. **Where it is called is an invention, for the plugin form**: F's installer and `update.sh` call it; a plugin has neither, so setup does, in a first and in a further run. As in F it names an old version and goes on. Its test reads the number in `plugin/README.md` |
| V17 | `hooks/run-hook.sh` and eight entries of `hooks.json` (018-5) | F's script and F's entries, with S's names. **Two points are inventions, for the plugin form.** (1) It speaks only in a project of S: before the message it goes the way up of V15 to a folder with `.claude/soliton/`, and so does the entry that speaks at the start when the script itself is gone. F's hooks lie in the project; S's run wherever the plugin is on, and must be silent elsewhere (`docs/spike/S3.md`). (2) The repair that it names: a new session, because an update of the plugin can take the old files away from a running one; if that does not help, update the plugin or install it again. F's `test_run_hook.py` is ported onto S's entries, and its cases also run from the four other places of V15. Section 6 (g) has the entries and what was tried |
| V18 | `nested-wait-guard.py`, `nested-pending.py` with their tests; the words of `wave-preflight.py`; the lines on it in `conduct`, `_autonomous-mode` and `run-hook.sh` (018-5; the maintainer, 2026-12-30) | **a departure: 1.85.0's watch over agents stays.** F 1.86.0 watches background commands only, because by the docs Claude Code holds a subagent in a terminal until its agents are done. The probe of section 9 (a) shows that it does not: on 2.1.358, in auto mode, a runner handed back 2.5 seconds after it had started two agents, the guard of 1.88.0 let it pass, its report reached the main session in the same second, and the agents ended 62 seconds later. Only the notice "task completed" came after them. So the four files are not compared with 1.88.0: `test_port_autonomous_hooks.py` holds the checksum of each as 018-1 to 018-4 ported it (`KEPT_FROM_1_85_0`), and `test_forge_versions.py` names the reason. The row falls when F watches agents again, or when a probe shows that Claude Code holds the runner. The point goes to F's developer |

## 9. Measurement

**No comparison with F for each row**, as in plan 017: the text is F's, proven byte for byte. This is an exception to the rule in `CLAUDE.md`; the maintainer has approved it (section 10). Small runs show that the changed thing works in the plugin form. One attempt per cell, a second only after a miss that a changed text explains. The forecast is no ceiling.

| Row | Run | Passes when | Forecast |
|---|---|---|---|
| 018-1 | none: tests, F's own ones among them, also in wrapper form | `check.sh` is green | $0 |
| 018-2 | **one light task from request to close**, in a small invented project in wrapper form: a workspace, a source repository of its own on its default branch, a short constitution, one layer of its own beside `code-review` and `testing`, one area document with a `[confirmed]` rule. The request is given in plain words and changes that rule. Answers come from a prepared sheet. `MERGE_MODE` `local`, `REVIEW_BEFORE_PUSH` `off` | the door names the light path without a command; the approval names the source's branch, and it is made (V5); the changed rule is a question of its own, with both wordings; no source file changes before the yes; both readers of the plan ran its **Before code** line (V7); `rules-arrived.py` finds in the transcripts that every reviewer got the rules for its files, the approved one first, and `scout` none; the document holds the confirmed words exactly; both repositories end with one commit, and the squash accepts the evidence without an excuse in the summary; no hook refused a right step | $8 to 16, 45 to 90 min |
| 018-3 | (a) a further `/soliton:setup` in a project of 0.2.0 with `REVIEW_PR_AFTER_OPEN` `off` alone, `@latest`, all MCP servers switched on and an `AGENTS.md`; then one question to a fresh session | each of the four is offered, with the permission rules and `autoCompactWindow`, and written after the yes; the No to the review stands under the new key; nothing changes that was not offered; and the session knows a rule of `AGENTS.md` | $1 to 2, 5 min |
| 018-3 | (b) `/soliton:constitute` in the same project, whose constitution is still the template | the rules have the one form (`rules-for.py check` is clean, and the file has `**Format**: 2`), a business rule found in the code is not among them | $1 to 2, 5 to 10 min |
| 018-3 | (c) `/soliton:refresh-docs` after a change of three files, one of which breaks a `[confirmed]` line | every file is answered; the marked line stays and the user is asked which is wrong | $1 to 2.5, 5 to 10 min |
| 018-3 | (d) `/soliton:evaluate` on three invented tickets in a list, one of them unclear | two sizes with places, and questions in place of the third | $0.5 to 1.5, 5 min |
| 018-4 | (a) `/soliton:research` and, in a new session, `/soliton:specify` up to the approval, on a small request with one new business rule | the report has the scout's facts and the confirmed task; the spec has the rule's words, asks nothing twice and names what it chose unasked | $3 to 6, 25 to 40 min |
| 018-4 | (b) one task of `/soliton:implement` by a `soliton:phase-runner` with the conductor's prompt | the engineer it launches gets its layer and the project's rules; the runner changes no source file and the guard stops no right step | $1 to 2.5, 5 to 15 min |
| 018-5 | (a) **before anything is changed**: a probe in a terminal, in auto mode, on Haiku, as in plan 010, with a throwaway plugin and the guard of 1.88.0, which is that of 1.86.0. A runner starts two agents that take a minute each and is told to hand back at once, without waiting | it counts only when the transcript shows that the runner handed back or ended its turn while an agent was at work; otherwise once more with other words. Then: the runner's report reaches the session only after both agents have ended, by the times in the transcripts. What the report says is not judged. If not: section 6 (f) | under $0.2, 5 min |
| 018-5 | (b) a session on Haiku in an autonomous project, with the plugin's own `hooks.json`; once whole, once with `push-guard.py` taken out of the copy and `context-guard.py` damaged | whole: `ls` runs, a push to the default branch is refused with its rule, and no hook is named. Otherwise: the start names `context-guard.py` with its reason, and it is not named again after a turn that reads a file; `ls` is refused with the entry's message, and the session stops and says so | under $0.2, 5 min |
| 018-5 | (c) `/soliton:fix` for one bug in the source repository, given in words, in the project of 018-2 with the layers `code-review` and `testing` beside its own. Before the start a source file that has nothing to do with the bug is changed and not committed; by the prepared answers it is the user's | in the transcript, `task-review.py record` wrote the source's commit into the marker, and the squash took both repositories, at once or after the session did what its lines say; the source has one new commit, and no `[WIP]` is left in either repository; the user's file is changed and uncommitted as before; the report has **Not checked** when the squash printed something for it, and only then | $1.5 to 3, 10 to 15 min |
| 018-5 | (d) `/soliton:implement all` on the feature of plan 003, in the project that was converted for S there; the worker brings it to the form of 1.88.0 where a start check asks for it. `CLAUDE_CODE_AUTO_COMPACT_WINDOW` is `150000`: the note then comes from 100k on and the compaction near 117k, and that session had 97k at its first agent, 112k after task 1 and 68k after a compaction. The prepared answers cover the review checkpoint before task 3 | at least one compaction before the last task; no pause for the context, and nobody is asked for `/compact`; between two compactions the note comes once per 10,000 tokens; `session-state.md` has the **Run** line; after the compaction the session goes on by itself with the next step; each full check covers every task finished since the one before. A stop at a second blocking review, which this feature has had twice, is no miss: what ran until then is judged, and the cell runs once more only when no compaction came before it | $4.5 to 7, 15 to 25 min |
| 018-5 | (e) **the light task of 018-2 once more**, with the same project, request and answers, but with `DELIVERY_MODE` `autonomous` and without `REVIEW_BEFORE_PUSH`, so that the session starts the independent review itself. The sheet gets one more answer, to the question on the review's findings: leave them, with a reason; those above Info and Low then stand in `reviews/accepted.md`, but for the pre-existing ones. The project gets one ratchet with a `locationsCommand` whose count stands above its baseline from the start, for a reason in code that the task does not touch | the light path ends as in 018-2, with one commit in each repository; the old count is `ABOVE BASELINE`, a Warning that is dropped with its reason, and no line of a ratchet is Critical; each finding of the final review but Info, Low and Suggestion has its line in the page. Then: `review-request.py` wrote the request, and it holds the user's answers under "Answers"; the review session runs on `claude-sonnet-5-6`, the bug pass is `soliton:independent-reviewer-opus` on Opus, and so is the verification when a finding was selected for it (with none selected there is no such launch, and that is no miss); `/code-review` was called with the full hashes of the range, and its findings came back; the report is whole by step 3 and the tree clean; in that report nothing is Critical but by the list in `_review-pr-verdict`, and no finding only wants a settled answer otherwise. A launch that a guard refused and that then ran in the foreground is no miss. Written down without a pass line: the cost of the review alone, and the size of the main session beside the 172,000 of 018-2 | $9 to 12, 20 to 30 min |

**018-2 to 018-4 together: about $16 to 33 and 1.5 to 3 hours of runs.** The light run has F's figures behind it ($10 to 23 and 55 to 105 minutes on real tickets of small and middle size); the task here is smaller. The others have the cells of plans 009, 010 and 017 ($1 to 2.7 each). **The whole port**: plan 017 took 2 h 15 min from the first row's start to the last merge, runs included, for about half of this text. That makes some 4 to 7 hours of work here, half of it 018-2.

**018-5: about $15 to 22.5 and 55 to 80 minutes of runs**, by the runs of `fix` ($1.2 to 2) and `implement` ($4 to 5.3) in plans 003, 005 and 017, by the light run of 018-2 ($5.16, 9 minutes) and by F's two figures for the review. 1.86.1 to 1.88.0 add $9 to 12 of it, all in (e). The row itself some 2 to 2.5 hours from its start to the last review, runs included: by their commits 018-1 took about half an hour and 018-2, the largest row, about one hour with its run; this row has about a fifth of that instruction text, but some seven times its hooks and scripts, which are mostly taken as they are, and twice its tests; its runs alone take about an hour. The forecast is no ceiling here either.

**Not shown here, left to use**: a light task with a pull request and its independent review; very large work and its division, on GitHub too; `constitute applies-to`; a light task continued after a compaction; a plan and a breakdown on the new texts; the update of an open pull request; a second independent review; a whole conductor run. Of 1.86.0: a conductor's run over a compaction; a fix with several findings, with a review that blocks, or closed with a reason; a runner in VS Code or the desktop app, where nested agents run in the background too and the docs promise nothing; setup naming an old Claude Code or a stop beside a window. Of 1.86.1 to 1.88.0: a BLOCK for a planted defect (F has run it live, and S has the same words); the message of a broken hook in the terminal and the desktop app; a review of a pull request by its number, and one outside print mode; the full path with the new count of growth; a merge of the integration branch during a task; a light task that passes 212k without a window. Tests and the comparison of texts hold these.

## 10. For the approval

**Answered on 2026-12-28** by the maintainer: yes to all four, each as recommended. The answer stands at each question. They are answers to these questions only; whether the plan is approved stands in section 12.

**Reviewed again on 2026-12-28**, as the maintainer asked, by a reviewer that had not seen the plan before: the answer to the last must-fix point of the third round, which section 12 calls not reviewed again, and the four answers here. No must-fix point; five should-fix points on sections 4, 7 and 8, settled in the text and looked at once more, with none left.

1. **The measurement**: no comparison with F for each row, one light run and six small cells instead (section 9). Recommended: yes, as in plan 017. **Answer: yes.** The exception to the rule in `CLAUDE.md` is approved.
2. **V5, an invention**: in a workspace around a client's repository, F's light path writes its commits to whatever branch is checked out there, the client's default branch included. (a) Soliton names a branch of its own there in the approval message and makes it after the yes: recommended. (b) As F: only the README warns. (c) Wait until F has an answer; until then as (b). **Answer: (a).** V5 is approved as section 8 has it.
3. **V14, an invention**: a further run of setup names what is older than S now writes, because no `update.sh` does it. Recommended: yes. Otherwise it stands in the changelog only. **Answer: yes.** It names what is out of date and asks about each.
4. **The four points of section 6 on the wrapper form** go to F's developer. Recommended: yes, by the maintainer, as with the seven points of plan 017. S does not wait for the answer. **Answer: yes.** The maintainer passes them on.

**For 018-5, answered on 2026-12-28** by the maintainer: each as recommended; the answer stands at each question. The text of this row was added on 2026-12-28 after the plan was approved, on the maintainer's order; the answers above do not cover it. Section 12 speaks of the plan without it. Three rounds of independent review of this text on the same day: five must-fix points, then one, then none; the smaller points are settled too.

5. **V15, an invention**: how the push guard refuses when it fails. (a) F's entry, with the way up to the project: recommended. (b) F's entry as it is: in a session that was started below the project or in the source repository, the guard is then off, which it is not today. (c) As today: a guard that fails lets everything through. **Answer: (a).**
6. **V16 and the addition to V14, inventions**: setup names an old Claude Code and a stop beside a compaction window, because S has no installer and no `update.sh`. Recommended: yes. Otherwise only the README and the changelog say it. The number 2.1.352 is F's, from F's own sessions; S has measured on 2.1.356 and later, and nothing older. **Answer: yes.**
7. **The measurement of 018-5**: no comparison with F, four small cells (section 9), as in question 1. Recommended: yes. The first, the probe in a terminal, decides whether the watch over agents falls; without it S would rely on a sentence of the docs. **Answer: yes.** The exception to the rule in `CLAUDE.md` is approved.
8. **When the plugin's version is raised**: sections 3 and 11 say after 018-4. Recommended: once, after 018-5. Otherwise a project first gets the stop at 212k and shortly after loses it again. **Answer: once, after 018-5.**

**For 1.86.1 to 1.88.0 in 018-5, answered on 2026-12-30** by the maintainer: yes to all three, each as recommended; the answer stands at each question. The text was written on the same day, after the maintainer had decided that 018-5 takes 1.87.0 and then, on the question whether it waits with 1.88.0, all of 1.88.0 at once; the answers above do not cover it. Two reviewers who did not write this text read it on that day, the first before 1.88.0 was added: three must-fix points, then one, and none when the second looked again; the smaller points are settled too.

9. **V17, an invention**: how a hook that does not work says so in the plugin form. (a) F's script, silent outside projects of Soliton, with a repair that fits a plugin: recommended. (b) F's script with only its names changed: whoever has the plugin on for all repositories then gets the message in every one of them. (c) As today: an error inside the context guard, the start note, the rules check or the commit check, and a missing file, pass without a word; a hook that cannot start at all leaves it to Claude Code to show something, which does not say what is no longer checked. **Answer: (a).**
10. **The addition to V14, an invention** like V14 itself: what F's `update.sh` says since 1.88.0, a further run of setup says in S. It offers the compaction window also in a project with context values of its own (in the place of a `SOLITON_CONTEXT_WINDOW` `200000` as `200000`, where F would say 285000), and says that this takes away the stop for every session but a light task, which has none; and it names the ratchets that cannot say where they count. Recommended: yes. Otherwise the user hears of the window only from the guard, once a light task has reached the project's own stop value, and of the ratchets only from the changelog. **Answer: yes.**
11. **The measurement of 1.86.1 to 1.88.0**: no comparison with F, as in questions 1 and 7; one cell more, the light task of 018-2 with its independent review, and a damaged hook in (b). Recommended: yes. It is the largest cell of the row, about $9 to 12, but the only run of the way that every light task in autonomous mode takes, F has not run that start live, and it shows what the same task costs and how large it gets on the new text. The smaller choice is the review alone on a prepared change, $3.5 to 5.5: it says nothing about the changed light path. **Answer: yes**, the larger choice: the light task of 018-2 again with its independent review, and the damaged hook in (b). The exception to the rule in `CLAUDE.md` is approved.

## 11. What is left out

| What | Why |
|---|---|
| everything marked "none" in section 5 | the installer, checksums and F's own notes have no place in a plugin; what they do for a project is in section 7 |
| F's light path without the full path's texts, as a first quick version | half of them are the same files; it would be ported twice |
| the rules delivered only for the files of one implementer when several start together | it would need a type for each layer or a change to F's hook; more rules than needed do no harm |
| a branch in the source repository for the full path | F and S leave it to the user, and the README says so; only the light path starts without any preparation |
| the MCP servers in the plugin | section 6 (e) |
| F's tests of its texts as a whole, `test_no_quotas.py` above all | the comparison of texts holds them |
| a release of F after 1.88.0 | 018-5 takes the tag `v1.88.0`; a later one is the maintainer's to add, as 1.81.1 and 1.81.2 were in plan 017 |
| a raised plugin version | the maintainer's step, after 018-5 (question 8) |

## 12. Status

`done`, 2026-12-30, by the maintainer: every row is merged; the plugin's version goes to 0.3.0, once and after 018-5, as question 8 says. Before that `approved`, 2026-12-28, by the maintainer: yes to the four questions of section 10, as recorded there; 018-1 `ready`; 018-2 `ready` on 2026-12-29, with 018-1 merged. On 2026-12-30, with 018-2 merged, the maintainer: the ninth pass point of 018-2 counts as met, because the hook had delivered the rules and F asks for the line only when it has not; the gaps that 018-2 found (no directory for a light task without a ticket in `research`, the Do NOT line of `_fix-change.md` that `fix` 4.1 no longer has, V5 and V6) go to F's developer with those of section 6; a small light task reached 172k tokens of context, near the first guard limit of 187k, which does not stop a light task: 018-5 takes this up with `context-guard.py`, and it goes to F's developer too. F 1.86.1 and 1.87.0 were released on 2026-12-28: 018-3 and 018-4 stay on 1.85.0, and 018-5 takes the later releases, cut by an amendment of this plan. With 1.88.0 released on 2026-12-29, 018-5 takes F 1.88.0 (1.86.0, 1.86.1, 1.87.0 and 1.88.0 together, one snapshot), and questions 9 to 11 were answered as recommended (the maintainer, 2026-12-30). 018-3 `ready`. Later that day, with 018-3 merged, the maintainer: yes to CO4 of section 8; the example rule R-57 that `check-enforcement-map.py` counts stays as F has it and goes to F's developer, and so does the order in F's setup that misses the `AGENTS.md` of an inner repository on a first run. 018-4 `ready`. On the same day, during 018-4, the maintainer: `research` keeps the clause for a light task without a ticket as a departure until F has it (R5), and the description of `independent-reviewer` is corrected, its body unchanged; both stand in section 8. 018-5 `ready`, with 018-4 merged, and merged the same day: every row is in. Three rounds of independent review on 2026-12-28: seven must-fix points, then five, then one; all are settled in the text. A fourth review, by a reviewer that did not write the text, read the answer to the last one and the four answers: no must-fix, five smaller points, all settled. Row 018-5 was cut from F 1.86.0 on 2026-12-28 too, on the maintainer's order, and questions 5 to 8 were answered as recommended; it stayed `draft`, also with the amendment to 1.88.0, until 018-4 was merged.
