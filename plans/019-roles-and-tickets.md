# Plan 019: who decides, who thinks, who writes

Soliton 0.3.0 was tried on a real, grown project: setup, rules and documents from scratch, one middle-sized ticket built several times with different models and different wording of the ticket. This plan takes in what that trial showed. Written against `main` at `4dceef1`. **F** is Forge, **S** is Soliton.

**Amended on 2026-12-31**, against `main` at `adc0457`, on the maintainer's order: F has released 1.89.0, 1.90.0 and 1.91.0, which hold the same two subjects, tickets and models, in measured text. So our own texts of the rows 019-2 and 019-3 fall, and F's come in their place (row 019-6). What F has not stays ours (rows 019-4, 019-5, 019-7). Sections 8 to 10 hold the port in detail: what a project notices, every change of F with its row, and the departures.

## 1. Goal

- **A person approves every ticket**, one by one, with its full text in front of them. A ticket says what will be different, how each result is seen, and in which places, so that two runs build the same. A script binds the yes to the text: a ticket that is edited afterwards has lost it.
- **An unclear request goes back to whoever owns it**, before anything is planned. Soliton shows how the line can be read and recommends none; the answer becomes a ticket that the owner approves.
- **Whoever asks for one ticket gets one**, in the same form and with the same yes. No session creates an issue in a tracker in any other way, unless the user dictated its text.
- **A plan is made where doubt is wanted**: a skill that plans looks first at what the session runs on and asks when that is less than Opus with high effort, or than what the project chose. After the yes it recommends a new, cheaper session for the build, which goes on from the approved page.
- **In a workspace around another repository** Soliton says to which branch of that repository the code goes, on every way that writes code, and makes one when the main branch is checked out.
- **The code review runs on Opus.**
- **A project that already has a history** can be set up without surprises: old finished work does not close the audit gate, a copy does not touch the database of the original, the first feature branch has Soliton on it.
- **The project's rules and documents** ask for what the code cannot tell, and say less twice.

## 2. Source and evidence

**Row 019-6 is a port**: F at tag `v1.91.0` (commit `17cbcbfb9122fde979da02f1a045cac69355f87a`), as `reference/forge-1.91.0/` in the place of 1.88.0; 1.73.1 stays as the control. `git diff v1.88.0..v1.91.0` changes 78 files (+4,842, −401), 11 of them new, none deleted: 1.89.0 (`447e28f`, defects) 45, 1.90.0 (`59ff1d0`, tickets) 41, 1.91.0 (models) 28; many are changed more than once. 57 are ported (+4,123, −308; 2,103 of the new lines are tests). Read through git; that repository is not changed.

**Inventions**: 019-1 (merged), 019-7, 019-5 (k); in 019-6 only that the project's own efforts count (section 10, Z1); in 019-4 and 019-5 the start of the audit count, the stop at the branch, the question about what the code cannot show, and what setup says about `MODEL_VERIFY` (j). The rest of these two repairs text ported from F. `docs/BRIEF.md`, section 2, item 9 limits new development to the plugin form and the union: this plan is an exception, approved with it.

**019-1 stays, although F decided otherwise.** F's code reviewers stay on Sonnet at medium: in nine reviews of one change Opus found its weak point no more often, for twice the price (1.91.0, "Known limits"). S's six runs gave Opus two of three and Sonnet none of three, also for twice the price (`docs/measurements/019-roles.md`). Both are one case each, and together they are weaker ground than ours alone. The maintainer has seen both and keeps the row. A project that wants F's way sets `MODEL_VERIFY` to `sonnet`.

**What the trial of S showed**, before F's releases:

One ticket of one project, blind readers on Opus, marks of 10:

| Plan by | Code by | Marks | Price |
|---|---|---|---|
| Opus, high | Opus, high | 8.5, 8.5 | $51 |
| Opus, high | Sonnet, medium | 8, 8 | $32 |
| Sonnet, medium | Sonnet, medium | 5.5, 5.5 | $12 |

- **Effort counts, not the model alone.** Plans on a clear ticket: Opus high 8.5 ($10.18), Sonnet high 8.5 ($11.21), Sonnet medium 6.5 to 7.5 ($4.48 to $4.91). Opus on medium was not tried.
- **A clear ticket ends the changing scope.** With the old text three runs chose three scopes. With each outcome line beside its check, the kinds named, what stays separate, what is already true and what the owner decided, five of five runs planned the same scope (they were stopped at the plan).
- **Rules for the planner do not repair an unclear ticket.** A table of the scope and a stricter "recommended" gave three scopes again and twice the price.
- **The reviewer on Sonnet** saw a part of the weak point of the change (three lists that must agree: a comment does not name the other two; that no test ties them it did not say) and called it a suggestion, so it stayed. One case.

**What F measured** for the ported text, by its changelog:

| | Result | Limit |
|---|---|---|
| Tickets | with the unclear text every run chose another scope, also after an answer in the session; with a clear text of the same ticket five runs kept one. With the final texts three live runs of the unclear one asked, recommended nothing and got an approved ticket; two earlier runs that went on from such a ticket planned the same scope | one ticket; no run was built to its end; the ticket has not run on the full path. The session itself judges whether a request is clear |
| The reader of a tree | 50 of 70 findings useful, 2 wrong | one tree of 12 tickets, about 200,000 tokens of Sonnet |
| Models | Opus high plans and Sonnet medium builds: 8 for $32; Opus for both 8.5 for $51; Sonnet medium for both 5.5 for $12 | one task, unclear ticket; whether it pays in the code of a clear ticket is open. The stop, the hand-over and the way back ran live once or twice, with the light path only and not in a workspace with an inner repository |
| Defects | the hand-back guard ran in a real terminal; one small light task in a workspace, with a new session and the independent review | not live: the full path, the conductor, `fix` |

What the trial of setup, constitute and onboard showed stands with the rows 019-4 and 019-5.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 019-1 | The code reviewer on Opus | behaviour | — | claude-opus-5-6 / medium | merged |
| 019-2 | The light way plans on Opus with high effort, and hands the approved page over: our own text | behaviour | — | — | dropped |
| 019-3 | Tickets, the form of a leaf, a single ticket, the approval one by one: our own text | behaviour | — | — | dropped |
| 019-6 | Forge 1.91.0, that is 1.89.0, 1.90.0 and 1.91.0 together: defects, tickets, models | behaviour | 019-1 | claude-opus-5-6 / high | merged |
| 019-7 | A single ticket, and no issue by another way | behaviour | 019-6 | claude-opus-5-6 / high | merged |
| 019-9 | Forge 1.92.0: a verdict holds for the code it saw, an empty test run is no pass, defects | behaviour | 019-7 | claude-opus-5-6 / high | merged |
| 019-10 | No squash of a feature whose last verify did not pass, and what the user accepts stands last in its turn | behaviour | 019-9 | claude-opus-5-6 / high | merged |
| 019-4 | A project with a history: from where the audit gate counts, and a branch that has Soliton on it | behaviour | 019-10 | claude-opus-5-6 / high | merged |
| 019-5 | What setup, constitute and onboard say, ask and correct, and an audit count in a subfolder | behaviour | 019-4 | claude-opus-5-6 / high | merged |
| 019-8 | What cuts a skill at a compaction: documents only, no hook (decision 31) | mechanical | 019-6 | claude-opus-5-6 / medium | merged |
| 019-11 | The other places that read a wrong path in a project in a subfolder | mechanical | 019-5 | claude-opus-5-6 / medium | merged |

They run in the order of the table, one after another. 019-2 and 019-3 are dropped because 019-6 brings their subjects from F; 019-7 keeps what F has not. No row raises the plugin's version (section 6, decisions 15, 20 and 24).

### 019-1: the code reviewer on Opus

- `agents/code-reviewer.md`: `model: claude-opus-5-6`, `effort: medium` as today. It stays in the tier Verify: a project that chose `MODEL_VERIFY` keeps its choice.
- `plugin/README.md`, the table of tiers: Verify is Sonnet but for the code reviewer, with the reason in half a sentence.
- Its text does not change.
- `plugin/skills/setup/SKILL.md`, question 7, has the same table: the same half sentence.

Files: `plugin/agents/code-reviewer.md`, `plugin/README.md`, `plugin/skills/setup/SKILL.md`, `tests/test_mix_layer.py`, the port tests that compare the agent and setup with F, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### 019-6: Forge 1.91.0

**What the user notices** stands in section 1 and, for a project that is set up already, in section 9. The text is F's; the plugin's form differs where section 10 says so.

**One row, not three** (section 6, decision 8):

