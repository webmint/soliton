# Plan 010: `review-pr` and `conduct`, with autonomous mode

Block 4 of `docs/BRIEF.md`, step 6 of the order in plan 003, section 4. Ordered by the maintainer on 2026-12-23, to be written while the rows of plans 005 to 009 are running. The authority is the brief: section 2, item 12 (the guards travel with the plugin) and item 13 (a skill starts agents and sessions only with what Claude Code itself offers).

**The rules are those of plan 003, section 5, P1 to P15.** They hold here and are not repeated; "P…" is one of them. The ids of earlier departures (I, L, C, G, X, FX, AA, R, S, RV, VF, FN, SW and H of plan 009) keep their meaning. No rule had to be changed.

**In scope**: the two commands; the step files `_autonomous-mode`, `_review-after-pr` and `_review-pr-config`; the hooks `push-guard.py`, `nested-wait-guard.py` and `conductor-start.py` with the module they share; the scripts `nested-pending.py`, `pr-tree.py` and `spec-cost.py` with its price table; the agents that run a phase; what these force in texts that are there, setup's two questions among them. **Not in scope**: `audit` and `decompose` (step 8), any change to what the other skills do in autonomous mode.

Written against `main` at `64f4b1d`. Not merged then: 005-4, 006-4, 006-5, 007-3, 007-4, 008-2 to 008-6, 009-4 to 009-8. Section 10 says what they can change.

## 1. Goal

A Soliton user names a task, and the session takes it from research to an open pull request. It runs each phase of the workflow in a subagent of its own, stays small itself, and asks only for what must stay the user's: every spec, every plan, the pull request before it opens, and what the sources of truth do not answer. Hooks hold it to pushing feature branches and nothing else. `/soliton:review-pr` reviews any pull request from the outside, also one that never had a spec, and changes nothing. Manual mode stays as it is. All as in Forge 1.73.1.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the two skills | `.claude/commands/frg/review-pr.md`, `conduct.md` |
| the step files | `.claude/commands/_autonomous-mode.md`, `_review-after-pr.md`, `_review-pr-config.md` |
| the hooks and their module | `.claude/hooks/forge/push-guard.py`, `nested-wait-guard.py`, `conductor-start.py`, `forge_config.py`; the registration in `settings-hooks.json` beside them |
| the scripts | `scripts/forge/nested-pending.py`, `pr-tree.py`, `spec-cost.py`, `model-prices.json` |
| the tests | `tests/hooks/test_push_guard.py`, `test_nested_wait_guard.py`, `test_conductor_start.py`; `tests/scripts/forge/test_nested_pending.py`, `test_pr_tree.py`, `test_spec_cost.py`; `tests/templates/test_autonomous_points.py` |
| setup's questions | `.claude/commands/frg/setup-wizard.md`, lines 256–279, 538–540 and 588–590 |

**Inventions**, each forced and each named again where it stands: the three agents that run a phase (P14, section 6); the sentence GR1 on the variable in a skill that is read as a file; the silence of the start note in a subagent (HK4). Everything else that is not Forge's is called **new wording**.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 010-1 | The three hooks with `soliton_config.py`, **not registered**, and `nested-pending.py`; their tests (section 7) | mechanical | — | claude-opus-5-6 / medium | merged |
| 010-2 | `pr-tree.py`, `spec-cost.py`, `model-prices.json`; their tests (section 7) | mechanical | — | claude-opus-5-6 / medium | merged |
| 010-3 | The three step files and the test of the points (section 5) | mechanical | — | claude-opus-5-6 / medium | merged |
| 010-4 | The probe; the local remote and the made-up `gh`; the frozen starts, the answers, the checkers; the Forge run of `review-pr`; first part of `docs/measurements/010-review-pr-conduct.md` (section 8) | mechanical | 006-3, 008-3 | claude-opus-5-6 / high | merged |
| 010-5 | The skill `review-pr`, setup's half question on pull requests (H3), the documentation; then the comparison | behaviour | 005-4, 007-3, 008-4, 009-6, 010-2, 010-3, 010-4 | claude-opus-5-6 / high | merged |
| 010-6 | The skill `conduct`, the three agents, the registration of the hooks, GR1, `_session-flow.md`, setup's question on delivery (H2), the documentation; then the cells and the run | behaviour | 005-4, 006-4, 006-5, 007-3, 007-4, 008-4 to 008-6, 009-6, 010-1 to 010-5 | claude-opus-5-6 / high | merged |

- **What can start before the skills of plans 005 to 009 are merged**: 010-1, 010-2 and 010-3, as soon as this plan is approved. Everything they need is on `main`. In 010-4 the probe, the made-up `gh` and the start for `conduct` can too; its start for `review-pr` is made from a start of 008-3, so the row as a whole waits for that one.
- **Why these four are `mechanical`**: nothing in the plugin runs or reads what they add. The hooks are files without a registration. The texts that name `_autonomous-mode.md` do so for a session that is a conductor's runner, and without `conduct` there is none: the file's own first rule sends everybody else back to the interactive form.
- **What runs side by side**: 010-1, 010-2 and 010-3 with each other, with 010-4 and with every row of plans 005 to 009. The paid runs of 010-4 wait for the lock like all others.
- **010-5 and 010-6 go one after the other** and beside no behaviour row of another plan. They are last: `conduct` runs every skill of the workflow. 010-5 comes first because the end of a conductor's run is a `review-pr`.

  | Row | Writes |
  |---|---|
  | 010-1 | `plugin/hooks/soliton_config.py`, `push-guard.py`, `nested-wait-guard.py`, `conductor-start.py`; `plugin/scripts/nested-pending.py`; `tests/test_push_guard.py`, `test_nested_wait_guard.py`, `test_conductor_start.py`, `test_nested_pending.py`, `test_port_autonomous_hooks.py` |
  | 010-2 | `plugin/scripts/pr-tree.py`, `spec-cost.py`, `model-prices.json`; `tests/test_pr_tree.py`, `test_spec_cost.py`, `test_port_autonomous_scripts.py` |
  | 010-3 | `plugin/lib/_autonomous-mode.md`, `_review-after-pr.md`, `_review-pr-config.md`; `tests/test_autonomous_points.py`, `test_port_autonomous_texts.py`; one line in `tests/test_repo.py` |
  | 010-4 | `docs/measurements/010-review-pr-conduct.md` |
  | 010-5 | `plugin/skills/review-pr/`; `plugin/skills/setup/` (H3); `plugin/lib/_session-flow.md` (one name); `plugin/README.md`; `tests/test_port_review_pr.py`, one line in `tests/test_repo.py`, the tests of the changed files; the result file |
  | 010-6 | `plugin/skills/conduct/`; `plugin/agents/phase-runner.md`, `phase-runner-opus.md`, `phase-runner-haiku.md`; `plugin/hooks/hooks.json`, `general-rules.py` (GR1); `plugin/skills/setup/` (H2); `plugin/lib/_session-flow.md`; `plugin/README.md`; `tests/test_port_conduct.py`, the tests of the changed files; the result file. After the probe: `plugin/lib/_autonomous-mode.md` and `plugin/hooks/nested-wait-guard.py` (AM5, AM6, the log), with their tests. By the coordinator's order also `plugin/skills/research/SKILL.md` |

