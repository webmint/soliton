---
description: Adversarial Codebase Audit
---

# /soliton:audit — Adversarial Codebase Audit

Standalone, on-demand whole-codebase audit for periodic "second opinion" quality reviews. Invokes review agents in ADVERSARIAL MODE to hunt for mislogic, contradictions, and lying code, and runs a **structural lens** (Phase 3.5) that measures duplication, single sources, variation points and responsibility placement across modules. Read-only for source code: it writes only its report, its temp files, `audits/.gitignore` and the findings register (`audits/register/`, with its `audits/.gitattributes`) under `audits/`, and the learning step's checklist items (Phase 5). Writes a dated report to `audits/YYYY-MM-DD-audit.md` (with its Structure section, the theme status against the previous audit and a drafted theme triage) and prints inline. **NOT part of any workflow chain — invoke manually after several specs ship, or on the audit cadence of the project's audit gate (`--since-last`).**

## Usage
```
/soliton:audit                      # full codebase audit (default)
/soliton:audit --full               # explicit full codebase audit
/soliton:audit --since-last         # cadence audit: files changed since the previous audit, plus the open themes
/soliton:audit src/auth/            # deep-dive one directory
/soliton:audit path/to/file.ts      # audit a single file
/soliton:audit path/to/file.ts:42-87    # audit a code selection
/soliton:audit --uncommitted        # audit only uncommitted changes
```

## Arguments
- `$ARGUMENTS` — one of the Usage forms. Empty means **full codebase**, deliberately differing from `/soliton:security` where empty means uncommitted. `--since-last` is the audit of an audit cadence (every few merged specs); a full audit runs on request.

When the project has no folder `.claude/soliton/`, stop and tell the user: "This project is not set up for Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:audit` with the same arguments again."

`<PLUGIN>` in the step files, the checklists and the further parts of this skill is `${CLAUDE_PLUGIN_ROOT}`. In a prompt for an agent, write that path instead of `<PLUGIN>`. In a file of the project, a commit message or a report, write neither, only the file's name.

The general rules of Soliton hold for the whole run. A hook puts them into your context at the start of a session, as "General rules, part 1", "part 2" and "part 3". If they are not there, the plugin's hooks did not run: tell the user so, and read `${CLAUDE_PLUGIN_ROOT}/lib/_session-rules.md`, `${CLAUDE_PLUGIN_ROOT}/lib/_session-flow.md` and `${CLAUDE_PLUGIN_ROOT}/lib/_session-state.md` now. If you may not read them, stop.

## PHASE 1 — Load Context & Guard

**Step order matters**: cheapest guards first, mode determination before mode-conditional I/O.

1. **Determine mode from `$ARGUMENTS` (no I/O)**:
   - Empty or `--full` → **broad mode**
   - `--since-last` → **broad mode** over the cadence file set (Phase 2); falls back to `--full` when there is no previous audit
   - `--uncommitted` → **narrow mode**
   - Looks like a path (file or directory) → **narrow mode**
   - Anything else → stop with usage hint

2. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two as well; otherwise STOP: "This project has layers, but none for [the review | the tests | the review and the tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add what is missing, then run `/soliton:audit` with the same arguments again."

3. Read `constitution.md`. **Guard**: if it contains `to populate_`, stop with:
   ```
   ⛔ constitution.md has not been populated yet. Run /soliton:constitute before /soliton:audit.
   ```

4. Read `CLAUDE.md` — note Source Root, project type, framework, language — and `.claude/project-config.json` for `DEFAULT_BRANCH` (missing: `main`). When the Source Root is not `.`, source files live under it: every agent gets it (Phase 3 step 5), and every git command over the sources (Phase 2) runs there (`git -C <Source Root>`). **`audits/` lives at the workspace root** (the directory containing `CLAUDE.md`), never under the Source Root and never in `docs/audits/`, even in wrapper mode.

5. Read `.claude/memory/MEMORY.md` — extract pitfalls, past incidents, lessons relevant to the audit.