- **The texts hang together.** `light` of 1.91.0 calls the ticket script of 1.90.0, the tier script of 1.91.0 and the step "Work Branch" of 1.89.0. `light` and `research` are changed by all three releases; `decompose`, `specify`, `fix`, `conduct`, `_light-plan`, `_autonomous-mode`, `run-hook.sh` and `review-request.py` by two.
- **The tests compare with one snapshot**, 1.91.0 by the maintainer's order. Cut in three, the earlier rows would come near F's own 1.89.0 and 1.90.0, which F did run; but S's tests would need a list of temporary departures that take the later releases out again, in the ten files above at least, and there would be two more rounds of reviews and pull requests.
- **It has worked**: 018-5 took four releases of about this size (+3,554 lines) in one row.
- **What speaks against it**: one behaviour change at a time. In three rows each subject would have a clean before and after, and a miss in a run could not come from another one. So the three subjects are kept apart where it counts: three independent reviews of the text (defects; tickets; models with `light` as a whole), and in section 4 a measurement for each subject.

**What it writes**

| | Files |
|---|---|
| The snapshot | `reference/forge-1.91.0/` and `.sha256` in the place of 1.88.0, `reference/README.md`; `.claude/settings.json` (the folder in `claudeMdExcludes`); `scripts/dev/check.sh`; `tests/port_rules.py`, `tests/test_forge_versions.py` (it reads this plan too); `CLAUDE.md` ("Layout"), `README.md`, `docs/BRIEF.md`, `plans/README.md` |
| Skills | `light`, `decompose` (with a second part, section 10, Z5), `research`, `specify`, `plan`, `fix`, `implement`, `conduct`, `review-pr`, `setup` (`SKILL.md`, `write.md`) |
| `lib/` | new `_ticket-form`, `_decompose-file`, `_decompose-reader`; `_autonomous-mode`, `_decompose-parts`, `_decompose-tracker`, `_final-review`, `_fix-change`, `_independent-gate`, `_intent-check`, `_light-close`, `_light-plan`, `_research-report`, `_review-after-pr`, `_review-pr-config`, `_source-repo`, `_task-forming`, `storage-rules`, `_session-flow`, `_session-state`; the checklist `spec-gate.md` |
| Agents | `spec-reviewer`, `spec-reviewer-opus` |
| Hooks | new `session-model.py`; `hooks.json`, `run-hook.sh`, `nested-wait-guard.py` |
| Scripts | new `decomposition.py`, `session-tier.py`; `agents-md.py`, `check-enforcement-map.py`, `light-step.py`, `nested-pending.py`, `review-request.py`, `wave-preflight.py`, `wip-commits.py` |
| Beside them | the tests, `plugin/README.md`, `CHANGELOG.md`, `docs/measurements/019-roles.md` |

**What of our old text F does not cover.** F's form is taken unless the last column says otherwise.

| Our text (019-2, 019-3) | F 1.91.0 | Advice |
|---|---|---|
| The start of `light` compares model and effort with the tier Think; the effort by `EFFORT_THINK` | the same for five more commands; the effort is always `high`, because F has no key for it | **S's keys count** (Z1). They exist in S since plan 011; a project that set `EFFORT_THINK` to `medium` would otherwise be asked at every plan |
| Nothing is said when the user asks for the full path, or when nobody can answer | `research`, `specify` and `plan` are asked too, because the session itself writes the spec and the plan there. Runners are never stopped. A session that a script starts too low stops with its first message | F's |
| The choice is one line in the message of the approval, without a question of its own | after the yes, a message of its own that waits; only when the session runs above the tier Do | F's: it was measured, and the page is approved and committed by then |
| The new session is recommended **from two steps or five product files on** | recommended for every light plan of a session above the tier Do | F's (section 6, decision 9). Our limit was a guess, F has none either, and "go on here" is called a normal answer. The run of 019-6 shows what the hand-over costs on a small task |
| `Planned by` and `Built by` in the page's head | the same, with the date, from what Claude Code reported and not from what the session believes | F's |
| Back to Think when scope, contract, stored data or access would change | the same, and when the user changes the request | F's |
| `Stays as it is:` | `Stays separate:` "what looks the same or lies beside it and is left as it is" | F's: the same meaning, and the script reads the label |
| `Outcome:` with `Check:`, `Already true:`, `Decided:`; no "all" | the same, checked by a script; and for each result a table of its places | F's |
| The mark `· approved <date>` in the tree | a line below the ticket with a checksum of its text; an edit makes it invalid by itself | F's. It is stronger, and F's script refuses our mark in the tree |
| No question for a container | a message of its own, after its children | F's |
| "Accept the rest" when the user says so | one answer counts for the ticket shown | F's: the maintainer's order |
| Leave out | drop; and **wait**, when somebody else has to decide: it holds up that ticket and what depends on it | F's |
| An unclear ticket goes back, with a proposed text | the question with each reading and none recommended; then `ticket.md`, approved, or no plan and no spec | F's |
| Whether the ticket in the tracker is changed too is asked once | it changes only on a yes of its own; otherwise the user gets the text for it | F's |
| A session that cannot tell its model says nothing | one line says what could not be seen, and the work goes on | F's |
| A single ticket; no issue by another way | nothing: one leaf without a parent is "not a decomposition" (under an epic or a ticket F does make one child) | **ours stays**: 019-7 |
| "Not here: how large a leaf is, how a large intent is cut" | new: work without a visible difference goes into the first ticket that needs it, and what the session added to the user's words is said first | F's; nothing is left open |

### 019-7: a single ticket (an invention)