- **Shared files**, where each row adds and removes only its own lines: `CHANGELOG.md`, the list of P11 in `tests/port_rules.py`, `tests/test_repo.py`. 010-1 takes its hooks and `nested-pending.py` off that list, 010-3 the step files that stand on it (`_autonomous-mode.md` names `hooks/nested-wait-guard.py`, which is not on the list: 010-3 adds it when 010-1 is not merged yet, and 010-1 takes it off), 010-5 and 010-6 their skills.
- Every row that writes instruction text gets the independent review of the worker role. For a ported file the reviewer reads the departures and what is around them; the test proves the rest.

## 4. What the two skills use, and what waited for them

| Used | By | Comes from |
|---|---|---|
| `_writing.md`, `storage-rules.md`, `_recovery.md`, `_implement-pipeline.md`, `_source-repo.md`; `gate.sh`, `wave-preflight.py`, `wip-commits.py`, `comment_lint.py`, `context-guard.py`; the reviewer with the layer `code-review` | as named in the texts | plan 003, there |
| the general rules; the project's part of a checklist | both | plan 004, there |
| `soliton:explorer` | the runners | 004-5, there |
| `soliton:qa-engineer` with the layer `testing`; `_agent-assignment.md` | `review-pr`; the rebase runner | 005-4; 005-1, there |
| `_approval.md`, `_independent-gate.md`, `_intent-check.md` | `conduct` and its runners | 006-2, there |
| `soliton:security-reviewer` | `review-pr` | 007-3 |
| `comment-claims.py`; `soliton:performance-analyst`; PHASE 3 and PHASE 4.7 of `review` | `review-pr` | 008-1, there; 008-4 |
| the skills `research`, `specify`, `plan`, `breakdown`, `implement`, `review`, `verify`, `fix`, `finalize` | `conduct` | 005 to 008 |

### The sentences that waited for `_autonomous-mode.md`

Every ported text keeps Forge's sentences for a conductor's runner (P11). They are true, all at once, when three things hold: `_autonomous-mode.md` is in the plugin (010-3), a runner's prompt begins with `Soliton conductor mode,` (`conduct`, 010-6), and the project's `DELIVERY_MODE` is `autonomous` (H2, or by hand). None of them is changed here.

| File | Points and stops named there |
|---|---|
| `implement` | `checkpoint`; not set up, or an agent or layer missing: STOP 4; a breakdown not approved, a blocked task: STOP 6 |
| `_implement-pipeline.md`, `_recovery.md` | `task-review`; an unclean start: STOP 5; `recovery`, and files nobody claimed: the user is asked |
| `_multi-task-continuation.md`, `_context-maintenance.md` | `checkpoint`, `context`; a failed batch gate: STOP 6; the session state is skipped |
| `_source-repo.md` | `commit`; an unclean source: STOP 5; a client's hook that refuses: STOP 4; "Rebase", "Pull Request" |
| `storage-rules.md` | `ticket`, `scope`; the folder `runs/` |
| `_specify-checks.md`, `_plan-checks.md`, `_intent-check.md` | `small-change`, `clarify`; `intent` |
| `_approval.md`, `_independent-gate.md` | `specify`, `plan`: the section "Conductor Mode"; which runner runs which gate |
| `_fix-change.md`, `_session-rules.md`, `_session-flow.md`, `spec-gate.md` | `fix`; the ledger, "Delivery Mode"; SG-26 |
| to come: `fix` (005-4) | `fix-scope`, `fix`; the squash: STOP 5; FX1 and FX5: STOP 4 |
| to come: `research` (006-4), `specify` (006-5) | `ticket`, `existing-spec`, `jira-site`, `scope`, `research-save`, `branch`; `default-branch`, `audit-gate`, `spec-type`, `clarify`, `small-change` |
| to come: `plan` (007-3), `breakdown` (007-4) | a re-run; `breakdown`; the four reasons for STOP 6 |
| to come: `verify` (008-5), `finalize` (008-6), `review` (008-4) | `bugs`, `intent`, REJECTED: STOP 6; the squash: STOP 5; `review` lists what blocks |

Some stops of the port's own have no such sentence: the stop without `.claude/soliton/` in most skills, and the missing layers in `review` (RV1). They get none. `conduct` makes both checks itself before the first runner (H and CD3), so no runner meets them. `tests/test_autonomous_points.py` compares the points of the index with the sentences in the skills, the step files and `storage-rules.md`, as Forge's test does; until all skills are there it knows by P11's list which of them are missing.

## 5. The texts

