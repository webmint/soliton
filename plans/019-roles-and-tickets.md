# Plan 019: who decides, who thinks, who writes

Soliton 0.3.0 was tried on a real, grown project: setup, rules and documents from scratch, one middle-sized ticket built several times with different models and different wording of the ticket. This plan takes in what that trial showed. Written against `main` at `4dceef1`. **F** is Forge, **S** is Soliton.

## 1. Goal

- **A person approves every ticket**, one by one, with the text in front of them. A ticket says what will be different and how each outcome is seen, so that two runs understand the same work.
- **A plan is made where doubt is wanted**: on Opus with high effort, also on the light way. The code may then be written by a cheaper model in a session of its own from the approved page.
- **The code review runs on Opus.**
- **A project that already has a history** can be set up without surprises: old finished work does not close the audit gate, a copy does not touch the database of the original, the first feature branch has Soliton on it.
- **The project's rules and documents** ask for what the code cannot tell, and say less twice.

## 2. Source and evidence

None in F at 1.88.0: rows 019-1 to 019-3 are **inventions**, ordered by the maintainer on 2026-12-31. F has announced releases on the same two subjects (tickets, models). When they are out, their measured text is compared with ours, and what is better is taken over in a plan of its own. In rows 019-4 and 019-5 the start of the audit count, the stop at the branch and the question about what the code cannot show are inventions too; the rest repairs text ported from F. `docs/BRIEF.md`, section 2, item 9 limits new development to the plugin form and the union: this plan is an exception, approved with it.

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

What the trial of setup, constitute and onboard showed stands with the rows 019-4 and 019-5.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 019-1 | The code reviewer on Opus | behaviour | — | claude-opus-5-6 / medium | merged |
| 019-2 | The light way plans on Opus with high effort, and hands the approved page over | behaviour | 019-1 | claude-opus-5-6 / high | draft |
| 019-3 | Tickets: the form of a leaf, a single ticket, the approval one by one | behaviour | 019-2 | claude-opus-5-6 / high | draft |
| 019-4 | A project with a history: from where the audit gate counts, and a branch that has Soliton on it | behaviour | 019-3 | claude-opus-5-6 / high | draft |
| 019-5 | What setup, constitute and onboard say, ask and correct | behaviour | 019-4 | claude-opus-5-6 / high | draft |

### 019-1: the code reviewer on Opus

- `agents/code-reviewer.md`: `model: claude-opus-5-6`, `effort: medium` as today. It stays in the tier Verify: a project that chose `MODEL_VERIFY` keeps its choice.
- `plugin/README.md`, the table of tiers: Verify is Sonnet but for the code reviewer, with the reason in half a sentence.
- Its text does not change.
- `plugin/skills/setup/SKILL.md`, question 7, has the same table: the same half sentence.

Files: `plugin/agents/code-reviewer.md`, `plugin/README.md`, `plugin/skills/setup/SKILL.md`, `tests/test_mix_layer.py`, the port tests that compare the agent and setup with F, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### 019-2: the plan on the light way

- **At the start of `/soliton:light`**, before the branch and the page are made, the session's model and `${CLAUDE_EFFORT}` (filled in when the skill is loaded; tried on 2026-12-31 with two levels) are compared with the tier Think: `MODEL_THINK` and `EFFORT_THINK`, else Opus and `high`. The order of models is haiku, sonnet, opus, fable; of efforts low, medium, high, xhigh, max.

  | Session | What happens |
  |---|---|
  | model and effort at least those of Think | nothing is said |
  | one of them lower, Sonnet on high included | one message: which one, `/model` and `/effort` to change it, then the same command again; or go on as it is. The answer is recorded |
  | it cannot tell its model | nothing is said |
  | work taken up at the build or later | nothing is said |
  | the request asks for the full path, or nobody is there to answer | nothing is said: there the planning runs on agents of the tier Think |

