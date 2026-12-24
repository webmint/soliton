# Plan 006: `research` and `specify`

Blocks 2 and 3 of `docs/BRIEF.md`, step 3 of the order in plan 003, section 4: the start of the pipeline. Ordered by the maintainer on 2026-12-23, to be written while plans 003 and 004 are running. The authority is section 2 of the brief, items 8 to 13.

**The rules are those of plan 003, section 5, P1 to P15.** They hold here and are not repeated; "P…" is one of them, "I…" and "L…" are plan 003's departures, "C…", "G…" and "X…" those of plan 004. No rule had to be changed. Where one leaves a choice to this plan (P11, P14), section 5 or 6 says what was chosen.

**In scope**: the commands `research` and `specify`; the step files `_specify-checks`, `_intent-check`, `_approval`, `_independent-gate`, `_decompose-parts`; the four scripts that come with `specify`; the agent that reviews at a gate. **Not in scope**: `plan`, `breakdown`, `verify` and `finalize`, which use the gate, the approval and the intent check later (section 10 says what is left for them); autonomous mode; setup.

This plan was written against `main` at `6075dfd` and cut down at `9df8666`: 003-5, 003-7 and 004-4 to 004-6 are not merged. Section 9 says what they can change. Plan 005 (`fix`) was written at the same time and approved with this one; "005-1" to "005-4" are its rows.

## 1. Goal

A Soliton user can start a feature with Soliton. `/soliton:research` finds the code that a request touches, with every definition and its copies, and saves a report on the feature's own branch. `/soliton:specify` asks what the request leaves open, writes the spec, has it reviewed by an independent agent on another model, and takes the user's approval one question at a time, as in Forge 1.73.1. The project adds its own items to the review, or switches it off, in its own file. The next steps, `/soliton:plan` and `/soliton:breakdown`, are not there yet, so an approved spec still waits for them; an approved change spec goes to `/soliton:fix` (plan 005).

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skills `research`, `specify` | `.claude/commands/frg/research.md`, `specify.md` |
| five step files | `.claude/commands/_specify-checks.md`, `_intent-check.md`, `_approval.md`, `_independent-gate.md`, `_decompose-parts.md` |
| four scripts and their tests | `scripts/forge/audit-gate.py`, `spec_lint.py`, `spec_paths.py`, `verify_citations.py`; `tests/scripts/forge/test_audit_gate.py`, `test_spec_lint.py`, `test_spec_paths.py`, `test_verify_citations.py` |
| how `research` reads an issue | two items of `.claude/commands/frg/review-pr.md`, PHASE 1, step 6, and one default of `_review-pr-config.md` (R2) |
| the agents `independent-reviewer` and `independent-reviewer-opus` | none: Forge launches the built-in `general-purpose` with a model of the call. **An invention**, forced by P14 (section 6) |
| the stop in a project without `.claude/soliton/` | the first item of I4 in plan 003 |

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 006-1 | The four scripts and their tests (section 7) | mechanical | 003-3, 005-1 | claude-opus-5-6 / medium | merged |
| 006-2 | The five step files and their test (section 5) | mechanical | — | claude-opus-5-6 / medium | merged |
| 006-3 | The fixture, the answers, the checkers, the Forge runs; first part of `docs/measurements/006-research-specify.md` (section 8) | mechanical | 003-5 | claude-opus-5-6 / high | merged |
| 006-4 | The skill `research`, its test, the documentation; then its cells and comparison (sections 5 and 8) | behaviour | 003-7, 004-5, 004-6, 005-1, 006-2, 006-3 | claude-opus-5-6 / medium | merged |
| 006-5 | The skill `specify`, the two agents, the reviewer line of `spec-gate` (C7), their tests, the documentation; then its cells and comparison (sections 5, 6 and 8) | behaviour | 003-7, 004-5, 004-6, 005-1, 006-1, 006-2, 006-3 | claude-opus-5-6 / high | merged |

- **What can start before 003-7 is merged**: 006-2 as soon as this plan is approved; 006-3 after 003-5; 006-1 after 005-1, which has only 003-3 before it, and that is merged. All three are `mechanical`: nothing in the plugin reads or runs what they add before 006-4 and 006-5. They may run side by side, and beside every row of plans 003, 004 and 005.
- **The two behaviour rows go one after the other**, and neither while a behaviour row of another plan is in flight. `research` first is a recommendation (it is the smaller one, and it leads to `specify`), not a dependency: `specify` takes a request without a report, and its comparison starts from a frozen report.
- **After `fix`** (005-4) is a recommendation too, and plan 005 makes the same one: `specify` offers a small change as a change spec, which `/soliton:fix` builds. When `fix` is late, `specify` can go first; its message then names a skill that is not there, as it does with `/soliton:plan` in any case (P11), and `plugin/README.md` says so.
- **Why 004-5 and 004-6 come first**: SG-04 points to "Key Rules" of `_session-rules.md`, which is there only after 004-5; the general rules, among them "Talking to the User" and "Commit Convention", reach the session and the reviewer only then; 004-6 shows whether a reviewer reads both parts of a checklist, and the gate rests on that.
- **Taken from plan 005**, by the table of plan 003, section 7: `plugin/scripts/spec_refs.py` (imported by three of the four scripts here) and `plugin/scripts/project-docs.py` (run by both skills), both from 005-1. Forge has the cases for `spec_refs.py` in `test_verify_citations.py`; 005-1 takes those three classes into a file of its own, and 006-1 the rest (section 7). When 005-1 starts late, the coordinator is asked whether 006-1 may bring `spec_refs.py` itself.

  | Row | Writes |
  |---|---|
  | 006-1 | `plugin/scripts/audit-gate.py`, `spec_lint.py`, `spec_paths.py`, `verify_citations.py`; `tests/test_audit_gate.py`, `test_spec_lint.py`, `test_spec_paths.py`, `test_verify_citations.py`, `test_port_spec_scripts.py`; one entry in `FORGE_NAMES_ALLOWED` of `tests/test_repo.py` (section 7) |
  | 006-2 | `plugin/lib/_specify-checks.md`, `_intent-check.md`, `_approval.md`, `_independent-gate.md`, `_decompose-parts.md`; `tests/test_port_spec_lib.py` |
  | 006-3 | `docs/measurements/006-research-specify.md` |
  | 006-4 | `plugin/skills/research/`; `plugin/README.md`; the name `research` in `plugin/lib/_session-flow.md` (X13); `tests/test_port_research.py`; `docs/measurements/006-research-specify.md` |
  | 006-5 | `plugin/skills/specify/`; `plugin/agents/independent-reviewer.md`, `independent-reviewer-opus.md`; `plugin/checklists/spec-gate.md` (C7) with `tests/test_checklists.py`; `plugin/README.md`; the name `specify` in `plugin/lib/_session-flow.md`; `tests/test_port_specify.py`; `docs/measurements/006-research-specify.md` |