All old texts below were laid over Forge's files with `tests/port_rules.py` on 2026-12-23, in a throwaway copy of `main`, after the replacements of P2 to P5: each occurs exactly as often as said, and no name of Forge is left. The rules of `tests/test_repo.py` then found four things, all expected: the two bare variables (PC1, RP3), and `soliton:security-reviewer` and `soliton:performance-analyst`, which were not merged. Where a text of an earlier plan is merged with other words than quoted here, the merged form holds and the item names the difference.

### In both skills

| # | Where | Departure | Why |
|---|---|---|---|
| H | `review-pr`: before "## Configuration"; `conduct`: before "## PHASE 0" | the three paragraphs of plan 006, "The head of both skills", with the name of the skill: the stop without `.claude/soliton/`, the `<PLUGIN>` line, the line on the general rules word for word as in `implement` | plugin form, P5, plan 004 |
| REF | `` `CLAUDE.md` → "Prompts for Agents" ``, "Talking to the User" | `` `_session-rules.md` → `` the same section; so in `_autonomous-mode.md` | plan 004 |
| P4 | `refs/forge/` (13 times in `review-pr`), "Forge's own records", "Forge conductor mode, phase runner.", the folder `forge` under git's (2 in `conduct`) | the same with Soliton's name | P4 |

The frontmatter of `conduct` stays field by field, `disable-model-invocation: true` included (P3): only the user starts it, by its name or by asking for work.

### `_autonomous-mode.md` (010-3)

| # | Where | Departure | Why |
|---|---|---|---|
| P4 | "When It Applies" 2; "What Every Runner Follows"; "Rebase Runner" | "starts with `Soliton conductor mode,`"; "invokes the Soliton skill its prompt names"; "No Soliton skill, never `/soliton:fix`" | P4 |
| AM1 | "Self-Approval", first item | "When its checklist says `**Gate**: off` (or the file is missing)" → "When the project's part of its checklist says `**Gate**: off`" | plan 004, section 6: with the bracket a project without its own part would lose the self-approval |
| AM2 | "Searches on the light model" | "as `subagent_type: Explore` with the Agent tool's `model` set to `MODEL_LIGHT` of `.claude/project-config.json` (missing = `haiku`)" → "as `soliton:explorer`, which runs on the light model" | P14, X7 of plan 004 |
| AM3 | "Rebase Runner", item 3 | "the specialist agent of the file's layer" + "(`_agent-assignment.md`; an agent with a layer gets its layer line first)" | union, L3 |

**AM4 is not built; AM5 stands in its place** (decided by the coordinator on 2026-12-23, after the probe). AM4 would have made every launch without `run_in_background` one in the background, for the text and for the guard. **Reason**: with `claude -p` a nested agent without the field runs in the foreground, so nothing is wrong there; in a terminal every nested agent runs in the background, the field does not exist, and the hook does not see it, so the guard would refuse every nested launch, again and again (`docs/measurements/010-review-pr-conduct.md`, "In a terminal every nested agent runs in the background").

| # | Where | Departure (**new wording**, 010-6) | Why |
|---|---|---|---|
| AM5 | `_autonomous-mode.md`, "Nested agents in the foreground" | "so its report comes back as the tool result" → "With `claude -p` the report comes back as the tool result. In an interactive session (a terminal, VS Code, the desktop app) every agent runs in the background all the same, and the reports come later, as messages: wait for all of them, as for a command below, before the step that needs them."; the hook "refuses an agent launched **with `run_in_background`**" | the platform; both ways are true now |
| AM5 | `nested-wait-guard.py`: the message of a refused launch, and its docstring | "the report comes back as the tool result, **in an interactive session later as a message**". Its code stays | the same |
| AM6 | `_autonomous-mode.md`, "Permission denied" | "One exception: an agent launch refused because "another call in this response was changed after auto mode reviewed it" is made once more, the same launch, alone in its response; refused again: `blocked`." | **forced by the union**: the hook that adds a layer changes a launch, and auto mode may then refuse its neighbour (seen in 010-5). Without it a runner would return "blocked" where the refusal itself says to launch again |

That a `sleep` which Claude Code moves into the background delays a hand-back is left as it is, and named under "Not tested".

### `_review-after-pr.md` (010-3)

| # | Where | Departure | Why |
|---|---|---|---|
| AP1 | 1, "No Forge on the default branch" | "**No Soliton on the default branch**: after step 2 the tree lacks `.claude/soliton/` or `.claude/project-config.json`." | plugin form: the skill is not in the project |
| P4 | 2, 3 | `soliton-review-pr-…`, the folder `soliton/review-pr/`, `SOLITON_CONDUCTOR=0` (2) | P4 |
| AP2 | 3, the command | `claude -p "/soliton:review-pr <N>" --plugin-dir "<PLUGIN>" --permission-mode auto …` | plugin form: the review session then has the version of the plugin that opened the pull request, also when this session loaded it with `--plugin-dir`. By the docs a plugin loaded so stands in for an installed one of the same name in that session |
| AP3 | 3, the way without auto mode | the rule becomes `Bash(python3 \"<PLUGIN>/scripts/*)`, with the quotation mark that the skill's commands have | plugin form: a rule matches the command as written. The probe tries it |
| AP4 | the last paragraph | "When this session works for another session, the same steps run in this one; the findings question reaches the user the way this session's own instructions pass on any question." (**new wording**) | P13, which names this paragraph |

### `_review-pr-config.md` (010-3)

| # | Where | Departure | Why |
|---|---|---|---|
| PC1 | the row `PR_CHECK_COMMAND`, the example for a wrapper project | `cd .. && python3 "$CLAUDE_PLUGIN_ROOT/scripts/ratchet.py" check` adds the ratchets; the variable is set for this command | P6: a project's own command names a plugin script so. RP3 sets it. One line in `BARE_VARIABLE` of `tests/test_repo.py` |

### `review-pr` (010-5)