- **The page's head** gets two lines: `**Planned by**: <model>, <effort>` and `**Built by**: <model>, <effort>`, each written by the session that does it. Scripts do not read them; a page without them stays valid.
- **At the approval** the message names the choice in one line: build here, or in a new session on the tier Do with `/soliton:light specs/<directory>`. Recommended is the new session from two steps or five product files on. That limit is a guess: the trial was one large change, and for a small one the hand-over surely costs more than it saves. "Never ask for a compaction or a new session" in the same skill gets this one exception, by name: it is offered at the approval, never for a full context. Which one was taken is no question of its own: whoever just says yes stays here.
- **Back to Think**: during the build the scope, a contract, stored data or access would have to change: the session stops, as today, and names the way back to a session on Think.
- **The final review** is started from the building session as today; its agents have their own models.
- The full path is not touched: there the planning steps run on agents and runners of the tier Think.

Files: `plugin/skills/light/SKILL.md`, `plugin/lib/_light-plan.md`, `plugin/README.md`, tests of the light page (`tests/test_light_step.py`: a page with and without the two lines), the port tests of both files, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

### 019-3: tickets

- **The form of a leaf** (`skills/decompose/SKILL.md`, PHASE 4), in this order: `Context:`, `Outcome:`, `Stays as it is:`, `Already true:`, `Out of scope:`, `Decided:`, `Depends on:`, `Open questions:`.
  - `Outcome:` holds checkable statements as today, one item per result, each followed by `Check:`, what shows it. The kinds, places or roles it covers are named one by one, never "all" or "the documents".
  - `Stays as it is:` names what is like it and is not touched, or stays separate; `Already true:` what only has to be kept. An empty one holds `—`.
  - "`Outcome:` statements are not acceptance criteria" becomes: they and their checks are what the requester wants to see; the criteria of a plan or a spec are finer and refer to them.
  - The agreement and check leaves of `_decompose-parts.md` follow the same form; their check is the one they have today.
  - Files and issues in the old form stay valid; nothing converts them.
- **A single ticket.** Whoever asks for a ticket gets it by the same command. The door (`lib/_door.md`, section 2) gets a line for it before "Everything else", and the description of the skill names it: one leaf is then a result, not "not a decomposition". That sentence stays for an intent that somebody wanted divided. The general rules (`lib/_session-flow.md`) say in one line that a session creates no issue in a tracker by another way, unless the user dictated its text.
- **The approval, one by one.** PHASE 5 shows the tree as today and asks about the cut. After this accept the file is written with its tree. Then each new leaf is shown with its full text and a question of its own: accept, change, leave out. An accept puts `· approved <date>` on its line in the tree at once, before `· key:`, which stays last; so nothing is lost when the run breaks off. The `**Scope**: divided` of a feature directory is written after the last answer.
  - The user may say "accept the rest" in their own words; the command never offers it.
  - A change that touches another leaf takes that one's mark away and shows it again.
  - A leaf that is left out is taken out of the file at once. The leaves that depend on it, or name it under `Out of scope:`, are shown again. A container left with one leaf collapses as PHASE 3 says; one without a leaf goes.
  - A container has no question of its own: it is shown with its first leaf.
  - PHASE 7 creates only marked leaves. On a resume, each new leaf with neither a mark nor a key is asked about first, in the skill itself and before PHASE 7, so also without a tracker. That covers files from before this change; "no review on a resume" in the skill is worded to fit.
- **An unclear ticket goes back.** In `_task-forming.md`, section 2: when outcome lines of a ticket allow different scopes, the first question is about the ticket's text, with a proposed new text, and not about the plan. The user's answer is recorded as today; whether the ticket in the tracker is changed too is asked once, and only the user's yes changes it.
- **Not here**: how large a leaf is and how a large intent is cut. That waits for F's announced release.

