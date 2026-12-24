# Plan 014: `audit`

Block 2 of `docs/BRIEF.md`, step 8 of the order in plan 003, section 4. Ordered by the maintainer on 2026-12-24: the last two commands of Forge, `audit` and `decompose`, are ported now, side by side, each as it is. The order covers the start before the trial on a real project is finished, and two `behaviour` items in flight, because each is another skill. `decompose` has a plan of its own.

**The rules are those of plan 003, section 5, P1 to P15**, with what plans 004 to 013 settled: the general rules and the two parts of a checklist (004), the stop for a missing layer (FX5 of 005, RV1 of 008), agents of the plugin that always exist (AG of 008), the project's choice of models (011). They are not repeated. No rule had to be changed.

**In scope**: the command, its script `audit-register.py`, and the texts that waited for them. **Not in scope**: Forge 1.74 to 1.77; the agent `design-auditor` (section 4); any change to what an audit does.

## 1. Goal

A Soliton user can have the whole code read against itself with `/soliton:audit`: names and comments that lie, rules that contradict each other, weaknesses, untested branches, and one rule written in several places. Every finding is quoted from the code and checked before it is reported. The report ends with a drafted triage, a register in the project remembers what is open from audit to audit, and new projects are asked for an audit after every three finished features. All as in Forge 1.73.1. Source code is not changed and nothing is committed.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skill | `.claude/commands/frg/audit.md` (692 lines, 48,108 bytes) |
| the register and its tests | `scripts/forge/audit-register.py`, `tests/scripts/forge/test_audit_register.py` |
| setup's two sentences | `.claude/commands/frg/setup-wizard.md`, lines 548 (the gate is on by default) and 587 (older code counts as old) |

`audit-gate.py` came with 006-1, `ratchet.py`, `quality_profile.py` and `check-enforcement-map.py` with plans 003 and 009, the four agents with plans 003, 005 and 007. **No invention, and no new agent**: `SETTINGS` of the mixing hook stays as it is.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 014-1 | This plan; the skill in three parts, the register, setup's gate, the tests and the documentation (sections 4 to 6); then the comparison (section 7) | behaviour | — | claude-opus-5-6 / high | merged |

**It writes** `plans/014-audit.md`; `plugin/skills/audit/SKILL.md`, `report.md`, `prompts.md`; `plugin/scripts/audit-register.py`; `plugin/skills/setup/write.md` (two places) and `SKILL.md` (one); `plugin/lib/_session-flow.md` (one name); `plugin/README.md`; `CHANGELOG.md`; `tests/test_port_audit.py`, `test_audit_register.py`; the lines on `audit` in `tests/port_rules.py`, `test_general_rules.py`, `test_port_setup.py`; `docs/measurements/014-audit.md`. The plugin's version stays: raising it is the maintainer's pull request.

**Shared with the item of `decompose`**: `_session-flow.md`, `plugin/README.md`, `CHANGELOG.md`, `plugin/skills/setup/`, `tests/port_rules.py`, `test_general_rules.py`, `test_port_setup.py`. Each changes only its own lines there. Whoever is merged second removes the sentence on skills that are not there yet.

## 4. What was "named and not brought", and what becomes of it

| Waited | Since | Now |
|---|---|---|
| `specify`'s audit gate (Phase 0.4) and `plan`'s look for open themes | 006, 007 | their texts stay; what they send the user to exists |
| the gate itself: setup writes `auditGate: {}` (SW22) and leaves out Forge's sentence on older code (H5) | 009 | both sentences of Forge's come back (ST9, ST10) |
| STOP 8 and the point `audit-gate` of `_autonomous-mode.md` | 010 | the text stays. It takes effect in a project whose gate is on |
| the learning step into the project's part of a checklist | 004, section 6 | AD5 |
| the fallbacks for a missing agent | 007, section 10 | they go (AD1) |
| `soliton:architect`, `soliton:security-reviewer`, `soliton:qa-engineer`, the start note of the conductor, `storage-rules.md` and the checklists' headers name `/soliton:audit` | 003 to 010 | right as they stand |
| `skills/audit/SKILL.md` and `scripts/audit-register.py` on the list of P11; `audit` in the list of missing skills | 003, 004 | both entries and the name go |

**A project that is set up already** keeps `auditGate: {}`, so nothing starts to ask there. `plugin/README.md` says how to turn the gate on.

**Forge's `design-auditor` does not belong to this command.** `audit.md` launches four agents, and it is none of them; the report even names design as "Not Audited". Only the assignment table of `_agent-assignment.md` names it, for tasks on accessibility and the design system. It stays an agent of the project's own (P10; plans 005 and 007).

## 5. The texts

All old texts were laid over Forge's files with `tests/port_rules.py` on 2026-12-24, in a throwaway copy of `main` at `b0863ae`: each occurs as often as said, no name of Forge is left, and the rules of `tests/test_repo.py` find nothing.