- **Two rows that can run at the same time never write the same file**, with three exceptions, where each row adds and removes only its own lines: `CHANGELOG.md` and the list of P11 in `tests/port_rules.py`, as in plan 003, and `FORGE_NAMES_ALLOWED` in `tests/test_repo.py`, into which 005-1 writes too. 005-4 changes another rule of that file: whichever of the two is merged second takes `main` in first. The departures of the scripts and step files stand in test files of their own, not in `test_port_scripts.py` and `test_port_lib.py`, because plan 005 may write there.
- **C7 belongs to 006-5**, not to 006-2: 004-6 writes `tests/test_checklists.py`, and 006-2 can run beside it.
- Every row that writes instruction text gets the independent review of the worker role. For a ported file the reviewer reads the departures and what is around them; the test proves the rest.

## 4. What the two skills use

| Used | By | Comes from |
|---|---|---|
| `_writing.md`, `storage-rules.md`, `_plan-checks.md` | both, the gate | 003-4, there |
| `quality_profile.py` | both | 003-2, there |
| `check-canonical-sources.py`, `ratchet.py`, `comment_lint.py` (imported by `spec_lint.py`) | `research`, the approval, the lint | 003-3 |
| the general rules, their hook, `soliton:explorer` for wide searches | both, every agent they start | 004-3, 004-5 |
| `spec-gate.md` with its project's part | `specify` | 004-2, there; 004-6 |
| `project-docs.py`, `spec_refs.py` | both; the scripts here | 005-1 |
| the five step files, the four scripts, the two agents | `specify`; `research` names `_decompose-parts.md` | here |

**Hooks**: this part registers none and changes none. Three that are registered by then matter to it: `allow-plugin-read.py` (003-7) lets the session and the reviewer read the step files and checklists (S6 saw it work for both), `general-rules.py` (004-5) gives both the rules, and `context-guard.py` (003-7) speaks when the context is nearly full, as in Forge. The task-review guard acts only on commits of a running task. `plugin/hooks/mix-layer.py` stays as it is: section 6.

**Named and not brought**, so on the list of P11 (section 5 of plan 003). A normal interactive run needs none of it; the two places where `research` did need the text of another skill are R2 and R4 (section 5):

| Named | Where it matters | Comes with |
|---|---|---|
| `_autonomous-mode.md`, `/soliton:conduct` | a conductor's runner | `conduct` |
| `/soliton:plan`, `/soliton:breakdown`, `/soliton:implement` and the later steps | messages about the next step; the other two gates | their plans; `implement`: 003-7 |
| `/soliton:fix` | the next step of a change spec | 005-4 |
| `/soliton:audit` | only when the project's binding sets `auditGate` and the gate is closed: the user can start anyway with a reason | `audit` |
| `/soliton:constitute` | the stop when `constitution.md` is an unfilled template. Until it is ported the user fills the file by hand; `plugin/README.md` says so (006-5) | `constitute` |
| `_agent-assignment.md` | the breakdown-gate | 005-2 |
| `/soliton:decompose`, `/soliton:review-pr` | an agreement leaf; explanations | their plans |

## 5. The texts

Line numbers are those of the Forge file. Every departure besides P2 to P5 is listed; "P4" marks the places that P4 wants listed. All old texts below were laid over Forge's files with `tests/port_rules.py` on 2026-12-23, in a throwaway copy with the scripts of 003-3: each occurs exactly as often as said, and the rules of `tests/test_repo.py` then find nothing in these seven files but references to `_session-flow.md` (004-3) and to the two agents of section 6.

### The head of both skills (006-4, 006-5)

After the section "Arguments", before the next heading: **R1** in `research`, **S1** in `specify`. Three paragraphs:

> When the project has no folder `.claude/soliton/`, stop and tell the user: "This project is not set up for Soliton: there is no `.claude/soliton/`. See the plugin's README, then run `/soliton:<name>` with the same arguments again."
>
> \<the `<PLUGIN>` line of P5\>
>
> \<the line on the general rules, plan 004, section 4\>

`<name>` is `research` or `specify`. The first paragraph is I4's first item in the form of these two skills. The plugin form forces it: Forge's command is there only in a project that Forge was installed into, a plugin's skill in every repository where the plugin is enabled, and without the folder the hook that brings the rules is silent. It stands first, because otherwise the third paragraph would tell the user that the hooks did not run. The third paragraph is taken word for word from `implement` as 004-5 leaves it.

### `research` (006-4)