Files: `plugin/skills/decompose/SKILL.md`, `plugin/lib/_decompose-tracker.md`, `plugin/lib/_decompose-parts.md` where it names the sections or the accept, `plugin/lib/_door.md`, `plugin/lib/_task-forming.md`, `plugin/lib/_session-flow.md`, `plugin/README.md`, `tests/test_port_decompose.py` and the tests of the general rules and the door, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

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

Files: `plugin/skills/setup/SKILL.md`, `plugin/skills/constitute/SKILL.md`, `plugin/skills/onboard/SKILL.md`, `plugin/lib/_project-docs.md`, `plugin/lib/_docs-run.md` only where it names the order, `plugin/README.md`, their port tests, `CHANGELOG.md`, `docs/measurements/019-roles.md`.

## 4. Measurement

The comparison with F 1.73.1 on recorded features does not fit: it has neither the light way nor these questions. S before the row is the control. That is an exception from `CLAUDE.md` and is approved with this plan.

| Row | How | Pass |
|---|---|---|
| 019-1 | The change of the trial with its three lists: only the code reviewer is launched, three times on Sonnet and three times on Opus, with the same prompt. The review exam outside the repository is not run: Sonnet finds 10 of 10 there already | Opus names the lists above Suggestion in two of three runs, more often than Sonnet, and its untrue findings are no more than one above those of Sonnet over the three runs. The price of both is reported and decides nothing alone. Not passed: the maintainer decides, with the runs in hand |
| 019-2 | The start in four sessions (Opus high, Opus medium, Sonnet high, `MODEL_THINK` set by the project), stopped after the first message. One small task planned on Opus and built by a new session on Sonnet | The table of the row holds in all four; the second session asks nothing that the page answers |
| 019-3 | Two made-up tickets, one unclear on purpose and one clear, each twice before the change and twice after it, up to the confirmed task. One intent of three leaves up to the file, broken off after the first approval and resumed | After the change the unclear one goes back with a proposed text, and both runs name one scope for each ticket; no leaf without its mark; the resume asks only for the missing ones |
| 019-4 | The tests of the script; a throwaway repository with eight finished specs and setup on a branch | The first task starts after the yes; the branch stop comes, and not when the folder is ignored |
| 019-5 | Setup, constitute and onboard once in a small made-up project with a fixed port, a leftover folder of F, a generated file and a wrong fact in a layer file | (a) to (c) are said, (e) and (g) are found, (f) and (h) come before the writers start |

Text of the skills is read by a reviewer who did not write it, against this plan, before each commit.

## 5. Left out on purpose

- Shorter paths in documents (a quarter of their text was repeated paths). `project-docs.py check` finds a wrong symbol or a missing file only by the whole path, and rules are delivered without the list of sources. It needs a change of the script first.
- The size of the memory after onboard: it stays within its limit.
- Onboard reads documents that were deleted within a year. That is right in normal life; only a test of a cold start stumbles over it.
- A tool that lets agents open design mockups: a question of its own.
- Accessible names and test ids as rules of the frontend layer: to be measured in a task with a screen.
- Database tests that need a reset after browser tests on the same base: a rule of that project.
- The coordinator that ends its turn without an answer: in plan 020, row 020-2.

## 6. Decisions of the maintainer (2026-12-31)

1. **Who builds after the approval**: the message recommends a new session on the tier Do from two steps or five product files on, and the user chooses. In the trial that cost $32 instead of $51 for half a mark. The limit is a guess and may be moved when there are more cases.
2. **The remaining tickets with one word**: accepted when the user says so themselves; the command never offers it.
3. **Two exceptions**, approved with this plan: new development beyond `docs/BRIEF.md`, section 2, item 9 (section 2 here), and S before the row as the control in place of F 1.73.1 (section 4).

## 7. Status

`approved`, 2026-12-31, by the maintainer, with the decisions of section 6. Reviewed by an independent reviewer (4 Critical, 11 Warning, 3 Info) and read again by the same one: fit after five small repairs, which are worked in and have not been read again. Row 019-1 is `ready`; the others stay `draft` until the maintainer's word.