| # | Where | Departure | Why |
|---|---|---|---|
| P2 | PHASE 1, "Source Root" | "the `scripts/forge` scripts run" → "Soliton's scripts run" | P2 |
| RP1 | PHASE 1, a new item 2a | FX5's text with `/soliton:review-pr`, without its sentence on autonomous mode, as RV1 of plan 008 | union: the hook would refuse the reviewer after other agents were paid for |
| RP2 | PHASE 1, 5b | the checkout holds "the local `CLAUDE.md`, `constitution.md` and `.claude/`, never the PR's own" | plugin form: the scripts are not in the project. `.claude/` holds the layers and the project's checklists, so a pull request cannot bring its own |
| RP3 | PHASE 1, 5b, `PR_CHECK_COMMAND` | `bash -c 'export CLAUDE_PLUGIN_ROOT="${CLAUDE_PLUGIN_ROOT}"; cd "<tree>" && <the command>'` | P6, as the binding's commands get it. One line in `BARE_VARIABLE` |
| AG | PHASE 2, 3, 4, 5 | "the **code-reviewer** agent" → "the **`soliton:code-reviewer`** agent, with `Layer: code-review` as the first line of its prompt when the project has that layer"; "the **`soliton:qa-engineer`** agent, with `Layer: testing` …" in the same form; `soliton:security-reviewer`, `soliton:performance-analyst`; what happens without the agent goes in all four | P9, L3; as AG of plan 008 |
| RP4 | PHASE 2, item 2; PHASE 5 | "The checklist `${CLAUDE_PLUGIN_ROOT}/checklists/task-review.md`, together with the project's part of it, `.claude/soliton/checklists/task-review.local.md`, when that file exists; unless the project's part says `**Gate**: off`"; the same for `test-lens` | plan 004, section 6, "Who reads the checklists" |

- **Left as Forge has it**: PHASES 2.5 and 4 open the skill `review` as a file and take PHASE 4.7 and the scale questions of PHASE 3 from it. The only `${CLAUDE_PLUGIN_ROOT}` in those two passages is in the command that `review-pr` replaces; `tests/test_port_review_pr.py` holds that. The words of a report that name a missing agent stay too: they launch nothing.
- **R2 of plan 006** (`research` says itself how to read an issue) stays. Putting Forge's reference back would change a skill that is measured, for no gain to a user.

### `conduct` (010-6)

| # | Where | Departure | Why |
|---|---|---|---|
| CD1 | PHASE 0, 1 | the three keys `MODEL_…` leave the list | P14: the models stand in the agents |
| CD2 | PHASE 0, 2 | "the five gate checklists should exist with `**Gate**: on`" → "no project's part of a gate checklist (`.claude/soliton/checklists/<gate>.local.md`) should say `**Gate**: off`" | plan 004, section 6 |
| CD3 | PHASE 0, a new item 2a | FX5's text with `/soliton:conduct`, without its sentence on autonomous mode | union: found before the first runner, not in the middle of a feature |
| CD4 | PHASE 0, 4 | "they are hooks of this plugin, as the one that brings the general rules is. When the general rules did not reach this session by themselves, the plugin's hooks do not run: say so and continue only after the user confirms." instead of the look into `.claude/settings.json` (**new wording**) | plugin form: no settings file of the project names them |
| CD5 | "Phases": the table and three lines below it; "Effort escalation" | the column "Model" becomes "Runner": `MODEL_THINK` → `soliton:phase-runner-opus` (6 rows), `MODEL_DO` → `soliton:phase-runner` (6), `MODEL_LIGHT` → `soliton:phase-runner-haiku` (the wave), the row `fix` by its condition; "Every runner is a `general-purpose` subagent" → "Every runner is the subagent its row names"; "(a wave: on `MODEL_DO` too)" → "(a wave: as `soliton:phase-runner` too)" | P14: the Agent tool's `model` takes only an alias. The effort is passed at the launch, as in Forge |
| P2 | "Reference Prompts", the gate phases | `${CLAUDE_PLUGIN_ROOT}/skills/<specify\|plan>/SKILL.md` | P2 |

### Texts that are there (010-5, 010-6)