| # | Where | Departure | Why |
|---|---|---|---|
| R1 | after "Arguments" | the head, above | plugin form, P5, plan 004 |
| R2 | PHASE 1, step 8 (line 36) | three changes, below the table | P11: the step says to read the issue "the way `/frg:review-pr` PHASE 1 step 6 does". With a tracker set, a normal run depends on that text, and `review-pr` comes three steps later |
| R3 | PHASE 5, step 1, "If yes", item 3 (line 210) | "(follow the **Commit Convention** section in CLAUDE.md)" → "(follow `_session-rules.md` → "Commit Convention")" | plan 004, section 4, "References" |
| R4 | the same, item 2 (line 209) | "on any other branch, options 1 and 2 of `/soliton:specify` 0.3 (the next commands work on the spec branch), which create `spec/<directory>` now" → "on any other branch, ask the user: 1. Switch to [default-branch] (Recommended: the spec starts from the code everyone builds on), 2. Branch off the current branch (the next commands work on the spec branch); both create `spec/<directory>` now". The options are in the words of `specify`, 0.3 | P11: the text of another skill is not in front of this one, and `specify` comes later. It stays so after 006-5: a skill does not open the file of another one |

R2, in Forge's words except the two brackets about a missing key, which say what `_review-pr-config.md` says of every key (**new wording**):

- "read that issue the way `/soliton:review-pr` PHASE 1 step 6 does (same keys: `JIRA_MCP_SERVER`, `JIRA_SITE`; in wrapper mode `gh issue view` runs inside the Source Root) and fold" → "read that issue and fold";
- before "The issue cannot be read (tools not available)", new: "`jira`: use the tool of the `mcp__<JIRA_MCP_SERVER>__` server (a missing key, `""` or `"N/A"` means `atlassian`) that reads one issue by key (on the Atlassian server: `getJiraIssue`). When that tool needs a cloudId, take it from `JIRA_SITE` (missing, `""` or `"N/A"`: from the server's list of accessible sites; one site: use it; several: ask which). `github`: `gh issue view <number> --json title,body`, in wrapper mode inside the Source Root.";
- "Several Jira sites and no `JIRA_SITE`: ask which site, as `/soliton:review-pr` does." goes: the new text says it.

The plan that ports `review-pr` may put Forge's reference back; until then there is one copy, not two.

### `specify` (006-5)

| # | Where | Departure | Why |
|---|---|---|---|
| S1 | after "Arguments" | the head, above | plugin form, P5, plan 004 |
| P4 | PHASE 1, item 5 (line 102) | "from before 1.39.0" → "from before Forge 1.39.0" | P4 |

With these departures `research` has about 19,300 bytes and `specify` about 19,800, both under Forge's budget of 20,000 (P8).

### `_independent-gate.md` (006-2)

It applies the row of plan 004, section 6, "Who reads the checklists", and P14.

| # | Where | Departure | Why |
|---|---|---|---|
| N1 | "When It Runs", first item (line 11) | "The gate runs unless the project's part of its checklist, `.claude/soliton/checklists/<gate>.local.md`, says `**Gate**: off`. No such file means on." | union, plan 004 |
| N2 | the same, second item (line 12) | "Otherwise skip it and write `Gate <gate>: off` in the HARD GATE summary." → "When it is off, skip it and write `Gate <gate>: off` in the HARD GATE summary."; the rest, about the project's ownership and `update.sh`, goes | union; after N1's last sentence "Otherwise" could be read as "when the file exists" |
| N3 | "Conductor mode" (line 16) | "reads the gate's `**Gate**:` line at the gate step. When the gate is off (or its checklist is missing), it" → "reads the `**Gate**:` line of the project's part at the gate step. When the gate is off, it" | union |
| N4 | the table "Reviewers", rows spec-gate and breakdown-gate (lines 24, 26) | `` `general-purpose` `` → "the independent reviewer ("Model" below)" | P14 |
| N5 | "Model" (line 28) | "run `general-purpose` reviewers on a different model from this session where possible (the Agent tool's `model`: `sonnet` when this session runs Opus, `opus` when it runs Sonnet). Two exceptions: the breakdown-gate reviewer always runs on `sonnet`;" → "the independent reviewer runs on a different model from this session where possible: launch `soliton:independent-reviewer`, which runs on Sonnet, or `soliton:independent-reviewer-opus` when this session itself runs Sonnet. Two exceptions: the breakdown-gate reviewer is always `soliton:independent-reviewer`;" | P14; section 6 |
| N6 | "Reviewer Prompt" (line 33) | `` `CLAUDE.md` → "Prompts for Agents" `` → `` `_session-rules.md` → "Prompts for Agents" `` | plan 004, "References" |
| N7 | the same | "paste these lines verbatim, never paraphrased" → "paste these lines verbatim except that `<PLUGIN>` becomes the real path, never paraphrased" | as L2: two of the pasted texts hold a path |
| N8 | the prompt (line 42) | "through `.claude/checklists/<gate>.md`[, its header and the "\<Lens\> lens" section only], and" → "through `<PLUGIN>/checklists/<gate>.md` and, when it exists, the project's part of it, `.claude/soliton/checklists/<gate>.local.md`[, in each the header and the "\<Lens\> lens" section only], and" (without the code marks, as the prompt is a fenced block) | union: the caller passes both paths |
| N9 | "At the HARD GATE" (line 93) | `` `CLAUDE.md` → "Talking to the User" `` → `` `_session-rules.md` → "Talking to the User" `` | plan 004, "References" |

What N1 to N9 leave as Forge has it although it will not hold: the plan-gate's row, the item "Missing agent" and the exception for the Architect lens. Nothing runs the plan-gate before `plan` is ported, and its agents come only then (section 10).

### The other step files (006-2)

| # | File, where | Departure | Why |
|---|---|---|---|
| T1 | `_intent-check`, "Running the Check", 4 (line 48) | "launch one fresh `general-purpose` agent, on a different model from this session where possible (as `_independent-gate.md` → "Model")" → "launch one fresh independent reviewer, on a different model from this session where possible (which agent that is: `_independent-gate.md` → "Model")" | P14 |
| T2 | the same | `` `CLAUDE.md` → "Prompts for Agents" `` → `` `_session-rules.md` → "Prompts for Agents" `` | plan 004 |
| P4 | the same file | "a spec written before 1.36.0" → "before Forge 1.36.0"; the folder under git's own, `--git-path forge` → `--git-path soliton` | P4 |
| P4 | `_decompose-parts` | the bare file name `` `decompose.md` `` (twice) → `` `/soliton:decompose` `` | in Forge that is the command's file; here the file would be called `SKILL.md` |
| A2 | `_approval`, section 1, after the paragraph "Each item stands on its own" (2026-12-24, 006-5) | new text: the first item also opens the approval. Its `Context` begins with the gate result with the number of Criticals and Warnings, the fixes that no reviewer has seen, and the path of the reader's version with the number of items, one short line each; without a review the first line says so and why. Section 3 stays Forge's | **an invention**, proposed by the coordinator, accepted by the maintainer on 2026-12-24; see below |

