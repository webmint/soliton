## PHASE 4 — Stream-Consolidate, Verify, & Rank

Never load all agents' findings at once: stream them, and validate each before accepting it (4.2).

### 4.1 — Stream agent outputs

For each agent in `[code-reviewer, architect, qa-engineer, security-reviewer, structural]` (`structural` is the Phase 3.5 pass, or `structural-1` … `structural-3` when it was split; its `## Measurements` and `## Concepts` sections, and every agent's `# Left out:` lines, are kept aside for the report before the findings are parsed):

1. Check if `audits/.tmp-{agent}.md` exists; after a module fan-out, one `audits/.tmp-{agent}-<module>.md` per module, each read as its own agent.
   - **`# No tests found`**: the report gets the High finding "No tests found: the whole codebase is a logic blind spot" (no file, not validated).
   - **Missing**: log `"Agent failed: {agent} (no output)"` to a `failed_agents` list. Skip and continue.
   - **`Status: failed`**: log `"Agent failed: {agent} ({reason})"` to `failed_agents`.
   - **`Status: complete, Finding count: 0`**: log `"Agent ran clean: {agent}"`.
   - **`Status: complete, Finding count > 0`**: parse using the regex format from the Output Contract.
2. For each parsed finding, run **finding validation** (4.2) before adding to the working list.
3. Delete the temp file once it is read (whatever its status).

### 4.2 — Finding validation (anti-hallucination guard)

For each finding extracted from an agent's temp file, run these checks **in order** and **discard the finding** if any check fails. Discarded findings are tallied for the report's "Findings discarded by validation" count.

1. **File exists check**: confirm the cited file path exists on disk under Source Root (or at workspace root for config files). Fail → discard.
2. **Line number sanity**: read the file, count lines, confirm the cited Line number is `1 ≤ N ≤ total_lines`. Fail → discard.
3. **Verbatim quote check (the critical guard)**: read the file content around the cited line (Line ± 30 lines for context). Confirm the Evidence block's content appears as a **literal substring** in the file. Whitespace-normalize (collapse runs of spaces, ignore trailing whitespace) before comparing, but require exact token match. Fail → discard.
4. **Evidence non-empty check**: confirm the Evidence block is not empty, not just `...`, not just whitespace. Fail → discard.
5. **Pattern field present**: confirm the Pattern field is non-empty. Fail → discard (these are unstructured findings that won't merge correctly).
6. **Also-at entries** (structural findings): run checks 1–3 on each entry against its own file and line. An entry that fails is dropped and counted under "Failed verbatim-quote check"; the finding stays when its main Evidence passed. The copy count in the finding is the number of entries that survive plus one.

Findings that pass checks 1–5 enter the working list. Track the discard count per agent for the report.

### 4.3 — Cross-agent consensus (exact-match only, no LLM judgment)

After every agent's output is streamed in:

1. Build a hash key for every finding: `sha1(file_path + ":" + line_number + ":" + normalized(pattern))`. Normalize the pattern by lowercasing and stripping punctuation.
2. Group findings by hash key.
3. For each group with **2 or more findings from different agents**:
   - Merge into a single finding (keep the highest-severity Evidence block).
   - Tag `[CROSS-AGENT]`.
   - Bump severity by exactly one level (Info → Medium → High → Critical, capped at Critical).
4. Findings whose hash key is unique stay as-is.

Differently worded findings are never merged.

### 4.4 — Force-rank the Top 10

Score each finding:

```
score = severity_weight × confidence_weight × cross_agent_bonus

where:
  severity_weight   = {Critical: 8, High: 4, Medium: 2, Info: 1}
  confidence_weight = {Certain: 3, Likely: 2, Speculative: 1}
  cross_agent_bonus = 1.5 if [CROSS-AGENT] else 1.0
```

Sort descending and number the findings `F-1`, `F-2`, … in that order (the report and the triage cite them). Take the top 10 (or top 5 in narrow mode).

### 4.5 — Register update (broad mode only)

Write every validated Critical and High finding, in 4.4's score order (the whole list), as a JSON array (`severity`, `file`, `line`, `evidence`, `rule`, `title`, `pattern`) to `audits/.tmp-findings.md` and the audit's file set (Phase 2), one path per line, to `audits/.tmp-read.md`; run `python3 "<PLUGIN>/scripts/audit-register.py" add --report <report path> --findings audits/.tmp-findings.md --read audits/.tmp-read.md`, then delete both. Its JSON gives each finding's `age`: tag an `old` one `[LEGACY]` (old-code debt, counted for its file). A known finding gets one more sighting, never a new record and never a higher severity. Report only: a quote under 20 characters, a High past 15 new per audit or 60 open (Critical always registered). `python3 "<PLUGIN>/scripts/audit-register.py" list` prints the report's Register section.

### 4.6 — Truncation safety

If the context fills before consolidation completes, the partial list still goes into the report with `⚠️ Consolidation truncated due to context limits — N agent reports merged out of M.` 

### 4.7 — Themes and theme status (broad mode only)

A triage view over the validated findings; it never merges findings or changes their severity (4.3's merges and severities stand).

1. **Group** every Critical and High finding, and every structural finding, into themes by root cause: one concept, one missing seam, one unenforced rule or one defect class is one theme. Start from the structural pass's S6 themes; add the mislogic and security findings that share a root cause, and every register finding still open after Phase 1 step 6 (it reproduces, and the agents were told not to report it; the triage cites its register id); findings without a shared cause stay single-finding themes.
2. **Theme status** for each open theme of the previous audit (Phase 1 step 7), from evidence only:
   - `fixed`: none of its findings reproduces, and its ratchet locations and copies are gone;
   - `shrinking`: fewer copies, sites or ratchet count than the previous audit recorded;
   - `unchanged`: the same copies or count;
   - `grown`: more copies, more modules or a higher ratchet count.
   Cite the counts (copies before → now, the ratchet trend from the measurements). A theme of the previous audit that this audit cannot re-measure is `unknown`, never `fixed`.
3. **Machine check for every theme**: every theme's row names the machine check its fix leaves behind, a lint rule, catalog test or ratchet that fails on a new copy (an existing ratchet with its locations, or the rule to add); a non-blocking theme with no copyable class may say `none: <reason>`. **Escalation**: a `grown` theme with new-code findings is marked **escalated**: its machine check becomes mandatory before the next feature spec starts, and the triage row says so.
4. **Disposition** of every new or still-open theme, a default that needs no ruling: `fix` (small, user-visible defects), `touch-rule` (fixed by the next change that touches its files), `class-guard` (a machine check first, then the fix), or `seam-before:<upcoming planning item>` (must land before the named item of the planning sources). Blocking: every theme with a Critical finding in new code, and every escalated theme; an all-`[LEGACY]` theme is `touch-rule` and never blocks. Inserting new work into the roadmap is not a disposition; it is proposed to the user with the theme list and a cost estimate.

## PHASE 5 — Write Report

1. Compute output path: `audits/YYYY-MM-DD-audit.md`. If exists, append `-2`, `-3`, ... until unused.
2. Write the report (format below). Describe the code, never the people; no hostile language.
3. **Audit learning step** (broad mode): for every root cause in "Root causes and gate learning", name the earliest gate that should have caught it (spec-gate, plan-gate, breakdown-gate, task-review, test-lens, or a machine check) and append at most ONE generic, reusable item to the project's part of that gate's checklist, `.claude/soliton/checklists/<gate>.local.md` (item format per `<PLUGIN>/lib/storage-rules.md` → "Checklist Rules", the same files `/soliton:finalize`'s learning step writes). When the file is missing, make it from `<PLUGIN>/templates/checklist.local.md`, with the headings that the template asks for. The item is:
   - worded as a check, never as this code base's instance (no file, concept or domain noun of this project);
   - with the next free id from 501 on and the origin `audit YYYY-MM-DD/<theme>` (the report date);
   - deduplicated, against the general checklist (`<PLUGIN>/checklists/<gate>.md`) too: when an existing item covers it, add the origin to that item instead; for a general item that is the line `- **<ID>** — <origin>` in the project's part.
   List the items in the report.
4. **Do NOT commit. Do NOT stage.** The user decides whether to keep the audit and its checklist items in git history ("Audit Gate" when `auditGate` is set).

### Report format

```markdown
# Audit Report — YYYY-MM-DD

**Scope**: [full / uncommitted / path]
**Files audited**: [count]
**Agents invoked**: [list, with "skipped (not installed)" for missing]
**Source Root**: [from CLAUDE.md]
**Framework / Language**: [from CLAUDE.md]

## Top 10 Priorities
Force-ranked across all buckets. Fix these first.
1. [severity] [file:line] — [one-line description] [confidence] [tags]
...

## Critical Findings

### Mislogic / Logic Contradictions
- [file:line] — [description]
  Evidence:
  ```
  [verbatim quoted code/comment]
  ```
  Why it's wrong: [the contradiction]
  Remediation: [specific fix]
  Confidence: Certain | Likely | Speculative
  Tags: [CROSS-AGENT] [CONSTITUTION-VIOLATION] [LEGACY]

### Cross-Module Contradictions
[same finding format]

### Security Regressions
[same finding format]

### Constitution Violations
(Always Critical, never downgraded.)
[same finding format]

## High Findings
[same sub-sections]

## Medium Findings
[same sub-sections]

## Info / Observations
[same sub-sections]

## Logic Blind Spots (Untested Branches)
[from qa-engineer]

## Register
(Broad mode, 4.5.) New N, seen again N, closed N ([ids]), reopened N, not registered N (why). Then the `list` output: the open findings, the accepted count and the old-code debt.

## Structure
(Broad mode; from the structural lens, Phase 3.5. Omitted in narrow mode.)

### Measurements
| Ratchet | Count | Baseline | Previous audit | Trend |
|---|---:|---:|---:|---|
| <name> | <n> | <n> | <n or -> | first measurement / unchanged / shrinking (-d) / grown (+d) / fixed (-d) |
Top locations per ratchet (from `locationsCommand`), and the concept each top cluster implements. Semantic step: counts, or "not enabled" / "skipped: model not downloaded".

### Concepts and registry conformance
| Concept | Kind | Registered | Single definition | Other derivations (copies) | Drift | Finding |
|---|---|---|---|---|---|---|
Rows the registry lacks are proposed registry rows (the bootstrap of an empty registry).

### Variation points
| Concept | Signal | Read or branch sites | Seam | Planned variation (planning source item) | Finding |
|---|---|---|---|---|---|

### Placement
Layer-direction, cohesion, coupling, information-expert and indirection findings, grouped by theme, each with its principle.

## Theme status
(Against the previous audit's open themes, Phase 4.7. "First audit under the loop" when there is none.)
| Theme | Issue | Previous | Now | Status | Evidence (counts) | Escalated |
|---|---|---|---|---|---|---|

## Root causes and gate learning
| Root cause | Themes | Gate that should have caught it | Checklist item added (id, origin) or "covered by <id>" |
|---|---|---|---|

## Theme triage
(Keep this heading exactly: `audit-gate.py triage-check` looks for it. Drafted by `/soliton:audit`; the user triages it, see "Audit Gate" below. Every column is mandatory: the check fails a row without a machine check and a blocking row that names no open blocking issue.)
| Theme | Findings | Disposition | Blocks | Escalated | Machine check | Issue |
|---|---|---|---|---|---|---|
| T1 <name> | F-n, … | fix / touch-rule / class-guard / seam-before:<item> | yes / no | yes / no | <lint rule / ratchet / catalog test that fails on a new copy; non-blocking only: none: <reason>> | blocking rows: (to file); other rows: - |

## Not Audited
- Left out by a limit (not validated, never registered): per agent its `# Left out:` count and lines; clusters not reviewed; concepts not examined; or "none"
- Runtime behavior (no dynamic analysis)
- Dependency CVEs (run `npm audit` / `pip audit` separately)
- Performance (out of scope — use /soliton:review)
- UI/design consistency (out of scope)
- Infrastructure / deployment config

## Summary
- Critical: N | High: N | Medium: N | Info: N
- Cross-agent consensus findings: N
- Register: open N (new N), closed N
- Agents skipped (not installed): [list]
- Agents failed (ran but errored): [list with reasons]
- Enforcement map problems (narrow mode or lens skipped): [list, none, or not set]
- Proposed machine checks (`review-only` rules violated in this and the previous audit): [list, none, or not set]
- **Findings discarded by validation**: N total
  - Failed file-exists check: N
  - Failed line-number sanity: N
  - Failed verbatim-quote check: N (likely hallucination)
  - Failed evidence-non-empty check: N
  - Failed pattern-field check: N

## Methodology
Adversarial mode — deliberate bias toward false positives over false negatives,
but every finding is grounded in a verbatim quote from the actual code.
Findings without grounding are discarded by Phase 4 validation. Confidence
tiers indicate certainty. "Speculative" findings are hypotheses, not verdicts.

If "Failed verbatim-quote check" count is high (>5), the agents are
hallucinating evidence — review the agent prompts for tone drift.
```

## PHASE 6 — Present Inline Summary

Print to console:

```
## Audit Complete

**Scope**: [scope]
**Findings**: N Critical, N High, N Medium, N Info
**Cross-agent consensus**: N
**Register**: open N (new N), closed N
**Agents skipped**: [list or "none"]
**Findings discarded by validation**: N (verbatim-quote failures: N)
**Structure**: <ratchet>=<n> (<trend>), …; concepts N (registered N, with copies N); variation points without a seam N
**Themes**: N (blocking N); previous themes fixed N / shrinking N / unchanged N / grown N (escalated N)

### Top 5 Priorities
1. … 5.

Full report: audits/YYYY-MM-DD-audit.md

Not committed — review, then commit if you want audit history in git, or delete. With `auditGate` set: triage, then commit and merge the report, or the gate stays due.
Next (broad mode): triage the `## Theme triage` table (see "Audit Gate").
```

## Audit Gate

A broad-mode audit ends with a drafted `## Theme triage` table; the user triages it:
- Confirm or change each row's disposition, `Blocks` and machine check.
- When the project uses an issue tracker, file one issue per blocking theme with the labels the binding's `auditGate.blockingIssues` command filters on, and replace the row's `(to file)` with its number (`#n`). The fixing change closes the issue. When you file them, each issue is shown first by itself, its title, labels and full text the last thing in a turn, with the question in words at its end, and is created only after the user's yes to that text: the yes in the triage is one to the row. No tool call follows the text: of a text before one the user may get only a short summary.
- Without an issue tracker, set `auditGate.blockingIssues.command` to `""`: the cadence and the triage check still run, and the triage table itself is the record: write `-` in the Issue column. A remediation spec names the themes instead of issues (`audit-gate.py start-line --remediation T1,T3`), and plans and tasks refer to a theme by its triage id (`fixes T1`).
- **Commit the report** when `auditGate` is set: the gate counts an audit only when a commit on the integration ref adds the report, so commit it with its triage, `audits/register/` and `audits/.gitattributes` (and the learning step's checklist items) and merge it there. Until then, `/soliton:research` keeps reporting the audit as due.
- Validate with `python3 "<PLUGIN>/scripts/audit-gate.py" triage-check --report audits/YYYY-MM-DD-audit.md` (exit 1 names each problem; with `auditGate` unset it prints one line and exits 0). `python3 "<PLUGIN>/scripts/audit-gate.py" status` shows whether the gate is open.