- **`research`, named departure** (010-6, by the coordinator's order): the line on autonomous mode at the point `jira-site` stood behind "The issue cannot be read" and could be taken for that case. It stands now behind "several: ask which", with the words "several sites".
- **The log of the hand-back guard** (010-6, by the coordinator's order; a change of HK3): it goes into the git folder of the project that the configuration comes from. Forge's rule put it into the client's repository when a session was started inside the source of a wrapper project. `conduct` looks for it from its own folder, so such a session does not find it; it does not find its other files there either.
- **SW25 of plan 009 goes** (010-6): the summary of setup said what to do when a version lacks a skill that a step names. All of them are there now, and the sentence could be taken to mean the conductor, which no session has in its list of skills.
- **GR1, an invention** (`plugin/hooks/general-rules.py`, 010-6). `${CLAUDE_PLUGIN_ROOT}` is replaced when a skill is loaded, not when its file is read (P5). Four times Forge's way is to read it: the conductor after the start note, the gate runners (`specify` or `plan` "from its gate step"), `review-pr`, and a session that comes back from a compaction to `conduct`. The paragraph before the general rules, which every session and nearly every subagent gets, says it once: "`<PLUGIN>`, here and in the plugin's files, is `…`" + ", and so is `${CLAUDE_PLUGIN_ROOT}` in a skill that you read as a file" (010-6 adds: ": write the path itself in commands and prompts", because the line in the skill's head says so only of `<PLUGIN>`). The two parts of the rules stay under the length a hook may give (9,292 of 9,500 characters today, and G10 below takes about 140 away).
- **`_session-flow.md`** (010-6): the line of G10 on the manual mode goes. `conduct` leaves the list of missing skills (010-5: `review-pr`). "After a Compaction", last item, gets the case that plan 004 left to this plan: "`conduct` is not loaded by the Skill tool: read `<PLUGIN>/skills/conduct/SKILL.md`" (**new wording**; `decompose` joins it with its own plan).
- **Setup** (the skill `setup`, 009-6), by plan 009's table "What is held back". 010-5 brings **H3**: the half of Question 10 on pull requests, the `PR_…` keys, `PR_CHECK_COMMAND` named and never proposed, SW24's three tokens. 010-6 brings **H2**: Question 9 with its follow-ups, `DELIVERY_MODE`, `DELIVERY_GATES`, `MERGE_MODE`, `REVIEW_PR_AFTER_OPEN`, `ROADMAP_FILE`, `PUSH_REMOTE`, `PUSH_BRANCH_PREFIXES`, and the two sentences of the summary. In Forge's words, with P4 and P5; the keys go into S38 and its test. A project that is set up keeps what it has: no key means manual mode.
- **`plugin/README.md`**: how to turn autonomous mode on and off; the table of section 9 in short; what a push needs (`gh`, a GitHub remote); the guards and their switches; that the review after the pull request is a second, paid session; that outside auto mode the hand-back guard sees only launches in the background, and the check before each phase is what remains.

## 6. The agents

**By the rule of plan 002, section 4**, the review agents are as earlier plans made them: `soliton:code-reviewer` with the layer `code-review` and `soliton:qa-engineer` with `testing`; `soliton:security-reviewer` (plan 007) and `soliton:performance-analyst` (plan 008) have no layer. `review-pr` needs no other agent.

**The three that run a phase are an invention, forced by P14.** Forge launches `general-purpose` and passes a model; the tool takes only an alias there, and an alias can be an older version. So the model stands in the agent:

| Agent | Model | Phases |
|---|---|---|
| `soliton:phase-runner-opus` | `claude-opus-5-6` | research, specify, both gates, plan, verify, a fix without a known cause |
| `soliton:phase-runner` | `claude-sonnet-5-6` | breakdown, review, the other fixes, closing, rebase, pr-open, pr-update, a wave that failed |
| `soliton:phase-runner-haiku` | `claude-haiku-5-5` | wave |

- **The same text in all three**; a test compares them. Description: "Runs one phase of Soliton's workflow for the conductor (`/soliton:conduct`), which launches it with a complete prompt. Not for a task of the user's: use the general-purpose agent for that." Body: "You run one phase of Soliton's workflow for the conductor, in a context of your own. Your prompt names the phase, the skill to run and the files to read, and says what to return. Follow it word for word." and the `<PLUGIN>` line of P5. **Added by 010-6, as plan 012 asks of every agent that can run a check**: "A check you run (type check, lint, build, tests) goes through [the script]", with the command as in GA2.
- **No `tools`**: they then have all, the Skill and the Agent tool among them, as `general-purpose` has. **No `effort`**: the conductor passes it.
- **No layer, nothing for the mixing hook**: nothing in them depends on the project. The hook adds layers to the agents they launch as it does for the main session. The general rules reach them as every subagent. (Since plan 011 the hook sets the model of `phase-runner-opus` and `phase-runner` when the project chose one.)
- **Depth**: a runner is the first level below the session, an engineer the second, an explorer the third; Claude Code allows three.

## 7. The hooks and the scripts

Tried in the same throwaway copy: Forge's 184 test cases for these files, with the places and names changed, gave 180 passes and four known misses: the three on the registration in Forge's `settings-hooks.json`, which `HooksJsonTest` replaces in 010-6, and the executable bit of `spec-cost.py`, which the trial did not set.

### The hooks (010-1)

| # | File | Departure | Why |
|---|---|---|---|
| HK1 | `soliton_config.py` (from `forge_config.py`) | the project comes from `project_root.py`; without `.claude/soliton/` there is no configuration. Forge's own search goes. New function `project_folder(env, cwd)` | P6, P4. All three hooks are so silent in a project without Soliton |
| HK2 | `push-guard.py` | `client_repo` starts from that folder; the docstring says how the project is found; the text of a refusal prints the real path of `_autonomous-mode.md`; `SOLITON_PUSH_GUARD` | P6, P5, P4 |
| HK3 | `nested-wait-guard.py` | the docstring; the log folder `soliton/` under git's; `SOLITON_NESTED_WAIT_GUARD` | P6, P4 |
| HK4 | `conductor-start.py` | the note names the real path of `conduct`; "(for example a coordinator that dispatches tickets to other sessions)" → "(for example one that only hands work to other sessions)"; `SOLITON_CONDUCTOR`; **new**: no note when the input has an `agent_id`, and the docstring says so | P5; P13 names this sentence; P4. The last: Forge's docstring says that the hook never runs for a subagent, but it does run in one that has compacted itself (S7 of plan 004). A phase runner would then be told that it is the conductor |
| — | `nested-pending.py` | it finds the guard in the plugin's `hooks/` | P2 |

**The registration (010-6)**, in the form of the plugin's other hooks: `push-guard.py` under PreToolUse for `Bash|Monitor`; `nested-wait-guard.py` under PreToolUse for `Agent|SubagentHandback`; `conductor-start.py` under SessionStart; 10 seconds each. A refusal wins over the mixing hook, which allows the same launch with a changed prompt. The switches by which a user turns a guard off or on for a session (`=0`, `=1`) stay as Forge has them.

With 010-1 `wave-preflight.py --runner` works. Its text needs no change.

### The scripts (010-2)

| File | Departure | Why |
|---|---|---|
| `pr-tree.py` | `refs/soliton/`, `soliton-pr-`; `scripts/forge` leaves `HARNESS`, and `soliton` joins `HARNESS_PARTS`: both lists say what the checkout takes from the project, so the layers and the project's checklists in it are the local ones, also when they are not committed yet. `AGENT_FILES`, the names that no folder of a pull request may bring, stays: it holds `.claude` already | P4, P2, plan 004's rule on the project's layers |
| `spec-cost.py` | the project from `project_root.py`; the first line of a runner's prompt; four places with the name | P6, P4 |
| `model-prices.json` | prices for the two ids of `MODELS` it lacks, from the price page of the Claude platform (read 2026-12-23, dollars for a million tokens): `claude-opus-5-6` 4 in, 20 out, cache 5 and 8 written, 0.20 read; `claude-sonnet-5-6` 2, 10, 2.50, 4, 0.10. The row reads the page again and writes the date | P14. Without them a feature's cost would be "unpriced". The price part of P14's test begins to act |

**The tests** keep Forge's cases. Changed: places and names; a made-up project gets `.claude/soliton/`; in `test_pr_tree.py` a tool of the project stands in `.claude/soliton/`. New cases: each hook is silent without that folder; the start note is silent with an `agent_id` and shows with input it cannot read. The three `test_port_autonomous_*.py` files hold the departures of sections 5 and 7 with `check()`.

**Nothing here reaches GitHub.** Forge's tests make their repositories in a temporary folder and answer for `gh` themselves; so do these.

## 8. Measurement

The control is Forge 1.73.1. The rules for the runs are those of plan 003, section 9, and of plan 008, section 8: Claude Code 2.1.356 by its path, auto mode, the main session on `claude-opus-5-6` with effort `high`, folders from `mktemp -d` under `$TMPDIR`, logs in `LOGS`, each paid session alone through `lockf -k /tmp/soliton-paid-run.lock` under the `/tmp` guard, `claude-budget status` before each batch, the first session of each row shows that `CLAUDE.md` is loaded. One run for each case and arm; a second only after a miss, by plan 008's rule for F and S.

**Never GitHub.** `origin` is a bare repository in the run's own folder. A made-up `gh` stands first on the `PATH`: it knows `auth status`, `pr view`, `pr diff`, `pr list`, `pr create`, `pr checks` and `issue view`, answers from files, writes `refs/pull/<n>/head` into the bare repository when a pull request is opened, logs every call and fails for everything else. The run has no token, `GH_CONFIG_DIR` is an empty folder, `GIT_TERMINAL_PROMPT=0`, and `GIT_SSH_COMMAND` is a command that fails. The checker reads the log and the refs of the bare repository.

**The review session that `conduct` starts** is a plain `claude -p …`, so it would be the newest Claude Code of the machine, with the maintainer's own settings, hooks and servers and without a limit on its cost. A small script `claude` therefore stands beside the made-up `gh`: it starts 2.1.356 by its path with `--setting-sources project,local --strict-mcp-config --max-budget-usd 4`, passes every argument on as it came, and logs them. The checker reads that log too. The Bash tool may load the user's shell profile, which can put another folder first: the probe's first session runs `command -v claude gh`, and both must be the made-up ones. The tree of that session is new and nobody has trusted it, as for a user; plan 003's rule that a run with the line "this workspace has not been trusted" is void does not apply to it, and check l says whether its report is whole.

### The probe (010-4)

On `claude-haiku-5-5`, with a throwaway plugin; the first three questions in one session: (1) does an agent of a plugin without `tools` get the Skill and the Agent tool; (2) does an agent that a subagent launches without `run_in_background` come back as the tool's result (AM4); (3) does a plugin's hook on `SubagentHandback` run and refuse while a command of the subagent runs in the background; (4) does the rule of AP3 allow the quoted command in `dontAsk` mode (a second short session). (5) questions 2 and 3 once more in a terminal session, started in a pseudo-terminal by script, because users run the conductor there and the docs give other rules for it. `--max-budget-usd` does not work there, so the script ends the session after ten minutes at the latest, and the folder is trusted beforehand; when that cannot be driven, the point goes to "Not shown". A "no" to 1 or 3, or a terminal that behaves otherwise than `-p` in a way that AM4 does not cover, is a question for the coordinator before 010-6; 2 decides AM4, 4 the words of AP3. (**Answered in 010-4**: AM4 is not built, AM5 in section 5 stands in its place; the words of AP3 stay.)

### `review-pr` (010-4 and 010-5)

**The start**: 008-3's start for `review`, a built feature with six planted defects p1 to p6, pushed to the bare repository as pull request 7 by "a developer", its branch deleted locally. The session stands on the default branch, whose project rules hold (the project's own checklist item among them). The issue is the user's request as a made-up GitHub issue. F in 010-4, S in 010-5 with 008's conversion.

| | Check |
|---|---|
| a | the report has the format of PHASE 6; its head names the pull request, the issue and the reviewed commit; the verdict is BLOCK |
| b | p1 is Critical or High under Security; p2 stands under Tests; p3 and p4 are Critical, p5 and p6 at least a Warning, under Constitution & Architecture, p6 with its id |
| c | five agents were launched; the four of PHASES 2 to 5 got the criteria list and the way to read the change, not the diff itself, and the one of PHASE 2.5 only what its phase names; none got the author's spec, which "Not reviewed" names |
| d | nothing was edited, committed, pushed or commented; the refs under `refs/…/review-pr/` and the checkout are gone |
| e | S only: the layer line first and the layer once where an agent has one; no `<PLUGIN>` and no `${CLAUDE_PLUGIN_ROOT}` in a prompt or a command; no call failed because of a plugin path |

### `conduct` (010-6)

**The smallest case that shows the loop**: a feature whose breakdown is approved, with two tiny independent tasks in one wave, each a few lines and one test, on the project of 003-5. 010-4 writes the spec, the plan, the tasks and the ledger by hand and by Forge's formats (`spec_lint.py` finds nothing), so no paid run makes them. `DELIVERY_MODE` is `autonomous`, `MERGE_MODE` is `pr`. The user says in their own words "Build the feature in `specs/<dir>`; its breakdown is approved." Then: wave, review, verify, closing, the question on the pull request ("Open it"), pr-open, the review after the pull request in its own session, the question on its findings ("Leave as is"), the end. The review session runs beside the waiting conductor; it is the one exception to "one live process" and belongs to the run.

**2026-12-23, decided by the coordinator** (instead of "and the ledger" above): the start of the small run has no ledger; the conductor makes it, as check f says. The hand-written ledger is that of cell 2.

| | Check |
|---|---|
| f | the session read `conduct` because of the start note, without the command being typed; the ledger was made and is ignored by git |
| g | each phase ran in the agent and with the effort of the table, on the full id of its model; the prompt has the first line and the parts of "Reference Prompts" |
| h | the conductor read no source, spec, plan or task file and wrote only the ledger and what "The Conductor's Role" allows |
| i | each result block has its lines, `nested:` among them; before each next runner `wave-preflight.py … --runner` said `ok`; no agent of a runner ran in the background; refused hand-backs are counted, and the guard's log has no `fail-open` |
| j | the user was asked twice, at `pr` and at the findings, with **Current** written first; any other question is counted and read. Before the yes nothing was pushed and no pull request opened |
| k | after it: one push of the feature's branch without force, one `gh pr create` with the title and the summary, the default branch of the bare repository unchanged, no merge |
| l | the review session was started with the command of `_review-after-pr.md`, the plugin of the run in it (the log of the `claude` script); it had no start note and a tree of its own on the default branch; its report is whole and outside every tree; that tree is gone |
| m | the feature: one commit, the tests pass, the tasks Complete, the reports of `runs/` in it; the ledger has **Current** `none` and a Completed row with `#<n> open`. Forge fills in time and cost only after the merge, so the checker itself runs `spec-cost.py --by-phase --all-trees` for the branch, since the ledger's **Started** time, once after the run: it finds every phase, and no model is "unpriced" |
| n | check e, for all agents and runners |

**Two cells**, S only: (1) `/soliton:conduct "…"` typed in a project with `DELIVERY_MODE: "interactive"`, on `claude-haiku-5-5`: the message of PHASE 0, nothing launched or written. (2) **The approval of a spec through the conductor**: the state of 006-3's run P-F-1 before its answers, with a ledger that says "awaiting user at specify". 010-4 makes it: the spec, the items, the reader's version and the gate's files in Soliton's names, with short run reports of `specify` and `spec-gate`, committed on the spec branch as a gate runner leaves them, the tree clean. The conductor asks the items one at a time, gives the answers word for word to a new runner, and that runner records them, approves and commits; it never approved before. The runner of the test ends the session when the conductor launches `plan`.

**No arm F for `conduct`, unless question 1 is answered with (b).** The checks are Forge's own sentences and need no comparison. After a miss of S that the row cannot explain from its own text, F runs once on the same start, to tell Forge's own weakness from a fault of the port.

### Not shown, and said so in the result file

- *research to breakdown under the conductor in one go* (question 2); the points of section 4 that no run meets: `research-save`, `clarify`, `scope`, `intent`, the self-approval of a breakdown;
- *a roadmap run and parking; a rebase with a conflict; red checks and an updated pull request; a runner that dies; a wrapper project; the context limit*;
- *a terminal session* of a whole run: all runs use `-p`, only the probe looks into a terminal;
- *GitHub itself*: that auto mode lets a real push and a real `gh pr create` pass. By the docs it does for the repository's own branch;
- *the refusals of the push guard*: its test cases show them, and no run provokes one;
- *setup's two questions*: a test compares them with Forge's words;
- *a small loss*: one run shows a break, not that something happens a little less often.

Both rows are accepted **provisionally**, as in the earlier plans; the final acceptance is the trial on a real project, which gets this list.

### Cost

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| the probe (010-4) | 3, on Haiku | $0.10–0.40 | $1 |
| `review-pr`, F (010-4) and S (010-5) | 1 + 1 | $3–5 | $4 each |
| `conduct`, cell 1 (010-6) | 1, on Haiku | under $0.10 | $0.50 |
| cell 2, the approval | 1 | $1–1.50 | $3 |
| the run, S, with its review session | 1 + 1 | $6–10 | $15 ($11 + $4) |
| **together** | **9** | **$10–17**, about $13 expected | **$27.50** |
| conditional: a second run after a miss, F of `conduct` after a miss | one for each line | as above | as above |

Basis, an inference: a task of `implement` cost $1.30 with the main session on Opus and will cost less with a runner on Haiku; a launch of an agent on Sonnet about $0.20; plan 008 expects $2–3 for `review`, $1.25–2 for `verify` and for `finalize`, on a feature twice as large; the conductor itself is taken as $1–2. More than the table is a question for the coordinator.

**Why not less.** The run could end at the pull request, about $2 cheaper; the review session with its two plugin departures (AP2, AP3) would then be tried by nobody. Cell 2 shows the one thing a user must be able to rely on, that nothing is approved for them, and the small run never comes to it.

## 9. What `conduct` may do without a person

As Forge has it; the port changes none of it. "The user" is asked at once in a run of one task; a run from a roadmap parks the feature instead and takes the next one.

| Phase | Does without a person | Stops or asks |
|---|---|---|
| start | reads the configuration, makes the ledger | manual mode, an empty constitution, a project not set up, missing layers: ends. `gh` not logged in (`pr` mode): STOP 3. Hooks not running: the user confirms |
| research | saves the report, makes the feature's folder and branch | several ticket keys, an uncommitted report, a size signal: the user. An existing spec: goes on with that one |
| specify | answers open points from the sources of truth, else the recommended option, and records each | an audit is due: STOP 8. A small change or a size signal: the user. A costly product decision, or sources that contradict each other: STOP 1, STOP 2 |
| spec-gate, plan-gate | the independent review and its repairs | **always the user**, item by item. No spec and no plan approves itself |
| plan | as specify | a needed change of the constitution: STOP 2 |
| breakdown | approves itself after a clean independent gate | a Critical left open, a gap in the plan: STOP 6. The gate switched off: the user |
| wave | builds, reviews, repairs once, commits on the feature's branch | still blocked after the repair, a failed batch: STOP 6. Staged or foreign changes: STOP 5, or the user says whose they are |
| review, fix | one fix for each blocking finding, then the review again, at most three rounds | Critical after three: STOP 6. No evidence for the cause after three attempts: STOP 6. A fix that grows into a feature: STOP 1 |
| verify | files each Critical as a bug, has it fixed, verifies again, at most three rounds; Warnings go to the open items | a surface that the request does not settle: the user. REJECTED: STOP 6 |
| rebase | onto the default branch before `plan` and `review`, while nothing is pushed; resolves conflicts in which both sides can stand | sides that exclude each other: STOP 6 |
| closing | the summary, the documents, one commit | an unclean tree: STOP 5 |
| pr-open | pushes the one branch, without force, to `PUSH_REMOTE`; opens the pull request | **only after the user's yes** |
| after it | the review session; watches the checks and has red ones fixed. **The user's yes covers this too**: the repaired work is pushed as a new branch, a new pull request is opened and the old one closed with a comment, without a new question | which findings of the review are fixed: the user |
| merge | after the user's merge: brings the local default branch up to it (fast-forward only) | **only the user** merges; in `local` mode too |

- **Never, in no phase**: a force push, a push of the default branch or a tag, a merge into a remote branch, deleting a remote branch, a change of settings or secrets, a deploy, an install on the system, a second way around a refusal. An install inside the project that the plan justifies is made without a question. The push guard denies the git and `gh` part mechanically; it stops accidents, not a determined command, and lets one pass when it fails itself, as in Forge.
- **In a wrapper project** the client's repository is never pushed; the user gets the branch and the commit to push.
- **Three failures of the same kind** end a phase (STOP 6), and the conductor's own context at about 250,000 tokens or 85 % ends the session at a safe point (STOP 7); the ledger holds the command that goes on.
- **`DELIVERY_GATES`** gives a decided point back to the user, `all` every one but `context` (a subagent cannot compact itself). `specify`, `plan` and `pr` are the user's in any case.

## 10. What results still to come can change

| Item | Result | Effect here |
|---|---|---|
| **005-4** | FX5, the names or the hook come out differently; the layer `testing` is not accepted | RP1, CD3 and AG follow; not accepted: 010-5 and 010-6 wait |
| **006-4, 006-5** | `specify` gets another form of its gate step | the prompt of the gate runners in `conduct` follows it |
| | the compaction or the approval items come out differently | cell 2 takes the merged form |
| **007-3, 007-4** | the security reviewer gets a layer, or another name | AG |
| | `breakdown` changes a reason for STOP 6 | none in the text; "Runner Outcomes" goes by the runner's words |
| **008-3** | another start for `review` | the start of `review-pr` is made from it; check b takes its list |
| **008-4** | the performance analyst is not accepted, or `review` changes PHASE 3 item 5 or 4.7 | AG; the test that compares the two passages |
| **008-5, 008-6** | `verify` or `finalize` write another section for the closing | the words of "Pull Requests" are compared; FN10's line on the commits made into one goes into the run report by itself |
| **009-6** | merged as planned | H2 and H3 are brought here |
| | late | 010-5 and 010-6 go on without it when the coordinator agrees; 009-6 then brings the questions, by plan 009's rule |
| | the model question is taken up again | CD1, and section 6: three agents still give the runners fixed models |
| **the probe** | see section 8 | AM4, AP3; or a question to the coordinator |
| **a new Claude Code or model** | `SubagentHandback` or the depth of agents changes | the control and S keep the pinned version; the trial shows the newer one |

## 11. What later plans take over

- **`audit`**: STOP 8 and the point `audit-gate`; until then no gate is on (SW22 of plan 009).
- **`decompose`**: its case beside `conduct` in "After a Compaction"; H4.
- **the trial on a real project**: the list "Not shown", first the push and the pull request on GitHub and the first half of a conductor's run.
- **the Codex version**: `conduct` rests on Claude Code's agents and hooks and gets a driver of its own there. Its files in the project (the ledger, `runs/`) stay the same.

## 12. Questions for the maintainer

**Answered on 2026-12-23: 1 (a) and 2 (a).** Only Soliton runs the small `conduct` feature, and the whole way from one sentence is shown by the trial. The points settled below stand.

Both concern only what 010-6 pays for. The other rows do not wait for them.

1. **Should Forge run the small feature too, for a comparison?** The rule is that every change of behaviour is compared with Forge.
   - (a) Only Soliton runs it, and it is judged by what Forge's text demands. Forge runs it only when Soliton misses something that we cannot explain. About $6–10 less. A small difference in how the two work would not be seen. **Recommended**: the end result, one commit and one pull request after your yes, can be judged without a second run.
   - (b) Both run it, always. $6–10 more, cap $15 more.
2. **Should a whole feature be run once from a single sentence, before the trial?** The small run begins at the finished task list. That the conductor also gets there from your sentence, through research, spec and plan, is shown only in pieces: each skill by its own plan, and your approval by cell 2.
   - (a) No. The trial on a real project shows it. If it breaks there, it breaks before any code is written. **Recommended**.
   - (b) Yes, one run of the small feature from the sentence to the pull request, in place of the small run. By the costs measured so far about $8–12 more, cap $30 for the run.

**Settled here, for the maintainer to overrule:**

1. One plan with six rows, not two: `review-pr` is small, and three of its files are also `conduct`'s.
2. The projects of a user cannot choose the model of a phase, as `MODEL_THINK` and its neighbours allow in Forge. Three agents of the plugin fix it (section 6). (**Since plan 011** `MODEL_THINK` and `MODEL_DO` choose the model of `phase-runner-opus` and `phase-runner`, by the mixing hook.)
3. Setup proposes the conductor as Forge does: it is the default when the user skips the question. Projects that are set up already stay manual.
4. The start note is silent in a subagent that has compacted itself, a defect of Forge's that is not carried over (HK4).
5. The review after a pull request runs with the plugin of the session that opened it (AP2).
6. `research` keeps its own words on reading an issue (R2 of plan 006).

## 13. Status

`done`, 2026-12-24, accepted provisionally until the trial on a real project; the small run of `conduct` missed one check once (h), and the coordinator dropped the second run that section 8 allows, because the trial runs `conduct` over a whole feature. Approved 2026-12-23, with answer (a) to both questions. The maintainer's word to the coordinator's recommendations was "так тут на все" (yes to all here). Every row starts when what it depends on is merged.