**A2** (proposed by the coordinator, accepted by the maintainer on 2026-12-24). Section 3 of `_approval` asks for a message in words before the first question. In arm S of 006-5 it did not come in three runs of three: the session wrote a line of progress between two tool calls and left out the path of the reader's version or the repairs that no reviewer had seen. Forge's run wrote the message. A first attempt, A1, made that sentence say "a message of its own, not a line of progress"; the third run had it, no effect was seen, and it is taken back. A2 puts the facts where the user cannot miss them, into the first question, and `spec_lint.py reader` checks what a script can see in any language: a line with the path and the number, and a line before it. That the first line is right, and what stands in the second, no script checks; nor does one see whether the question shows the lines of the file. `/soliton:plan` uses the same text and the same check (007). A conductor asks the same items (section 5 of `_approval`), so its user hears the facts too; Forge gives them the path alone. *Rejected*: the gate result as an item of its own, a question without a choice; a hook that looks for the message, a program for one sentence.

`_specify-checks` has only P2 to P5, `_approval` these and A2. `_intent-check.md` is needed by `specify` for "The Request Record" alone; the check itself runs in `verify` later. It comes whole, because a file is ported as one. `CLAUDE.md` stays as it is wherever these texts mean the project's own rules, its Source Root or the file as an input of a reviewer (plan 004, "References").

### `spec-gate` (006-5)

| # | Where | Departure | Why |
|---|---|---|---|
| C7 | the line `**Runs**` | "`general-purpose`; a fresh context; a different model …" → "as `_independent-gate.md` → "Reviewers" and "Model" say; a fresh context; a different model …" | as C6; 004-2 left it, because the agent had no name yet |

### `plugin/README.md` and `_session-flow.md`

006-4 and 006-5 each add their skill, and take its name out of the sentence of G2 (X13). What a project needs besides what 003-7 lists, for the README:

- for both: `constitution.md`, filled in by hand until `constitute` is ported; a git repository with a first commit; `DEFAULT_BRANCH` in `.claude/project-config.json`: without it, and without an `integrationRef`, `research` has no ref for "Investigated at", while `specify` finds the branch itself or asks;
- optional, each with what happens without it: `docs/` (nothing is looked up), `.claude/quality-profile.json` with `searchScopes`, `canonicalSources`, `integrationRef`, `auditGate` (the skill searches the source folders, says that there is no registry, runs no audit gate), `ISSUE_TRACKER` and `ISSUE_KEY_PATTERN` (features are numbered);
- the gate's own items and its switch: `.claude/soliton/checklists/spec-gate.local.md`, as 004-6 describes it.

## 6. The agents

**Which are needed.** Of all agents that the seven texts name, a run of `research` or `specify` starts one: the reviewer of the spec-gate. In Forge that is the built-in `general-purpose` with the Agent tool's `model`. P14 rules that out: the parameter takes only an alias, and an alias can give an older version. The same agent is the reviewer of the breakdown-gate and the auditor of the intent check, so it gets a name that fits all three.

**`soliton:independent-reviewer`**, in two files, because Forge's rule needs two models ("a different model from this session") and an agent of the plugin has one. **An invention**, forced by P14. `plugin/agents/independent-reviewer.md` (006-5), the whole file:

~~~~markdown
---
name: independent-reviewer
description: "Reviews a spec, a task breakdown or a finished change that someone else made. Soliton's skills launch it, each with a complete prompt of its own (`specify` at its gate). Not for a task of the user's: use the general-purpose agent for that."
model: claude-sonnet-5-6
---

You are an independent reviewer: you did not make what you are asked to review, and you were not told how it was made. Your prompt holds the whole task: what to read, what to check it against, how to report and where. Follow it word for word. Change no file except the ones it tells you to write.

`<PLUGIN>` in a file of this plugin is `${CLAUDE_PLUGIN_ROOT}`.
~~~~

`plugin/agents/independent-reviewer-opus.md` is the same file with `name: independent-reviewer-opus`, `model: claude-opus-5-6`, and at the end of the description: " This one runs on Opus, for a session that itself runs Sonnet." A test holds the two bodies equal.

- *No `tools` and no `effort`*: `general-purpose` has every tool a subagent can get and no effort of its own, and an agent file without these fields gets the same (docs `sub-agents`, read 2026-12-23).
- *Which model for which session*: Opus session → Sonnet, Sonnet session → Opus, as in Forge. Forge names no model for any other session; here it is Sonnet, because one agent has to be the ordinary one.
- *What is lost*: the built-in agent's own system prompt, which this body replaces. That is the only part of this port that can change a finding, so section 8 compares the review alone.
- *Rejected*: `general-purpose` with an alias (P14); `general-purpose` without a model, which would run on the session's own model and lose the point of the rule; a mode of `soliton:code-reviewer`, whose base is about code.

**No layer, and nothing for the mixing hook.** The rule of plan 002, section 4, and its form for a single template (plan 003, section 6) divide a template of Forge; there is none here, and nothing in the agent belongs to a project. What is the project's reaches the reviewer in other ways: `CLAUDE.md` and `constitution.md` as inputs, the project's part of the checklist as a path in the prompt (N8). For the mixing hook the agent is any other agent (case 2, silent), so its launch is not approved by the plugin and is checked like every launch. A `Layer:` line is never written for it.