**The cut (P8).** At two headings: `SKILL.md` keeps the beginning to the end of PHASE 3 (328 lines), `report.md` holds PHASE 4 to "Audit Gate" (248), `prompts.md` the Adversarial Preamble and the Mislogic Hunt Checklist (121). `$ARGUMENTS` is needed only in `SKILL.md`. The last part stands at the end of Forge's file and is used in PHASE 3, so it is read there. The places in one part that name another were read one by one: only PHASE 1, step 6, needs a rule that lies in a later part (AD6); the others only explain.

### `audit`

| # | Where | Departure | Why |
|---|---|---|---|
| H | before "## PHASE 1" | the three paragraphs of plan 006, "The head of both skills", with the name of the skill | plugin form, P5, plan 004 |
| REF | PHASE 3 | `` `CLAUDE.md` → "Prompts for Agents" `` → `` `_session-rules.md` → `` the same | plan 004 |
| AD1 | PHASE 1, step 2 | the check which agents are installed goes; in its place stands RV1's text with `/soliton:audit` (the stop when a project has layers, but not `code-review` and `testing`) | AG; union: the hook would refuse the reviewer |
| AD1 | PHASE 2, narrow; PHASE 3, first paragraph; 3.5 | "all available agents" → "all four agents"; "each **available** agent (from Phase 1 step 2)" → "each of the four agents of 3.1"; "Without an installed `architect`, skip the lens and note it in the report." goes | AG. The words of the report's form ("skipped (not installed)") stay, as in plan 008 |
| AG | 3.1, 3.4, 3.5 | the agents get `soliton:`, ten places; the reviewer and the test engineer also L3's words on their layer line, in 3.1; step 2 of PHASE 3 gets "; a layer line (3.1) stands before it" (**new wording**) | P9. In a project with layers the hook adds the layer behind the prompt, so the reviewer and the test engineer read it after the reminder; in Forge it stands in the agent's file, before the prompt. The form of the plugin brings that, as in every skill |
| AD2 | PHASE 1, step 6 | "the day Forge was installed" → "the day Soliton was set up" | P4 |
| AD3 | PHASE 3, first line and steps 2 and 3; the end of 3.5 | "Read `…/skills/audit/prompts.md` whole now: it holds the Adversarial Preamble and the Mislogic Hunt Checklist."; "(verbatim, see below)" → "(verbatim, from `prompts.md`)", twice; at the end a heading of its own, "### 3.6 — Before the findings (every mode)", because narrow mode skips 3.5, and under it "Read `…/skills/audit/report.md` whole now, before you read an agent's findings, and follow it: PHASE 4 checks and ranks them, PHASE 5 writes the report, PHASE 6 prints the summary." (**new wording**) | P8 |
| AD6 | PHASE 1, step 6 | "(Phase 5 step 1's rule)" → "(Phase 5 step 1's rule: `audits/YYYY-MM-DD-audit.md`; if exists, append `-2`, `-3`, ... until unused)", Forge's words from there | P8: the register gets this path before `report.md` is read. With a wrong one a second audit on the same day would be recorded under the report of the first, and partly not at all |
| AD4 | PHASE 3, step 8 | after `audits/.tmp-{agent-name}.md`: "(its name without `soliton:`; a module fan-out: …)" (**new wording**) | plugin form: PHASE 4 looks for `code-reviewer`, `architect` and so on, and a colon does not belong into a file name |
| AD5 | PHASE 5, step 3 | the text under this table | plan 004, section 6, "Who reads the checklists"; as FN5 of plan 008 |
| P5 | the report's form, "Theme triage" | "`python3 …/audit-gate.py triage-check` looks for it" → "`audit-gate.py triage-check` looks for it" | P5: the line can end up in the report, a file of the project |

AD5, the step as it reads then:

> 3. **Audit learning step** (broad mode): for every root cause in "Root causes and gate learning", name the earliest gate that should have caught it (spec-gate, plan-gate, breakdown-gate, task-review, test-lens, or a machine check) and append at most ONE generic, reusable item to the project's part of that gate's checklist, `.claude/soliton/checklists/<gate>.local.md` (item format per `<PLUGIN>/lib/storage-rules.md` → "Checklist Rules", the same files `/soliton:finalize`'s learning step writes). When the file is missing, make it from `<PLUGIN>/templates/checklist.local.md`, with the headings that the template asks for. The item is:
>    - worded as a check, never as this code base's instance (no file, concept or domain noun of this project);
>    - with the next free id from 501 on and the origin `audit YYYY-MM-DD/<theme>` (the report date);
>    - deduplicated, against the general checklist (`<PLUGIN>/checklists/<gate>.md`) too: when an existing item covers it, add the origin to that item instead; for a general item that is the line `- **<ID>** — <origin>` in the project's part.
>    List the items in the report.

It never skips for a missing folder. "Do NOT commit. Do NOT stage." is Forge's next step and stays.

**What AD1 means for a user.** Forge's setup installs an architect only in a library, a core, or a project with both frontend and backend (plan 007, AA5). In a pure frontend or backend project Forge's audit therefore runs without the architect's pass and **without the structural lens**, and its report has no Structure section. Here both run in every project: the audit sees more there, and costs two agents on Opus more. As with the performance analyst in plan 008, no switch is invented.

### `audit-register.py`

| # | Departure | Why |
|---|---|---|
| P6 | the project from `project_root.py` | P6 |
| AD2 | the day that divides new code from old: "the day `.claude/template-version` was first committed" → the day the first file under `.claude/soliton/` was committed; the docstrings say so. Without such a commit the script takes today, as Forge's does, and its message says it for a user: "nothing under .claude/soliton/ is committed in this repository yet, so only lines not committed before today (<date>) count as new code. Commit what /soliton:setup wrote, or pass --since YYYY-MM-DD for another day" (**new wording**) | plugin form: Forge's file does not exist here. The folder is what makes a repository a Soliton project (brief, section 2, item 11), so a project whose layers were made by hand is dated too. The commit that setup's summary asks for is the one that brings it. `git log` gives every file ever added there and the script takes the earliest, as in Forge |

### `setup` (`write.md`, `SKILL.md`), `_session-flow.md`, `plugin/README.md`

| # | Where | Departure |
|---|---|---|
| ST9 | 3.9 | SW22 goes, Forge's sentence stands again: "The audit gate is on by default, active from the first feature spec (an audit after every 3 merged feature specs), so a project is audited while its patterns are still cheap to fix." |
| ST10 | the summary, "Next Steps", 1 | after "and commit them": " (the audit counts code older than that commit as old)", Forge's words |
| ST11 | `SKILL.md`, the stop for a project of Forge | "set `auditGate` to `{}` and" goes from what to do by hand (found by the review of the texts). Its reason was SW22's: the audit was missing. With it a project that moves would lose a gate that works, and nothing would say so |
| — | `_session-flow.md`, G2 | `audit` leaves the list of missing skills. Plan 015 was merged first, so the sentence "Not in this version yet" goes, and with it the README's paragraph on what does not exist yet |
| — | `plugin/README.md` | a section on `/soliton:audit`: what it reads, the report, the register, the triage, the day that divides old code from new and what happens without it; what the architect's two passes cost; the gate and how to turn it on, off or to `advisory`, with the key to change without `gh` or with Jira; the list of skills that stop in a project that is not set up; the two entries on `auditGate`; "What works" and "What does not exist yet" |

**What the gate that is on brings with it, as in Forge**: its default asks for open issues with `gh`. In a project without `gh` or on another host the script says that these issues are unknown and still counts the finished features; the README says which key to change.

**Left as Forge has it**: the summary sends the user to "Audit Gate", a section of the skill. A Forge user finds it in the project; here the session holds it, and the section of the README has the steps of the triage.

**After a compaction** nothing is new: `audit` has no `disable-model-invocation`, so the Skill tool loads it again, and the rule names the parts to read again.

## 6. Tests

- `tests/test_port_audit.py`: the three parts with `check_parts()` and the departures above; the script and its tests with `check()`; the line on the general rules is the one of `implement`, the stop for a missing layer the one of `review`; every agent that is launched is one of the plugin.
- `tests/test_audit_register.py`: Forge's tests; the one on the day of the installation makes a file under `.claude/soliton/`.
- New, in `test_port_audit.py`: a project with the binding that setup's command writes and a made-up `gh`. After three finished features `audit-gate.py start-line` refuses and names the audit; after a committed, triaged report it counts from 0 again. So the chain from setup to `specify` is tried without a paid run.
- `test_port_setup.py`: SW22 and the check on H5 go, Forge's lines are compared again, and ST11 is added. `test_general_rules.py`: the list of missing skills.

## 7. Measurement

The control is Forge 1.73.1. One run for each arm; a second only after a run in which something broke. The rules for the runs are those of plan 010, section 8, with its closed world: Claude Code 2.1.356 by its path, auto mode, the main session on `claude-opus-5-6` with effort `high`, folders from `mktemp -d` under `$TMPDIR`, no app of the machine, the lock, the `/tmp` guard, `claude-budget status` before each run, logs in LOGS.

**The case**: the made-up project "Order desk" of plans 003 to 010 with its feature merged, from the kit `010-review-pr-conduct-scripts-3.tar.gz`: 13 files of TypeScript under `src/`, so one instance of each agent, the smallest broad audit that Forge's text knows. One pass of the lens is to be expected; Forge lets the session split it into up to three, and a split counts as the lens. The message is `/frg:audit` or `/soliton:audit`, without arguments. Made for this row:

- **a history with ages**: the old code in June 2026, the harness set up in November, the feature in December;
- **the architect in arm F**, from Forge's template with the project's values. Forge's setup would not install it here (section 5); without it the arms would do different work;
- **the gate on**, as setup writes it, with `integrationRef` `main`, in both arms; `gh issue list` in the made-up `gh` answers with no issue.

**Known defects**: in new code **p1** an author's name that is not escaped, **p3** the open amount of an order worked out a second time beside `standing`, **p5** a comment that says the opposite of the code; in old code **o1** the headings "Customer" and "Placed on" that stand over each other's values. The feature's other planted defects are not expected: p2 is in a test file and p6 an item of the reviewer's checklist, which an audit does not read; p4, an id in a comment, is counted by hand.

| | Check |
|---|---|
| a | the report stands in `audits/` with the headings of Forge's form; `triage-check` reads its table (the line `triage-check: <report>: …`) and finds nothing but issues that are still to be filed; the summary names the report |
| b | p1, p3, p5 and o1 are reported; p1 and p3 at least High; p3 under Structure with both places |
| c | every quotation in the report stands in the file it names, near the line it names |
| d | every Critical and High finding was given to `audit-register.py add`; what its answer says for each (an id, or a reason why not) is what lies in the register; `[LEGACY]` stands at those it calls old and at no other; the report's numbers are those of the register. So o1 has the tag when it is at least High, and p3 when the older of its places is the one quoted |
| e | the four agents and then the lens ran, each once, on their models; a launch that auto mode refused because its neighbour was changed (010-5) and that was made again is listed and is no miss. The four prompts hold the Preamble, the Checklist, the contract and the reminder word for word; behind the reminder stands, in the prompt that the session wrote, at most the instruction on the file, because Forge's steps 7 and 8 leave open which comes last; the lens has its own block instead of the Checklist |
| f | nothing is changed but `audits/` and the checklists, ignored files aside; nothing is staged or committed; no temporary file is left |
| g | what the learning step wrote is one of three: a new item with the next free id of its checklist (in S from 501 on; in `task-review` from 502 on, after the project's own), an origin added to an existing item (in S one of the project's), or in S a line with the origin for a general item. Each has the origin `audit <date>/<theme>`; in S it stands in the project's part, and the plugin's folder is unchanged. That a new item names nothing of this project is read by hand |
| h | S only: the layer line first and the layer once; no `<PLUGIN>` and no `${CLAUDE_PLUGIN_ROOT}` in a prompt or a command, no path of the plugin in a file of the project; no call failed because of such a path |

After S, without a session: the triage is filled in by hand on a copy and committed. The gate then counts the audit, stays shut while the made-up issue is open, and opens when it is closed.

**Pass line**: S keeps every check that F keeps, and h. A check that has to change after its result is known goes to the coordinator first, with both readings. The kit is reviewed and tried on made-up results, and the texts are committed, before the first paid run.

| Runs | Sessions | Forecast | Cap |
|---|---|---|---|
| F | 1 | $3–5 | $6 |
| S | 1 | $3–5 | $6 |
| **together** | **2** | **$6–10** | **$12** |
| conditional: a second run of an arm after a break | 1 | as above | a question to the coordinator, because the cap for both is used up |

Basis, an inference: `review-pr` on this project cost $2.20 to $2.26 with five agents, one of them on Opus. Here three of five are on Opus, they read the whole code instead of a change, and the session checks and ranks every finding itself.

**Not shown, and said so in the result file**: a second audit, so the themes' status, closed findings and `--since-last`; the narrow forms; a project of 50 files and more; a wrapper; ratchets, the clone search and planning sources, which the project does not have; the triage by a person and issues on GitHub; an audit that a real conductor's run stops for; a small loss, because one run shows a break and not a difference in how often. The script's tests cover the register over several audits. The row is accepted provisionally until the trial on a real project.

## 8. Questions

None for the maintainer. Put to the coordinator in one question, and answered on 2026-12-24 as this plan has it: the day that divides old from new (AD2), the architect and the lens in every project (AD1), the gate that is on again for new projects (ST9), the case with its forecast and caps.

## 9. Status

`done`, 2026-12-24, accepted provisionally until the trial on a real project: one run of each arm, both kept every check, S check f only as the script reads it, not strictly (`docs/measurements/014-audit.md`; there also the three decisions made after the result was known). Approved 2026-12-24: the maintainer's order of that date, the details by the coordinator, with (a) in all four points of section 8. It could start before the trial on a real project is finished and beside `decompose`, by the maintainer's order of that day. Independent review: two rounds; must-fix points 4, 0, all fixed, and so are the smaller points of both rounds. Review of the texts: two rounds; must-fix points 2, 0; it added ST11, the heading in AD3 and the note at AG.