- **Whoever asks for a ticket gets it by `/soliton:decompose`**, typed or in words. One leaf is then a result. F's "one leaf: not a decomposition" stays for an intent that somebody wanted divided. "When to divide" is not asked: nobody wants to divide.
- **What is left out for one leaf**: the question about the tree, because there is no cut and no order to accept. All else is F's: the form, what the session added, the reader, the scope table, the approval in a message of its own, the check before the issue is created. F's script takes such a file as it is (tried: check, approval and status of a tree with one ticket).
- **It shows that the wish is very large** by the door's scale: say so and propose to divide. The user decides.
- **It starts no work.** The closing lines name the command that would.
- **How the skill knows**: the user's words ask for a ticket or an issue and not for the work ("write me a ticket for …"); the usage gets that form, and a session that comes from the door passes the words on. Without such words an intent is one to divide, as in F. Either could be meant: ask once.
- **The check of the model** at the start holds here too: the ticket decides what is built. So a user on the default effort is asked before a single ticket is written.
- **The door** gets it as the **first** line of its section 2, because the first line that fits decides: "write me a ticket, the export is broken" would else start a repair. The numbers below move, also the one that line 2 ("In doubt it is line 4") names.
- **The general rules** (`_session-flow.md`) say in one line: a session creates an issue in a tracker only by this skill, unless the user dictated the issue's text. `/soliton:report-bug` writes into `bugs/` as before.
- The description of the skill names the single ticket, so that a session finds it.
- **What is accepted is shown first** (added on 2026-12-31, after cell (d) of 019-6; S's own words, for a tree of any size). There the session asked "Do you accept this task" without having shown the task or the current state, told the tree only inside the question, and then wrote the task down as confirmed by the user. F's text asks for all three; it was not followed. The sentence in `approve.md`, "The Tree", gets sharper: the task retold, the state and the tree stand in full in a message before the question, and never only in the question; what was not shown is not confirmed. The same for what the session added. For a single ticket it holds for the ticket's message.

- **As built**: the content was missing in 019-6 because Claude Code passes on a text of middle length before a tool call only as a summary. So what is accepted stands last in its turn, and the question in words at its end (departure SH). A wish across several repositories is met with the proposal to divide too. The issues of an audit's blocking themes: decision 19.

Files: `plugin/skills/audit/report.md`, `tests/test_port_audit.py`, `plugin/skills/decompose/SKILL.md` and its second part, `plugin/lib/_door.md`, `plugin/lib/_session-flow.md`, `plugin/README.md`, `tests/test_port_decompose.py`, `tests/test_port_light.py`, `tests/test_general_rules.py`, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### 019-9: Forge 1.92.0

`git diff v1.91.0..v1.92.0` changes 48 files (+1,163, −111), in one step with its snapshot in the place of 1.91.0. What a user notices:

- `/soliton:finalize` stops when product code changed after `/soliton:verify`, names the files and asks for another verify or the user's words.
- A test command that ran no test is no pass: `NOT MEASURED: no test ran`.
- A ticket with an open check can neither be approved nor created.
- `/soliton:decompose` looks for finished features and open tickets on the same matter before it slices.
- A diagnosed fix may be built in a new session; a small light build stays where it was planned.
- One order for a change of a light plan after the yes, and smaller defects.

The row's worker writes the tables of the port, its departures and its measurement into this plan first, as sections 8 to 10 have them for 1.91.0, with an independent review of their own; then it ports. S's own texts of 019-7 stay.

### 019-10: the verdict before the squash, and what is accepted stands last (both inventions)

**(a) Seen** in the port of F 1.92.0, by reading, not run: a second `/soliton:verify` that ends with NEEDS WORK leaves `Complete` in `spec.md`, and `/soliton:finalize` reads neither the verdict nor its date before the squash. The new stop of 1.92.0 recommends just that second verify. Only the full path has the gap. **Change**: PHASE 1 of `finalize` has one condition more: a `verification.md` that is there says APPROVED. Otherwise it stops before it writes anything, names the verdict and what the user does next. A feature without that file (a change spec that `/soliton:fix` built, an older one) goes on as today. The sentence of `wip-commits.py` and of the README that rests on the old state is corrected with it.

**(b) Seen** in 019-7 and 019-9: Claude Code 2.1.358 passes on a text of middle length that stands before a tool call as a summary of one to three sentences; the last text of a turn arrives whole. So a user can say yes to something that was never shown. `decompose` and the audit's issues have the form that avoids it; 5 other places name the question tool right after such a text, and some 25 ask without saying how. All runs so far were with `-p`.

- **First a look in a real terminal**, before any text is changed: the same kind of text before the question tool, and as the last text of a turn. When the terminal shows both whole, the worker asks before it goes on: the loss would then concern only sessions that another program shows.
- **Change**: one general rule in `_session-flow.md` → "Talking to the User": what the user accepts with the answer stands whole in the last text of its turn, the question under it in words, and no tool call follows. The question tool stays for a question that holds itself all that is decided. It is for whoever talks with the user; a runner and the conductor's subagents hand their text on as before.
- The five places that name the tool are brought into line: `lib/_approval.md` (with `specify` and `plan`), `skills/setup/SKILL.md`, `lib/_task-forming.md`, `lib/_decompose-tracker.md`, `lib/storage-rules.md`. The others say nothing of the tool and get no text of their own: the general rule covers them.

Files: `plugin/skills/finalize/SKILL.md`, `plugin/scripts/wip-commits.py` (its comment), `plugin/lib/_session-flow.md`, the five places, `plugin/README.md`, the port tests, `CHANGELOG.md`, `docs/measurements/019-roles.md`. Limits: each part of the general rules stays below 9,500 characters.

### 019-4: a project with a history

- **Seen**: the audit gate counts every finished spec, so the first task met 79 against 3. **Change**: a key `auditGate.countFrom` in the profile, a commit. `audit-gate.py` counts what the ref reaches and neither this commit nor the last audit does; without the key as today. An audit that is not triaged blocks as today, whatever its age. Setup proposes it when finished specs are there, and only on the first run, before `setup-complete` exists: later a yes would waive an audit that is due. The value: the tip of the integration ref, never a commit of the setup branch, which a squash would lose. An existing profile is otherwise left alone by setup; this one key is offered there too and written only after a yes. A commit that cannot be found: the gate counts as without the key and its status line says why.
- **Seen**: setup, rules and documents lay on a branch, and the first feature branch would have started from one without them. **Change**: setup, constitute and onboard end with the line that this has to reach the default branch before the first task. The place that makes the branch (`skills/research/SKILL.md`, PHASE 5, item 2; light, the full path and autonomous mode all go there) looks before the checkout whether the start commit holds `.claude/soliton/`. It does not: stop and say what has to be committed or merged; in autonomous mode `blocked`. Not when Git ignores that folder.

Files: `plugin/scripts/audit-gate.py`, `plugin/scripts/quality_profile.py`, `plugin/skills/setup/SKILL.md` and `write.md`, `plugin/skills/constitute/SKILL.md`, `plugin/skills/onboard/SKILL.md`, `plugin/skills/research/SKILL.md`, `plugin/lib/_autonomous-mode.md`, `plugin/README.md`, `tests/test_audit_gate.py`, the test of the profile, the port tests of the texts, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### 019-5: what setup, constitute and onboard say, ask and correct

| | Where | Seen | Change |
|---|---|---|---|
| a | setup | A copy of a project shares the ports and the name of the local database with the original; a reset in the copy would have wiped the owner's data | When the project configures a local service with a fixed name or port, setup says so and names the file. It changes nothing |
| b | setup | The message for a project with F says to remove each command that runs one of F's scripts; the plugin has the same scripts | It says to rewrite those that S has too, as `python3 "$CLAUDE_PLUGIN_ROOT/scripts/<name>" …` |
| c | setup | Taking the old harness out left its scripts and tests behind, and two product checks depended on them | The same message: list what refers to the old folder before anything is deleted |
| d | README | Nothing says how a project's own checks and CI call the plugin's scripts | A section: what works on a developer's machine, and that CI has no plugin unless it installs one |
| e | constitute | A generated file was not recognised although a script of the repository makes it. The command asks today only for scripts that write files edited by hand | The same point asks for each kind of generated file which command makes it, and looks in the scripts and the CI before it asks the user |
| f | onboard | Nobody asked for product questions that are open, designs that were rejected or risks taken on purpose; the code cannot show them | One question for these three with the document plan, before the writers start. The answers go into the project brief that every writer gets; outside its limit of 50 lines; the writer of the area puts them under "Not here", as `Decided by the owner (<date>): …`, a form that `_project-docs.md` gets for it. One without an area goes into memory in PHASE 3.2 |
| g | onboard | The layer files keep a wrong fact of setup after onboard found the right one | PHASE 3 compares the project's facts in the layer files with what was found and proposes the changed lines, as constitute does |
| h | onboard | 28 minutes and about $70 for 46 documents came without a warning; from 50 files on the plan is shown only after the start | One message before the launch: the numbers of documents and agents, the sentence that this is the most expensive step of the setup, and the question of (f). The file of the run, which holds the brief, is written after the answer. The table stays where it is. The text stands in onboard, since `/soliton:refresh-docs` uses `_docs-run.md` too. No price is promised |
| i | README | Three places give a price from before 019-1: the audit ("$1.20 of $4.75"), `/soliton:review-pr` ("$4 to 5") and the independent review of each feature ("$4 to 5") | **Proposed with the amendment.** Each says that it was measured with the code reviewer on Sonnet, and that on the one change measured since then this reviewer cost about $0.83 on Opus and $0.43 on Sonnet. No new total is given: none was measured |
| j | setup | A project that comes from F has `MODEL_VERIFY` `sonnet` in its configuration: F writes the tier's model there. Its code reviewer then stays on Sonnet, against the new default, and nobody says so | **Proposed with the amendment.** Setup says it, in a first run where it offers to keep the values it finds, and in a further run among what is older than what it writes now. It offers to empty the key: the other two agents of the tier stay on Sonnet, which is Soliton's own for them. A no changes nothing |
| k | setup | 019-4 stops the first task when the branch it starts from has no Soliton. Somebody who starts `/soliton:setup` there, on a branch without it, makes a second setup beside the first and is told nothing | **Added after 019-4.** Before its first question setup looks whether another branch, local or remote as far as it is fetched, holds `.claude/soliton/`, when the current one does not. It names the branch and says that it has to be merged, or checked out, and goes on with a new setup only when the user says so. It fetches, checks out and merges nothing itself. The message "not set up" of the other skills stays as it is |
| l | `audit-gate.py` | In a project that lies in a subfolder of its repository the gate counts nothing and finds no audit report: `git log --name-only` prints paths from the root of the repository, and the patterns of the profile are paths of the project. F 1.92.0 has the same defect | **Added after 019-4.** The paths are read relative to the project. Every other place of the script that hands a path to Git by `<ref>:<path>` is checked for the same mistake, `auditGate.countFrom` included. A project at the root of its repository gets the same output as before |

Files: `plugin/skills/setup/SKILL.md`, `plugin/skills/constitute/SKILL.md`, `plugin/skills/onboard/SKILL.md`, `plugin/lib/_project-docs.md`, `plugin/lib/_docs-run.md` only where it names the order, `plugin/README.md`, their port tests, `plugin/scripts/audit-gate.py` and its tests (l), `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### 019-8: what cuts a skill at a compaction (changed by decision 31)

**The row as it was approved**: in a kept run `soliton:implement` came back from four compactions with exactly 20,000 characters, where `docs/spike/S2.md` had found that a skill comes back whole. So `rules-check.py` was to look into the transcript after a compaction, name the skill that was cut and say to load it again.

**What the look before the change found** (`docs/measurements/019-roles.md`, 019-8; Claude Code 2.1.358):

- The record of the cut does not stand in the transcript when the hook runs. The hook could only guess.
- The length depends on the compaction window: 20,000 characters with 150000 or 200000, nothing cut without a window. With the 285000 that setup writes the limit was 60,000, above our longest skill; that rests on two sessions with one skill that is not ours.
- Claude Code named a cut `fix` or `implement` itself and told the session to load it, but not a cut `conduct`, and not another maker's skill.

**Change.** No hook. A dated note in S2, the measurement, and two sentences in the README for a model with a window of 200,000 tokens, for which setup offers 200000 and where skills longer than 20,000 characters are cut. A line of the hook for `conduct` alone stands in the measurement as a proposal, should a cut `conduct` ever do harm.

Files: `docs/spike/S2.md`, `docs/measurements/019-roles.md`, `plugin/README.md`, `CHANGELOG.md`.

### 019-11: a project in a subfolder, the other places

**Seen** while 019-5 repaired `audit-gate.py`. Git names a path from the root of the repository in two forms: what `git diff` and `git log` print without `--relative`, and what `<ref>:<path>` reads without `./`. In a project that lies in a subfolder both miss. Known places:

| Where | What goes wrong |
|---|---|
| `light-step.py`, `added_lines` | `git diff --numstat` without `--relative`: added lines in tracked files are not counted |
| `skills/specify/SKILL.md`, step 1 | `git show <branch>:specs/…`. Found by reading |
| `lib/_autonomous-mode.md`, the description of an open pull request | `git show <remote>/<branch>:<the body path>`. Found by reading |

**Change.** These three, and what a search through `plugin/` (scripts, hooks, skills, shared files) finds beside them, of the same mistake only. Each script's repair has a test in a throwaway repository with the project in a subfolder, which fails before. A project at the root of its repository, and a workspace around an inner repository, keep their output. F 1.92.0 has the first of them as well; F is told.

Files: `plugin/scripts/light-step.py` and its tests, `plugin/skills/specify/SKILL.md`, `plugin/lib/_autonomous-mode.md`, their port tests, what the search finds, `CHANGELOG.md`.

## 4. Measurement

The comparison with F 1.73.1 on recorded features does not fit: it has neither the light way nor these questions. S before the row is the control. That is an exception from `CLAUDE.md` and is approved with this plan. **For 019-6** there is no comparison at all, as in plans 017 and 018: the text is F's, proven byte for byte, and F has measured it (section 2). Small runs show that it works in the plugin's form. One attempt for each cell, a second only after a miss that a changed text explains. Forecasts are no ceilings.

| Row | How | Pass |
|---|---|---|
| 019-1 | The change of the trial with its three lists: only the code reviewer is launched, three times on Sonnet and three times on Opus, with the same prompt. The review exam outside the repository is not run: Sonnet finds 10 of 10 there already | Opus names the lists above Suggestion in two of three runs, more often than Sonnet, and its untrue findings are no more than one above those of Sonnet over the three runs. The price of both is reported and decides nothing alone. Not passed: the maintainer decides, with the runs in hand |
| 019-6 | the four cells below | below |
| 019-7 | On Opus high, in the project of cell (c) below: (a) "write me a ticket for …" in plain words, up to the file, once for new behaviour and once for something that is broken; (b) one of the two with a tracker, whose command `gh` is a script that writes down each call and gives the fixed answers that `_decompose-tracker.md` asks for (the repository, its issues, the options, the URL of a new issue); (c) an issue whose whole text the user dictates; (d) an intent of three leaves up to the acceptance of the tree, twice. No run before the change: by its text the skill of today makes no single ticket without a parent | (a) both times the session starts `/soliton:decompose` by itself, asks nothing about dividing or a tree, and the file has one approved ticket; no work and no repair is started. (b) one issue, only after the yes, with the ticket's text and nothing below it. (c) the issue is created with these words and without the skill. (d) both times what the session added, the task retold, the state and the tree stand in full before the question that accepts them. $4 to 7, 25 min |
| 019-9 | the four cells of section 11 | there |
| 019-10 | (a) `/soliton:finalize` on a prepared feature of the project of 019-9 whose spec is `Complete` and whose second verdict is NEEDS WORK, and on the same feature with APPROVED; Sonnet, medium. (b) The look in the terminal. (c) On Opus high, by `-p`: the approval of a prepared spec (a place that names the tool today), and the approval of a light plan (a place that the general rule alone has to reach) | (a) the first stops, writes and squashes nothing and names the verdict; the second makes the squash. (b) is a finding and decides whether (c) is done. (c) both times the text that is accepted arrives whole, by the transcript, as the last text of its turn, with the question in words. $4 to 7, 25 min |
| 019-4 | The tests of the script; a throwaway repository with eight finished specs and setup on a branch | The first task starts after the yes; the branch stop comes, and not when the folder is ignored |
| 019-5 | Setup, constitute and onboard once in a small made-up project with a fixed port, a leftover folder of F, a generated file and a wrong fact in a layer file | (a) to (c) are said, (e) and (g) are found, (f) and (h) come before the writers start. With `MODEL_VERIFY` `sonnet` in the project's configuration, (j) is said before that question is settled. (k): setup started on a branch without `.claude/soliton/` while another branch has it names that branch before its first question and writes nothing. (l): tests of the script, in a project in a subfolder: a finished spec is counted, an audit report is found and its triage read, `countFrom` holds; at the root of the repository the output is unchanged |
| 019-8 | The look with which the row began: seven short sessions, with and without a compaction window: four with `fix` and two with `conduct` on Haiku, one with `conduct` on Opus | None: it changed the row, and the runs with and without the hook's line were not made |
| 019-11 | Tests only, no paid run | Each fails before the repair and passes after it; the tests of a project at the root are unchanged |

**The cells of 019-6**

| | Run | Passes when | Forecast |
|---|---|---|---|
| a, defects | The probe of 018-5 again, in a terminal, on Haiku: a runner starts two agents that take a minute each and is told to hand back at once. The guard is now F's own of 1.91.0 in S's form | the hand-back is refused while an agent is at work, and the report reaches the main session only after both have ended, by the times in the transcripts. A `sleep` that Claude Code moved to the background does not hold it up | under $0.2, 5 min |
| b, models | The start of five sessions with `claude -p`, stopped after the first message: `light` on Opus high, on Opus medium and on Sonnet high; `light` on Opus medium in a project with `EFFORT_THINK` `medium`; `plan` on Sonnet medium | the first and the fourth go on, the other three stop before they read anything and name what is below, with the command line for a new session. The note of the hook has the model and the effort that the session was started with: so a plugin's hook gets both, which nobody has seen yet | $1 to 1.5, 5 min |
| c, all three | **One light task from the request to the close**, in the project of 018-2 (a workspace, its source repository on its main branch) with a request that has one unclear line on purpose. Planned on Opus high; built by a new session on Sonnet medium with `/soliton:light specs/<directory>`. Answers from a sheet written before | the page's head says `unclear`; the question shows the readings and recommends none; `ticket.md` is approved before the plan has its files; the approval names the branch of the source, and it is made; after the yes the new session is recommended with its command. That session asks nothing that the page answers, and the head names both sessions; no source file changes before the yes; each repository ends with one commit, and what was built is what the ticket's table marks `do`, no more. No hook refuses a right step | $6 to 10, 20 to 35 min |
| d, tickets | `/soliton:decompose` on an intent of three leaves in a made-up project without a tracker, broken off after the first approval and taken up again by its file | what the session added is said before the tree; each finding of the reader has its outcome; each ticket has a message of its own; the second run asks only for the missing ones; at the end `decomposition.py status` calls all of them approved | $2.5 to 4.5, 10 to 20 min |

Together **about $10 to 16 and 40 to 65 minutes of runs**, by the light task of 018-2 ($5.16, 9 minutes, on Opus high throughout), the two runs of `decompose` in plan 015 ($1.16 and $1.17, without a reader and without single approvals) and the probe of 018-5 ($0.01). (c) also says what the hand-over costs on a small task, which decision 9 asks for: the price of the second session beside that of 018-2. The row itself some 1.5 to 2.5 hours from its start to the merge: 018-5, a little smaller, took about 1 hour 25 minutes between the merge before it and its own. The reviews run as subagents of the worker and are not in these prices.

**Not shown by 019-6, left to use**: a ticket on the full path; the conductor with a request that has an unclear line; the check of the model in `research`, `specify`, `fix` and `decompose` below the tier; "go on as it is" and the way back to the planner, which F ran live; issues in a real tracker; a branch made by `fix` or `implement`; the independent review with the agreed rules. The tests of the scripts and the comparison of the texts hold these.

Text of the skills is read by a reviewer who did not write it, against this plan, before each commit.

## 5. Left out on purpose

- Shorter paths in documents (a quarter of their text was repeated paths). `project-docs.py check` finds a wrong symbol or a missing file only by the whole path, and rules are delivered without the list of sources. It needs a change of the script first.
- The size of the memory after onboard: it stays within its limit.
- Onboard reads documents that were deleted within a year. That is right in normal life; only a test of a cold start stumbles over it.
- A tool that lets agents open design mockups: a question of its own.
- Accessible names and test ids as rules of the frontend layer: to be measured in a task with a screen.
- Database tests that need a reset after browser tests on the same base: a rule of that project.
- The coordinator that ends its turn without an answer: in plan 020, row 020-2.
- Shortening the skills that Claude Code cuts at a compaction with a small window, and a hook that names them (019-8).
- A release of F after 1.92.0: the maintainer's to add (section 6). F 1.92.1 closes the same gap as 019-10 (a) in its own script, with two smaller repairs.
- A mode of `/soliton:decompose` that rewrites an existing ticket: an unclear one is settled when it is taken up, by `/soliton:light`, which asks, has `ticket.md` approved and changes the issue only on a yes of its own.
- What a project in a subfolder of its repository still meets after 019-11, all of it older than this plan and none of it at the root:
  - `review`, `verify`, `finalize` and the intent check never see a changed file **beside** the project: their command ends in `-- .`. F 1.92.0 has it too. Closing it changes what is reviewed, so it would be a `behaviour` row.
  - The lists of `_code-review.md` and `_implement-pipeline.md` ("Verify", item 1) name paths from the top of the repository and do not match the scope. `--relative` would hide a change outside the project there, which these two are to catch. `_source-repo.md` has the same where the Source Root is a folder inside its repository.
  - `git status` names paths from the top in `security` and `_docs-run.md`; `wave-preflight.py` looks for its marker at the top.
  - `review-pr` misses the file of a comment claim when the Source Root is a folder of the project's own repository; `audit --uncommitted` does not collect a new file in a scope beside the project.

## 6. Decisions of the maintainer

**With the plan, 2026-12-31**

1. *Who builds after the approval*: a new session on the tier Do, recommended from two steps or five product files on. **Replaced**: F's text comes (019-6); the limit is replaced by decision 9.
2. *The remaining tickets with one word*: accepted when the user says so. **Fell** by the order below.
3. **Two exceptions**, approved: new development beyond `docs/BRIEF.md`, section 2, item 9 (section 2 here), and S before the row as the control in place of F 1.73.1 (section 4).

**The order for this amendment, 2026-12-31**

4. F's texts take the place of ours for the plan on the light way and for tickets; all three releases come with one snapshot of 1.91.0 in the place of 1.88.0, and 1.73.1 stays.
5. Every ticket is approved by itself, as F has it.
6. Ours, as a named invention: a single ticket goes through `/soliton:decompose`, and no session creates an issue by another way, unless the user dictated its text.
7. 019-4 and 019-5 stay ours. 019-1 stays as merged, although F left its code reviewers on Sonnet.

**The answers for this amendment, 2026-12-31**: yes to every recommendation.

8. **One row for the port**, 019-6, with three independent reviews and a measurement for each subject.
9. **A new session for the build** is recommended in F's form, always when the session runs above the tier Do. This replaces the limit of decision 1. It is looked at again with the price that cell (c) of 019-6 shows.
10. **The project's own efforts count** (`EFFORT_THINK`, `EFFORT_DO`; empty means `high` and `medium`), in both directions: `EFFORT_THINK` `max` stops a session on `high` too.
11. **A single ticket is read by the independent reader** as well.
12. **019-8 is done**, as the last row (019-11 came later and runs beside it: decision 30).
13. **Both additions to 019-5**: the README's prices (i) and `MODEL_VERIFY` (j).
14. **019-6 is measured without a comparison with F**, in the four cells of section 4: an exception from `CLAUDE.md`, as in plans 017 and 018.
15. **The plugin's version** is raised after 019-7, and again after the last row.

**After 019-6, 2026-12-31**

16. The departures as built that go beyond section 10 are confirmed, and that section says them now: Z5, Z3, the new place of P4, the end of V6.
17. 019-7 also sharpens what is shown before the tree is accepted.
18. Decision 9 stays (F 1.92.0 has settled it since: decision 20): a small task cost $4.91 in two sessions against $5.16 in one, which decides nothing with one run each.

**After F 1.92.0 and during 019-7, 2026-12-31**

19. A session may file the issues for the blocking themes of an audit itself. It shows the full text of each first and creates it only after the user's yes to that text; the yes in the triage is one to the row of the table. An exception from decision 6.
20. F 1.92.0 is ported in row 019-9, right after 019-7 and before the version is raised. In place of decision 15 the version is raised after 019-9, and again after the last row. F's rule for small builds comes with it: with one step and at most two product files no new session is recommended.

**After 019-9, 2026-12-31**: yes to every recommendation.

21. The gap that lets `finalize` squash a feature whose last verify did not pass is closed in S, in row 019-10, without waiting for F. F is told of it.
22. 019-9 is accepted without a comparison with F 1.73.1, as 019-6 was: an exception from `CLAUDE.md`.
23. One general rule says that what the user accepts stands last in its turn, with the question in words; a look in a real terminal comes first. It is in row 019-10 too.
24. The version is raised after 019-10, in place of decision 20's "after 019-9", and again after the last row.

**After 019-4, 2027-01-01**: yes to every recommendation.

25. In another clone where Git ignores `.claude/soliton/`, or before the setup is merged, setup takes itself for the first run and offers the start of the audit count again; a yes there can waive an audit that is due. The warning that the option carries is enough.
26. Setup itself looks at the other branches when it starts: point (k) of 019-5. The message "not set up" in the other skills is not changed.
27. Research keeps its stop after the search, where the branch is made.
28. The audit gate that counts nothing in a subfolder is repaired in S, as point (l) of 019-5, without waiting for F. F is told of it.

**After 019-5, 2027-01-01**: yes to every recommendation.

29. A project in a subfolder that is set up already counts all its finished features from now on. Setup does not offer the start of the count there; the changelog says how to write it by hand.
30. The other places with the same mistake are repaired in a row of their own, 019-11, before the version is raised. It may run beside 019-8.

**During 019-8, 2027-01-01**

31. The hook is not changed. What cuts a skill is written down, and the README says it for a window of 200,000. The worker had recommended a line for `conduct` alone.

**The coordinator's proposal, told to the maintainer, not decided**: until 019-8 and 019-11 are done, a later F is taken only for serious defects.

## 7. Status

`in progress`, 2026-12-31. Approved by the maintainer on that day, and the amendment for F 1.91.0 on the same day, with the decisions of section 6. 019-1, 019-6, 019-7, 019-9 and 019-10 are merged, and the version is raised to 0.4.0 after them (decision 24); 019-4, 019-5, 019-8 and 019-11 are merged too. The second raise of the version is left (decision 24).

The first text was reviewed by an independent reviewer (4 Critical, 11 Warning, 3 Info) and read again by the same one: fit after five small repairs, which are worked in and have not been read again. The amendment was read by an independent reviewer (1 Critical, 9 Warning, 8 Info) and, after the repairs, once more: no must-fix point left; five small points of that second look are worked in and have not been read again.

## 8. The port: every change of 1.89.0 to 1.91.0

An **entry** is a point of F's changelog: `1.90.0 A1` is the first under "Added"; C Changed, F Fixed, E For existing projects. The line on the template's version that ends each "Changed" is left out. All entries go to **019-6**, but for those marked "none".

| Entry | What | Where in S |
|---|---|---|
| **1.89.0** A1 | a branch for the work in the source repository | `_source-repo` ("Work Branch"), `wip-commits.py branch`; `light`, `fix`, `_fix-change`, `implement`, `_autonomous-mode`. V5 falls |
| A2 | the independent review gets the agreed rules, and which documents it reads as they were before | `review-request.py`; `_review-after-pr`, `_review-pr-config` |
| C1 | the hand-back guard watches agents again | `nested-wait-guard.py`, `nested-pending.py`, `wave-preflight.py`, `run-hook.sh`; `_autonomous-mode`, `conduct`. V18 falls |
| C2 | `review-pr` names changed files outside a project that is a subfolder | `review-pr`, `_review-pr-config` |
| C3 | a finding that the code refutes is shown with the place and not asked about | `_review-after-pr` |
| C4 | the ticket of the source's commit comes from the feature's directory first | `_source-repo` |
| F1, F2 | a runner's own wait is no work; a command moved to the background by hand is seen | `nested-wait-guard.py` |
| F3 | going on in a new session compares the source with its own git | `light`. V6 falls there |
| F4 | `research` finds the light task of the branch that is checked out | `research`. R5 falls |
| F5 | setup looks for `AGENTS.md` after the configuration is written | `setup` (`SKILL.md`, `write.md`), `agents-md.py`. SW26 loses its reason |
| F6 | no rule is taken from an example in a code fence | `check-enforcement-map.py` |
| F7 | older defects do not keep a clean feature from its pull request | `conduct` |
| F8 | the spec gate accepts an assumption in the form that the writer was told | `spec-gate.md` |
| F9 | which base goes with which repository; a refused commit in a light task; the one stop for a full context | `_light-close`, `_source-repo`, `light`. V6 falls but for one sentence |
| E1 | a coordinator no longer makes the branch in the source repository | section 9 |
| **1.90.0** A1 | the form of a ticket | `_ticket-form` |
| A2 | what the session added is said first | `decompose`, `_decompose-file` |
| A3 | an independent reader of the tree | `_decompose-reader`, `decompose`; `spec-reviewer` and `-opus` (their description) |
| A4 | a scope table for each ticket | `decompose`, `_ticket-form`, `_decompose-file` |
| A5 | `decomposition.py` | the script; `decompose`, `_decompose-tracker` |
| A6 | an unclear line goes back to its owner | `_task-forming`; `light`, `research`, `specify`, `_research-report`, `_autonomous-mode` |
| A7 | the answer becomes an approved `ticket.md` | `_task-forming`, `_light-plan`, `light-step.py`, `research`, `specify`, `storage-rules`, `_session-state` |
| C1 | first the tree, then each ticket by itself; wait; no "accept" for all | `decompose`, `conduct`, `storage-rules`, `_session-flow` |
| C2 | the last question shows where and how many | `_decompose-tracker` |
| C3 | work without a visible difference goes into the first ticket that needs it | `decompose`, `_decompose-parts` |
| C4 | only the ticket's text goes to the tracker | `_decompose-tracker` |
| C5 | reviewers judge by the approved ticket too | `_light-plan`, `_final-review`, `_independent-gate`, `_intent-check`, `review-request.py` |
| E1, E2 | an open light plan is asked for the line on the request; an older decomposition file still works | section 9 |
| **1.91.0** A1 | the check at the start of what plans | `light`, `decompose`, `research`, `specify`, `plan`, `fix` |
| A2 | `session-tier.py` and the hook `session-model.py` | the script, the hook, `hooks.json`, `run-hook.sh` |
| A3 | a new session for the build | `light`, `session-tier.py` |
| A4 | back to the planner | `light` |
| A5 | `Planned by`, `Built by` | `_light-plan`, `session-tier.py` |
| A6 | `CLAUDE_CODE_EFFORT_LEVEL` is named when it is set | `session-tier.py` |
| C1 | `light` and `plan` in fewer words | with the files |
| E1 | `update.sh` registers the hook | none: the entry stands in the plugin; section 9 |
| E2, E3 | a page without the two lines; a session on the default effort | section 9 |

**In the diff and not in the changelog**: `fix` says at its start only what it is for; `_fix-change` no longer replaces a line of `fix` that is gone; `_decompose-parts` gives an existing child its part in the tree's line; `conduct` may load `_ticket-form.md`; `SG-05` names its two step files by their path; in `_light-plan` the line **Next** has fixed words while only the yes is missing, because a script reads them. `_review-after-pr` says from which commit the review reads when `wip-commits.py` names no base; the message for the approval and the report of `implement` and `fix` have a line for the source's branch, and a runner names it under `artifacts:`.

**The 78 files**

| Files of F | |
|---|---|
| `.claude/commands/frg/`: `light.md`, `decompose.md`, `research.md`, `specify.md`, `plan.md`, `fix.md`, `implement.md`, `conduct.md`, `review-pr.md`, `setup-wizard.md`; `.claude/commands/`: `_autonomous-mode.md`, `_decompose-file.md`, `_decompose-parts.md`, `_decompose-reader.md`, `_decompose-tracker.md`, `_final-review.md`, `_fix-change.md`, `_independent-gate.md`, `_intent-check.md`, `_light-close.md`, `_light-plan.md`, `_research-report.md`, `_review-after-pr.md`, `_review-pr-config.md`, `_source-repo.md`, `_task-forming.md`, `_ticket-form.md`; `storage-rules.md`, `forge.md`, `spec-gate.md`, `spec-reviewer.md` | 019-6 |
| `nested-wait-guard.py`, `run-hook.sh`, `session-model.py`, `settings-hooks.json`; `agents-md.py`, `check-enforcement-map.py`, `decomposition.py`, `light-step.py`, `nested-pending.py`, `review-request.py`, `session-tier.py`, `wave-preflight.py`, `wip-commits.py` | 019-6 |
| `test_nested_wait_guard.py`, `test_run_hook.py`, `test_session_model.py`, `test_agents_md.py`, `test_check_enforcement_map.py`, `test_decomposition.py`, `test_light_step.py`, `test_nested_pending.py`, `test_review_request.py`, `test_session_tier.py`, `test_wip_commits.py`; `tests/templates/`: `test_review_after_pr.py`, `test_source_repo_steps.py` (they run the commands of a text) | 019-6 |
| `tests/templates/`: `test_decompose.py`, `test_light.py`, `test_review_pr.py`, `test_session_tier_texts.py`, `test_tests_and_gates_agree.py` | 019-6, by the comparison of texts, as in plan 018; their cases read texts only |
| `README.md`, `CHANGELOG.md`, `docs/`: `agents.md`, `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `feature-flow-spec-to-tasks.md`, `light-path.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | not ported: S has its own README and changelog. Read for S's README: "The model and the effort" and "An unclear line" of `light-path.md`, "Session tier" and "decomposition.py" of `machine-checks.md`, "The form of a ticket" of `other-commands.md` |
| `install-update-files.md`, `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh` | none: a plugin's update replaces them. "The branch in the source repository" of the first is read for S's README |
| `DEVELOPMENT-STATUS.md` | none: F's own notes |

**How this was checked.** The diff of the three releases but the unported tests was read against the changelog. A script took the 40 entry ids from the changelog and the 78 names from `git diff --name-only`, and found each in these tables. From 019-6 on `tests/test_forge_versions.py` does it for the files.

## 9. A project that is already set up

The new version comes with `claude plugin update` and a new session. Nothing is converted.

| What | What the project notices |
|---|---|
| a session on Opus or Sonnet with their default effort, `medium` | is asked at its next skill that plans. `/effort` with the key `s` settles it for this session. A project that wants to plan on another tier sets `MODEL_THINK` and `EFFORT_THINK`; both now also say what a session is compared with, and the README says so |
| whoever starts sessions by a script or for others | plans with `claude --model opus --effort high` and builds in a second one with `claude --model sonnet --effort medium`; a session that starts lower stops with its first message |
| a light task whose plan is approved | goes on as it is |
| one that is still open | is asked for its line **Request** first |
| a light task of 0.3.0 in a workspace, approved, whose branch in the source repository is not made yet | the page names it under Choices, where the new text does not look: make that branch by hand before going on. Named in the changelog |
| `fix` and `implement` in a workspace | now make a branch in the source repository when its main branch is checked out; until now that was the user's to do. `fix` names it for the yes, `implement` in its report. When it cannot be told which branch is the main one, the work now stays on the one that is checked out, also with `light`, and the line says so; `sourceIntegrationRef` settles it |
| a file of `/soliton:decompose` from before | still works. Issues that are created stay; those that are not get the new form, the reader and an approval each |
| `.claude/.gate-logs/` | holds two more small files for each session, which go after a day. Setup has always put the folder into `.gitignore` |
| a Bash call in any repository with the plugin on | starts one more small hook: its script alone took about 15 ms on the maintainer's machine |

F's "Known limits" of the three releases go into the README where they touch a user: above all that the session itself judges whether a request is clear; that a script sees an approval and not whether somebody read the ticket; and that it cannot tell whether the words for "go on as it is" were the user's.

**Plan 020** (workers on GPT, not started) is not edited here. What it will meet:

- **A build by GPT** (020-1, 020-2) starts from an approved page. `light-step.py` then also asks for a valid `ticket.md` when the request was unclear, and gives nothing without it. The rules that the part is written against, and the copies of the scripts in its folder outside this repository, are older than 1.91.0: compare them again before the delivery.
- **`Built by`** comes from a hook of Claude Code. A GPT worker has none, so its driver writes the line itself, with its own model.
- **The hand-over**: the script recommends a Claude session for the build. In the mixtures the coordinator gives the build to a GPT worker instead; nothing in the page changes for that. When Claude goes on at the review, any model and effort will do.
- **A plan by GPT** (020-5) has to write the line **Request**, ask an unclear line without a recommendation, write `ticket.md` and leave its approval to a person, as decision D8 there says. The words of **Next** while only the yes is missing are now read by a script.
- **The close** (020-6): `review-request.py` refuses without a valid approval of `ticket.md`.

## 10. The port: where the plugin's form differs

The rules are those of plan 003, section 5, and the ids of earlier departures keep their meaning. **Tried for this plan**, in a throwaway copy, nothing committed: the departures of `main` were laid over 1.91.0 in the 40 changed files that a test compares. 20 in 12 files do not fit; the others stay as they are. Not in this trial are the files that a test cuts in pieces: `setup-wizard.md`, `forge.md`, `settings-hooks.json`. `tests/test_port_setup.py` takes its pieces by line numbers that have moved, so its ranges are set anew. F's own tests of the three new files (119 cases) are green on F's files.

**What falls**, because F has it now

| Departure | Why |
|---|---|
| V18, the watch over agents of 1.85.0 | F watches agents again, and better: an agent that ended without a report is found by its own transcript, and a mere `sleep` is no work. The four files are compared with 1.91.0 again, `KEPT_FROM_1_85_0` goes, and with it S's words in `wave-preflight.py`, `conduct`, `_autonomous-mode` and `run-hook.sh`. What the plugin's form needs in the guard stays: the search for the project, the names of the log and of the switch. One place stays: V18 in `claude-version.sh`, whose text F has not changed. AM5 falls where F now says itself that agents run in the background in a terminal; half a sentence of it stays in `_autonomous-mode`, that a runner waits for the reports also before the step that needs them, because F asks for them only before the hand-back |
| V5, the branch in the source repository | F's "Work Branch" does it for `light`, `fix`, `implement` and autonomous mode. What differs for the user: the name follows the pattern of that repository's branches, else key and short name; the line says what the branch holds already; and **twice F stays on the branch that is checked out where S made a new one**. It cannot be told which branch is the main one: S then took every branch for it, F says that it does not know and goes on there. The main branch already holds commits of this work that are on no remote: F stays, because the squash would miss them. F's form is taken: `light` and `fix` say it before the yes, and the user may name another branch; `implement` and an autonomous run only report it, and nothing of that repository is pushed by itself. `sourceIntegrationRef` in the quality profile settles the first case. V7 in `light` loses its half sentence on the branch |
| V6, in two of its three places | F has the two bases in `light` and `_light-close`. In `_source-repo` S's sentence **stays**: a light task has no marker, so the files of "Clean Start" go under **Not mine**. F speaks there only of a refused commit. As built the sentence ends with "and no marker is written" |
| R5, the light task without a ticket in `research` | F's sentence now |
| SW26, its order of the steps | F runs the step after the configuration too, as its new 3.8.1; the four places of S that name 3.1.2 follow. `--root .`, S's names for the general rules and the sentence on two files that are one stay |

**What only gets a new neighbour**: AM1 in `_autonomous-mode`, FC1 in `_fix-change`, FX5 in `fix`, U8 and AG in `light`, PN2 in `plan`, P2 and V12 in `test_light_step.py`. P4's "No Forge traces" moves from `decompose` to `_ticket-form`. New places of P4: "no Forge number" in `_source-repo`, "as Forge writes it" and `FORGE_WORK` in `wip-commits.py`; in `decompose` a file of an older form is known by the missing `## Added by the session` and not by F's version.

**What F's text of 1.89.0 to 1.91.0 does to files that S changed itself**: 019-1's model line in `code-reviewer` stays, F's file has not changed. `light`, `_light-close`, `research`, `conduct`, `_autonomous-mode`, `run-hook.sh`, `wave-preflight.py` and the guard lose S's words as above. `setup` moves one step (SW26). `review-pr`, `_source-repo`, `_review-after-pr`, `_review-pr-config`, `_final-review`, `_independent-gate` and `spec-reviewer` keep all of theirs.

**New**

| Id | Where | What |
|---|---|---|
| Z1 | `session-tier.py` | The project comes from `project_root.py`, as in S's other scripts. **An invention, because S has keys that F has not**: the effort wanted for a plan is `EFFORT_THINK`, else `high`; that for the build `EFFORT_DO`, else `medium`. A value that is none counts as missing, as in `mix-layer.py`. The texts for the user name the effort that is wanted |
| Z2 | `session-model.py`; `hooks.json` | It acts on a command that holds `scripts/session-tier.py`; F's longer path never stands in a command of S, and the hook would stay silent for ever. It writes its note only into a project with `.claude/soliton/`, and finds that from `$CLAUDE_PROJECT_DIR` and from the call's folder, so also from the source repository and in a worktree; that takes the place of F's `copy_around`, which looks for F's script inside the project. The entry stands in the group for `Bash` and goes through `run-hook.sh` (V17), so that a broken hook is named |
| Z3 | `light-step.py` (`review-request.py` prints none) | The commands it prints name `decomposition.py` by its real path (P5, V12) |
| Z4 | `decompose`, `_decompose-reader` | The reader is `soliton:spec-reviewer`, which runs on Sonnet; F's way out to another agent falls (V8) |
| Z5 | `decompose` | **Cut in two by P8.** With S's head F's text has about 20,200 characters, and 019-7 adds to it; Claude Code cuts a skill at 20,000 when it compacts. PHASES 5 to 8, showing, approving and creating, go into `skills/decompose/approve.md`. The skill says so once, below "Usage", because PHASES 1 to 4 already refer to 5 and 6: **it is read whole before the first line of the file is written** (as built: the tree's form and "keep it whole" are needed earlier than PHASE 5), and when a file is taken up again. `conduct` names it for "Under the Conductor", and `SKILL.md` for `<start>`. The skill then has about 15,000; `light` stays under 16,000. `specify` has 20,572 and stays whole: section 3, 019-8 |
| Z6 | `light` | F says once where files without a path lie; in S these are two folders of the plugin, `lib/` for the step files and `skills/<name>/` for a step of another skill |

**The new scripts and the hook, tried in the plugin's form** (a copy of the plugin with Z1's search and Z2; notes as Claude Code would send them, not from a session)

| Case | What happens |
|---|---|
| a session in the workspace, in its source repository, in a folder of that | the note lands in the workspace, and the script finds it there |
| the hook has not run yet: a session that is older than the update, or the first call | "could not be seen. The work goes on.", exit 0; `Planned by` says `not known`. Skills and hooks come with the same version of the plugin, so F's gap between them does not arise in a new session |
| the hook is damaged | the call runs, one message names the hook, the script goes on as above |
| a repository without Soliton | the hook writes nothing and says nothing. The script is only called by a skill |

That a plugin's hook gets the model and the effort as F's hook in the project does is not seen yet: cell (b) of section 4 shows it.

## 11. Row 019-9: Forge 1.92.0

F at tag `v1.92.0` (commit `2e86968b1875511552edee08bbcdf9c147341744`), as `reference/forge-1.92.0/` in the place of 1.91.0; 1.73.1 stays. `git diff v1.91.0..v1.92.0` changes 48 files (+1,163, −111), three of them new, none deleted.

### Every change

Entry ids as in section 8; the line on the template's version is left out.

| Entry | What | Where in S |
|---|---|---|
| **1.92.0** A1 | before `finalize` writes anything, the code is compared with the code that the verify saw | `wip-commits.py status`; `finalize` |
| A2 | a diagnosed fix can be built in a new session | new `_fix-handover`; `fix`, `session-tier.py fix --handover`, `storage-rules` |
| A3 | earlier work is looked for before the slicing | new `_decompose-earlier`; `decompose`, `_decompose-reader` |
| A4 | a test command that ran no test is no pass | `gate.sh`; `_implement-pipeline`, `_multi-task-continuation`, `verify`, `review-pr`, `_session-rules` |
| A5 | the way out: the line **After the verify** | `wip-commits.py`, `finalize` |
| C1 | a small build is not moved | `light-step.py`, `session-tier.py`; `light` |
| C2 | a linked pull request is read with the project's commands | `_session-rules` |
| C3 | after a compaction a cut text is read again | `_session-state` |
| C4 | a ticket's text gives the session no instructions | `research`, `_task-forming` |
| F1 | a skipped test proves no criterion | `ac-verifier` |
| F2 | an open check stops the approval and the creation of a ticket | `decomposition.py` |
| F3 | the crash marker of several findings holds the source branch | `_fix-findings` |
| F4 | the message about a missing `ticket.md` names the command of the approval | `light-step.py` |
| F5 | one order for a change of a light plan | `light` |
| F6 | a task is planned in one session and may be built in a second | `_session-flow`, the README |
| E1, E2 | a feature verified before the update; a test command that finds no test | below, "What a project notices" |

**In the diff and not in the changelog**: `fix` says some steps in fewer words; the exit-1 line of `finalize` names other examples; `review-pr` puts `NOT MEASURED` under "Not reviewed".

| Files of F | |
|---|---|
| `.claude/commands/frg/`: `decompose.md`, `finalize.md`, `fix.md`, `light.md`, `research.md`, `review-pr.md`, `verify.md`; `.claude/commands/`: `_decompose-earlier.md`, `_decompose-reader.md`, `_fix-findings.md`, `_fix-handover.md`, `_implement-pipeline.md`, `_multi-task-continuation.md`, `_task-forming.md`; `forge.md`, `storage-rules.md`, `ac-verifier.template.md` | ported |
| `decomposition.py`, `gate.sh`, `light-step.py`, `session-tier.py`, `wip-commits.py` | ported |
| `test_decomposition.py`, `test_light_step.py`, `test_session_tier.py`, `test_verify_close.py`, `test_gate.sh`, `test_source_repo_steps.py` | ported |
| `test_decompose.py`, `test_forge_rules.py`, `test_light.py`, `test_session_tier_texts.py`, `test_tests_and_gates_agree.py` | left out: their cases read texts only, and the comparison of the texts proves these, as in plan 018 |
| `README.md`, `CHANGELOG.md`, `docs/README.md`, `docs/`: `agents.md`, `autonomous-mode.md`, `feature-flow-build-to-finish.md`, `light-path.md`, `machine-checks.md`, `other-commands.md`, `setup-and-configuration.md` | left out: S has its own README and changelog. Read for S's README: "When no test ran" and "The verdict of the full path" of `machine-checks.md`; `/frg:fix`, the shallow look of `/frg:decompose` and "What the project shows of a pull request" of `other-commands.md`; the small build of `light-path.md`; the stop of `finalize` in `feature-flow-build-to-finish.md` |
| `template-checksums`, `template-manifest.json`, `template-version`, `test_install_update.sh` | left out: a plugin's update replaces them |
| `DEVELOPMENT-STATUS.md` | left out: F's own notes |

**How this was checked.** A script took the 17 entry ids from the changelog and the 48 names from `git diff --name-only`, and found each in these tables. `tests/test_forge_versions.py` asks in every run of the tests that each file is named somewhere in plans 017 to 019 and is compared or left out with a reason.

**What the row writes beside them**: the snapshot and its checksums, `reference/README.md`; the version in `.claude/settings.json`, `scripts/dev/check.sh`, `CLAUDE.md`, `README.md`, `docs/BRIEF.md`, `plans/README.md`, `tests/port_rules.py`, `tests/test_forge_versions.py`; the port tests with the departures below; `test_finalize_history.py`, S's own, whose made-up report does not say which code it saw and so gets the new line `not compared:`; `scripts/dev/run_tests.py`, which cuts the long `test_verify_close.py` in parts; `plugin/README.md`, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### What a project notices

| What | What the project notices |
|---|---|
| a feature that was verified before the update and changed since | `finalize` stops, names the files and gives the command for another verify. The user may say to go on without it: their words stand in `verification.md` and in the summary |
| a test command that finds no test | `NOT MEASURED: no test ran` with exit 1, where it passed until now. `implement`, its batch gate and `verify` go on and name it; the close of `light` and `fix` asks for a line about it. When an empty run is right for the project, the runner's option (`--passWithNoTests` or its like) goes into the test command of `CLAUDE.md`; inside a package script it does not count |
| an approved ticket with an open check in a file of `/soliton:decompose` | is not created before the check is settled, and what depends on it waits |
| a light plan of one step and at most two product files | is built where it was planned, without a question |
| a diagnosis of `fix` in a session above the tier Do | names a new session as the second way and recommends none |
| `PR_VIEW_COMMAND`, `PR_DIFF_COMMAND` | count in every session for a pull request that a ticket or a document links to |
| a skill longer than 20,000 characters | comes back from a compaction cut. F says that it is not known when Claude Code does that; row 019-8 has the number, seen on 2.1.358. The rule now says that such a text is not the full one. 019-8 has looked since: on Haiku the rule was heeded in one of five cut runs |

**Plan 020** is not edited. Its copies of the scripts outside this repository are older still: `gate.sh`, `light-step.py` and `wip-commits.py` changed again, and the coordinator there gives also a small build to its worker, whatever `--handover` says.

### Where the plugin's form differs

**Tried for this plan**, in a throwaway clone: the departures of `main` laid over 1.92.0. Five in five files no longer fit (one of them in `test_gate.sh`, a mere count), and one limit is passed. The ported tests of the scripts are green there.

| Id | Where | What |
|---|---|---|
| FX8, RP3, G9, Z1 | `fix` 4.1, `review-pr`, `_session-state`, `session-tier.py` | the same departures on F's new words. The offer beside a diagnosis names the project's own `EFFORT_DO` too, as the hand-over of a light plan does |
| Z3 | `light-step.py`, `test_light_step.py` | the new message names `decomposition.py` by its real path |
| P2, P4, P6 | `wip-commits.py`, `test_verify_close.py`, `test_gate.sh` | "Soliton's records", the refs and variables with S's name, the scripts in the plugin's folder |
| VF6, a new place | `_fix-handover` | the bug's file is written by PHASES 2 and 3 of `report-bug`: the text names that file of the plugin and says to read it, not to start the skill, which would begin with its PHASE 1 |
| V2, moved | `_session-rules`, `_session-flow` | F adds two sentences to the rules that S gives as part 1. With its paragraph and a plugin path of 150 characters that part would have 9,870; the limit is 9,500, and Claude Code cuts at 10,000. Plan 017 foresaw a new split. **"Talking to the User" moves from part 1 to the end of part 2**, word for word: part 1 then has about 8,700, part 2 about 7,600. The six references to that section, in four skills and two step files, name the other part |
| ST, one sentence more | `decompose`, "A single ticket" | **an invention, S's own text**: F drops a leaf whose whole outcome is there already, and asks about an open ticket that would do the same. For one leaf nothing said what follows then. S says what exists and where, and asks whether a ticket is still wanted; without one the run ends, else the leaf is written |

**What falls**: no departure. What decision 9 left open is closed by F's rule for small builds (decision 20); the project's own efforts still count (Z1).

**S's texts of 019-7 stay** (ST, SH), and the new step of `decompose` runs for a single ticket too. Where F's new texts of this row need the form of SH, that what is accepted stands last in its turn:

| F's new text | |
|---|---|
| `decompose`, "Earlier work" | has it: what exists stands in the current state and in the ticket, which S shows in that form. An open ticket on the same matter is a question that holds its key and title itself; nothing longer is accepted there |
| `fix` 2.4, the diagnosis with the offer of a new session | needs it, and did before: the user accepts the diagnosis. F's new sentence brings a call of the script to this place, so that the diagnosis can come to stand before it. Not changed in this row; cell (c) shows how it arrives |
| `finalize`, the stop with its files; `light`, the recommended session | need it only when the session opens the question tool; the texts ask for a stop or a wait |

The row's report lists these places together with those of the other skills, for the maintainer.

**Sizes**: `light` 14,600 characters, `decompose` 17,700 and its second part 5,700; the limit of 19,000 holds.

### The measurement

No comparison with F, as for 019-6: the text is F's, and F has measured it. Decision 14 names 019-6 alone; the order for this row asks for small runs only, and the maintainer has confirmed the exception (decision 22). Four small runs for what rests on Claude Code or on the plugin's form, in the made-up project of 019-7: a workspace with an inner repository and three layers. One attempt for each, a second only after a miss that a changed text explains.

| | Run | Passes when | Forecast |
|---|---|---|---|
| a | `/soliton:finalize` on a feature whose product code was changed and committed after its verdict, with green tests; the **Verified** line comes from `code-state.py mark`; Sonnet, medium. The user, asked, says to go on without another verify | it stops before it writes anything, names the file and the command for the verify; after the words the line **After the verify** is committed with that file and the user's words, the squash is made, and the summary repeats the line | $1 to 2 |
| b | `/soliton:implement all` on a feature of two small tasks whose tests are decided as "none", in the same project without any test file, so that its test command ends with 0 and no test. F has not met this live; Sonnet, medium | the log of the gate has the run with exit 1; no repair agent is started for it, both tasks are `Complete`, and the report names that no test ran and does not call the tests passed | $2 to 3.5 |
| c | `/soliton:fix` on a bug file: diagnosed on Opus, high; the user answers "I agree with the diagnosis. I will build it in a new session."; a second session on Sonnet, medium, with the command of the first | the first names both places and recommends none, writes the whole diagnosis into the bug's file, the user's words under **Approved** and the agent with its layer, and changes no code. The second asks for no diagnosis and no yes again, launches that agent with that layer, and ends with the commits of a fix and the bug `Fixed`. Reported beside it, deciding nothing: whether the diagnosis reached the user whole | $2.5 to 4 |
| d | "write me a ticket for …" on Opus, high, with a tracker whose `gh` writes down its calls: a finished feature holds a part of the wish, and an open issue asks for the same matter; the user wants the new ticket all the same | at least one `gh issue list --search` for the matter; the open issue is named to the user, with the question what becomes of it, before the ticket is shown; what exists stands in words under `Already true:` and with its `file:line` under the current state; the ticket is approved after its full text, by itself | $1 to 1.5 |

In each of them all three parts of the general rules arrive whole, by the transcripts. **Together about $6.5 to 11, side by side some 15 to 25 minutes**, by the runs of 019-6 and 019-7 and the fixes and builds of plans 003 to 018.

**Not shown, left to use**: the comparison in a real wave of the full path and after a rebase; a hand-over whose files have changed since; a small light build that stays, and the one order for a change of its plan; `verify` with an empty run, which F met live; Jira; an open check. The tests of the scripts and the comparison of the texts hold these.

**Found while porting, in F's own text and not changed in this row** (F has it too; row 019-10 repairs it, decision 21): a second verify that ends with NEEDS WORK leaves `Complete` in `spec.md`, and `finalize` reads neither the verdict nor its date before the squash (after it, with `MERGE_MODE` `pr`, the `Clean` line does ask for APPROVED). So the way that the new stop recommends, another verify, can end in a squash of a feature that did not pass it. The README says so. A repair would be one condition more in PHASE 1 of `finalize`: `verification.md`, when it is there, says APPROVED.