5a. **Project binding** (`.claude/quality-profile.json`, when present; an unset key falls back as noted):
   - `searchScopes` and `generatedDirs`: every glob, grep and file count of this audit, and of every agent it launches, stays inside the search scopes and skips the generated directories (`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/quality_profile.py" scopes` prints the resolved scopes). Unset: the Source Root, nothing skipped.
   - `enforcementMap`: run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check-enforcement-map.py"` (each problem it prints is a finding of the structural lens; in narrow mode, or when the lens is skipped, list the problems in the report's Summary instead), then read the enforcement map (the table under that heading). A rule tagged `review-only` with a violation in this audit and in the previous audit gets a proposed machine check (lint rule, catalog test or ratchet) in the report's Summary. Unset: skip.
   - `ratchets` and `baselineFile`: the measurements of the structural lens (Phase 3.5, S1): each ratchet's count, its baseline and the locations behind it (`locationsCommand`). Unset: S1 records "no ratchets bound" and the lens relies on its own searches.
   - `semanticClones`: the optional semantic-clone step of the structural lens (S1a). Unset or `enabled` false: the step is skipped.
   - `canonicalSources`: the canonical sources registry (the table under that heading): the concepts with a single definition, checked by the structural lens (S2, S3). Unset or an empty table: the lens builds its concept list from its other sources (S2) and proposes the first rows.
   - `planningSources`: the documents that declare future variations (roadmap, brief, open questions): read by the structural lens for variation points (S4). Unset: S4 uses the code signals only.
   - `layers`: the declared layer directions; the structural lens checks imports against them (S5). Unset: S5 uses the layering the constitution states.
   - `auditGate` and `integrationRef`: where audit reports live (`auditGate.auditReports`) and the branch whose history dates the previous audit (the first that resolves (`git rev-parse --verify -q`): the binding's `integrationRef`, `origin/[DEFAULT_BRANCH]`, `[DEFAULT_BRANCH]`). Unset: the previous audit is the newest `audits/*-audit.md` by name, dated from the working tree.

6. **Findings register (broad mode only)**: `audits/register/`, kept by `${CLAUDE_PLUGIN_ROOT}/scripts/audit-register.py` (its docstring has the format) for every developer. Findings are split by the age of the quoted line (`git blame` against the day Soliton was set up): new code gets one record per Critical or High finding, which can block; old code is debt, counted per source file, which never blocks. Fix the report path now (Phase 5 step 1's rule: `audits/YYYY-MM-DD-audit.md`; if exists, append `-2`, `-3`, ... until unused) and use it for the rest of the run. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/audit-register.py" compact` (drops what closed 30+ days ago), then `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/audit-register.py" check --report <report path>`: an open finding whose quoted line is still in its file is seen again, the others closed. Mechanical: every developer gets the same answer. No register yet: skip; this audit starts it (4.5).

7. **Previous audit (broad mode only)**: the newest audit report other than the one this run writes (on the integration ref when `auditGate` is set; the commit that added it dates it). From it take:
   - its `## Structure` measurements table (the ratchet counts the trend in S1 compares with); a report without one means "first measurement";
   - its `## Theme triage` table: every theme with its findings, disposition and issue. These are the **open themes** this audit re-measures (Phase 4.7). A theme whose issue is closed is still re-measured once, to confirm it stays fixed.
   No previous report: skip, and say so in the report ("first audit under the loop").

## PHASE 2 — Determine Scope

There are two pipeline shapes: **broad** (`--full`) and **narrow** (file / directory / `--uncommitted`). Narrow scopes simplify the pipeline.

### Broad mode (`--full` / empty) — full pipeline

Count source files under the search scopes (Phase 1 step 5a; the Source Root when unset) (exclude `node_modules`, `.git`, `dist`, `build`, `__pycache__`, `vendor`, test files):

- **`<50` files**: read all source files. Single agent invocations on the full set.
- **`50–200` files**: identify module boundaries (top-level source directories). Module-based subagent fan-out — one agent instance per top-level source dir, per agent type.
- **`200+` files**: sample-based scan. Prioritize these categories:
  - Entry points (main files, index files, app bootstrap)
  - Auth/authorization code (middleware, guards, login handlers)
  - API handlers (routes, controllers, endpoints)
  - Data access (database queries, ORM usage, repositories)
  - Configuration (env handling, secrets loading)
  - Core domain modules

### Cadence set (`--since-last`)

The file set is the union of:
- the files under the search scopes changed since the previous audit (`git diff --name-only <base>..<integration ref> -- <search scopes>`). `<base>` is the commit that added the previous report; when that report was never committed, or in wrapper mode (the report and the sources are in different repositories), the last commit of the sources on or before the date in its file name (`git rev-list -1 --before="<date> 23:59:59" <ref>`). In wrapper mode `<ref>`, here and in the diff, is the first of `origin/[DEFAULT_BRANCH]`, `[DEFAULT_BRANCH]` that resolves in the source repository;
- the files cited by the open themes (Phase 1 step 7), so a theme is re-measured even where nothing changed.

Count and fan out this set as in broad mode. The structural lens (Phase 3.5) still runs over the whole search scope: duplication and single sources are cross-module questions, and a copy added to a changed file matters only next to the unchanged original.

### Narrow mode (`--uncommitted` / file / directory) — simplified pipeline

- **`--uncommitted`**: collect the changed files with `git diff --name-only`, `git diff --cached --name-only` and the new ones with `git ls-files --others --exclude-standard`, under the search scopes, never `audits/`. If no uncommitted changes, stop with: `No uncommitted changes. Use --full or specify a path.`
- **File path**: read the file (full content even if `:start-end` line range given). If line range specified, mark it as the focus area but include the full file for context. Read up to 3 import-related files for cross-file logic flow.
- **Directory path**: glob source files in the directory, exclude tests/config/assets. If more than 20, prioritize by criticality heuristic (auth, API, data access).

**Pipeline simplifications for narrow mode**:
- **The register is not touched** (Phase 1 step 6, 4.5): a narrow target sees only part of the code.
- **No module fan-out**. Run all four agents on the same input set, single-batch.
- **Force-rank still runs** but produces a Top 5 (not Top 10).
- **No structural lens** (Phase 3.5), no theme status and no triage draft: a narrow target cannot show cross-module structure.

## PHASE 3 — Launch Adversarial Agents

Read `${CLAUDE_PLUGIN_ROOT}/skills/audit/prompts.md` whole now: it holds the Adversarial Preamble and the Mislogic Hunt Checklist.

First `mkdir -p audits` (Phase 1 step 4); when `audits/.gitignore` does not exist, create it with the single line `.tmp-*.md`, so temp files are never committed. Then delete any `audits/.tmp-*.md` left by an interrupted run: Phase 4 would read it as this run's output. For each of the four agents of 3.1, build the prompt as follows:

1. Launch the agent by its type: its file is already its system prompt, so do not paste it.
2. Start the prompt with the **Adversarial Preamble** (verbatim, from `prompts.md`); a layer line (3.1) stands before it.
3. Append the **Mislogic Hunt Checklist** (verbatim, from `prompts.md`).
4. Append the agent-specific focus block (see 3.1).
5. Append the target files, constitution rules, MEMORY.md excerpts, the Source Root (Phase 1 step 4) and, in broad mode, the register's open findings (`audit-register.py list --open`) as "Known open findings: do not report them again".
6. Append the **Output Contract** (see 3.2 — every agent must follow it identically so the parent can parse it), then the rule ids it takes (`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/audit-register.py" rules`).
7. **Append the closing mode reminder as the very last instruction** (see 3.3).
8. Instruct the agent to write its findings to `audits/.tmp-{agent-name}.md` (its name without `soliton:`; a module fan-out: `.tmp-{agent-name}-<module>.md`) instead of returning them inline; Phase 4 reads these files.

Every agent prompt of this command (the structural lens's too) carries only facts (`_session-rules.md` → "Prompts for Agents").

### 3.1 — Agent-specific focus blocks

**`soliton:code-reviewer`**, with `Layer: code-review` as the first line of its prompt when the project has that layer (primary mislogic hunter):
> Your primary mission in ADVERSARIAL MODE: find naming-vs-behavior mismatches, lying comments, dead branches, off-by-one errors, inverted conditions, copy-paste bugs, and scope-creep residue. A constitution violation stays Critical (advice is not one).

**`soliton:architect`** (cross-module contradictions):
> Your primary mission in ADVERSARIAL MODE: find cross-module contradictions, layering drift, contradictory domain rules in different files, and dependency direction violations. You are looking for the "two files that can't both be right" situations. Duplication, single sources, variation points and responsibility placement are measured by the structural lens (Phase 3.5); report them here only when you meet them inside your module, with the Lens field set to `structural`.

**`soliton:qa-engineer`**, with `Layer: testing` as the first line of its prompt when the project has that layer (logic blind spots, NOT test writing):
> Your primary mission in ADVERSARIAL MODE: treat untested branches as **logic blind spots** where mislogic hides. Do **NOT** write tests. Report each significant untested branch as an audit finding with severity based on how much domain logic is uncovered.
>
> **Branch scope (strict)**: only consider untested **public functions and methods in business-logic modules** (services, controllers, use cases, domain logic). Do NOT report: private helpers, pure utility functions, type-only files, configuration files, generated code, or files matching `*.test.*` / `*.spec.*`.
>
> If the project has zero tests, write `# Finding count: 0` and the line `# No tests found`, and stop.

**`soliton:security-reviewer`** (drift scan):
> Your primary mission in ADVERSARIAL MODE: scan for security regressions and drift in code that has **NOT** been touched in recent features. You are the second line of defense after per-feature `/soliton:review`. Assume nothing is safe just because it is old.

### 3.2 — Output Contract (every agent must follow this exactly)

Each agent writes its findings to the file its prompt names using this **fixed parseable format**. The parent command will regex-parse these headings, so deviation breaks the pipeline.

````
# Agent: {agent-name}
# Status: complete
# Finding count: N

## Finding 1
Severity: Critical | High | Medium | Info
File: path/to/file.ext
Line: 42
Pattern: <one-line pattern name, e.g. "Naming lie">
Rule: <one rule id from the list after this contract, e.g. naming-lie>
Confidence: Certain | Likely | Speculative
Evidence:
```
<verbatim quoted code or comment, copy-pasted from the file, no edits>
```
Why it's wrong: <one paragraph>
Remediation: <one paragraph>
Lens: mislogic | structural                      (optional; default mislogic)
Concept: <the concept or seam the finding is about> (structural findings only)
Principle: <GRASP pattern; SOLID principle only on a confirmed axis> (structural findings only)
Also at:                                         (structural findings only: every other copy or site, one per line)
- path/to/other.ext:17 — `<verbatim line from that file>`
- path/to/third.ext:88 — `<verbatim line from that file>`

## Finding 2
[same fields]

...

## Top 5 Priorities (this agent only)
1. Finding #N — <one-line description>
2. ...
````

**Hard rules for the agent**:
- **Cap at 30 findings.** Self-triage. If you have more, drop the lowest-confidence ones.
- **The Evidence block must be a literal copy from the file.** Do not paraphrase, do not abbreviate, do not insert `...`. If the relevant code is more than 20 lines, cite the most important 5–10 lines.
- **The Line field must point to the first line of the Evidence block in the actual file.**
- **Every `Also at` entry carries its own verbatim line** from the cited file; Phase 4.2 validates each entry like the Evidence block and drops an entry that fails (the finding stays if its main Evidence holds).
- If the agent fails partway, it must still write a temp file with `# Status: failed` and a `# Reason: <message>` line, so Phase 4 can detect failure.
- Nothing found: a temp file with `# Status: complete` and `# Finding count: 0`.

### 3.3 — Closing mode reminder (verbatim, appended as the last instruction in every agent prompt)

```
REMEMBER: ADVERSARIAL AUDIT MODE is in effect. Bias toward false positives ONLY when grounded in verbatim quotes from the actual code. Fabrications are forbidden. Cap your findings at 30 — self-triage to the most important. Every finding needs a verbatim Evidence quote and a Confidence tier. Do not soften. Critical of code, not people.
```

### 3.4 — Batched parallel launch

Batches keep the agents' results from filling the context at once:

- **Batch A (parallel)**: `soliton:code-reviewer` + `soliton:architect` → wait.
- **Batch B (parallel)**: `soliton:qa-engineer` + `soliton:security-reviewer` → wait.
- **Batch C (broad mode only)**: the structural lens (3.5), one pass or up to three in parallel → writes `audits/.tmp-structural.md` (split: `audits/.tmp-structural-<n>.md`).

When the scan fans out by module (50–200 files, Phase 2), run **one module** through Batch A → Batch B before moving to the next module. Do **not** fan out every module in parallel. Batch C runs once, over the whole search scope, never per module.

### 3.5 — Structural lens (broad mode)

The mislogic hunt reads file by file; it does not see that one rule is written in five places, that a shared helper is bypassed, or that a closed set is spread as literals. This lens measures that. It produces the report's `## Structure` section, which feeds the theme status and triage (Phase 4.7) and the learning step (Phase 5).

**Who runs it**: one dedicated pass by the `soliton:architect` agent (the Adversarial Preamble, then the **Structural Lens** block below instead of the Mislogic Hunt Checklist, then the Output Contract with `Lens: structural`, then the closing reminder). On a large scope the parent `/soliton:audit` may launch the lens as up to three `soliton:architect` passes in parallel (for example S1–S3, S4, S5), each over the whole search scope and each with the steps it runs; it never splits by module. A single pass writes `audits/.tmp-structural.md`; split passes write `audits/.tmp-structural-1.md`, `-2.md`, `-3.md`, one each, and Phase 4.1 reads each as its own agent. The pass that runs S1 appends the S1 measurements after its findings under a `## Measurements` heading, and the pass that runs S2 appends the S2 concept table under a `## Concepts` heading (Phase 4 copies both into the report).

**Structural Lens block** (verbatim, appended to the agent prompt; the parent fills `<…>` from Phase 1):

```
=== STRUCTURAL LENS ===

You measure structure across the whole search scope (<search scopes>). You do not hunt
line-level bugs. Every finding still needs a verbatim Evidence quote, and every other
copy or site you cite goes into "Also at" with its own verbatim line. Use the language
of GRASP for responsibility (Information Expert, Controller, Creator, High Cohesion,
Low Coupling, Polymorphism, Pure Fabrication, Indirection, Protected Variations).
Name a SOLID principle only on a confirmed axis of change (S4): never report a missing
abstraction for a concept without a variation signal. These steps are a procedure, not
a list of problems this code base has; report only what you can quote.

S1 Measurements. Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ratchet.py" report --previous <previous report>`
   (without --previous on a first audit). When it prints that no ratchets are bound,
   record "no ratchets bound" and rely on your own searches. Record each count, its
   baseline, the previous audit's count and the trend, and the top locations. Read the
   top duplicate locations (exact, renamed-identifier and similar-function clones alike)
   and name the concept each cluster implements: every cluster is a candidate for S2.

S1a Semantic candidates (optional). Runs only when `semanticClones` in
   .claude/quality-profile.json is set and its `enabled` is true; otherwise record
   "semantic step: not enabled" in the Measurements and go on. The step lists candidate
   Type-4 clones (code that does the same thing written differently, found by comparing
   embeddings of functions; experimental). It is never a ratchet and never a finding by
   itself.
   - Run the project's semantic clone detector under `nice` with the binding's `paths`,
     `scope`, `model`, `ignore` and `threshold`. Embeddings run locally; never point the
     step at a remote embeddings API. The user downloads the model once: the audit never
     downloads it, and when it is missing records "skipped: model not downloaded" and
     goes on.
   - Report by cluster, not by pair: group the pairs that share a function into one
     cluster (one concept, N copies). Rank clusters by lines x copies, largest first, and
     review the top ones (at most about 20). Before a cluster is filed, check it against
     the open themes and the registry: a cluster that is already tracked extends that
     item instead of opening a new one. A confirmed duplicate (the same decision or rule
     implemented twice) becomes a concept for S2 and, with S3's evidence rules, a
     finding. Noise (getters, mappers, CRUD boilerplate, exhaustiveness switches,
     generated or declarative code) is dismissed with a one-line reason. Record the
     counts: pairs reported, clusters, confirmed, dismissed, already tracked.

S2 Concept inventory. List the concepts that must have exactly one definition:
   a. every row of the canonical sources registry (<canonical sources>; may be empty);
   b. the concepts behind the S1 duplicate clusters;
   c. derived figures and business rules: values computed from other data (totals,
      remaining or open quantities, balances, states derived from other records) and
      rules the constitution, the architecture doc or the planning sources state;
   d. closed sets: every field or parameter that holds a kind, type, status, mode or
      role, found by its declaration (enum, union type, check constraint, literal list);
   e. cross-cutting technical concerns every feature module needs: reading and
      validating untyped payloads, error normalization, guarding async work against a
      changed session, tenant or input (stale responses), formatting numbers, dates and
      money, read-only or permission decisions, list and filter state, routing or
      registration of modules;
   f. the exports of the shared layer (each is a single definition by construction);
   g. operation families: one operation offered once per kind (a function, endpoint or
      handler per entity or document kind doing the same job). The family is one
      concept: compare every member, including its execution or security mode.
   Keep the concepts with two or more consumers, at most about 40, most consumers first.
   Write them as a table: concept, kind (derived figure | business rule | closed set |
   shared helper | cross-cutting seam), owner if one exists, the files that use it.

S3 Derivations. For each concept, search the scope three ways: by name, by signature,
   and by meaning (the same expression shape: the same join, filter or aggregate, the
   same literal set, the same guard idiom, the same mapping table). Sort every hit into:
   the single definition, a consumer that goes through it, or another derivation.
   - Another derivation of a registered concept: Critical.
   - A business rule or derived figure with two or more derivations: High; Critical when
     the copies differ. Compare every copy with the first and list the differences
     (literals, limits, error codes, member lists, branches, execution or security
     mode): differences mean the copies have already drifted.
   - A technical helper or idiom hand-rolled in three or more modules: High; Critical
     when the copies differ (Pure Fabrication missing).
   - A shared definition that exists while other code does the same thing without it:
     High (an unadopted shared source; Indirection or Information Expert).
   One finding per concept, never per copy: the first copy in Evidence, the rest in
   Also at, the count in the title.

S4 Variation points. A concept is a variation point when one of these signals holds:
   a planning source (<planning sources>) says it will gain variants or a new factor;
   a second implementation of it exists; S1 or S3 found it derived in several places;
   code branches on the members of a closed set outside one registry (switch, if-chain,
   a map keyed by member, a per-member check constraint, a literal member list in a
   query or report, a default branch that silently absorbs a new member); a decision
   is made from a proxy at several sites under several names (for example a state
   standing in for a permission). For each: count the read or branch sites, name the
   seam that would isolate it (one owner: a resolver, a registry or a strategy), and
   report it when no such seam exists: High, Critical when a planning source schedules
   the variation in its upcoming items. A closed set used by two or more modules
   without one typed registry is at least High.

S5 Responsibility placement.
   - Layer directions: check imports against the declared layers (<layers>, or the
     constitution): presentation code that calls the data layer, or orchestrates a use
     case itself (Controller). One finding per direction, all sites in Also at.
   - High Cohesion: list the ten largest units of each layer by line count and name
     their responsibilities; a unit with two or more unrelated responsibilities, or
     the same large unit copied across features (parallel cores), is a finding.
   - Low Coupling: hub files that many features edit (count the commits that touch
     them) and that register modules by string, side effect or list entry without a
     compile-time link, so a forgotten entry fails silently.
   - Information Expert: a figure computed away from the module that owns its data,
     while the owner exists.
   - Indirection: a facade or seam that exists and is bypassed.

S6 Themes. Group the findings of S3–S5 by root cause: one concept or one missing seam
   is one theme. Each theme: a short name, the principle, the number of copies or
   sites, the finding ids. A theme that matches an open theme of the previous audit
   (<open themes>) keeps that theme's name.

Severity: a constitution rule the structure breaks (for example a stated single-source
or layering rule) is Critical and tagged [CONSTITUTION-VIOLATION]. Never report a
"future" abstraction: no signal, no finding.
```

### 3.6 — Before the findings (every mode)

Read `${CLAUDE_PLUGIN_ROOT}/skills/audit/report.md` whole now, before you read an agent's findings, and follow it: PHASE 4 checks and ranks them, PHASE 5 writes the report, PHASE 6 prints the summary.