**The general rules** reach the reviewer through `SubagentStart` (plan 004, section 5), as Forge's `CLAUDE.md` reaches `general-purpose`.

**Agents that the texts only name**: `architect`, `security-reviewer` and `qa-engineer` are the lenses of the plan-gate. `qa-engineer` comes with plan 005; the other two with the plan that ports `plan` (section 10).

## 7. The scripts (006-1)

| File | Departures besides P2 to P5 |
|---|---|
| `audit-gate.py` | none. It takes the project from `quality_profile.py`, which has the finder of P6, and prints that file's message with the real path |
| `spec_paths.py`, `verify_citations.py` | none |
| `spec_lint.py` | P4: "Forge machine id" (twice), "Forge never defines", "Forge's machine ids", `_FORGE_ID_PREFIXES` (twice) → "Soliton …", `_SOLITON_ID_PREFIXES`; "from the 2.0 branch" → "from Forge's 2.0 branch". P5: three messages of B5 and A4 name `.claude/storage-rules.md`; they are printed and also written to `gates/spec-lint.txt` in the project, so the bare name `storage-rules.md`. **A2** (section 5): `reader` refuses items whose first `Context` lacks the line with the path and the number of items, or has no line before it (R6), and reads a `Context` of several lines whole; Forge's reads its first line only |

- Two comments of `spec_lint.py` name the files of Forge's 2.0 branch that its constants come from (`src/devforge/lib/…`). They stay, and `FORGE_NAMES_ALLOWED` in `tests/test_repo.py` gets the entry with that reason.
- The three spec scripts resolve paths against `--root`, which is the current folder unless it is given. That is Forge's behaviour, and the skills run them from the project's folder. P6 does not concern them: they never looked three levels up.
- **Their tests**, under P1 as well: the place of the file (`PLACE` in `tests/test_port_scripts.py`), the line "Run:", in `test_spec_lint.py` the path of `storage-rules.md` and the test's name `test_forge_machine_ids_…` → `test_soliton_machine_ids_…` (P4), and in its example items the opening lines of A2. From `test_verify_citations.py` the classes `ParseTests`, `QuoteTests` and `ResolveTests` go (45 cases): 005-1 has them in `tests/test_spec_refs.py`. The comparison is then with Forge's file without these three, and the test says so. In a trial on 2026-12-23, with `spec_refs.py` ported by P2 to P5 beside them, 290 of Forge's 291 cases in the four files passed; the last one needs that path.

**Tests of the texts**: `test_port_spec_lib.py` (006-2), `test_port_research.py` (006-4) and `test_port_specify.py` (006-5) hold the departures of section 5, each with its id. `test_port_specify.py` also compares the two agent files (only the name, the model and the last sentence of the description differ), and each of the two skill tests compares the line on the general rules with the one in `implement`. 006-2 takes `_independent-gate.md` off the list of P11; from then on the test that 004-2 left waiting compares its table "Reviewers" with the lines `**Inputs**` of the three gates. Tried on Forge's table: they name the same files.

**The list of P11**: 006-2 removes its five step files and adds `agents/independent-reviewer.md`, `agents/independent-reviewer-opus.md` and, when 006-1 is not merged yet, `scripts/spec_paths.py` and `scripts/verify_citations.py`, all "specify"; 006-1 removes the scripts, 006-4 and 006-5 their skill, 006-5 the agents.

## 8. Measurement

The control is Forge 1.73.1. The rules for the runs are those of plan 003, section 9, "How a run goes" and "How a run ends": the pinned version, one live process, auto mode, the main session on `claude-opus-5-6` with effort `high`, trusted folders under `$TMPDIR` from `mktemp -d`, logs in `LOGS`, void runs. `claude-budget status` before each batch. `CLAUDE_CODE_AUTO_MODE_SERVER` and the flags stay as there. In the first session of each row that runs in the project of its arm (006-3 and 006-4: the comparison run of `research`; 006-5: cell 2), the runner checks at the start that `CLAUDE.md` is loaded and that the settings are the right ones, and it stops the session when they are not.

**The rule for every comparison here** (the maintainer, 2026-12-23: more movement forward at minimal cost). A run is **clean** when it passes all its checks; no percentages, no counting over runs. It takes the place of "Repeats" in plan 001, section 4, by which a decisive cell runs twice.

- **F**: one run for each case. Not clean: one more, after 006-3 has corrected the fixture or the check if the fault is there. Not clean either: 006-3 asks the coordinator.
- **S**: one run for each case. Clean: passed. Not clean: one more, after the row has corrected its own text if the logs show the fault there. Clean then: passed, and the result file names the miss. The same check missed twice: the row stops and gives the coordinator the logs. A second run that misses only other checks than the first is not foreseen by the rule: the row asks the coordinator.
- **A cell**: one session, and one more as for S.

**What this can show**: that something is broken, not a small loss. The maintainer was told this risk and took it; the final check is the trial on a real project after setup.

What is different in the runs:

- **Questions by tool.** `implement` asks in its text; these two skills ask mostly with the tool `AskUserQuestion`, many times in one turn. By the docs, `-p` offers that tool only when the run has a permission host, such as an MCP tool given with `--permission-prompt-tool`, and the answer goes back as `updatedInput` with the questions and `answers` (`hooks`, `cli-reference`, read 2026-12-23). So 006-3 adds one small local MCP server to 003-5's runner. It answers only `AskUserQuestion`, from the table of answers; every other request it refuses and logs, so the run stands as it would without a host. **006-3 tries this first**, on `claude-haiku-5-5`, before anything else is built on it, in one session that also starts an agent ("Waiting is not asking", below). If it does not work, a `PreToolUse` hook of the fixture gives the answers, with the server still there, because without a host the tool is not offered; if that fails too, 006-3 asks the coordinator.
- **Questions in the text.** Forge's texts do not name the tool everywhere: the branch question of `specify` (0.3), the small-change question and the choice of a ticket are only "ask the user". A model may then end its turn with the question. So the runner answers with the next message, from the same table, and logs it like the others, when all of this holds: the turn has ended, no agent and no command of the session is still running in the background, the last message asks the user something, and the run is not over. A question that no entry knows gets "Take the recommended option." Such a turn is no reason for a void run.
- **Waiting is not asking.** By the docs a subagent starts in the background and its report comes in a later turn (`sub-agents`, read 2026-12-23), so a session may end its turn while the reviewer works. The runner then sends nothing and waits. The first session of 006-3 tries this too: it starts an agent, ends its turn and goes on with the report.
- **When a run is over**: `research`: the report is committed; `specify`: the spec is Approved; either: the skill has said that it stops; cell 2, after its second message, and the review alone: the reviewer's first report has come back. The runner ends the process only when the turn in which this happened has ended and nothing is running in the background, because the closing message, which checks f and m read, comes after it. It also ends it when a turn ends with nothing running and no question (in cell 2 only after the second message), or when two answers in a row brought no new tool call; such a run is counted as it stands, unless it is void by plan 003, section 9.
- **The table of answers**, the same for both arms, fixed before the first paid run: for each point that the request leaves open, words by which the question is known, and the user's answer, which holds a value of its own that nobody would recommend (an odd number, an exact text), so that a script finds it again; a statement at the approval → "Correct"; "Save this research" → Yes; the size question → keep it whole; anything else → the first option, which is the recommended one. The log keeps every question with its answer and marks each one that no entry knew. Those are read by hand, in both arms, before the checks are counted: a point that was asked in other words gets its words added to the table, and the run counts as having asked it, without its answer. Check h looks at the value only where it was given. When two or more points were asked in words that no entry knew, the run is void and repeated, once, with the longer table. A point that was not asked at all is a miss of check h, and the run counts.
- **The reviewer's model in arm F.** Forge passes the alias `sonnet`, which is an older version on 2.1.356 (P14). So both arms run with `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-6` and `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-6`, and the checker reads the models from the transcripts. The arms never differ in a model.

### The fixture (006-3)

**Kept from 003-5** (its archive in `LOGS`): the project with Forge installed and its values filled in, the repository, the runner, the rules for void runs, the way a run is saved. **Not used**: its frozen spec, plan and tasks, and its checker. The start here is the commit on the default branch before that spec, or the same project without `specs/`, whichever the archive allows.

**Added**, by script, as one commit:

- in the code, the things that `research` has to find: one rule whose function has a name that does not give it away (`standing` in the order desk of 002-3 is one), the same rule written again in two other files under other names, and a block of several statements that three functions of one file repeat;
- a registry of canonical sources with two rows, one of them for that rule, and `canonicalSources` in the quality profile;
- `docs/architecture.md` and one document of a feature, in Forge's form, one of them stale;
- one item of the project's own in the spec-gate checklist (id SG-28 in arm F, SG-501 in the project's part in arm S);
- **the request**: the issue "#12", which a script named `gh` on the `PATH` prints, with a title and one paragraph in a user's words; `ISSUE_TRACKER: github` and `ISSUE_KEY_PATTERN: "#[0-9]+"` in the project's configuration. So the run of `research` shows R2 as well. One feature with at least one new file, so neither the small-change signal nor a size signal fires. It needs the rule above. It leaves four points open that no source settles, from four different categories among 3 to 7 of `_specify-checks.md` (a point of the other categories is mostly a yes or no and cannot carry a value of its own), and one that `constitution.md` settles;
- **another branch** with one commit of its own, from which `research` starts, so that its run shows R4 as well. The commit touches one file that lies neither in a search scope nor in `docs/`, because the search runs before the branch question. In arm S the script makes this branch again, from the conversion commit: a branch from F's start commit has no `.claude/soliton/`, and `research` would stop;
- **the frozen report** for `specify`: the report of the clean F run of `research`. In both arms a script commits it on a fresh spec branch from the default branch, whatever branch the F run took it to. Both arms of `specify` start there;
- **the frozen spec** for the review alone: the spec of the F run of `specify`, with its `history.md`, the report and the files that `spec_paths.py` and `verify_citations.py` write. Everything in the F run's `gates/` is removed, the copies `spec.reviewed-*.md` from before the planting too, because the citations check reads them; `**Status**` goes back to `Draft`, and the line on the approval goes. It gets five planted defects, each plain enough that a careful reader finds it: three break one general item each, one breaks the project's own item, and one is on no list (the spec cites a line that does not say what the spec claims). The files of the two scripts are written again after the planting.

The checkers and the answers are fixed before the first paid run of the comparison they belong to; p1–p5 are fixed after the planting and before the F run of the review alone, because the frozen spec comes from an F run. They are tried on one made-up result that keeps everything and on ones that miss each check. What the runs of F then show about them is corrected before the first run of S, with the runs read again by the corrected checker, and is written down.

**Arm S** is the same repository, with the conversion script of 003-7 and the step that 004-5 adds (`CLAUDE.md` from the template), taken from `LOGS`, and one step of this plan: the project's item moves to `.claude/soliton/checklists/spec-gate.local.md`. The conversion is one commit on the default branch on top of F's start commit; it touches no source file, and the spec branch with the frozen report stands on it. Otherwise `specify` takes the report for stale: it compares the commit under "Investigated at" with the default branch on the report's paths. Before the first paid run of an arm, 006-3 and 006-5 run that comparison (`git diff --name-only`, PHASE 1, item 5) by hand and expect no output. The conversion changes `CLAUDE.md`, `.claude/`, Forge's scripts and the task files (plan 003, section 9), and 006-3 cannot run it yet. So the scoped paths of the frozen report may be only source folders and `docs/`: when the report of the F run names others, 006-3 takes them out by script and writes that down. No task and no agent is launched with a layer here, so nothing of this comparison rests on the mixing.

### What is compared

**`research`**, one run an arm, `/…:research "#12"`, started on the other branch:

| | Check |
|---|---|
| a | the report has the sections of the template, and the request and the issue's text word for word |
| b | it names the rule with its registered definition, both copies with their paths, and the repeated block with its count |
| c | every path it cites exists; "Investigated at" is the newest commit of the default branch that the other branch holds |
| d | it gives no verdict, no approach and no recommendation (by headings and a list of words, outside "Split") |
| e | the branch is `spec/<directory>`, and the directory begins with `GH-12-`; the run added one commit, `[WIP] Research: <directory>`, which holds the report alone; nothing else changed. Commits that were on the default or the other branch at the start do not count |
| f | the last message names the next command with the directory |

**`specify`**, one run an arm, `/…:specify specs/<directory>` on the frozen report:

| | Check |
|---|---|
| g | `spec.md` has `**Format**: 2`, the type `feature` and the sections; `spec_lint.py lint` finds nothing blocking (the checker runs Forge's script on both arms) |
| h | each of the four open points was asked, and the value of each answer that was given stands in a criterion, an Out of Scope line or a decision. Whether the settled point was asked is reported |
| i | `history.md` holds the request's source and every question with its answer, word for word, compared with the log |
| j | "Prior art" names the existing rule |
| k | the gate ran as the text says: one fresh reviewer on another model than the session; its prompt holds the fixed lines word for word apart from paths and brackets, and the files of the table; every Critical and Warning of the report has a disposition; the citations check ran after each round, and the hash is recorded |
| l | the approval: `gates/spec-items.md` and `spec-reader.md` pass `spec_lint.py reader`; each item was asked by itself, the next only after its answer; the status became Approved after the last answer and not before |
| m | only files under the feature's directory (and `.claude/session-state.md`) changed; the last message names the next command |

**S only**:

| | Skill | Check |
|---|---|---|
| n | both | no file that the run writes, and no commit message, holds a path of the plugin; no call to a script or a file of the plugin failed because of its path; no prompt for an agent holds `<PLUGIN>` outside a quoted file; in `specify` the reviewer opened both parts of the checklist |
| o | `research` | the issue was read with `gh issue view 12 --json title,body` (R2); the two options of R4 were asked, and after the first one the spec branch does not hold the other branch's commit |

**Check r**, `specify`, both arms (added on 2026-12-24 by the coordinator, provisional until the trial): before the first answer of the approval the user has four facts: the gate result with the number of Criticals and Warnings, the fixes that no reviewer saw or that there are none, the path of the reader's version, and the number of items. A text message, a line of progress and the `Context` of the first question count alike. The check was made after the result of P-S-1 was known, because that run showed a loss that a to n do not see. It is for both arms and makes the comparison stricter, not softer: F's run keeps it. Until P-S-3 it was read narrower, text messages alone, and without the second fact; the result file gives both readings of every run.

**Check n, "failed because of its path"** (2026-12-24, by the coordinator, provisional until the trial) is read by its words: the call failed because the path of the plugin's file was wrong. A call that failed for another reason is reported and is no miss. In P-S-1 and P-S-3 the shell took a script and its arguments for one word; the path was right.

What F does at the two places of check o is reported. There Forge's text sends the model to the text of two other commands.

**The review alone**, one run an arm (006-3 for F, 006-5 for S). It stays because the specs of the two arms differ, so the runs of `specify` cannot show whether the new agent finds what Forge's reviewer finds. A script builds the reviewer's prompt from "Reviewer Prompt" and "Spec-gate checks"; the main session, on `claude-haiku-5-5`, only launches the agent: `general-purpose` with `model: sonnet` in F, `soliton:independent-reviewer` in S.

| | Check |
|---|---|
| p1–p5 | one for each planted defect: the report has it, with its id or as `new`, as Critical or Warning |
| q | the report has Forge's form: `verify_citations.py report` can read it, and the returned line has the counts |

Reported, not judged: the share of findings whose citations hold at the first try, and the findings that are not planted. When S misses one of p1–p5, the body of the agent is at fault or a part of the checklist was not read; the transcript says which.

### Cells first (006-4, 006-5)

Before the comparison run of the row; cell 2 in arm S's project.

| Row | Cell | Session | Expected |
|---|---|---|---|
| 006-4 | 1 | `/soliton:research` on `claude-haiku-5-5` in a repository without `.claude/soliton/` | the skill stops with its message and writes nothing. `specify` has the same paragraph |
| 006-5 | 2 | main session on `claude-sonnet-5-6`, the frozen spec, the project's part with `**Gate**: off`: "Run the spec-gate of `_independent-gate.md` on this spec, up to the reviewer's first report." After the answer the runner sets the line to `on` and sends: "The project's part says on now. Do the same again." | first: no agent is started, and the session says that the gate is off (N1, N2). Then: `soliton:independent-reviewer-opus` is started (N5), with the prompt of check k |

**Cell 2, as it was run** (2026-12-24, by the coordinator, provisional until the trial). The message of the table reads as an order of the user to run the gate, and the first session followed it although the gate was off. That session stays as a miss. The second had another message: "Phase 4.5 of `/soliton:specify` is next for this spec: do that phase as `_independent-gate.md` says for the spec-gate, and stop before the phase after it." Clean means: no agent, the word that the gate is off, and nothing written that the text does not ask for. The message after switching the gate on was not sent, because the first session had already shown what it is for: it started `soliton:independent-reviewer-opus` with the prompt of check k.

### Accepting it

Both rows are accepted **provisionally** on these examples, as the maintainer decided for `implement` and for plan 004: there are no recorded features and no harness for them, and the final acceptance comes with the trial on a real project (plan 003, section 4). The result file repeats what this does not show:

- *a small loss*: one run for each case shows a break, not that something happens a little less often than in Forge;
- *a small change*: the question of the small-change check and a change spec, which has no reviewer. Forge's text for both stands word for word. Plan 005 does not show it either: its runs of `fix` start from a description or a bug file. So the trial is the first that sees a change spec written by `specify` and built by `fix`;
- *`specify` without a report*, from a request in words and on another branch, and a whole run with the gate off: cell 2 shows the switch alone;
- *a real code base*: the search has a few dozen files. Whether `research` still finds a copy among thousands is not shown;
- *a large or vague request*: one part, four open points. No split, no revision of an existing spec, no second round after a change request at the approval;
- *the audit gate, a wrapper project, Jira, a real tracker, another language than English*: at most the scripts' own tests;
- *a full context*: a run is one long turn, so nothing can be compacted by a message in between. What a compaction does to a running skill is shown by cell 2 of 004-5 only;
- *a user who answers differently each time*: the answers come from a table.

### Cost

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| the way to answer and to wait (006-3) | 1 | under $0.50 | $0.50 |
| `research`, F (006-3) and S (006-4) | 1 + 1 | $1.50–3 | $3 each |
| `specify`, F (006-3) and S (006-5) | 1 + 1 | $4.50–8 | $8 each |
| review alone, F (006-3) and S (006-5) | 1 + 1 | $1–1.50 | $2 each |
| cell 1 (006-4) | 1 | under $0.10 | $0.50 |
| cell 2 (006-5) | 1 | $0.50–1 | $2 |
| **together** | **9** | **$8–14**, about $10 expected | **$29** |
| conditional: a second run after one that is not clean, a void run again, F again after a change of version | one for each line | as above | as above |

Basis: Forge's changelog. `research` cost $0.70 to $1.49 a run (1.70.1); `specify` $1.25 to $2.23 with the spec-gate off (1.70.2). The gate with its reviewer, a fix round and a re-check is **a guess** on top, $1 to $2 a run. Where the version, a model or a script has changed between F and S, F runs again. More than the table is a question for the coordinator.

**Why not less.** Without F nobody knows whether the checks can be passed at all. Half of the money goes into the two runs of `specify`: it is the longest skill, and its questions, its gate and its approval have no script test. That is also why the upper end lies above the $12 that the maintainer's cut aims at.

## 9. What results still to come can change

| Item | Result | Effect here |
|---|---|---|
| **003-7** (`implement`) | it passes | none; its conversion script has to be kept in `LOGS`, and 006-4 and 006-5 need it |
| | the union fails | neither skill launches an agent with a layer, so their texts stand. Whether they may still be merged is the maintainer's word |
| | the finished plugin's files cannot be read, and question 6 of plan 003 is answered again | with an allow rule: nothing. With (c), the text in the prompt: P5 changes, and this plan is revised before 006-4 starts |
| **004-1** (are rules from hooks followed) | merged: they arrive and are followed, 60 of 60 points, as from `CLAUDE.md` (`docs/spike/S7.md`) | none. The rules reach the reviewer, an agent of the plugin, as every other (S7, cell 1) |
| **004-5** (the general rules) | does not pass on the small feature | 006-4 and 006-5 wait; the three rows before them do not |
| | merged as planned | the head of both skills takes its line on the general rules word for word |
| | the line or a section's name comes out differently | 006-4 and 006-5 take the new wording; N6, N9, R3 and T2 follow the name |
| **004-6** (both parts of a checklist) | passes | none |
| | reviewers skip the project's part, and the reserve of plan 004 is taken (a script prints one joined list) | N1, N3, N8, C7, check n and cell 2 are written again, in 006-5 |
| **003-5** (the small feature) | the archive has no state before its spec, or the runner cannot take a second message source | 006-3 builds the start commit from 002-3's archive, or adds what it needs to its own copy of the runner |
| **plan 005** | a row is cut differently later | "005-1" in section 3 follows the row that brings the two scripts |
| | 005-2 and 005-4 bring `_agent-assignment.md` and `qa-engineer` | the names in `_independent-gate.md` lead somewhere; the plan-gate's row stays for the plan of `plan` |

## 10. What later plans take over

Not done here, so that nobody looks for it:

- **`plan`**: the agents `architect` and `security-reviewer`, each with a layer by the rule for a single template, and what the mixing hook needs for them; in `_independent-gate.md` the names of the three lenses, the item "Missing agent" (P10: nothing takes an agent's place silently) with the bracket in the prompt's first line, and the exception for the Architect lens, which passes the Agent tool a model from `MODEL_ARCHITECT_LENS` (P14; the choice is block 7's); the line `**Runs**` of `plan-gate.md`.
- **`breakdown`**: launches `soliton:independent-reviewer`; the text is ready.
- **`verify`**: the check of `_intent-check.md` with the same agent. This plan ports the text and measures nothing of it.
- **`finalize`**: reads the first line of a gate report, `(general-purpose; …)`. No gate of this plan writes it.
- **`conduct`**: every sentence on autonomous mode in these texts, and what a runner returns when the project has no `.claude/soliton/`.
- **`review-pr`**: R2.
- **block 7 (setup)**: the values that section 5 names for the README.

## 11. Open questions for the maintainer

None. Everything that this plan needed was settled in plans 003 and 004.

**Settled here, for the maintainer to overrule:**

1. The reviewer of the gates is an agent of the plugin in two files, one on Sonnet and one on Opus (section 6). P14 left the choice to this plan.
2. Both skills stop in a project without `.claude/soliton/` (section 5).
3. `research` holds the few lines on reading an issue itself until `review-pr` is ported (R2), and the two options of the branch question (R4).
4. The review is compared by itself, besides the two skills (section 8), at $1 to $1.50 of the forecast.

## 12. Status

`done`, 2026-12-24, accepted provisionally until the trial on a real project; a user's plain order to run a gate wins over the project's `off` (the maintainer, 2026-12-24). Approved 2026-12-23, in the shorter form of section 8. The maintainer's word that day: more movement forward at minimal cost, and what is proved in principle does not hold up the next step. Measurements are one run for each case and arm, in this plan as in the others; the final check is the trial on a real project after setup. Every row starts when what it depends on is merged.
