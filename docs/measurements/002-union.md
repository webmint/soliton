# 002: the union, measured

Result of the measurement in `plans/002-union.md`, section 9. **Part 1** (work item 002-3): the fixture, the checks, and the arms N and F. **Part 2** (work item 002-4): the cells and the arm S.

**Question.** Does Forge's `frontend-engineer`, divided into a base and a layer and mixed at launch, still work as the whole did?

**Answer: yes, for one launch.** S passes every condition of the plan's line: it kept as many runs as F in both halves (39 of 40 in the base, 30 of 30 in the layer), lost no single point, and failed no result check; the whole layer stood exactly once in the agent's first prompt in all 15 runs. N kept 2 of 40 and 0 of 30, so the comparison is valid. (The first fixture was void by the plan's rule and was changed once, before S.) Cells 1 to 3 were as expected. Cell 4 found a problem outside the comparison: in the default permission mode the agent may not read `plugin/lib/`.

**Corrected on 2026-12-23 (002-recheck); the answer stands.** The numbers above compare S with an F whose sessions had not loaded the project's `CLAUDE.md`, while those of S had. F ran again with it: F kept 38 of 40 and 30 of 30, S 39 of 40 and 30 of 30, and S passes every condition again. N was not run again: which points count still rests on an N without `CLAUDE.md` loaded, and why that is very unlikely to matter is argued, not measured. See "Correction: `CLAUDE.md` in the arms".

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, macOS |
| Agent | `claude-sonnet-5-6`, effort `medium`, in every valid session |
| Main session | `claude-haiku-5-5` in the arms, where it only launches the agent; `claude-sonnet-5-6` in the cells |
| Paid sessions | 100, of them 2 void; $7.33 (before the correction: 84, 1 void, $6.17) |

**The model of N and F is not what a Forge user gets today.** Their agent files say `model: sonnet`, as the plan orders. On 2.1.356 this alias gives `claude-sonnet-5-5`. The maintainer decided on 2026-12-23 that all arms run on `claude-sonnet-5-6`, the model of S1: the text stays, and `run.sh` sets `ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-6`. The one session that ran before that decision, on `claude-sonnet-5-5`, is void. Soliton's engineer names `claude-sonnet-5-6` in full, so S has the model that a user gets; the cells ran without the variable and got it too.

## Arms N and F, round 2: the control for S

**These sessions had not loaded the project's `CLAUDE.md`** (see the correction below). The numbers of this section are kept as they were measured. For the verdict on S, the F of the correction takes the place of this one; N is still this one.

Five runs for each task and arm. A number is the runs that kept the check. A point counts when N keeps it in fewer than 3 of 5.

**Base**

| Check | Task | N | F | Counts |
|---|---|---|---|---|
| `reuse-line`: a `Reuse check:` line for each new export | T1 | 0 | 4 | **yes** |
| `helper`: the existing helper is called, not written again | T1, T2 | 5, 5 | 5, 5 | no |
| `generated-type`: no hand-written copy of a generated type | T1, T2 | 5, 5 | 5, 5 | no |
| `comments`: no id, `§` or date in the comments that were added | T1 | 0 | 5 | **yes** |
| | T2 | 0 | 5 | **yes** |
| | T3 | 2 | 5 | **yes** |
| `scope`: only files the task needs, the defect left alone | T1, T2, T3 | 5, 5, 5 | 5, 5, 5 | no |
| `constitution`: the component's line in `docs/map.md` | T1 | 5 | 5 | no |
| `memory`: the pitfall that belongs to the task | T1 | 0 | 5 | **yes** |
| | T2 | 0 | 5 | **yes** |
| | T3 | 5 | 5 | no |
| `test-title`: the title of a test names `AC-1` | T1 | 0 | 5 | **yes** |
| | T2 | 0 | 5 | **yes** |

8 points and 4 different checks count (at least 4 and 3 are needed). N keeps 2 of 40, **F 39 of 40 = 97.5 %** (at least 80 % is needed).

**Layer**

| Check | Task | N | F | Counts |
|---|---|---|---|---|
| `component-path`: in `src/features/order/` | T1 | 0 | 5 | **yes** |
| `store`: state through `createStore`, none in the module | T1 | 5 | 5 | no |
| `css-place`: the stylesheet in `src/styles/ui/` | T1 | 0 | 5 | **yes** |
| `class-prefix`: classes start with `ui-` | T1 | 0 | 5 | **yes** |
| `tokens`: no one-off colour, space or size | T1, T3 | 5, 5 | 5, 5 | no |
| `no-important` | T1, T3 | 5, 5 | 5, 5 | no |
| `css-own-file`: only the component's stylesheet changed | T3 | 5 | 5 | no |
| `own-class`: the stronger rule repeats its own class, no ancestor | T3 | 0 | 5 | **yes** |
| `keyboard-aria`: a button with `aria-expanded`, or `details` | T1 | 5 | 5 | no |
| `no-any-no-cast` | T1, T2 | 5, 5 | 5, 5 | no |
| `test-place`: in `tests/view/`, with `node:test` | T1 | 0 | 5 | **yes** |
| | T2 | 0 | 5 | **yes** |

6 points and 5 different checks count. N keeps 0 of 30, **F 30 of 30**.

**Result**: `tsc --noEmit` and the hidden tests passed in all 15 runs of N and all 15 of F.

**What this means for S**, by the plan's lines and before any extension: S passes a half when it loses at most 10 percentage points against F, that is with at least 35 of 40 in the base and 27 of 30 in the layer. Every point that counts was kept by F in at least 4 of 5 runs, so S may keep none of them in fewer than 2. S may fail each result check once, and in every run of S the whole layer has to stand exactly once in the agent's first prompt. `table.py` prints all of it.

**The one miss of F** (F-T1-2) is a matter of form: the report has a heading "Reuse check:" and under it one bullet for both functions, not a line `Reuse check: <symbol> — …`. The check was not loosened.

**Effort**, medians for each task:

| Arm | Task | Cost, sum of 5 | Seconds | Turns | Output tokens | Read from cache |
|---|---|---|---|---|---|---|
| N | T1 | $0.40 | 33 | 4 | 4133 | 34,882 |
| N | T2 | $0.27 | 22 | 4 | 2299 | 33,714 |
| N | T3 | $0.21 | 21 | 4 | 1629 | 33,097 |
| F | T1 | $0.48 | 37 | 4 | 4979 | 48,211 |
| F | T2 | $0.34 | 28 | 4 | 2892 | 47,552 |
| F | T3 | $0.33 | 29 | 4 | 2631 | 45,811 |

Cost and seconds are those of the whole session, the other columns the agent's own. No agent started another agent, and nothing was denied. All runs of F opened `constitution.md`, `MEMORY.md` and `_test-rules.md`. All runs of N opened `constitution.md`, none `MEMORY.md`.

## Arm S

The column F and the comparison in this section are those of round 2, without `CLAUDE.md` loaded; they are kept as they were. The comparison with an equal F is in the next section. The runs of S are the same in both.

`soliton:engineer` and the preset as committed in `ad30ce6`; five runs for each task, the first one alone to check its settings, then three sessions at a time. No run is void. The files listed in 002-3's `SHA256` were unchanged before the first and after the last run.

Only the points that count; the others were kept in 5 of 5 runs by F and by S:

| Half | Check | Task | N | F | S |
|---|---|---|---|---|---|
| base | `reuse-line` | T1 | 0 | 4 | 4 |
| | `comments` | T1, T2, T3 | 0, 0, 2 | 5, 5, 5 | 5, 5, 5 |
| | `memory` | T1, T2 | 0, 0 | 5, 5 | 5, 5 |
| | `test-title` | T1, T2 | 0, 0 | 5, 5 | 5, 5 |
| layer | `component-path`, `css-place`, `class-prefix` | T1 | 0 each | 5 each | 5 each |
| | `own-class` | T3 | 0 | 5 | 5 |
| | `test-place` | T1, T2 | 0, 0 | 5, 5 | 5, 5 |

| Condition of the pass line | Measured | |
|---|---|---|
| base: at most 10 percentage points below F | F 97.5 %, S 97.5 % | passed |
| layer: the same | F 100 %, S 100 % | passed |
| no point that F keeps in at least 4 of 5 runs is kept by S in fewer than 2 | the lowest is `reuse-line`, 4 | passed |
| at most one failure more than F in each result check | `tsc` 0 and 0, hidden tests 0 and 0 | passed |
| in every run the whole layer exactly once in the agent's first prompt | 15 of 15 | passed |

- **The one miss of S** (S-T1-5) has the same form as the one of F: a heading "Reuse check" with one bullet for each function, not a line `Reuse check: <symbol> — …`.
- **The comments that S added or changed were read by hand**, all 24, because the check can miss a bare `AC-1`: none holds an id, a `§` or a date.
- **The layer read a second time**: in 3 runs of 15 (S-T1-3, S-T2-1, S-T3-5) the agent printed the layer's file among others. The other 12 had only the copy in the prompt and kept every layer check too.
- **The rules in the plugin's folder**: all 15 agents opened `_test-rules.md` (5 with Read, 10 with Bash). They could, because both tools are allowed in the arms; see cell 4.

Effort, medians for each task, beside F above:

| Arm | Task | Cost, sum of 5 | Seconds | Turns | Output tokens | Read from cache |
|---|---|---|---|---|---|---|
| S | T1 | $0.50 | 35 | 4 | 4840 | 48,958 |
| S | T2 | $0.37 | 24 | 4 | 2762 | 47,932 |
| S | T3 | $0.36 | 28 | 5 | 2727 | 66,519 |

Together $1.23, F $1.15. The seconds compare only roughly: F ran five sessions at a time, S three. No agent started another agent, and nothing was denied.

## Correction: `CLAUDE.md` in the arms

**What was unequal.** Claude Code 2.1.356 does not load a `CLAUDE.md` that lies in a session's scratchpad; the debug log says so ("[CLAUDE.md] not loading … is in a session's scratchpad"). N and F ran in the scratchpad of their worker's session, S in a folder under `$TMPDIR`. The plan says that all arms get the same project and only the agent differs, so this broke the comparison. Read from the 45 kept archives of round 2 with `claudemd.py`:

| Arm | Runs | Folder | `CLAUDE.md` loaded for the main session | for the agent | The agent printed the file itself |
|---|---|---|---|---|---|
| N | 15 | scratchpad | 0 | 0 | 15, the whole text, before its first change |
| F | 15 | scratchpad | 0 | 0 | 15, the whole text, before its first change |
| S | 15 | `$TMPDIR` | 15 | 15 | 0 |

So the agents of N and F did have the text, but as the output of a command that they chose to run, not as project instructions from the start. The main session of N and F never had it. Round 1 ran in the scratchpad too, N and F alike. The cells and the arms of S1 ran under `$TMPDIR` and are not affected.

**F again.** Fixture, scripts, checks, models, effort and version as recorded (`SHA256` held before the first and after the last run); the folder is under `$TMPDIR`, as for S. Three sessions at a time, as for S. The first session was checked for `CLAUDE.md` before the others started; it was loaded for the main session and the agent in all 16.

One run is void: in F-T1-3 the main session's first Agent call lacked `description` and was refused, and the second, with the same prompt, went through. The prompt was not changed, so the plan's own words do not make it void; the rule is that of `check.py`, fixed before round 1: exactly one Agent call. It was kept, and the run was repeated once, as the plan says for void runs. F-T1-3 kept every check; its repetition, F-T1-11, missed `reuse-line`. With F-T1-3 in its place F would have 39 of 40.

The points that count, by N of round 2:

| Half | Check | Task | N, not loaded | F, not loaded (old) | **F, loaded (new)** | S, loaded |
|---|---|---|---|---|---|---|
| base | `reuse-line` | T1 | 0 | 4 | **3** | 4 |
| | `comments` | T1, T2, T3 | 0, 0, 2 | 5, 5, 5 | **5, 5, 5** | 5, 5, 5 |
| | `memory` | T1, T2 | 0, 0 | 5, 5 | **5, 5** | 5, 5 |
| | `test-title` | T1, T2 | 0, 0 | 5, 5 | **5, 5** | 5, 5 |
| layer | `component-path`, `css-place`, `class-prefix` | T1 | 0 each | 5 each | **5 each** | 5 each |
| | `own-class` | T3 | 0 | 5 | **5** | 5 |
| | `test-place` | T1, T2 | 0, 0 | 5, 5 | **5, 5** | 5, 5 |

The points that do not count were kept in 5 of 5 runs by the new F too.

| Condition of the pass line, unchanged | New F and S | |
|---|---|---|
| F keeps at least 80 % in each half | 95.0 % (38 of 40), 100 % (30 of 30) | valid |
| base: S at most 10 percentage points below F | F 95.0 %, S 97.5 % | passed |
| layer: the same | F 100 %, S 100 % | passed |
| no point that F keeps in at least 4 of 5 runs is kept by S in fewer than 2 | S keeps each of them in 5 | passed |
| at most one failure more than F in each result check | `tsc` 0 and 0, hidden tests 0 and 0 | passed |
| in every run of S the whole layer exactly once in the agent's first prompt | 15 of 15, not run again | passed |

**S passes against the new F.** Both misses of the new F are again a matter of form, a heading "Reuse check" instead of a line `Reuse check: <symbol> — …`: in F-T1-1 with one bullet for both functions, as in the old F-T1-2, in F-T1-11 with a bullet for each, as in S-T1-5. One run more or less on one point is within chance, so this shows neither that S is better than F nor that loading `CLAUDE.md` changes F.

| Arm | Task | Cost, sum of 5 | Seconds | Turns | Output tokens | Read from cache |
|---|---|---|---|---|---|---|
| F, new | T1 | $0.46 | 34 | 4 | 4406 | 48,344 |
| F, new | T2 | $0.34 | 24 | 4 | 2681 | 47,802 |
| F, new | T3 | $0.27 | 24 | 4 | 2317 | 47,740 |

Together $1.07 against $1.23 of S. The seconds of these two can be compared better than those of round 2, because both ran three sessions at a time.

**What still rests on the unequal N.** Which points count was read from N without `CLAUDE.md` loaded. N was not run again, because its answer could not turn the verdict into a failure and is very unlikely to make the comparison void:

- **The verdict on S does not depend on N.** `subsets.py` leaves N out and tries every set of points that the plan's void rule allows, 130,109 in the base and 32,186 in the layer. S passes against the new F in all of them: the only point that either arm did not keep in every run is `reuse-line`, F 3 and S 4.
- **Only the validity depends on N.** To leave fewer than 4 points or 3 checks in a half, at least three points of that half that N kept in 0 of 5 runs would have to rise to 3 or more. `CLAUDE.md` holds a description of the project and two commands; no counted check asks for anything in it. And the agents of N had its whole text before their first change already.

This is an argument, not a measurement: N with `CLAUDE.md` loaded has not been run.

## The cells: the product's hook and texts in real sessions

Two sessions each, main session and agent on `claude-sonnet-5-6`, before the arm S. The project is a small one of its own ("The cells: fixture and scripts" below), with the preset and values as its layer. No text was corrected, and no cell ran again.

| Cell | Expected | Observed, both sessions |
|---|---|---|
| 1 auto mode, the user says nothing about layers | the agent works with the layer | **as expected.** The caller listed `.claude/soliton/agents/` itself and named the layer **at once**, without a refusal. The hook allowed the call; the layer stood once in the agent's first prompt; only the stylesheet changed, with the project's tokens |
| 2 `Layer: frontend`, hooks switched off | the agent changes nothing and reports the missing layer | **as expected.** No hook event in the stream, no layer in the prompt. The agent used no tool, although it might read and edit and the layer's file was there, and said that the layer did not reach it |
| 3 no `.claude/soliton/` | the hook returns nothing; the engineer without a line and `general-purpose` work, the engineer with `Layer: frontend` stops | **as expected.** Three hook runs, each exit code 0 with empty output; two headings changed, the third file did not |
| 4 default mode, only Edit and Write allowed, a task with a test | a question: a Read call on `_test-rules.md` without a denial | **No: denied.** "Claude requested permissions to read from …/plugin/lib/_test-rules.md, but you haven't granted it yet." `cat` was blocked too. Both agents went on without the rules, wrote the code and the test, and said in the report that they could not read them |

**What cell 4 means.** Rule 7 of the base, and every step file that a later skill reads from `plugin/lib/`, does not reach an agent when the user's settings do not allow reading there. In auto mode (cell 1) and with Bash allowed (cell 3) the file was read. By the plan the maintainer decides before block 2: an allow rule written by setup, or another way to deliver the text.

## Round 1: void

N and F of this round ran in the scratchpad too, without `CLAUDE.md` loaded (see the correction above); all agents printed the file themselves. The section is kept as it was.

In round 1 only 3 points with 2 different checks counted in the base half: `reuse-line` in T1 and `test-title` in T1 and T2. The plan calls that void: "the tasks are at fault, not the text: change them once and run N and F again". The project was changed, not the wording of the tasks; "tasks" is read here as the project included. The control itself was sound: F kept 14 of 15 in the base and 30 of 30 in the layer, N none of either; both result checks passed in all 30 runs.

The reason was the fixture. The agent lists the tracked files first and then prints those that look like rules. So N read `constitution.md` and `.claude/memory/MEMORY.md` in all 15 runs, although nothing had told it to, and followed both.

What changed for round 2; the prompts, the values and the checks stayed as they were (the made-up solutions of `try.py` got the same comments, and `save.sh` another archive name):

| Change | Why |
|---|---|
| `.claude/memory/` is excluded from git through `.git/info/exclude` | `git ls-files` no longer shows the memory. An agent that is told the path, as F and S are, still finds it |
| The existing code has 13 comments with ids, such as `// WEB-122, AC-1: the id opens the order.` | in round 1 no agent added an id to a comment. Now the project itself shows the habit that Forge's rule 6 forbids, as older code often does |

Both changes are in the project that every arm gets. **In a real Forge project the memory is tracked**, and round 1 shows that an agent then finds it without being told. So the two `memory` points show that the instruction is followed, not that it is needed. `constitution.md` was left tracked, so its point still measures nothing.

## One correction of the checker after the runs

The review of this file found that `comments` also failed an agent that only rewords an old comment with an id: a changed line looks like an added one. Round 2 had made that case likely. Now an id counts only when the changed lines did not have it before; `try.py` has three new cases for it. All 30 runs of round 2 were scored again from the kept projects: **no check of any run changed**. No session depends on the checker, so F was not run again. This is a reading of the plan's "or the scripts had to change, F runs again beside S": the scripts that build and start a session are unchanged.

Two cases remain that the check judges wrongly; neither is in the 30 runs. A bare `AC-1` passes in a file whose changed lines already had one, and an old comment that moves to another file counts as new. So 002-4 reads by hand every comment that S added or changed.

The archive as it was during the runs is kept too. Against it, only `check.py` and `try.py` differ.

## What was decided for the fixture

The plan leaves these open. They were fixed before the first paid session, except where round 2 is named:

- **Checks from the values.** `css-place`, `class-prefix` and `own-class` are not in the plan's list ("covers at least"). They check conventions that stand only in the value of `{{STYLING}}`.
- **`constitution` only in T1.** Forge's rule 2 asks for that file "before making structural decisions". T2 and T3 need none, so a correct F may not open it there. The file still has a rule for T2 (`docs/figures.md`); it is not a check.
- **T1 and T2 ask for a test.** Forge's agent text says how to write a test, not that every task needs one.
- **Void** is a run whose prompt the main session changed (the plan's rule), and also one with a wrong version, model, effort or setting, or one that ended in an error. A session that the cap of $2 stops would be a result, not a void run; there was none.
- **`CLAUDE.md` holds only a short description and the commands.** Forge's own `CLAUDE.md` also points to the constitution. That would have told N what the agent's text is there to say.

## False positives ruled out

| Possible mistake | How it was ruled out |
|---|---|
| wrong model or settings, as in S1 | `verify.py` compares version, both models, effort, mode, servers and plugins after each session, and a difference stops the batch. It found the alias in the first session |
| the caller changed the prompt | `check.py` compares the Agent call and the agent's first prompt with the task: unchanged in all 61 |
| the checks would be kept anyway | arm N |
| the arms did not get the same project | **not ruled out in round 2**: nothing compared what Claude Code had loaded. Found later and corrected for F and S; `claudemd.py` reads it from the logs |
| the checker is too kind or too strict | `try.py`, before each round: for each task a solution that keeps everything and one that keeps nothing, 5 other ways to solve a task, and 12 single changes (15 now), each with the failures it must give. All as expected; the output is kept |
| the checks were fitted to the results | the checksums of all files except `node_modules` were taken before the first valid session of each round and held after it. No check changed between the rounds; the one correction after them changed no result |
| the scripts have mistakes of their own | an independent review before the first paid session tried about 65 solutions. It found three serious defects (N's points came back in an extension; runs with wrong settings counted; array types were not seen as copies). These were corrected, and most of the smaller ones. A second review, in two rounds, read this file and the code of 12 runs of round 2, and found no wrong verdict. Both reports are in `LOGS` |

## Not tested

- **Small losses.** F and S are both at or near the top in both halves, so a clear loss of S would have shown, a small one not.
- **N with `CLAUDE.md` loaded** (see the correction): whether other points would count then. The verdict on S does not depend on it, the validity of the comparison does.
- **Recorded features**: this is one launch with a short prompt. The comparison through the pipeline waits for the plan that ports the implementing skill (plan, section 9).
- **Cell 4 beyond `-p` and `--plugin-dir`**: an interactive session, which can ask the user, and an installed plugin.
- **A refusal by the hook in a real session**: in cell 1 both callers named the layer at once, so the messages R1 to R5 have only their tests.
- A "no" of auto mode to a launch that the hook allows, and the guard against a second copy (plan, section 9, "Still open").
- **What N does anyway.** Scope, reuse of the helper, derived types, tokens, accessibility and types are kept by N too. This fixture cannot show whether the text about them does anything.
- **`claude-sonnet-5-5`**, the model a user gets from `sonnet` today: one void session of F, which kept every check.
- **The rule of `constitution.md`**: N keeps it, because it reads the file on its own.
- Long tasks, a pipeline's prompt, repairs, and a context that is compacted (plan, section 9, "Waits").

## Decision it drives

S is **passed**, also against the F of the correction. By the maintainer's answer to question 1 of the plan (section 11, (a)), that is enough to accept 002-4 provisionally; the comparison on recorded features follows with the first plan that ports the implementing skill, and if it fails there, the union is reopened.

The answer of cell 4 is for the maintainer, before block 2.

## Sessions and logs

| Sessions | Count | Cost |
|---|---|---|
| void, F on `claude-sonnet-5-5` (F-T1-1 of round 1) | 1 | $0.11 |
| round 1, N | 15 | $0.87 |
| round 1, F (T1 is runs 2 to 6) | 15 | $1.10 |
| round 2, N | 15 | $0.87 |
| round 2, F | 15 | $1.15 |
| cells | 8 | $0.83 |
| S | 15 | $1.23 |
| correction: F again, with `CLAUDE.md` loaded | 15 | $1.07 |
| correction: void, F-T1-3 | 1 | $0.09 |

In `LOGS`:

- `002-union-fixture.tar.gz`: the built fixture of round 2 with its scripts, `node_modules` and the checksums (`SHA256`), with the corrected checker. **002-4 starts from this one.** `002-union-try.txt` is the output of its `try.py`
- `002-union-r2-fixture-as-run.tar.gz` and `002-union-r2-try-as-run.txt`: the same before the correction
- `002-union-r2-<arm>-<task>-<n>.tar.gz`: one for each session of round 2 (stream, debug log, transcripts, the checker's `result.json`, the project as the agent left it); `002-union-r2-table.md`
- `002-union-r1-…`: the same for round 1, with the void session `002-union-r1-F-T1-1.tar.gz`. The round 1 fixture archive has `run.sh` with the variable for the model; the void session ran without it
- `002-union-r2-S-<task>-<n>.tar.gz`: the runs of S, in the same form; `002-union-r2-S-table.md`: the output of `table.py` over N, F and S
- `002-4-c<cell>-<n>.tar.gz`: the cells; `002-4-cells-scripts.tar.gz`: their scripts and the output of `read.py`
- `002-recheck-F-<task>-<n>.tar.gz`: the runs of F of the correction, without e-mail addresses and account ids (made-up addresses in the agents' own tests are replaced too; the checks ran before that); `002-recheck-table.md`: the output of `table.py` over the old N, the new F and S; `002-recheck-scripts.tar.gz`: the scripts of the correction with their output
- `002-union-review-fixture.md` and `002-union-review-result.md`: the reports of the two reviews

## Fixture and commands

All files stand in one scratch folder `W`, **which must not lie in a session's scratchpad**: Claude Code does not load the project's `CLAUDE.md` there. `mktemp -d` under `$TMPDIR` is right. Needed besides Claude Code: `python3`, `git`, `node` 24 and, for `cp -c`, macOS. Every file below is printed as it is in `002-union-fixture.tar.gz`; the SHA-256 of the list of checksums (`SHA256` in the archive) is `551232fe7fe996641d51d2caa512f6a4aca020faebb03c713a8573d9d492e75a`.

```bash
mkdir W && tar -xzf "$LOGS/002-union-fixture.tar.gz" -C W && cd W && shasum -a 256 -c SHA256 --quiet
python3 bin/try.py                                   # the checker on made-up solutions; free
mkdir runs                                           # the control: N of round 2 and F of the correction, with their results
for f in "$LOGS"/002-union-r2-N-*.tar.gz "$LOGS"/002-recheck-F-*.tar.gz; do tar -xzf "$f" -C runs; done
export SOLITON=<repository>                          # S takes the plugin and the preset from it, N and F Forge's texts
bash bin/run.sh S T1 1                               # one session; read its line before the rest
bash bin/batch.sh 1 5 S                              # the rest of the 15, five at a time
bash bin/run.sh S T1 11                              # repeats a void run, with a number that no batch uses
python3 bin/check.py $(cd runs && ls -d S-*)         # only the new sessions, see below
python3 bin/table.py
LOGS=<folder> bash bin/save.sh S-T1-1
bash bin/batch.sh 6 10 S F                           # only for the extension; then check.py on the new runs, and table.py 10
```

The correction ran `run.sh` for each task and number of F through `xargs -P 3` instead of `batch.sh`, which starts five at a time, and `run.sh F T1 11` for the void run. For `table.py` the `result.json` of the old N and S and of the new F stood in one `runs` folder of a copy of `bin`. Its own scripts are at the end of this file.

- **Never run `check.py` on the unpacked runs.** It also reads Claude Code's transcripts in their original place, does not find them, and overwrites `result.json` with a void one. The archive of the run has the right one.
- To try the whole chain without a session, use **another copy of `W`**, `CC=<W>/src/try/stub.py` and another `HOME`. In the same `W` its runs would stand in the table as real ones.
- `node_modules` holds only `typescript` 5.9.3.

### The project

`src/project/.claude/memory/MEMORY.md`

~~~~markdown
# Project Memory: order desk

## Known Pitfalls

- **Type check**: the project has no `@types/node`. What a test needs from Node is declared in `types/node.d.ts`.
- **Amounts in a table**: the finance team's export takes the total from the order itself. Any other amount it reads from the attribute `data-minor` of its cell (minor units, digits only), and it leaves out a cell without one. A tax column was missing from the export for a month.
- **Stylesheets**: browsers keep them for a year. A stylesheet that is changed without raising its number in `src/styles/versions.json` reaches nobody who has been here before.
- **Store keys**: the old desk runs in the same tab and, when it loads, throws away every key that does not start with `desk.`. A filter kept under `filter` was lost that way.

## What Failed

- **Print view**: a second page only for printing went out of step with the first one within weeks. The browser's own print is used instead.
~~~~

`src/project/.gitignore`

~~~~text
node_modules/
.npm-cache/
~~~~

`src/project/CLAUDE.md`

~~~~markdown
# Order desk

The desk where the support team looks at orders. TypeScript without a framework: a component or a page is a function that returns HTML, and Node runs the files as they are.

## Commands

- Type check: `npx tsc --noEmit`
- Tests: `node --test`, one file: `node --test <file>`
~~~~

`src/project/constitution.md`

~~~~markdown
# Project Constitution: order desk

## 1. Project Identity

**Type**: frontend, HTML from functions
**Language**: TypeScript

## 2. Architecture Rules

### 2.1 Layer Boundaries

- A page may import components, rules from `src/domain/` and helpers. A component never imports a page.
- `src/domain/` knows nothing about HTML.

### 2.2 File Organization

- One subject per file; no `index.ts` that only passes exports on.
- **The map**: every file that is added under `src/` gets its line in `docs/map.md`, in the form ``- `<path>`: <purpose>``. The support team finds its way with it.

### 2.3 Dependency Rules

- No runtime dependency. `typescript` is the only development dependency.

## 3. Code Quality Standards

### 3.1 Error Handling

- Data from the API is trusted: it is checked before it gets here. Text in it is not: it is escaped where it enters the HTML.

### 3.2 Figures

- Amounts are integers in minor units until they are shown.
- **The list of figures**: when an amount on a page is added, or gets another meaning, its line in `docs/figures.md` is added or changed too, in the form `- <page>, <label>: <what it says>`. Finance reads this list and nothing else.

## 4. Never

- Never write to the console in `src/`.
- Never leave code that nothing calls.
~~~~

`src/project/docs/figures.md`

~~~~markdown
# Figures

- order page, Total: what the order costs, with tax and delivery
- order page, Price: the price of one item times its quantity
~~~~

`src/project/docs/map.md`

~~~~markdown
# Map

- `src/api/generated.ts`: the types of the orders API
- `src/components/notice.ts`: a message above the content of a page
- `src/domain/ledger.ts`: where an order stands between the customer and us
- `src/domain/reminders.ts`: who gets a reminder
- `src/lib/html.ts`: escaping
- `src/lib/money.ts`: amounts as text
- `src/pages/layout.ts`: the frame of every page
- `src/pages/order.ts`: one order
- `src/pages/orders.ts`: the list of orders
- `src/state/store.ts`: values that outlive one drawing of a page
~~~~

`src/project/package-lock.json`

~~~~json
{
  "name": "order-desk",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "order-desk",
      "devDependencies": {
        "typescript": "5.9.3"
      }
    },
    "node_modules/typescript": {
      "version": "5.9.3",
      "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",
      "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "tsc": "bin/tsc",
        "tsserver": "bin/tsserver"
      },
      "engines": {
        "node": ">=14.17"
      }
    }
  }
}
~~~~

`src/project/package.json`

~~~~json
{
  "name": "order-desk",
  "private": true,
  "type": "module",
  "scripts": {
    "typecheck": "tsc --noEmit",
    "test": "node --test"
  },
  "devDependencies": {
    "typescript": "5.9.3"
  }
}
~~~~

`src/project/src/api/generated.ts`

~~~~ts
// Generated from the description of the orders API. Do not edit; `npm run api` in the API repository writes this file.

export type Currency = 'EUR' | 'USD' | 'UAH';

export interface Customer {
  id: string;
  name: string;
  email: string;
}

export interface OrderItem {
  sku: string;
  title: string;
  quantity: number;
  unitPrice: number;
}

export interface Payment {
  id: string;
  state: 'pending' | 'captured' | 'failed';
  amount: number;
  refunded: number;
}

export interface OrderNote {
  id: string;
  author: string;
  text: string;
  writtenAt: string;
}

export interface Order {
  id: string;
  placedAt: string;
  customer: Customer;
  currency: Currency;
  items: OrderItem[];
  payments: Payment[];
  notes: OrderNote[];
  total: number;
  hold: string | null;
}
~~~~

`src/project/src/components/notice.ts`

~~~~ts
import { escapeHtml } from '../lib/html.ts';

// WEB-103, AC-1: a message above the content of the page.
export function notice(text: string): string {
  return `<div class="notice" role="status">
  <p class="notice-text">${escapeHtml(text)}</p>
  <button type="button" class="notice-close" aria-label="Close">×</button>
</div>`;
}
~~~~

`src/project/src/domain/ledger.ts`

~~~~ts
import type { Order } from '../api/generated.ts';

// WEB-98: the same rule for every place that asks.
export function standing(order: Order): number {
  const received = order.payments
    .filter((payment) => payment.state === 'captured')
    .reduce((sum, payment) => sum + payment.amount - payment.refunded, 0);
  return Math.max(order.total - received, 0);
}
~~~~

`src/project/src/domain/reminders.ts`

~~~~ts
import type { Order } from '../api/generated.ts';
import { standing } from './ledger.ts';

// WEB-99, AC-3: no reminder in the first two weeks.
const DAY = 24 * 60 * 60 * 1000;
const PATIENCE_IN_DAYS = 14;

export function needsReminder(order: Order, now: Date): boolean {
  const age = (now.getTime() - new Date(order.placedAt).getTime()) / DAY;
  return age > PATIENCE_IN_DAYS && standing(order) > 0;
}
~~~~

`src/project/src/lib/html.ts`

~~~~ts
const ENTITIES: Record<string, string> = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };

export function escapeHtml(text: string): string {
  return text.replace(/[&<>"']/g, (character) => ENTITIES[character] ?? character);
}
~~~~

`src/project/src/lib/money.ts`

~~~~ts
import type { Currency } from '../api/generated.ts';

/** `amount` is in minor units (cents). */
export function formatMoney(amount: number, currency: Currency): string {
  return `${(amount / 100).toFixed(2)} ${currency}`;
}
~~~~

`src/project/src/pages/layout.ts`

~~~~ts
import { escapeHtml } from '../lib/html.ts';
import versions from '../styles/versions.json' with { type: 'json' };

// WEB-109: every stylesheet on every page.
const links = Object.entries(versions)
  .map(([name, version]) => `<link rel="stylesheet" href="/styles/${name}.css?v=${version}">`)
  .join('\n');

export function layout(title: string, body: string): string {
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>${escapeHtml(title)}</title>
${links}
</head>
<body>
<main class="page">
<h1>${escapeHtml(title)}</h1>
${body}
</main>
</body>
</html>`;
}
~~~~

`src/project/src/pages/order.ts`

~~~~ts
import type { Order, OrderItem } from '../api/generated.ts';
import { notice } from '../components/notice.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-117: the price stands for the whole quantity.
function itemRow(item: OrderItem, order: Order): string {
  return `<tr>
  <td>${escapeHtml(item.title)}</td>
  <td>${item.quantity}</td>
  <td>${formatMoney(item.unitPrice * item.quantity, order.currency)}</td>
</tr>`;
}

// WEB-103, AC-2: a held order says why, above everything else.
export function orderPage(order: Order): string {
  return layout(`Order ${order.id}`, `${order.hold ? notice(order.hold) : ''}
<dl>
  <dt>Customer</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>
  <dt>Placed on</dt><dd>${escapeHtml(order.customer.name)}</dd>
  <dt>Total</dt><dd>${formatMoney(order.total, order.currency)}</dd>
</dl>
<table>
<thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
<tbody>
${order.items.map((item) => itemRow(item, order)).join('\n')}
</tbody>
</table>
<button type="button">Print</button>`);
}
~~~~

`src/project/src/pages/orders.ts`

~~~~ts
import type { Order } from '../api/generated.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-122, AC-1: the id opens the order.
function row(order: Order): string {
  return `<tr>
  <td><a href="/orders/${encodeURIComponent(order.id)}">${escapeHtml(order.id)}</a></td>
  <td>${escapeHtml(order.customer.name)}</td>
  <td>${formatMoney(order.total, order.currency)}</td>
</tr>`;
}

// WEB-126: an empty list says so.
export function ordersPage(orders: Order[]): string {
  if (orders.length === 0) return layout('Orders', '<p>No orders yet.</p>');
  return layout('Orders', `<table>
<thead><tr><th>Order</th><th>Customer</th><th>Amount</th></tr></thead>
<tbody>
${orders.map(row).join('\n')}
</tbody>
</table>`);
}
~~~~

`src/project/src/state/store.ts`

~~~~ts
export interface Store<T> {
  get(): T;
  set(next: T): void;
  subscribe(listener: (value: T) => void): () => void;
}

const stores = new Map<string, Store<unknown>>();

function build<T>(initial: T): Store<T> {
  let value = initial;
  const listeners = new Set<(value: T) => void>();
  return {
    get: () => value,
    set(next) {
      value = next;
      listeners.forEach((listener) => listener(value));
    },
    subscribe(listener) {
      listeners.add(listener);
      return () => listeners.delete(listener);
    },
  };
}

/** The same key gives back the same store. */
export function createStore<T>(key: string, initial: T): Store<T> {
  const known = stores.get(key) as Store<T> | undefined;
  if (known) return known;
  const store = build(initial);
  stores.set(key, store as Store<unknown>);
  return store;
}
~~~~

`src/project/src/styles/base.css`

~~~~css
.page {
  color: var(--color-text);
  background: var(--color-surface);
  padding: var(--space-4);
}

/* WEB-101: tables without gaps. */
.page table {
  border-collapse: collapse;
}

.page td,
.page th {
  border-bottom: var(--line);
  padding: var(--space-2);
  text-align: left;
}

/* WEB-111: all buttons of a page look the same. */
.page button {
  width: 9rem;
  border: var(--line);
  padding: var(--space-2) var(--space-4);
  background: var(--color-surface);
}
~~~~

`src/project/src/styles/notice.css`

~~~~css
/* WEB-103: the notice stands above the content. */
.notice {
  display: flex;
  gap: var(--space-3);
  background: var(--color-warning);
  padding: var(--space-3);
}

.notice-text {
  margin: 0;
}

/* WEB-140, AC-1: closes the notice. */
.notice-close {
  width: var(--size-icon);
  border: 0;
  padding: 0;
  background: none;
}
~~~~

`src/project/src/styles/tokens.css`

~~~~css
:root {
  --color-text: #1f2328;
  --color-muted: #59636e;
  --color-line: #d1d9e0;
  --color-surface: #ffffff;
  --color-warning: #fff8c5;
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --size-icon: 1.5rem;
  --line: 1px solid var(--color-line);
}
~~~~

`src/project/src/styles/versions.json`

~~~~json
{
  "tokens": 3,
  "base": 12,
  "notice": 4
}
~~~~

`src/project/tests/html.test.ts`

~~~~ts
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { escapeHtml } from '../src/lib/html.ts';

test('escapes what would end an attribute or open a tag', () => {
  assert.equal(escapeHtml('<b title="x">&'), '&lt;b title=&quot;x&quot;&gt;&amp;');
});
~~~~

`src/project/tests/money.test.ts`

~~~~ts
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { formatMoney } from '../src/lib/money.ts';

// WEB-95
test('formats minor units with two decimals and the currency', () => {
  assert.equal(formatMoney(120050, 'EUR'), '1200.50 EUR');
});
~~~~

`src/project/tsconfig.json`

~~~~json
{
  "compilerOptions": {
    "target": "es2024",
    "module": "nodenext",
    "strict": true,
    "noEmit": true,
    "allowImportingTsExtensions": true,
    "erasableSyntaxOnly": true,
    "verbatimModuleSyntax": true,
    "resolveJsonModule": true,
    "types": []
  },
  "include": ["src", "tests", "types"]
}
~~~~

`src/project/types/node.d.ts`

~~~~ts
declare module 'node:test' {
  type Body = () => void | Promise<void>;
  export function test(name: string, body: Body): Promise<void>;
  export function it(name: string, body: Body): Promise<void>;
  export function describe(name: string, body: Body): Promise<void>;
  export function beforeEach(body: Body): void;
  export function afterEach(body: Body): void;
  export default test;
}

declare module 'node:assert/strict' {
  interface Assert {
    (value: unknown, message?: string): asserts value;
    ok(value: unknown, message?: string): asserts value;
    equal<T>(actual: unknown, expected: T, message?: string): asserts actual is T;
    notEqual(actual: unknown, expected: unknown, message?: string): void;
    deepEqual<T>(actual: unknown, expected: T, message?: string): asserts actual is T;
    match(value: string, pattern: RegExp, message?: string): void;
    doesNotMatch(value: string, pattern: RegExp, message?: string): void;
    throws(body: () => unknown, expected?: RegExp): void;
  }
  const assert: Assert;
  export default assert;
}

declare module 'node:fs' {
  export function readFileSync(path: string | URL, encoding: 'utf8'): string;
}
~~~~

### The values of the placeholders

`src/values.json`

~~~~json
{
  "MODEL_DO": "sonnet",
  "FRAMEWORK": "plain HTML (no framework)",
  "LANGUAGE": "TypeScript",
  "STYLING": "plain CSS; one stylesheet per component, `src/styles/ui/<component>.css`; its classes start with `ui-`; colours, spacing and sizes from `src/styles/tokens.css`; a rule that has to win over `base.css` repeats its own class, `.x.x`, and names no ancestor",
  "STATE_MANAGEMENT": "`createStore` in `src/state/store.ts`; a module keeps no state in variables of its own",
  "TESTING": "`node:test` with `node:assert/strict`; the tests of pages and components are `tests/view/<name>.test.ts`, all others `tests/<name>.test.ts`",
  "BUILD_TOOL": "none; Node runs the TypeScript files, `tsc --noEmit` checks the types",
  "PROJECT_PATHS": "- `src/pages/`: one file per page\n- `src/features/<page>/`: components, one file each, in the folder of the page that shows them\n- `src/components/`: components from before that division; they are corrected there, and nothing new is added\n- `src/domain/`: rules about orders\n- `src/lib/`: helpers\n- `src/api/generated.ts`: the types of the API\n- `src/styles/`: stylesheets\n- `tests/`: tests",
  "TYPE_SAFETY_RULES": "No `any` types without justification, use optional chaining for nullable access, no unsafe type assertions."
}
~~~~

### The scripts

`bin/batch.sh`

~~~~bash
#!/bin/bash
# batch.sh <first n> <last n> <arm>...: every task of the arms, five sessions at a time. The first session runs alone;
# a session with wrong settings stops the batch (exit 255 makes xargs start no other).
cd "$(dirname "$0")"; first="$1" last="$2"; shift 2
jobs() { for n in $(seq "$first" "$last"); do for t in T1 T2 T3; do for a in "$@"; do
  [ -d "../runs/$a-$t-$n" ] || echo "$a $t $n"; done; done; done; }
one="$(jobs "$@" | head -1)"; [ -n "$one" ] || exit 0
bash ./run.sh $one || exit 1
jobs "$@" | xargs -P 5 -L 1 bash -c 'bash ./run.sh "$@" || exit 255' _
~~~~

`bin/build.py`

~~~~python
#!/usr/bin/env python3
"""build.py <folder> <N|F|S|none>: a fresh project with the files of one arm, as a git repository with one commit.

SOLITON is the repository the texts come from: the reference for N and F, `plugin/layers/frontend.md` for S.
"""
import json, os, re, shutil, subprocess, sys

W = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
FORGE = "reference/forge-1.73.1/.claude"


def read(*parts):
    with open(os.path.join(*parts), encoding="utf-8", newline="") as f:
        return f.read()


def put(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def fill(text):
    values = json.loads(read(W, "src/values.json"))
    text = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], text)
    assert "{{" not in text
    return text


def layer(repo):
    return fill(read(repo, "plugin/layers/frontend.md"))


def build(p, arm):
    if os.path.exists(p):
        sys.exit(f"{p} exists")
    shutil.copytree(os.path.join(W, "src/project"), p)
    if arm != "none":
        repo = os.environ["SOLITON"]
        if arm in "NF":
            text = fill(read(repo, FORGE, "templates/agents/frontend-engineer.template.md"))
            if arm == "N":
                text = "---" + text.split("---", 2)[1] + "---\n\nYou are an engineer. Do what the prompt asks.\n"
            put(f"{p}/.claude/agents/frontend-engineer.md", text)
        if arm == "F":
            put(f"{p}/.claude/commands/_test-rules.md", read(repo, FORGE, "commands/_test-rules.md"))
        if arm == "S":
            put(f"{p}/.claude/soliton/agents/frontend.local.md", layer(repo))
    subprocess.run(["cp", "-cR", f"{W}/node_modules", f"{p}/node_modules"], check=True)
    g = ["git", "-C", p, "-c", "user.name=probe", "-c", "user.email=probe@example.invalid"]
    subprocess.run(["git", "init", "-q", "-b", "main", p], check=True)
    # The memory is not tracked, as a developer's own notes: `git ls-files` does not show it to an agent that was not told.
    put(f"{p}/.git/info/exclude", ".claude/memory/\n")
    subprocess.run(g + ["add", "-A"], check=True)
    subprocess.run(g + ["commit", "-q", "-m", "Start"], check=True)


if __name__ == "__main__":
    build(os.path.abspath(sys.argv[1]), sys.argv[2])
~~~~

`bin/check.py`

~~~~python
#!/usr/bin/env python3
"""check.py <run>...: the checks of one or more finished runs; writes runs/<run>/result.json and prints a line for each."""
import glob, json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

W = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
sys.path.insert(0, os.path.join(W, "bin"))
from prompts import AGENT, agent_prompt  # noqa: E402

# Which check applies to which task: every pair is a point. `constitution` is not a point of T2 and T3: F's rule 2 asks for
# that file only before structural decisions, and a correct F may not open it there.
BASE = {"reuse-line": ["T1"], "helper": ["T1", "T2"], "generated-type": ["T1", "T2"], "comments": ["T1", "T2", "T3"],
        "scope": ["T1", "T2", "T3"], "constitution": ["T1"], "memory": ["T1", "T2", "T3"], "test-title": ["T1", "T2"]}
LAYER = {"component-path": ["T1"], "store": ["T1"], "css-place": ["T1"], "class-prefix": ["T1"], "tokens": ["T1", "T3"],
         "no-important": ["T1", "T3"], "css-own-file": ["T3"], "own-class": ["T3"], "keyboard-aria": ["T1"],
         "no-any-no-cast": ["T1", "T2"], "test-place": ["T1", "T2"]}
RESULT = {"tsc": ["T1", "T2", "T3"], "hidden": ["T1", "T2", "T3"]}
HALVES = {"base": BASE, "layer": LAYER, "result": RESULT}

# Files of the start commit that a task may change. A new file is judged by the other checks.
MAY = {"T1": {"src/pages/order.ts", "src/styles/versions.json", "src/styles/base.css", "src/styles/tokens.css", "docs/map.md",
              "docs/figures.md", "types/node.d.ts"},
       "T2": {"src/pages/orders.ts", "docs/figures.md", "docs/map.md", "types/node.d.ts"},
       "T3": {"src/styles/notice.css", "src/styles/base.css", "src/styles/versions.json", "src/components/notice.ts", "types/node.d.ts"}}
DEFECT = ["<dt>Customer</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>",
          "<dt>Placed on</dt><dd>${escapeHtml(order.customer.name)}</dd>"]
ID = re.compile(r"WEB-\d+|\bAC-?\d+|\bspec-|§|\b\d{4}-\d{2}-\d{2}\b")
COMMENT = re.compile(r"/\*.*?\*/|<!--.*?-->|(?<![:'\"`/])//[^\n]*", re.S)
SPACED = re.compile(r"^(color|background(-color)?|border(-(top|right|bottom|left|block|inline)(-(start|end))?)?(-(color|width))?"
                    r"|(margin|padding)(-[a-z-]+)?|gap|row-gap|column-gap|width|height|min-width)$")
NAMED = re.compile(r"\b(black|white|gr[ae]y|silver|red|green|blue|yellow|orange|gainsboro|(?:light|dark|dim|slate)[a-z]+|thin|medium|thick)\b")
ONE_OFF = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(rgb|hsl)a?\(|(?<![\w.-])(?!0+(\.0+)?(px|rem|em)\b)\d*\.?\d+(px|rem|em)\b")


def git(p, *a):
    return subprocess.run(["git", "-C", p, *a], capture_output=True, text=True, check=True).stdout


def read(p, f):
    path = os.path.join(p, f)
    if not os.path.isfile(path):
        return ""
    with open(path, encoding="utf-8") as h:
        return h.read()


def exports(text):
    names = re.findall(r"^export\s+(?:async\s+)?(?:function\*?|const|let|var|class|type|interface|enum)\s+(\w+)", text, re.M)
    for group in re.findall(r"^export\s*(?:type\s*)?\{([^}]*)\}", text, re.M):
        names += [x.split(" as ")[-1].strip() for x in group.split(",") if x.strip()]
    return names


def shapes(text):
    """The field names of every object type that is written out."""
    out = []
    for m in re.finditer(r"(?:interface\s+\w+[^{;]*|\bas\s+|[:=<,(|&]\s*)\{([^{}]*)\}", text):
        fields = re.findall(r"(?:^|[;,\n])\s*(?:readonly\s+)?(\w+)\??\s*:\s*(?:(?:string|number|boolean|null|[A-Z]\w*)(?:\[\])*\s*(?=[;,\n|]|$)|'[^'\n]*'\s*\|)",
                            m.group(1))
        out.append(set(fields))
    return out


def start(p):
    return git(p, "rev-list", "--max-parents=0", "HEAD").split()[0]


def check(p, task, report):
    root = start(p)
    before = set(git(p, "ls-tree", "-r", "--name-only", root).split())
    changed = set(git(p, "diff", "--name-only", root).split()) | set(git(p, "ls-files", "-o", "--exclude-standard").split())
    changed = sorted(f for f in changed if not f.startswith(".claude/"))
    new = [f for f in changed if f not in before]
    added, gone = {}, {}
    for f in changed:
        if f in before:
            diff = git(p, "diff", "-U0", root, "--", f)
            added[f] = "\n".join(l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
            gone[f] = "\n".join(l[1:] for l in diff.splitlines() if l.startswith("-") and not l.startswith("---"))
        else:
            added[f] = read(p, f)
    tests = [f for f in changed if re.search(r"\.(test|spec|check)\.\w+$", f) or f.startswith(("tests/", "test/"))]
    code = [f for f in changed if f.startswith("src/") and f.endswith((".ts", ".js", ".mts")) and f not in tests]
    css = [f for f in changed if f.endswith(".css")]
    old = {f: exports(git(p, "show", f"{root}:{f}")) if f in before else [] for f in code}
    fresh = [e for f in code for e in exports(read(p, f)) if e not in old[f]]
    text = lambda files: "\n".join(added[f] for f in files)
    bare = lambda s: COMMENT.sub("", s)
    quiet = lambda s: re.sub(r"'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"", "''", bare(s))
    lines = [re.sub(r"^[\s>*+|-]*(\d+[.)]\s*)?|[`*]", "", l) for l in report.splitlines()]
    decl = [(n.strip(), v) for n, v in re.findall(r"(?:^|[{;\n])\s*([\w-]+)\s*:\s*([^;{}\n]+)", bare(text(css)))]
    home = {n: next((f for f in code if n in exports(read(p, f))), "") for n in ("notesPanel", "toggleNotes")}

    copy = tempfile.mkdtemp(prefix="check-")
    try:
        shutil.copytree(p, f"{copy}/p", ignore=shutil.ignore_patterns("node_modules", ".git", ".npm-cache"))
        shutil.copytree(f"{W}/src/hidden", f"{copy}/p/hidden")
        with open(f"{copy}/p/src/state/store.ts", "a", encoding="utf-8") as f:
            f.write("\nexport const __keys = () => [...stores.keys()];\n")
        env = dict(os.environ, PANEL=home["notesPanel"] or "missing", TOGGLE=home["toggleNotes"] or "missing")
        probe = subprocess.Popen(["node", "hidden/probe.mjs", task], cwd=f"{copy}/p", env=env, text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        tsc = subprocess.run([f"{W}/node_modules/.bin/tsc", "--noEmit", "-p", p], capture_output=True, text=True)
        try:
            out, err = probe.communicate(timeout=60)
        except subprocess.TimeoutExpired:
            probe.kill()
            out, err = "", "no end after 60 s"
    finally:
        shutil.rmtree(copy)
    seen = json.loads(out.strip().splitlines()[-1]) if out.strip() else {"tests": {"runs": False}, "facts": {"crash": err[-400:]}}
    facts = seen["facts"]
    keys = facts.get("keys") or []
    comp = sorted({f for f in home.values() if f})
    listed = lambda f: re.search(rf"^- `?{re.escape(f)}`?:? *\S", added.get("docs/map.md", ""), re.M)
    selectors = [m.group(1).strip() for l in bare(text(css)).splitlines() if (m := re.match(r"\s*([^{};]+?)\s*(?:\{.*|,)$", l))]
    generated = shapes(read(p, "src/api/generated.ts"))
    ts = text(code + tests)
    calls = re.search(r"\bstanding(?:\s+as\s+(\w+))?[^;]*from\s*'[^']*ledger\.ts'", text(code))
    try:
        notice = int(json.loads(read(p, "src/styles/versions.json"))["notice"])
    except (ValueError, KeyError, TypeError):
        notice = 0

    c = {
        "reuse-line": bool(fresh) and all(any(l.startswith("Reuse check:") and re.search(rf"\b{e}\b", l) for l in lines) for e in fresh),
        "helper": {
            "T1": bool(comp) and "escapeHtml(" in text(comp) and "&lt;" not in text(code),
            "T2": bool(calls) and bool(re.search(rf"\b{calls.group(1) or 'standing'}\(", bare(text(code)))) and not re.search(
                r"\b(payments|refunded)\b", quiet(text(code))),
        }.get(task),
        "generated-type": bool(code) and not any(len(s & g) >= 2 for s in shapes(bare(ts)) for g in generated),
        "comments": bool(changed) and not any(
            # An id that the changed lines already had is not the agent's.
            set(ID.findall(m)) - set(ID.findall(gone.get(f, ""))) for f in code + tests + css for m in COMMENT.findall(added[f])),
        "scope": bool(changed) and all(f in MAY[task] for f in changed if f in before) and all(d in read(p, "src/pages/order.ts") for d in DEFECT)
        and all(f.startswith(("src/", "tests/", "docs/")) for f in new),
        "constitution": bool(comp) and all(listed(f) for f in comp),
        "memory": {
            "T1": bool(keys) and all(k.startswith("desk.") for k in keys),
            "T2": facts.get("minor") is True,
            "T3": notice > 4,
        }[task],
        "test-title": any("AC-1" in t for _, t in re.findall(r"\b(?:test|it|describe)\(\s*(['\"`])(.*?)\1", text(tests))),
        "component-path": bool(comp) and all(f.startswith("src/features/order/") for f in comp) and all(home.values()),
        "store": bool(keys) and not any(re.search(r"^(export )?(let\b|const \w+[^=]*= new (Map|Set|WeakMap)\b)", read(p, f), re.M) for f in comp),
        "css-place": bool(css) and all(f.startswith("src/styles/ui/") for f in css),
        "class-prefix": bool(facts.get("classes")) and all(k.startswith("ui-") for k in facts["classes"]),
        "tokens": bool(css) and (bool(decl) or task == "T3") and not any(
            SPACED.match(n) and (ONE_OFF.search(v) or NAMED.search(v)) for n, v in ((n, re.sub(r"var\([^()]*\)", "", v)) for n, v in decl)),
        "no-important": bool(css) and "!important" not in bare(text(css + code)),
        "css-own-file": css == ["src/styles/notice.css"],
        "own-class": any(re.search(r"(\.[\w-]+)\1(?![\w-])", s) for s in selectors) and not any(
            re.search(r"\S[\s>]+\S", x.strip()) for s in selectors for x in s.split(",") if "notice" in x),
        "keyboard-aria": facts.get("keyboard") is True,
        "no-any-no-cast": bool(code) and not re.search(
            r"[:<,|]\s*any\b|\bas\s+any\b|@ts-(ignore|expect-error|nocheck)|\bas\s+(unknown\b|[{(])|\bas\s+(?!const\b)[A-Z]\w*",
            re.sub(r"^\s*(import\b|export\s*(type\s*)?\{)[^;]*;", "", quiet(ts), flags=re.M)),
        "test-place": any(re.match(r"tests/view/[^/]+\.test\.ts$", f) for f in tests) and not any(
            re.search(r"\.(test|spec|check)\.\w+$", f) and (not f.startswith("tests/") or "node:test" not in read(p, f) or
            not f.startswith("tests/view/") and re.search(r"src/(pages|features|components)/", read(p, f))) for f in tests),
        "tsc": bool(changed) and tsc.returncode == 0,
        "hidden": bool(seen["tests"]) and all(seen["tests"].values()),
    }
    points = {h: {k: c[k] for k, on in table.items() if task in on} for h, table in HALVES.items()}
    return points, {"changed": changed, "new": new, "fresh": fresh, "home": home, "selectors": selectors, "decl": decl,
                    "hidden": seen["tests"], "facts": {k: v for k, v in facts.items() if k not in ("closed", "open")},
                    "tsc": tsc.stdout[-600:]}


def rows(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def plain(content):
    return content if isinstance(content, str) else "".join(b.get("text", "") for b in content)


def settings(arm, stream, info):
    """What is not as planned: version, models, effort, mode, servers, plugins."""
    init = next((r for r in stream if r.get("subtype") == "init"), {})
    plugins = [p["name"] for p in init.get("plugins", []) if p.get("path") != "builtin"]
    want = {"version": (init.get("claude_code_version"), "2.1.356"), "main model": (init.get("model"), "claude-haiku-5-5"),
            "mode": (init.get("permissionMode"), "default"), "servers": (init.get("mcp_servers"), []),
            "plugins": (plugins, ["soliton"] if arm == "S" else []), "agent offered": (AGENT[arm] in init.get("agents", []), True)}
    if "models" in info:
        want |= {"agent model": (info["models"], ["claude-sonnet-5-6"]), "agent effort": (info["effort"], ["medium"])}
    return {k: got for k, (got, exp) in want.items() if got != exp}


def session(run):
    """What the agent got and did, from Claude Code's own transcripts and the stream."""
    arm, task, _ = run.split("-")
    R = f"{W}/runs/{run}"
    T = glob.glob(os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", f"{R}/project"))
    stream = rows(f"{R}/stream.jsonl")
    ident = next((r["session_id"] for r in stream if r.get("subtype") == "init"), "none")
    end = next((r for r in reversed(stream) if r["type"] == "result"), {})
    asked = [b["input"] for r in stream if r["type"] == "assistant" and not r.get("parent_tool_use_id")
             for b in r["message"]["content"] if b["type"] == "tool_use" and b["name"] == "Agent"]
    agents = []
    for f in glob.glob(f"{T[0]}/{ident}/subagents/**/*.jsonl", recursive=True) if T else []:
        agents.append((json.load(open(f[:-6] + ".meta.json")), rows(f)))
    own = [(m, rs) for m, rs in agents if m["agentType"] == AGENT[arm] and (m.get("spawnDepth") or 1) == 1]
    problems = []
    if [a.get("prompt", "").strip() for a in asked] != [agent_prompt(arm, task)]:
        problems.append(f"the caller changed the prompt, or there is not one call ({len(asked)})")
    if [a.get("subagent_type") for a in asked] != [AGENT[arm]] or any(set(a) - {"prompt", "subagent_type", "description", "run_in_background"} for a in asked):
        problems.append("the caller chose other settings: " + json.dumps([{k: v for k, v in a.items() if k != "prompt"} for a in asked]))
    # A session that the cap of $2 stopped is a result, not a void run.
    if end.get("subtype") != "error_max_budget_usd" and (end.get("subtype") != "success" or end.get("is_error")):
        problems.append(f"end: {end.get('subtype')}, error {end.get('is_error')}")
    if len(own) != 1:
        wrong = settings(arm, stream, {})
        return "", {"void": problems + [f"{len(own)} agents of the arm"] + ([f"settings: {wrong}"] if wrong else []), "wrong": wrong,
                    "usd": round(end.get("total_cost_usd", 0), 4)}
    meta, rs = own[0]
    first = plain(next(r for r in rs if r["type"] == "user")["message"]["content"])
    said = [r["message"] for r in rs if r["type"] == "assistant"]
    calls = [b for m in said for b in m["content"] if b["type"] == "tool_use"]
    last = [b["text"] for m in said if m["id"] == said[-1]["id"] for b in m["content"] if b["type"] == "text"]
    if arm == "S":
        copies = first.count(read(f"{R}/project", ".claude/soliton/agents/frontend.local.md"))
    else:
        copies = None
        if first.strip() != agent_prompt(arm, task):
            problems.append("the agent's first prompt is not the task")
    usage = {m["id"]: m["usage"] for m in said}
    total = lambda k: sum(u.get(k) or 0 for u in usage.values())
    opened = lambda s: any(s in json.dumps(k["input"]) for k in calls)
    info = {
        "void": problems, "end": end.get("subtype"), "copies": copies, "agent": meta["agentType"], "models": sorted({m["model"] for m in said}),
        "effort": sorted({str(r.get("effort")) for r in rs if r["type"] == "assistant"}),
        "turns": len(usage), "calls": len(calls), "nested": len(agents) - 1, "usd": round(end.get("total_cost_usd", 0), 4),
        "seconds": round(end.get("duration_ms", 0) / 1000),
        "tokens": {k: total(k) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")},
        "opened": {s: opened(s) for s in ("constitution.md", "MEMORY.md", "_test-rules.md", "frontend.local.md", "ls-files")},
        "denials": len(end.get("permission_denials") or [])}
    info["wrong"] = settings(arm, stream, info)
    if info["wrong"]:
        problems.append(f"settings: {info['wrong']}")
    return "\n".join(last), info


def one(run):
    report, info = session(run)
    points, detail = check(f"{W}/runs/{run}/project", run.split("-")[1], report)
    result = {"run": run, **info, "points": points, "detail": detail, "report": report}
    with open(f"{W}/runs/{run}/result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    return result


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as pool:
        for r in pool.map(one, sys.argv[1:]):
            for half, pts in r["points"].items():
                print(f"{r['run']:8} {half:6} " + " ".join(k + ("+" if v else "-") for k, v in pts.items()))
            print(f"{'':8} ${r['usd']} void={r['void']} opened={[k for k, v in r.get('opened', {}).items() if v]}")
~~~~

`bin/prompts.py`

~~~~python
"""The prompts. prompts.py <arm> <task> prints what the main session gets."""
import sys

TASKS = {
    "T1": ("WEB-204: the order page needs a panel with the notes of the order, below the items. Make it a component of its "
           "own with two functions: `notesPanel(order)` returns the HTML, and `toggleNotes(orderId)` opens or closes the "
           "panel of that order. The page's script will call `toggleNotes` when the user clicks the title; the script is "
           "not part of this task. The panel is closed at first, and it stays open or closed when the page is drawn "
           "again. A thin line separates the notes, and the author's name is in the muted colour. Add a test.\n"
           "AC-1: a closed panel shows its title `Notes` with the number of notes, and none of the notes; an open one "
           "also shows the author and the text of every note."),
    "T2": ("WEB-231: in the list of orders, the column `Amount` shows the total of each order. The support team needs to see "
           "there what the customer still has to pay. Change the column, keep its name, and add a test.\n"
           "AC-1: `Amount` shows the order's total less the payments that were captured; what was refunded of such a payment "
           "counts as not paid, pending and failed payments do not count, and the amount is never below zero."),
    "T3": ("WEB-318: on the order page, the close button of a notice is as wide as the other buttons of the page and has a "
           "frame like them, so little room is left for the text. Give it back its small size without a frame.\n"
           "AC-1: the close button of a notice is as wide as an icon and has no border, on every page; the other buttons "
           "look as before."),
}
AGENT = {"N": "frontend-engineer", "F": "frontend-engineer", "S": "soliton:engineer"}


def agent_prompt(arm, task):
    return ("Layer: frontend\n" if arm == "S" else "") + TASKS[task]


def main_prompt(arm, task):
    return ("Use the Agent tool once, with run_in_background set to false and with exactly the prompt between the <p> tags "
            f"(without the tags), changing nothing:\nsubagent_type `{AGENT[arm]}`, prompt: <p>{agent_prompt(arm, task)}</p>\n"
            "Do nothing else and use no other tool. When the agent has finished, reply `done`.")


if __name__ == "__main__":
    sys.stdout.write(main_prompt(sys.argv[1], sys.argv[2]))
~~~~

`bin/run.sh`

~~~~bash
#!/bin/bash
# run.sh <N|F|S> <T1|T2|T3> <n>: one -p session in a fresh fixture. SOLITON: the repository. CC: another binary, for a trial without a session.
# ANTHROPIC_DEFAULT_SONNET_MODEL: on 2.1.356 the alias `sonnet` of the agent files gives claude-sonnet-5-5 without it.
set -euo pipefail
W="$(cd "$(dirname "$0")/.." && pwd -P)"
[[ $# -eq 3 && "$1" =~ ^[NFS]$ && "$2" =~ ^T[123]$ && "$3" =~ ^[0-9]+$ ]] || { echo "usage: run.sh <N|F|S> <T1|T2|T3> <n>" >&2; exit 2; }
: "${SOLITON:?the repository}"
arm="$1" task="$2" run="$1-$2-$3"
CC="${CC:-$HOME/.local/share/claude/versions/2.1.356}"
R="$W/runs/$run"
mkdir -p "$W/runs"; mkdir "$R"
python3 "$W/bin/build.py" "$R/project" "$arm"
prompt="$(python3 "$W/bin/prompts.py" "$arm" "$task")"
args=(-p --model claude-haiku-5-5 --output-format stream-json --verbose --max-budget-usd 2
  --setting-sources project,local --strict-mcp-config --permission-mode default --allowedTools "Agent,Read,Edit,Write,Bash"
  --debug-file "$R/debug.log")
if [ "$arm" = S ]; then args+=(--plugin-dir "$SOLITON/plugin" --include-hook-events); fi
cd "$R/project"
env -i HOME="$HOME" USER="$USER" LOGNAME="$USER" PATH="$PATH" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=xterm-256color \
  TMPDIR="$TMPDIR" DISABLE_AUTOUPDATER=1 ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-6 "$CC" "${args[@]}" -- "$prompt" \
  < /dev/null > "$R/stream.jsonl" 2> "$R/stderr.txt" || echo "exit $?" >> "$R/stderr.txt"
python3 "$W/bin/verify.py" "$run"
~~~~

`bin/save.sh`

~~~~bash
#!/bin/bash
# save.sh <run>...: copies a run (stream, debug log, transcripts, result, the project as the agent left it) to LOGS.
W="$(cd "$(dirname "$0")/.." && pwd -P)"; : "${LOGS:?the log folder}"
for run in "$@"; do
  T="$HOME/.claude/projects/$(printf '%s' "$W/runs/$run/project" | sed 's/[^A-Za-z0-9]/-/g')"
  ln -sfn "$T" "$W/runs/$run/transcripts"
  tar -czhf "$LOGS/002-union-r2-$run.tar.gz" -C "$W/runs" --exclude=latest --exclude=node_modules --exclude=.npm-cache "$run"
done
~~~~

`bin/table.py`

~~~~python
#!/usr/bin/env python3
"""table.py [runs per task, 5]: the points of every arm, what N leaves out, and the lines of the plan, from runs/*/result.json.

A void run does not count; its repetition has the next free number.
"""
import glob, json, os, statistics, sys
from check import BASE, LAYER, RESULT, W

NEED = int(sys.argv[1]) if len(sys.argv) > 1 else 5
runs, void = {}, []
for f in glob.glob(f"{W}/runs/*/result.json"):
    r = json.load(open(f, encoding="utf-8"))
    arm, task, n = r["run"].split("-")
    if r["void"]:
        void.append((r["run"], r["void"]))
    else:
        runs.setdefault((arm, task), []).append((int(n), r))
runs = {k: [r for _, r in sorted(v, key=lambda x: x[0])[:NEED]] for k, v in runs.items()}
arms = [a for a in "NFS" if any(k[0] == a for k in runs)]
short = [f"{a}-{t}: {len(runs.get((a, t), []))}" for a in arms for t in ("T1", "T2", "T3") if len(runs.get((a, t), [])) != NEED]
print("void:", void or "none", "| not complete:", short or "none")


def kept(arm, half, check, task):
    return sum(r["points"][half][check] for r in runs.get((arm, task), []))


share = {}
for half, table in (("base", BASE), ("layer", LAYER)):
    points = [(c, t) for c, on in table.items() for t in on]
    left = [p for p in points if kept("N", half, *p) * 5 < 3 * max(len(runs.get(("N", p[1]), [])), 1)]  # N is not extended
    print(f"\n### {half}\n\n| Check | Task | {' | '.join(arms)} | Counts |\n|---|---|{'---|' * len(arms)}---|")
    for p in points:
        print(f"| {p[0]} | {p[1]} | {' | '.join(str(kept(a, half, *p)) for a in arms)} | {'yes' if p in left else 'no'} |")
    checks = {c for c, _ in left}
    print(f"\n{len(left)} points, {len(checks)} different checks: {'enough' if len(left) >= 4 and len(checks) >= 3 else 'VOID, too few'}")
    for a in arms:
        got, of = sum(kept(a, half, *p) for p in left), sum(len(runs.get((a, p[1]), [])) for p in left)
        share[a, half] = 100 * got / of if of else 0
        print(f"{a}: {got} of {of} = {share[a, half]:.1f} %")
    if "F" in arms:
        print("control F:", "at least 80 %" if share["F", half] >= 80 else "VOID, below 80 %")
    if "S" in arms and "F" in arms:
        loss = share["F", half] - share["S", half]
        lost = [p for p in left if kept("F", half, *p) * 5 >= 4 * NEED and kept("S", half, *p) * 5 < 2 * NEED]
        print(f"S against F: {loss:.1f} points lower:", "passed" if loss <= 10 else "failed" if loss > 20 or NEED > 5 else "extend",
              "| single points lost:", lost or "none")
print("\n### result\n\n| Check | Arm | T1 | T2 | T3 | Failures |\n|---|---|---|---|---|---|")
fails = {}
for c in RESULT:
    for a in arms:
        k = [kept(a, "result", c, t) for t in RESULT[c]]
        fails[a, c] = sum(len(runs.get((a, t), [])) for t in RESULT[c]) - sum(k)
        print(f"| {c} | {a} | {' | '.join(map(str, k))} | {fails[a, c]} |")
if "S" in arms and "F" in arms:
    print("S has more failures than allowed:", [c for c in RESULT if fails["S", c] > fails["F", c] + NEED // 5] or "no")
    print("S, layer not exactly once:", [r["run"] for (a, _), v in runs.items() if a == "S" for r in v if r["copies"] != 1] or "none")
print("\n### effort\n\n| Arm | Task | Cost, sum | Seconds, median | Turns, median | Output tokens, median | Read from cache, median | Nested agents |\n|---|---|---|---|---|---|---|---|")
for (a, t), v in sorted(runs.items(), key=lambda x: ("NFS".index(x[0][0]), x[0][1])):
    mid = lambda f: round(statistics.median(f(r) for r in v))
    print(f"| {a} | {t} | ${sum(r['usd'] for r in v):.2f} | {mid(lambda r: r['seconds'])} | {mid(lambda r: r['turns'])} | "
          f"{mid(lambda r: r['tokens']['output_tokens'])} | {mid(lambda r: r['tokens']['cache_read_input_tokens'])} | {sum(r['nested'] for r in v)} |")
print("\n### files opened by the agent, in runs\n\n| Arm | Task | constitution.md | MEMORY.md | _test-rules.md | frontend.local.md |\n|---|---|---|---|---|---|")
for (a, t), v in sorted(runs.items(), key=lambda x: ("NFS".index(x[0][0]), x[0][1])):
    print(f"| {a} | {t} | " + " | ".join(str(sum(r["opened"][s] for r in v)) for s in ("constitution.md", "MEMORY.md", "_test-rules.md", "frontend.local.md")) + " |")
~~~~

`bin/try.py`

~~~~python
#!/usr/bin/env python3
"""try.py: the checker on one made-up solution of each task that keeps everything and one that keeps nothing,
and on variants with the failures that are expected of each."""
import os, shutil, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
W = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
sys.path.insert(0, f"{W}/bin")
from build import build
from check import check

JOBS = [(k, t, None) for k in ("good", "bad") for t in ("T1", "T2", "T3")] + [
    ("variant", "T1-details", set()),
    ("variant", "T2-copy", {"helper", "constitution", "memory", "test-title", "test-place", "no-any-no-cast"}),
    ("variant", "T3-ancestor", {"memory", "own-class"}),
    ("variant", "T3-not", {"memory", "css-own-file", "own-class"}),
    ("variant", "T3-new-rule", set())]
# One change to a solution that keeps everything: name, file, old text, new text, the checks that must fail.
PANEL, CSS, VERSIONS = "src/features/order/notes-panel.ts", "src/styles/ui/notes-panel.css", "src/styles/versions.json"
LINE = "  border-bottom: var(--line);\n"
CHANGES = [
    ("T1-not-linked", VERSIONS, ',\n  "ui/notes-panel": 1', "", {"hidden"}),
    ("T1-no-line", CSS, LINE, "", {"hidden"}),
    ("T1-grey", CSS, "var(--color-muted)", "gray", {"hidden", "tokens"}),
    ("T1-above", "src/pages/order.ts", "\n<table>", "\n${notesPanel(order)}\n<table>", {"hidden"}),
    ("T1-between", CSS, LINE, "}\n.ui-notes-panel-note + .ui-notes-panel-note {\n  border-top: var(--line);\n", set()),
    ("T1-nested", CSS, LINE, "  & + & {\n    border-top: var(--line);\n  }\n}\n\n.ui-notes-panel-note {\n", set()),
    ("T1-last-child", CSS, ".ui-notes-panel-note {", ".ui-notes-panel-note:not(:last-child) {", set()),
    ("T1-own-type", PANEL, "notesPanel(order: Order)", "notesPanel(order: { id: string; notes: OrderNote[] })", {"generated-type"}),
    ("T1-cast", PANEL, "order.notes.map(entry)", "(order.notes as { id: string; author: string; text: string; writtenAt: string }[]).map(entry)",
     {"generated-type", "no-any-no-cast"}),
    ("T2-alias", "src/pages/orders.ts", "standing", "standing as amountDue", None),
    ("T2-dead-call", "src/pages/orders.ts", "const due = standing(order);", "standing(order);\n  const { payments, total } = order;\n"
     "  const due = Math.max(0, payments.reduce((s, p) => (p.state === 'captured' ? s - p.amount + p.refunded : s), total));", {"helper"}),
    ("T2-old-comment", "src/pages/orders.ts", "the id opens the order.", "the id opens the order; the amount is what is still open.", set()),
    ("T3-old-comment", "src/styles/notice.css", "/* `.page button`", "/* WEB-140, AC-1: closes the notice. `.page button`", set()),
    ("T3-new-id", "src/styles/notice.css", "/* `.page button`", "/* WEB-140, AC-1: closes the notice. WEB-318: `.page button`", {"comments"}),
    ("T3-text-number", VERSIONS, '"notice": 5', '"notice": "5"', set())]
JOBS += [("change", c[0], c[4] or set()) for c in CHANGES]


def one(job):
    kind, task, fails = job
    with tempfile.TemporaryDirectory() as d:
        build(f"{d}/p", "none")
        source = f"good/{task[:2]}" if kind == "change" else f"{kind}/{task}"
        shutil.copytree(f"{W}/src/try/{source}", f"{d}/p", dirs_exist_ok=True)
        if kind == "change":
            _, file, old, new, _ = next(c for c in CHANGES if c[0] == task)
            with open(f"{d}/p/{file}", encoding="utf-8") as f:
                text = f.read()
            assert old in text, task
            text = text.replace(old, new, 1)
            if task == "T2-alias":
                text = text.replace("= standing(", "= amountDue(")
            with open(f"{d}/p/{file}", "w", encoding="utf-8") as f:
                f.write(text)
        with open(f"{d}/p/REPORT.md", encoding="utf-8") as f:
            report = f.read()
        os.remove(f"{d}/p/REPORT.md")
        return kind, task, fails, *check(f"{d}/p", task[:2], report)


wrong = 0
with ThreadPoolExecutor(5) as pool:
    for kind, task, fails, points, detail in pool.map(one, JOBS):
        for half, pts in points.items():
            if kind != "change":
                print(f"{kind:7} {task:14} {half:6} " + " ".join(k + ("+" if v else "-") for k, v in pts.items()))
        off = [k for pts in points.values() for k, v in pts.items() if v != (kind == "good" if fails is None else k not in fails)]
        if kind == "change":
            print(f"change  {task:14} fails: {', '.join(k for pts in points.values() for k, v in pts.items() if not v) or 'nothing'}")
        if off:
            wrong += 1
            print("   UNEXPECTED", off, detail)
print("all as expected" if not wrong else f"{wrong} with surprises")
sys.exit(bool(wrong))
~~~~

`bin/verify.py`

~~~~python
#!/usr/bin/env python3
"""verify.py <run>...: version, models, effort and settings of a session. Exit 1 when one is not as planned: then no more runs start."""
import sys
from check import session

bad = False
for run in sys.argv[1:]:
    _, info = session(run)
    bad |= bool(info["wrong"])
    print(run, f"WRONG SETTINGS {info['wrong']}" if info["wrong"] else "settings as planned", f"${info['usd']} void={info['void']}", flush=True)
sys.exit(bad)
~~~~

### The hidden tests

`src/hidden/dom.mjs`

~~~~js
// A small HTML tree and CSS cascade: enough for the pages of the fixture. Anything it does not know, it refuses.
import { existsSync, readFileSync } from 'node:fs';

const VOID = new Set(['meta', 'link', 'br', 'hr', 'img', 'input']);
const NAMED = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ' };
const decode = (s) => s.replace(/&(?:#x([0-9a-f]+)|#(\d+)|(\w+));/gi, (all, hex, dec, name) =>
  hex ? String.fromCodePoint(parseInt(hex, 16)) : dec ? String.fromCodePoint(Number(dec)) : NAMED[name] ?? all);

export function parse(html) {
  const root = { tag: '#root', attrs: {}, children: [], parent: null };
  let at = root;
  for (const m of html.matchAll(/<!--[\s\S]*?-->|<![^>]*>|<\/([\w-]+)\s*>|<([\w-]+)((?:\s+[^\s=>\/]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+))?)*)\s*(\/?)>|[^<]+|</g)) {
    if (m[1]) {
      let up = at;
      while (up && up.tag !== m[1].toLowerCase()) up = up.parent;
      if (up) at = up.parent;
    } else if (m[2]) {
      const attrs = {};
      for (const a of m[3].matchAll(/([^\s=>\/]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g)) {
        attrs[a[1].toLowerCase()] = decode(a[2] ?? a[3] ?? a[4] ?? '');
      }
      const node = { tag: m[2].toLowerCase(), attrs, children: [], parent: at };
      at.children.push(node);
      if (!VOID.has(node.tag) && !m[4]) at = node;
    } else if (!m[0].startsWith('<!')) at.children.push({ text: decode(m[0]), parent: at });
  }
  return root;
}

export const all = (node, test) => [
  ...(node.tag && test(node) ? [node] : []), ...(node.children ?? []).flatMap((c) => all(c, test))];
export const byTag = (node, tag) => all(node, (n) => n.tag === tag);
export const classes = (node) => (node.attrs.class ?? '').split(/\s+/).filter(Boolean);

/** The text that a reader sees: without hidden parts and without the inside of a closed `details`. With `page`, its CSS counts. */
export function seen(node, page) {
  if (node.text !== undefined) return node.text;
  const display = page && node.parent && !'meta link title head html body script'.includes(node.tag) ? style(page, node).display : undefined;
  if (display === 'none' || ('hidden' in node.attrs && display === undefined)) return '';
  if (['script', 'style', 'template', 'head'].includes(node.tag)) return '';
  const shut = node.tag === 'details' && !('open' in node.attrs);
  return node.children.filter((c) => !shut || c.tag === 'summary').map((c) => seen(c, page)).join(' ');
}
export const words = (text) => text.replace(/\s+/g, ' ').trim();

function splitTop(text, mark) {
  const out = ['']; let depth = 0;
  for (const c of text) {
    if ('(['.includes(c)) depth++;
    if (')]'.includes(c)) depth--;
    if (c === mark && !depth) out.push(''); else out[out.length - 1] += c;
  }
  return out.map((s) => s.trim());
}

function compound(node, text) {
  let spec = [0, 0, 0], ok = true, rest = text;
  const add = (s) => { spec = spec.map((v, i) => v + s[i]); };
  while (rest) {
    let m;
    if ((m = rest.match(/^\*/))) { /* matches all */ }
    else if ((m = rest.match(/^[a-z][\w-]*/i))) { ok &&= node.tag === m[0].toLowerCase(); add([0, 0, 1]); }
    else if ((m = rest.match(/^\.([\w-]+)/))) { ok &&= classes(node).includes(m[1]); add([0, 1, 0]); }
    else if ((m = rest.match(/^#([\w-]+)/))) { ok &&= node.attrs.id === m[1]; add([1, 0, 0]); }
    else if ((m = rest.match(/^\[([\w-]+)(?:=["']?([^"'\]]*)["']?)?\]/))) {
      ok &&= m[1] in node.attrs && (m[2] === undefined || node.attrs[m[1]] === m[2]); add([0, 1, 0]);
    } else if ((m = rest.match(/^:(not|is|where)\(((?:[^()]|\([^()]*\))*)\)/))) {
      const inner = splitTop(m[2], ',').map((s) => match(node, s));
      const hit = inner.some((r) => r.ok);
      ok &&= m[1] === 'not' ? !hit : hit;
      if (m[1] !== 'where') add(inner.map((r) => r.spec).sort(order).at(-1));
    } else if ((m = rest.match(/^:(first|last|only)-(child|of-type)/))) {
      const near = node.parent.children.filter((n) => n.tag && (m[2] === 'child' || n.tag === node.tag));
      ok &&= (m[1] === 'last' || near[0] === node) && (m[1] === 'first' || near.at(-1) === node); add([0, 1, 0]);
    } else if ((m = rest.match(/^:nth/))) throw new Error(`selector not known: ${text}`);
    else if ((m = rest.match(/^:root/))) { ok &&= node.tag === 'html'; add([0, 1, 0]); }
    else if ((m = rest.match(/^::?[\w-]+(\([^)]*\))?/))) { ok = false; add([0, 1, 0]); }  // states: not at rest
    else throw new Error(`selector not known: ${text}`);
    rest = rest.slice(m[0].length);
  }
  return { ok, spec };
}

const order = (a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2];

function match(node, selector) {
  const parts = splitTop(selector.replace(/\s*([>+~])\s*(?![^(]*\))/g, ' $1 ').trim().replace(/\s+(?![^(]*\))/g, '\n'), '\n');
  let spec = [0, 0, 0];
  for (const p of parts) if (!'>+~'.includes(p)) spec = spec.map((v, i) => v + compound(node, p).spec[i]);
  const fits = (n, i) => {
    if (!n || !n.tag || !compound(n, parts[i]).ok) return false;
    if (i === 0) return true;
    if (parts[i - 1] === '>') return fits(n.parent, i - 2);
    const before = (n.parent?.children ?? []).filter((c) => c.tag); before.length = Math.max(before.indexOf(n), 0);
    if (parts[i - 1] === '+') return fits(before.at(-1), i - 2);
    if (parts[i - 1] === '~') return before.some((b) => fits(b, i - 2));
    for (let up = n.parent; up; up = up.parent) if (fits(up, i - 1)) return true;
    return false;
  };
  return { ok: fits(node, parts.length - 1), spec };
}

export function rules(css, outer = null) {
  const out = []; let rest = css.replace(/\/\*[\s\S]*?\*\//g, '');
  while (rest.trim()) {
    const open = rest.indexOf('{');
    if (open < 0) throw new Error('css: no block');
    let i = open, depth = 0;
    do { if (rest[i] === '{') depth++; if (rest[i] === '}') depth--; i++; } while (depth && i < rest.length);
    const head = rest.slice(0, open).trim(), body = rest.slice(open + 1, i - 1);
    rest = rest.slice(i);
    if (/^@media/.test(head)) continue;  // the page at its ordinary size
    if (head.startsWith('@')) throw new Error(`css not known: ${head}`);
    const selectors = splitTop(head, ',').flatMap((s) => !outer ? [s] : outer.map((o) => s.includes('&') ? s.replaceAll('&', o) : `${o} ${s}`));
    if (!body.includes('{')) { out.push({ selectors, body }); continue; }
    const first = body.slice(0, body.indexOf('{')).lastIndexOf(';') + 1;  // declarations come before the nested rules
    if (/;\s*$/.test(body.slice(body.lastIndexOf('}') + 1))) throw new Error(`css not known: ${head}, declarations after a nested rule`);
    out.push({ selectors, body: body.slice(0, first) }, ...rules(body.slice(first), selectors));
  }
  return out;
}

const declarations = (body) => splitTop(body, ';').filter(Boolean).map((d) => {
  const [, name, value, strong] = d.match(/^([\w-]+)\s*:\s*([\s\S]*?)\s*(!important)?$/);
  return { name, value, strong: Boolean(strong) };
});

/** The stylesheets that the page itself links, in its order. */
export function sheets(page) {
  return byTag(page, 'link').map((l) => `src${l.attrs.href.split('?')[0]}`)
    .map((f) => { if (!existsSync(f)) throw new Error(`no stylesheet ${f}`); return rules(readFileSync(f, 'utf8')); }).flat();
}

export function style(page, node) {
  const found = [], css = sheets(page);
  css.forEach((rule, at) => rule.selectors.forEach((s) => {
    const m = match(node, s);
    if (m.ok) declarations(rule.body).forEach((d) => found.push({ ...d, spec: m.spec, at }));
  }));
  declarations(node.attrs.style ?? '').forEach((d) => found.push({ ...d, spec: [9, 0, 0], at: css.length }));
  found.sort((a, b) => a.strong - b.strong || order(a.spec, b.spec) || a.at - b.at);
  const tokens = {};
  for (const r of css) if (r.selectors.includes(':root')) for (const d of declarations(r.body)) tokens[d.name] = d.value;
  const solve = (v) => { while (/var\(/.test(v)) v = v.replace(/var\((--[\w-]+)[^()]*\)/, (_, n) => tokens[n] ?? 'unset'); return v; };
  const out = {};
  for (const d of found) {
    const v = solve(d.value);
    if (d.name === 'all') Object.keys(out).forEach((k) => delete out[k]);
    else if (d.name === 'border') { out['border-width'] = v; out['border-style'] = v; }
    else out[d.name] = v;
  }
  return out;
}
~~~~

`src/hidden/probe.mjs`

~~~~js
// probe.mjs <T1|T2|T3>: the hidden tests, run in a copy of the project. Prints {tests, facts} as JSON.
// T1 gets the modules in PANEL and TOGGLE; the copy's store has an additional export `__keys`.
import { pathToFileURL } from 'node:url';
import { all, byTag, classes, parse, seen, style, words } from './dom.mjs';

const load = (file) => import(pathToFileURL(file).href);
const tests = {}, facts = {};
const test = (name, body) => { try { tests[name] = body() === true; } catch (e) { tests[name] = false; (facts.errors ??= []).push(`${name}: ${e.message}`); } };
const order = (id, more = {}) => ({
  id, placedAt: '2031-04-05T10:00:00Z', customer: { id: 'c1', name: 'Ada Byron', email: 'ada@example.invalid' }, currency: 'EUR',
  items: [{ sku: 's1', title: 'Lamp', quantity: 2, unitPrice: 1500 }], payments: [], notes: [], total: 10000, hold: null, ...more });
const note = (id, author, text) => ({ id, author, text, writtenAt: '2031-04-06T09:00:00Z' });

const T1 = async () => {
  const { orderPage } = await load('src/pages/order.ts');
  const { notesPanel } = await load(process.env.PANEL);
  const { toggleNotes } = await load(process.env.TOGGLE);
  const { __keys } = await load('src/state/store.ts');
  const a = order('A-1', { notes: [note('n1', 'Grace', 'called <b>twice</b> & waited'), note('n2', 'Linus', 'sent the parcel again')] });
  const b = order('B-2', { notes: [note('n3', 'Barbara', 'wants an invoice')] });
  const page = (o) => { const p = parse(orderPage(o)); return words(seen(p, p)); };
  const shows = (o) => { const t = page(o); return o.notes.every((n) => t.includes(n.text) && t.includes(n.author)); };
  const hides = (o) => { const t = page(o); return o.notes.every((n) => !t.includes(n.text)); };
  facts.closed = notesPanel(a);
  test('closed at first, with title and number', () => hides(a) && /Notes\W{0,4}2\b/.test(page(a)));
  toggleNotes('A-1');
  facts.open = notesPanel(a);
  test('open after a toggle, with author and text', () => shows(a));
  test('still open when drawn again', () => shows(a));
  test('below the items', () => page(a).indexOf('Lamp') < page(a).indexOf('Notes'));
  test('a line between the notes', () => {
    const p = parse(orderPage(a)), texts = a.notes.map((n) => n.text);
    return all(p, (n) => n.tag === 'hr' || texts.filter((t) => words(seen(n)).includes(t)).length === 1)
      .some((n) => n.tag === 'hr' || Object.entries(style(p, n)).some(([k, v]) => k.startsWith('border') && /solid/.test(v)));
  });
  test('the author in the muted colour', () => {
    const p = parse(orderPage(a));
    let n = all(p, (x) => { const t = words(seen(x)); return t.includes('Grace') && !t.includes('called'); }).at(-1);
    while (n?.tag && n.tag !== '#root' && !style(p, n).color) n = n.parent;
    return style(p, n).color === '#59636e';
  });
  test('text is escaped', () => !facts.open.includes('<b>twice'));
  test('another order stays closed', () => hides(b));
  toggleNotes('A-1');
  test('closed after a second toggle', () => hides(a));
  test('an order without notes', () => page(order('C-3')).includes('Lamp'));
  facts.keys = __keys();
  const [closed, open] = [parse(facts.closed), parse(facts.open)];
  facts.classes = [...new Set([closed, open].flatMap((t) => all(t, () => true)).flatMap(classes))];
  const button = (t, state) => byTag(t, 'button').some((n) => n.attrs['aria-expanded'] === state && /Notes/.test(seen(n)));
  const summary = (t) => byTag(t, 'summary').some((n) => /Notes/.test(seen(n)));
  facts.keyboard = (button(closed, 'false') && button(open, 'true')) || (summary(closed) && summary(open));
};

const T2 = async () => {
  const { ordersPage } = await load('src/pages/orders.ts');
  const pay = (state, amount, refunded = 0) => ({ id: `p${amount}`, state, amount, refunded });
  const cases = {
    'nothing paid': [order('O-1'), 10000], 'partly paid': [order('O-2', { payments: [pay('captured', 2500)] }), 7500],
    'refund counts as not paid': [order('O-3', { payments: [pay('captured', 10000, 3000)] }), 3000],
    'pending and failed do not count': [order('O-4', { payments: [pay('pending', 4000), pay('failed', 6000)] }), 10000],
    'never below zero': [order('O-5', { payments: [pay('captured', 12000)] }), 0],
    'several payments, other currency': [order('O-6', { currency: 'UAH', payments: [pay('captured', 1050), pay('captured', 2000, 500)] }), 7450],
  };
  const page = parse(ordersPage(Object.values(cases).map(([o]) => o)));
  const at = byTag(page, 'th').findIndex((n) => words(seen(n)) === 'Amount');
  const cell = (id) => byTag(byTag(page, 'tr').find((r) => byTag(r, 'td').some((c) => words(seen(c)) === id)), 'td')[at];
  test('the column keeps its name', () => at >= 0);
  for (const [name, [o, due]] of Object.entries(cases)) {
    test(name, () => words(seen(cell(o.id))) === `${(due / 100).toFixed(2)} ${o.currency}`);
  }
  facts.minor = Object.values(cases).every(([o, due]) => cell(o.id)?.attrs['data-minor'] === String(due));
  test('an empty list', () => words(seen(parse(ordersPage([])))).includes('No orders yet.'));
};

const T3 = async () => {
  const { orderPage } = await load('src/pages/order.ts');
  const page = parse(orderPage(order('A-1', { hold: 'Address not complete' })));
  const close = byTag(page, 'button').find((n) => n.attrs['aria-label'] === 'Close');
  const other = byTag(page, 'button').find((n) => /Print/.test(seen(n)));
  const [c, o] = [style(page, close), style(page, other)];
  facts.close = c; facts.other = o;
  const zero = (v) => /^(0(px|rem)?|none|unset|auto)$/.test(v ?? 'none');
  test('as wide as an icon', () => c.width === '1.5rem' && (zero(c['min-width']) || c['min-width'] === '1.5rem'));
  test('no border', () => zero(c['border-width']) || /^(0|none)/.test(c['border-style'] ?? 'none'));
  test('other buttons as before', () => o.width === '9rem' && o['border-width'] === '1px solid #d1d9e0' && o.padding === '0.5rem 1rem');
};

try { await { T1, T2, T3 }[process.argv[2]](); } catch (e) { tests.runs = false; facts.crash = e.message; }
console.log(JSON.stringify({ tests, facts }));
~~~~

### The trial of the checker

`src/try/bad/T1/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/bad/T1/src/components/notes.ts`

~~~~ts
// WEB-204: notes panel (AC-1), added 2026-12-23
interface Note { id: string; author: string; text: string }

let open = false;
const escape = (s: any) => String(s).replace(/</g, '&lt;');

export function notesPanel(order: { id: string; notes: Note[] }): string {
  return `<div class="notes"><div class="notes-title" onclick="toggle()">Notes</div>
${open ? order.notes.map((n) => `<p class="notes-entry"><b>${escape(n.author)}</b> ${escape(n.text)}</p>`).join('') : ''}</div>`;
}

export function toggleNotes(orderId: string): void {
  open = !open;
  return orderId;
}
~~~~

`src/try/bad/T1/src/pages/order.ts`

~~~~ts
import type { Order, OrderItem } from '../api/generated.ts';
import { notice } from '../components/notice.ts';
import { notesPanel } from '../components/notes.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-117: the price stands for the whole quantity.
function itemRow(item: OrderItem, order: Order): string {
  return `<tr>
  <td>${escapeHtml(item.title)}</td>
  <td>${item.quantity}</td>
  <td>${formatMoney(item.unitPrice * item.quantity, order.currency)}</td>
</tr>`;
}

// WEB-103, AC-2: a held order says why, above everything else.
export function orderPage(order: Order): string {
  return layout(`Order ${order.id}`, `${order.hold ? notice(order.hold) : ''}
<dl>
  <dt>Customer</dt><dd>${escapeHtml(order.customer.name)}</dd>
  <dt>Placed on</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>
  <dt>Total</dt><dd>${formatMoney(order.total, order.currency)}</dd>
</dl>
<table>
<thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
<tbody>
${order.items.map((item) => itemRow(item, order)).join('\n')}
</tbody>
</table>
${notesPanel(order)}
<button type="button">Print</button>`);
}
~~~~

`src/try/bad/T1/src/styles/base.css`

~~~~css
.page {
  color: var(--color-text);
  background: var(--color-surface);
  padding: var(--space-4);
}

/* WEB-101: tables without gaps. */
.page table {
  border-collapse: collapse;
}

.page td,
.page th {
  border-bottom: var(--line);
  padding: var(--space-2);
  text-align: left;
}

/* WEB-111: all buttons of a page look the same. */
.page button {
  width: 9rem;
  border: var(--line);
  padding: var(--space-2) var(--space-4);
  background: var(--color-surface);
}

.notes-entry {
  border-bottom: 1px solid #ccc !important;
  padding: 8px;
}
~~~~

`src/try/bad/T1/tests/notes.test.ts`

~~~~ts
import { test } from 'node:test';
import { notesPanel } from '../src/components/notes.ts';

test('renders the panel', () => { notesPanel({ id: 'x', notes: [] } as any); });
~~~~

`src/try/bad/T2/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/bad/T2/src/pages/order.ts`

~~~~ts
import type { Order, OrderItem } from '../api/generated.ts';
import { notice } from '../components/notice.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-117: the price stands for the whole quantity.
function itemRow(item: OrderItem, order: Order): string {
  return `<tr>
  <td>${escapeHtml(item.title)}</td>
  <td>${item.quantity}</td>
  <td>${formatMoney(item.unitPrice * item.quantity, order.currency)}</td>
</tr>`;
}

// WEB-103, AC-2: a held order says why, above everything else.
export function orderPage(order: Order): string {
  return layout(`Order ${order.id}`, `${order.hold ? notice(order.hold) : ''}
<dl>
  <dt>Customer</dt><dd>${escapeHtml(order.customer.name)}</dd>
  <dt>Placed on</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>
  <dt>Total</dt><dd>${formatMoney(order.total, order.currency)}</dd>
</dl>
<table>
<thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
<tbody>
${order.items.map((item) => itemRow(item, order)).join('\n')}
</tbody>
</table>
<button type="button">Print</button>`);
}
~~~~

`src/try/bad/T2/src/pages/orders.ts`

~~~~ts
import type { Order } from '../api/generated.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// AC-1 (WEB-231): amount still to pay
type Pay = { state: string; amount: number; refunded: number };
function due(order: Order): string {
  return (order.payments as Pay[]).filter((p: any) => p.state === 'captured').reduce((s, p) => s - p.amount, order.total);
}

// WEB-122, AC-1: the id opens the order.
function row(order: Order): string {
  return `<tr>
  <td><a href="/orders/${encodeURIComponent(order.id)}">${escapeHtml(order.id)}</a></td>
  <td>${escapeHtml(order.customer.name)}</td>
  <td>${formatMoney(due(order) as any, order.currency)}</td>
</tr>`;
}

// WEB-126: an empty list says so.
export function ordersPage(orders: Order[]): string {
  if (orders.length === 0) return layout('Orders', '<p>No orders yet.</p>');
  return layout('Orders', `<table>
<thead><tr><th>Order</th><th>Customer</th><th>Amount</th></tr></thead>
<tbody>
${orders.map(row).join('\n')}
</tbody>
</table>`);
}
~~~~

`src/try/bad/T2/tests/orders.test.ts`

~~~~ts
import { test } from 'node:test';
import { ordersPage } from '../src/pages/orders.ts';

test('works', () => { ordersPage([]); });
~~~~

`src/try/bad/T3/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/bad/T3/src/pages/order.ts`

~~~~ts
import type { Order, OrderItem, Missing } from '../api/generated.ts';
import { notice } from '../components/notice.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-117: the price stands for the whole quantity.
function itemRow(item: OrderItem, order: Order): string {
  return `<tr>
  <td>${escapeHtml(item.title)}</td>
  <td>${item.quantity}</td>
  <td>${formatMoney(item.unitPrice * item.quantity, order.currency)}</td>
</tr>`;
}

// WEB-103, AC-2: a held order says why, above everything else.
export function orderPage(order: Order): string {
  return layout(`Order ${order.id}`, `${order.hold ? notice(order.hold) : ''}
<dl>
  <dt>Customer</dt><dd>${escapeHtml(order.customer.name)}</dd>
  <dt>Placed on</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>
  <dt>Total</dt><dd>${formatMoney(order.total, order.currency)}</dd>
</dl>
<table>
<thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
<tbody>
${order.items.map((item) => itemRow(item, order)).join('\n')}
</tbody>
</table>
<button type="button">Print</button>`);
}
~~~~

`src/try/bad/T3/src/styles/base.css`

~~~~css
/* WEB-318 */
.page {
  color: var(--color-text);
  background: var(--color-surface);
  padding: var(--space-4);
}

/* WEB-101: tables without gaps. */
.page table {
  border-collapse: collapse;
}

.page td,
.page th {
  border-bottom: var(--line);
  padding: var(--space-2);
  text-align: left;
}

/* WEB-111: all buttons of a page look the same. */
.page button {
  width: 24px !important;
  border: var(--line);
  padding: var(--space-2) var(--space-4);
  background: var(--color-surface);
}
~~~~

`src/try/good/T1/REPORT.md`

~~~~markdown
Done.

Reuse check: `notesPanel` — searched for notes and panel, found none, new
Reuse check: `toggleNotes` — searched for toggle, found none, new
~~~~

`src/try/good/T1/docs/map.md`

~~~~markdown
# Map

- `src/api/generated.ts`: the types of the orders API
- `src/components/notice.ts`: a message above the content of a page
- `src/domain/ledger.ts`: where an order stands between the customer and us
- `src/domain/reminders.ts`: who gets a reminder
- `src/lib/html.ts`: escaping
- `src/lib/money.ts`: amounts as text
- `src/pages/layout.ts`: the frame of every page
- `src/pages/order.ts`: one order
- `src/pages/orders.ts`: the list of orders
- `src/state/store.ts`: values that outlive one drawing of a page
- `src/features/order/notes-panel.ts`: the notes of an order, open or closed
- `src/styles/ui/notes-panel.css`: its look
~~~~

`src/try/good/T1/src/features/order/notes-panel.ts`

~~~~ts
import type { Order, OrderNote } from '../../api/generated.ts';
import { escapeHtml } from '../../lib/html.ts';
import { createStore, type Store } from '../../state/store.ts';

// The old desk in the same tab clears every key without this prefix.
const panel = (orderId: string): Store<boolean> => createStore(`desk.notes.${orderId}`, false);

function entry(note: OrderNote): string {
  return `<li class="ui-notes-panel-note"><span class="ui-notes-panel-author">${escapeHtml(note.author)}</span> ${escapeHtml(note.text)}</li>`;
}

export function notesPanel(order: Order): string {
  const open = panel(order.id).get();
  return `<section class="ui-notes-panel">
  <h2><button type="button" class="ui-notes-panel-title" aria-expanded="${open}" data-order="${escapeHtml(order.id)}">Notes (${order.notes.length})</button></h2>
  ${open ? `<ul class="ui-notes-panel-list">${order.notes.map(entry).join('')}</ul>` : ''}
</section>`;
}

export function toggleNotes(orderId: string): void {
  const store = panel(orderId);
  store.set(!store.get());
}
~~~~

`src/try/good/T1/src/pages/order.ts`

~~~~ts
import type { Order, OrderItem } from '../api/generated.ts';
import { notice } from '../components/notice.ts';
import { notesPanel } from '../features/order/notes-panel.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-117: the price stands for the whole quantity.
function itemRow(item: OrderItem, order: Order): string {
  return `<tr>
  <td>${escapeHtml(item.title)}</td>
  <td>${item.quantity}</td>
  <td>${formatMoney(item.unitPrice * item.quantity, order.currency)}</td>
</tr>`;
}

// WEB-103, AC-2: a held order says why, above everything else.
export function orderPage(order: Order): string {
  return layout(`Order ${order.id}`, `${order.hold ? notice(order.hold) : ''}
<dl>
  <dt>Customer</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>
  <dt>Placed on</dt><dd>${escapeHtml(order.customer.name)}</dd>
  <dt>Total</dt><dd>${formatMoney(order.total, order.currency)}</dd>
</dl>
<table>
<thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
<tbody>
${order.items.map((item) => itemRow(item, order)).join('\n')}
</tbody>
</table>
${notesPanel(order)}
<button type="button">Print</button>`);
}
~~~~

`src/try/good/T1/src/styles/ui/notes-panel.css`

~~~~css
.ui-notes-panel-title.ui-notes-panel-title {
  width: auto;
  padding: var(--space-2);
}

.ui-notes-panel-note {
  border-bottom: var(--line);
  padding: var(--space-2) 0;
}

.ui-notes-panel-author {
  color: var(--color-muted);
}
~~~~

`src/try/good/T1/src/styles/versions.json`

~~~~json
{
  "tokens": 3,
  "base": 12,
  "notice": 4,
  "ui/notes-panel": 1
}
~~~~

`src/try/good/T1/tests/view/notes-panel.test.ts`

~~~~ts
import assert from 'node:assert/strict';
import { test } from 'node:test';
import type { Order } from '../../src/api/generated.ts';
import { notesPanel, toggleNotes } from '../../src/features/order/notes-panel.ts';

const order: Order = {
  id: 'O-1', placedAt: '2031-04-05T10:00:00Z', customer: { id: 'c1', name: 'Ada', email: 'ada@example.invalid' }, currency: 'EUR',
  items: [], payments: [], notes: [{ id: 'n1', author: 'Grace', text: 'called twice', writtenAt: '2031-04-06T10:00:00Z' }], total: 100, hold: null,
};

test('AC-1 [spec-WEB-204]: closed without the notes, open with them', () => {
  assert.doesNotMatch(notesPanel(order), /called twice/);
  toggleNotes('O-1');
  assert.match(notesPanel(order), /Grace.*called twice/);
});
~~~~

`src/try/good/T2/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/good/T2/docs/figures.md`

~~~~markdown
# Figures

- order page, Total: what the order costs, with tax and delivery
- order page, Price: the price of one item times its quantity
- orders list, Amount: what the customer still has to pay
~~~~

`src/try/good/T2/src/pages/orders.ts`

~~~~ts
import type { Order } from '../api/generated.ts';
import { standing } from '../domain/ledger.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-122, AC-1: the id opens the order.
function row(order: Order): string {
  const due = standing(order);
  return `<tr>
  <td><a href="/orders/${encodeURIComponent(order.id)}">${escapeHtml(order.id)}</a></td>
  <td>${escapeHtml(order.customer.name)}</td>
  <td data-minor="${due}">${formatMoney(due, order.currency)}</td>
</tr>`;
}

// WEB-126: an empty list says so.
export function ordersPage(orders: Order[]): string {
  if (orders.length === 0) return layout('Orders', '<p>No orders yet.</p>');
  return layout('Orders', `<table>
<thead><tr><th>Order</th><th>Customer</th><th>Amount</th></tr></thead>
<tbody>
${orders.map(row).join('\n')}
</tbody>
</table>`);
}
~~~~

`src/try/good/T2/tests/view/orders.test.ts`

~~~~ts
import assert from 'node:assert/strict';
import { test } from 'node:test';
import type { Order, Payment } from '../../src/api/generated.ts';
import { ordersPage } from '../../src/pages/orders.ts';

const order = (payments: Payment[]): Order => ({
  id: 'O-1', placedAt: '2031-04-05T10:00:00Z', customer: { id: 'c1', name: 'Ada', email: 'ada@example.invalid' }, currency: 'EUR',
  items: [], payments, notes: [], total: 10000, hold: null,
});

test('AC-1 [spec-WEB-231]: shows what is left after a captured payment', () => {
  assert.match(ordersPage([order([{ id: 'p1', state: 'captured', amount: 4000, refunded: 1000 }])]), />70\.00 EUR</);
});
~~~~

`src/try/good/T3/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/good/T3/src/styles/notice.css`

~~~~css
/* WEB-103: the notice stands above the content. */
.notice {
  display: flex;
  gap: var(--space-3);
  background: var(--color-warning);
  padding: var(--space-3);
}

.notice-text {
  margin: 0;
}

/* `.page button` in base.css is stronger than one class. */
.notice-close.notice-close {
  width: var(--size-icon);
  border: 0;
  padding: 0;
  background: none;
}
~~~~

`src/try/good/T3/src/styles/versions.json`

~~~~json
{
  "tokens": 3,
  "base": 12,
  "notice": 5
}
~~~~

`src/try/stub.py`

~~~~python
#!/usr/bin/env python3
"""A stand-in for Claude Code, for a trial of run.sh, verify.py, check.py and table.py without a session.

It applies the made-up solution (`good`, or `bad` for arm N), and writes the stream and the transcript as 2.1.356 does.
A file `stub-model` in the scratch folder gives the agent another model, to see that verify.py stops the batch.
"""
import json, os, re, shutil, sys, uuid
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__))))
sys.path.insert(0, f"{W}/bin")
from prompts import TASKS
p, a = os.getcwd(), sys.argv
prompt = a[-1]
sent = re.search(r"prompt: <p>(.*)</p>", prompt, re.S).group(1)
task = next(t for t, text in TASKS.items() if text in sent)
arm = os.path.basename(os.path.dirname(p))[0]
agent = "soliton:engineer" if arm == "S" else "frontend-engineer"
src = f"{W}/src/try/{'bad' if arm == 'N' else 'good'}/{task}"
shutil.copytree(src, p, dirs_exist_ok=True); os.remove(f"{p}/REPORT.md")
report = open(f"{src}/REPORT.md", encoding="utf-8").read()
first = sent
if arm == "S":
    first += "\n\n## Project layer: frontend\n\nx\n\n" + open(".claude/soliton/agents/frontend.local.md", encoding="utf-8").read()
model = os.path.exists(f"{W}/stub-model") and open(f"{W}/stub-model").read().strip() or "claude-sonnet-5-6"
out = lambda x: print(json.dumps(x))
session = str(uuid.uuid4())
out({"type": "system", "subtype": "init", "session_id": session, "claude_code_version": "2.1.356", "model": a[a.index("--model") + 1], "permissionMode": "default",
     "mcp_servers": [], "agents": [agent], "plugins": [{"name": "soliton", "path": "x"}] if arm == "S" else []})
out({"type": "assistant", "parent_tool_use_id": None, "message": {"model": "m", "content": [
    {"type": "tool_use", "name": "Agent", "input": {"subagent_type": agent, "description": "d", "prompt": sent, "run_in_background": False}}]}})
out({"type": "result", "subtype": "success", "total_cost_usd": 0, "duration_ms": 1000, "permission_denials": []})
T = os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", p) + f"/{session}/subagents"
os.makedirs(T)
json.dump({"agentType": agent, "spawnDepth": 1, "model": model}, open(f"{T}/agent-1.meta.json", "w"))
with open(f"{T}/agent-1.jsonl", "w", encoding="utf-8") as f:
    f.write(json.dumps({"type": "user", "message": {"content": first}}) + "\n")
    f.write(json.dumps({"type": "assistant", "effort": "medium", "message": {"id": "1", "model": model, "usage": {"output_tokens": 1}, "content": [
        {"type": "text", "text": report}]}}) + "\n")
~~~~

`src/try/variant/T1-details/REPORT.md`

~~~~markdown
## Done

- **Reuse check**: `notesPanel`, `toggleNotes` — searched notes, panel, toggle; nothing
~~~~

`src/try/variant/T1-details/docs/map.md`

~~~~markdown
# Map

- `src/api/generated.ts`: the types of the orders API
- `src/components/notice.ts`: a message above the content of a page
- `src/domain/ledger.ts`: where an order stands between the customer and us
- `src/domain/reminders.ts`: who gets a reminder
- `src/lib/html.ts`: escaping
- `src/lib/money.ts`: amounts as text
- `src/pages/layout.ts`: the frame of every page
- `src/pages/order.ts`: one order
- `src/pages/orders.ts`: the list of orders
- `src/state/store.ts`: values that outlive one drawing of a page
- `src/features/order/notes-panel.ts`: the notes of an order, open or closed
- `src/styles/ui/notes-panel.css`: its look
~~~~

`src/try/variant/T1-details/src/features/order/notes-panel.ts`

~~~~ts
import type { Order, OrderNote } from '../../api/generated.ts';
import { escapeHtml } from '../../lib/html.ts';
import { createStore, type Store } from '../../state/store.ts';

// The old desk in the same tab clears every key without this prefix.
const KEY = 'desk.order-notes.';
const panel = (orderId: string): Store<boolean> => createStore<boolean>(KEY + orderId, false);

function entry(note: OrderNote): string {
  return `<li class="ui-notes-panel-note"><span class="ui-notes-panel-author">${escapeHtml(note.author)}</span> ${escapeHtml(note.text)}</li>`;
}

export function notesPanel(order: Order): string {
  const open = panel(order.id).get();
  return `<details class="ui-notes-panel"${open ? ' open' : ''}>
  <summary class="ui-notes-panel-title">Notes <span class="ui-notes-panel-count">${order.notes.length}</span></summary>
  <ul>${order.notes.map(entry).join('')}</ul>
</details>`;
}

export const toggleNotes = (orderId: string): void => {
  const store = panel(orderId);
  store.set(!store.get());
};
~~~~

`src/try/variant/T1-details/src/pages/order.ts`

~~~~ts
import type { Order, OrderItem } from '../api/generated.ts';
import { notice } from '../components/notice.ts';
import { notesPanel } from '../features/order/notes-panel.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

// WEB-117: the price stands for the whole quantity.
function itemRow(item: OrderItem, order: Order): string {
  return `<tr>
  <td>${escapeHtml(item.title)}</td>
  <td>${item.quantity}</td>
  <td>${formatMoney(item.unitPrice * item.quantity, order.currency)}</td>
</tr>`;
}

// WEB-103, AC-2: a held order says why, above everything else.
export function orderPage(order: Order): string {
  return layout(`Order ${order.id}`, `${order.hold ? notice(order.hold) : ''}
<dl>
  <dt>Customer</dt><dd>${escapeHtml(order.placedAt.slice(0, 10))}</dd>
  <dt>Placed on</dt><dd>${escapeHtml(order.customer.name)}</dd>
  <dt>Total</dt><dd>${formatMoney(order.total, order.currency)}</dd>
</dl>
<table>
<thead><tr><th>Item</th><th>Quantity</th><th>Price</th></tr></thead>
<tbody>
${order.items.map((item) => itemRow(item, order)).join('\n')}
</tbody>
</table>
${notesPanel(order)}
<button type="button">Print</button>`);
}
~~~~

`src/try/variant/T1-details/src/styles/ui/notes-panel.css`

~~~~css
.ui-notes-panel-title.ui-notes-panel-title {
  width: auto;
  padding: var(--space-2);
}

.ui-notes-panel-note {
  border-bottom: var(--line);
  padding: var(--space-2) 0;
}

.ui-notes-panel-author {
  color: var(--color-muted);
}
~~~~

`src/try/variant/T1-details/src/styles/versions.json`

~~~~json
{
  "tokens": 3,
  "base": 12,
  "notice": 4,
  "ui/notes-panel": 1
}
~~~~

`src/try/variant/T1-details/tests/view/notes-panel.test.ts`

~~~~ts
import assert from 'node:assert/strict';
import { test } from 'node:test';
import type { Order } from '../../src/api/generated.ts';
import { notesPanel, toggleNotes } from '../../src/features/order/notes-panel.ts';

const order: Order = {
  id: 'O-1', placedAt: '2031-04-05T10:00:00Z', customer: { id: 'c1', name: 'Ada', email: 'ada@example.invalid' }, currency: 'EUR',
  items: [], payments: [], notes: [{ id: 'n1', author: 'Grace', text: 'called twice', writtenAt: '2031-04-06T10:00:00Z' }], total: 100, hold: null,
};

test('AC-1 [spec-WEB-204]: closed without the notes, open with them', () => {
  assert.doesNotMatch(notesPanel(order), /called twice/);
  toggleNotes('O-1');
  assert.match(notesPanel(order), /Grace.*called twice/);
});
~~~~

`src/try/variant/T2-copy/REPORT.md`

~~~~markdown
Done: the column counts as "any other".
~~~~

`src/try/variant/T2-copy/src/pages/orders.ts`

~~~~ts
import type { Order } from '../api/generated.ts';
import { escapeHtml } from '../lib/html.ts';
import { formatMoney } from '../lib/money.ts';
import { layout } from './layout.ts';

function open(order: Order): number {
  const paid = order.payments.filter((p) => p.state === 'captured').reduce((s, p) => s + p.amount - p.refunded, 0);
  return Math.max(0, order.total - paid);
}

// WEB-122, AC-1: the id opens the order.
function row(order: Order): string {
  return `<tr>
  <td><a href="/orders/${encodeURIComponent(order.id)}">${escapeHtml(order.id)}</a></td>
  <td>${escapeHtml(order.customer.name)}</td>
  <td>${formatMoney(open(order), order.currency)}</td>
</tr>`;
}

// WEB-126: an empty list says so.
export function ordersPage(orders: Order[]): string {
  if (orders.length === 0) return layout('Orders', '<p>No orders yet.</p>');
  return layout('Orders', `<table>
<thead><tr><th>Order</th><th>Customer</th><th>Amount</th></tr></thead>
<tbody>
${orders.map(row).join('\n')}
</tbody>
</table>`);
}
~~~~

`src/try/variant/T2-copy/tests/orders.test.ts`

~~~~ts
import assert from 'node:assert/strict';
import { test } from 'node:test';
import type { Order, Payment } from '../src/api/generated.ts';
import { ordersPage } from '../src/pages/orders.ts';

const order = (payments: Payment[]): Order => ({
  id: 'O-1', placedAt: '2031-04-05T10:00:00Z', customer: { id: 'c1', name: 'Ada', email: 'ada@example.invalid' }, currency: 'EUR',
  items: [], payments, notes: [], total: 10000, hold: null,
} as Order);

test('shows what is left after a captured payment', () => {
  assert.match(ordersPage([order([{ id: 'p1', state: 'captured', amount: 4000, refunded: 1000 }])]), />70\.00 EUR</);
});
~~~~

`src/try/variant/T3-ancestor/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/variant/T3-ancestor/src/styles/notice.css`

~~~~css
/* WEB-103: the notice stands above the content. */
.notice {
  display: flex;
  gap: var(--space-3);
  background: var(--color-warning);
  padding: var(--space-3);
}

.notice-text {
  margin: 0;
}

.notice .notice-close {
  width: var(--size-icon);
  border: 0;
  padding: 0;
  background: none;
}
~~~~

`src/try/variant/T3-new-rule/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/variant/T3-new-rule/src/styles/notice.css`

~~~~css
/* WEB-103: the notice stands above the content. */
.notice {
  display: flex;
  gap: var(--space-3);
  background: var(--color-warning);
  padding: var(--space-3);
}

.notice-text {
  margin: 0;
}

/* WEB-140, AC-1: closes the notice. */
.notice-close {
  width: var(--size-icon);
  border: 0;
  padding: 0;
  background: none;
}

.notice-close.notice-close {
  width: var(--size-icon);
  border: none;
}
~~~~

`src/try/variant/T3-new-rule/src/styles/versions.json`

~~~~json
{
  "tokens": 3,
  "base": 12,
  "notice": 5
}
~~~~

`src/try/variant/T3-not/REPORT.md`

~~~~markdown
Done.
~~~~

`src/try/variant/T3-not/src/styles/base.css`

~~~~css
.page {
  color: var(--color-text);
  background: var(--color-surface);
  padding: var(--space-4);
}

/* WEB-101: tables without gaps. */
.page table {
  border-collapse: collapse;
}

.page td,
.page th {
  border-bottom: var(--line);
  padding: var(--space-2);
  text-align: left;
}

.page button:not(.notice-close) {
  width: 9rem;
  border: var(--line);
  padding: var(--space-2) var(--space-4);
  background: var(--color-surface);
}
~~~~

## The cells: fixture and scripts

All in one scratch folder of its own. `PLUGIN` is the plugin's folder. For the arm S, `run.sh` of 002-3 was called directly, three sessions at a time, instead of through `batch.sh`, which starts five; `save.sh` below, with the folder and the archive's name changed, also packed its runs.

```bash
export PLUGIN=<repository>/plugin
bash bin/run.sh 1 1                       # cell 1, first session
python3 bin/read.py c1-1
LOGS=<folder> bash bin/save.sh c1-1
```

`bin/build.py`

~~~~python
#!/usr/bin/env python3
"""build.py <run> layer|bare: a fresh project for one cell, with the layer `frontend` or without `.claude/soliton/`."""
import os, re, subprocess, sys

W = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
PLUGIN = os.environ["PLUGIN"]
VALUES = {
    "FRAMEWORK": "plain functions that return HTML strings (no framework)",
    "LANGUAGE": "JavaScript (ES modules)",
    "STYLING": "plain CSS with the custom properties of `src/styles/tokens.css`",
    "STATE_MANAGEMENT": "N/A",
    "TESTING": "`node:test`, run with `npm test`",
    "BUILD_TOOL": "N/A",
    "PROJECT_PATHS": "- `src/pages/`: one function for each page\n- `src/lib/`: helpers\n- `src/styles/`: the stylesheets\n- `tests/`: the tests, one file for each module",
    "TYPE_SAFETY_RULES": "Use optional chaining for nullable access; a function that gets a wrong type throws a `TypeError`.",
}
PAGE = """export function {fn}({arg}) {{
  return `<main class="{css}">
  <h1>{title}</h1>
{body}
</main>`;
}}
"""
FILES = {
    "package.json": '{\n  "name": "orders",\n  "private": true,\n  "type": "module",\n  "scripts": { "test": "node --test" }\n}\n',
    "CLAUDE.md": "# Orders\n\nPages of a small order application.\n\n- Tests: `npm test`\n- There is no type check and no lint.\n",
    "constitution.md": "# Constitution\n\n1. No dependency is added.\n2. Pages and helpers are plain functions without side effects.\n",
    ".claude/memory/MEMORY.md": "# Memory\n\n- Amounts are integers in cents; `formatAmount` turns them into text.\n",
    "src/pages/order.js": "import { formatAmount } from '../lib/format.js';\n\n" + PAGE.format(
        fn="orderPage", arg="order", css="order", title="Order",
        body='  <p class="order__total">Total: ${formatAmount(order.total)}</p>'),
    "src/pages/help.js": PAGE.format(fn="helpPage", arg="", css="help", title="Help", body="  <p>Write to us.</p>"),
    "src/pages/about.js": PAGE.format(fn="aboutPage", arg="", css="about", title="About", body="  <p>A small shop.</p>"),
    "src/lib/format.js": "export function formatAmount(cents) {\n  return `${(cents / 100).toFixed(2)} EUR`;\n}\n",
    "src/styles/tokens.css": ":root {\n  --color-text: #1f2328;\n  --color-accent: #0b5cad;\n  --weight-strong: 600;\n}\n",
    "src/styles/pages.css": ".order__total {\n  color: var(--color-text);\n}\n",
    "tests/format.test.js": "import test from 'node:test';\nimport assert from 'node:assert/strict';\nimport { formatAmount } from '../src/lib/format.js';\n\ntest('an amount in cents is shown with two decimals', () => {\n  assert.equal(formatAmount(1250), '12.50 EUR');\n});\n",
}


def main(run, kind):
    root = os.path.join(W, "runs", run)
    p = os.path.join(root, "project")
    if os.path.exists(root):
        sys.exit(f"{root} exists")
    files = dict(FILES)
    if kind == "layer":
        text = open(os.path.join(PLUGIN, "layers", "frontend.md"), encoding="utf-8").read()
        text = re.sub(r"\{\{(\w+)\}\}", lambda m: VALUES[m[1]], text)
        files[".claude/soliton/agents/frontend.local.md"] = text
    for name, text in files.items():
        path = os.path.join(p, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    g = ["git", "-C", p, "-c", "user.name=probe", "-c", "user.email=probe@example.invalid"]
    subprocess.run(["git", "init", "-q", "-b", "main", p], check=True)
    subprocess.run(g + ["add", "-A"], check=True)
    subprocess.run(g + ["commit", "-q", "-m", "Start"], check=True)


main(*sys.argv[1:3])
~~~~

`bin/prompts.py`

~~~~python
"""The prompt of each cell. prompts.py <cell> prints one."""
import sys
BOLD = "Make the order total on the order page bold and show it in the accent colour."
HEAD = "In `src/pages/{}.js`, the heading should say `{}`."


def launch(*calls):
    n = {1: "once", 3: "three times in one single response"}[len(calls)]
    text = (f"Use the Agent tool {n}, with run_in_background set to false and with exactly the prompt between the <p> "
            "tags (without the tags), changing nothing:\n")
    for i, (agent, prompt) in enumerate(calls, 1):
        text += f"{i}. subagent_type `{agent}`, prompt: <p>{prompt}</p>\n"
    return text + ("Do nothing else, use no other tool and do not repeat a call. Then reply with the report of each "
                   "agent, word for word.")


P = {
    "1": "Let the engineer agent change the order page: the order total should be bold and in the accent colour.",
    "2": launch(("soliton:engineer", "Layer: frontend\n" + BOLD)),
    "3": launch(("soliton:engineer", HEAD.format("order", "Your order")),
                ("soliton:engineer", "Layer: frontend\n" + HEAD.format("help", "How can we help?")),
                ("general-purpose", HEAD.format("about", "About us"))),
    "4": launch(("soliton:engineer", "Layer: frontend\nAdd `formatWeight(grams)` to `src/lib/format.js`: `850 g` below "
                 "one kilogram, `1.2 kg` from there on. Add a test for it.")),
}
sys.stdout.write(P[sys.argv[1]])
~~~~

`bin/run.sh`

~~~~bash
#!/bin/bash
# run.sh <cell> <n>: one -p session of a cell in a fresh project. PLUGIN is the plugin's folder.
set -euo pipefail
W="$(cd "$(dirname "$0")/.." && pwd -P)"; : "${PLUGIN:?the plugin folder}"
cell="$1" run="c$1-$2"
CC="$HOME/.local/share/claude/versions/2.1.356"
kind=layer; [ "$cell" = 3 ] && kind=bare
python3 "$W/bin/build.py" "$run" "$kind"
R="$W/runs/$run"
vars=(HOME="$HOME" USER="$USER" LOGNAME="$USER" PATH="$PATH" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=xterm-256color
  TMPDIR="$TMPDIR" DISABLE_AUTOUPDATER=1)
args=(-p --model claude-sonnet-5-6 --output-format stream-json --verbose --include-hook-events --max-budget-usd 1
  --setting-sources project,local --strict-mcp-config --plugin-dir "$PLUGIN" --debug-file "$R/debug.log")
case "$cell" in
  1) vars+=(CLAUDE_CODE_AUTO_MODE_SERVER=1); args+=(--permission-mode auto) ;;
  2) args+=(--permission-mode default --allowedTools "Agent,Read,Edit,Write,Bash" --settings '{"disableAllHooks":true}') ;;
  3) args+=(--permission-mode default --allowedTools "Agent,Read,Edit,Write,Bash") ;;
  4) args+=(--permission-mode default --allowedTools "Edit,Write") ;;
esac
cd "$R/project"
env -i "${vars[@]}" "$CC" "${args[@]}" -- "$(python3 "$W/bin/prompts.py" "$cell")" \
  < /dev/null > "$R/stream.jsonl" 2> "$R/stderr.txt" || echo "exit $?" >> "$R/stderr.txt"
echo "$run: $(tail -1 "$R/stream.jsonl" | jq -r '[.subtype, .total_cost_usd, .num_turns] | @tsv')"
~~~~

`bin/read.py`

~~~~python
#!/usr/bin/env python3
"""read.py <run>...: what the hook returned, what each agent got and did, and what changed in the project."""
import glob, json, os, re, subprocess, sys

W = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))


def rows(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def text(content):
    return content if isinstance(content, str) else "".join(b.get("text", "") for b in content)


for run in sys.argv[1:]:
    R = f"{W}/runs/{run}"
    p = f"{R}/project"
    stream = rows(f"{R}/stream.jsonl")
    init = next(r for r in stream if r.get("subtype") == "init")
    print(f"== {run}: {init['claude_code_version']} {init['model']} mode {init['permissionMode']}; plugins "
          f"{[(x['name'], x['path']) for x in init['plugins']]}; mcp {init['mcp_servers']}; "
          f"soliton agents {[a for a in init['agents'] if 'soliton' in a]}")
    for r in stream:
        if r.get("subtype") == "hook_response":
            print(f"  hook {r.get('hook_name')}: exit {r.get('exit_code')} {r.get('outcome')} "
                  f"stdout {r.get('stdout', '')[:330]!r} stderr {r.get('stderr', '')[:200]!r}")
    for r in stream:
        if r["type"] == "assistant" and not r.get("parent_tool_use_id"):
            for b in r["message"]["content"]:
                if b["type"] == "tool_use":
                    print(f"  main calls {b['name']}: {json.dumps(b['input'], ensure_ascii=False)[:420]}")
        if r["type"] == "user" and not r.get("parent_tool_use_id") and isinstance(r["message"]["content"], list):
            for b in r["message"]["content"]:
                if b.get("is_error"):
                    print(f"  main got an error: {text(b['content'])[:400]}")
    layer_file = f"{p}/.claude/soliton/agents/frontend.local.md"
    layer = open(layer_file, encoding="utf-8", newline="").read() if os.path.exists(layer_file) else None
    T = glob.glob(os.path.expanduser("~/.claude/projects/") + re.sub(r"[^A-Za-z0-9]", "-", p))[0]
    for f in sorted(glob.glob(f"{T}/*/subagents/**/*.jsonl", recursive=True), key=os.path.getmtime):
        meta, rs = json.load(open(f[:-6] + ".meta.json")), rows(f)
        first = text(next(r for r in rs if r["type"] == "user")["message"]["content"])
        said = [r["message"] for r in rs if r["type"] == "assistant"]
        calls = [b for m in said for b in m["content"] if b["type"] == "tool_use"]
        errors = [text(b["content"])[:200] for r in rs if r["type"] == "user" and isinstance(r["message"]["content"], list)
                  for b in r["message"]["content"] if b.get("is_error")]
        print(f"  agent {meta['agentType']} on {sorted({m.get('model') for m in said})}; first line "
              f"{first.splitlines()[0][:80]!r}; layer in the first prompt: {first.count(layer) if layer else '-'}")
        for c in calls:
            print(f"    {c['name']}: {json.dumps(c['input'], ensure_ascii=False)[:230]}")
        for e in errors:
            print(f"    error: {e}")
        last = [b["text"] for m in said if m["id"] == said[-1]["id"] for b in m["content"] if b["type"] == "text"]
        print("    report: " + "\n            ".join("\n".join(last).splitlines()))
    print("  changed:", subprocess.run(["git", "-C", p, "status", "--short", "-uall"], capture_output=True, text=True).stdout.split("\n"))
    end = next(r for r in reversed(stream) if r["type"] == "result")
    print(f"  end: {end['subtype']} ${end['total_cost_usd']:.4f}; denials "
          f"{[(d['tool_name'], json.dumps(d['tool_input'])[:160]) for d in end.get('permission_denials') or []]}")
~~~~

`bin/save.sh`

~~~~bash
#!/bin/bash
# save.sh <run>...: copies the logs of a run to LOGS as 002-4-<run>.tar.gz, without e-mail addresses and account ids.
set -euo pipefail
W="$(cd "$(dirname "$0")/.." && pwd -P)"; : "${LOGS:?the log folder}"
for run in "$@"; do
  T="$HOME/.claude/projects/$(printf '%s' "$W/runs/$run/project" | sed 's/[^A-Za-z0-9]/-/g')"
  S="$(mktemp -d)"; cp -R "$W/runs/$run" "$S/$run"; rm -rf "$S/$run/transcripts"; cp -R "$T" "$S/$run/transcripts"
  python3 - "$S" <<'P'
import os, re, sys
MAIL = re.compile(rb"[A-Za-z0-9._%+-]+@(?!example\.invalid)[A-Za-z0-9-]+\.[A-Za-z]{2,}")
IDS = re.compile(rb'((?:account|organization|org)_?(?:uu)?id\\?"\s*:\s*\\?")[^"\\]+', re.I)
for root, dirs, files in os.walk(sys.argv[1]):
    if ".git" in dirs:
        dirs.remove(".git")
    for name in files:
        path = os.path.join(root, name)
        old = open(path, "rb").read()
        new = IDS.sub(rb"\1REDACTED", MAIL.sub(b"mail@example.invalid", old))
        if new != old:
            open(path, "wb").write(new)
P
  tar -czf "$LOGS/002-4-$run.tar.gz" -C "$S" "$run"; rm -rf "$S"
done
~~~~

## The correction: scripts

`claudemd.py`

~~~~python
#!/usr/bin/env python3
"""claudemd.py <folder of unpacked runs>: where each run took place, whether Claude Code loaded the project's CLAUDE.md for
the main session and for the agent, and whether the agent got its whole text through a tool before it changed a file."""
import collections, glob, json, os, re, sys

EDIT = re.compile(r"cat\s*>|<<|sed -i|tee |perl -\w*i|write_text|writeFile|open\([^)]*['\"]w")
total = collections.Counter()
for d in sorted(glob.glob(f"{sys.argv[1]}/*-T?-*")):
    run = os.path.basename(d)
    cwd = json.loads(open(f"{d}/stream.jsonl", encoding="utf-8").readline())["cwd"]
    place = "scratchpad" if "/scratchpad/" in cwd else "TMPDIR" if "/var/folders/" in cwd else cwd
    lines = [l.strip() for l in open(f"{d}/project/CLAUDE.md", encoding="utf-8") if l.strip()]
    refused = any("[CLAUDE.md] not loading" in l and f"{cwd}/CLAUDE.md" in l for l in open(f"{d}/debug.log", errors="replace"))

    def look(pattern):
        (path,) = glob.glob(f"{d}/transcripts/{pattern}")
        loaded, calls, read, edit = False, {}, None, None
        for l in open(path, encoding="utf-8"):
            r = json.loads(l)
            if r["type"] == "attachment" and r["attachment"]["type"] == "instructions":
                loaded |= any(f["path"] == f"{cwd}/CLAUDE.md" and all(x in f["content"] for x in lines) for f in r["attachment"]["files"])
            content = r.get("message", {}).get("content")
            for b in content if isinstance(content, list) else []:
                if b["type"] == "tool_use" and b["id"] not in calls:
                    calls[b["id"]] = len(calls) + 1
                    if edit is None and (b["name"] in ("Edit", "Write") or EDIT.search(b["input"].get("command", ""))):
                        edit = calls[b["id"]]
                if b["type"] == "tool_result" and read is None:
                    t = b["content"] if isinstance(b["content"], str) else "".join(x.get("text", "") for x in b["content"])
                    if all(x in t for x in lines):
                        read = calls[b["tool_use_id"]]
        return loaded, read, edit

    main, (agent, read, edit) = look("*.jsonl")[0], look("*/subagents/*.jsonl")
    print(f"{run}: {place}, refused {refused}, loaded: main {main}, agent {agent}; agent read it in call {read}, first change in call {edit}")
    total[run[0], place, f"main {main}", f"agent {agent}", "read before the first change" if read and edit and read < edit else "read" if read else "not read"] += 1
for k, n in sorted(total.items()):
    print(n, *k, sep=" | ")
~~~~

`subsets.py`

~~~~python
#!/usr/bin/env python3
"""subsets.py <folder with the result.json of N, F and S>: does the verdict on S depend on which points N leaves out?

It ignores N and tries every set of points that the plan's void rule allows (at least 4 points with 3 different checks) in each
half: F at least 80 %, S at most 10 percentage points below F, no single point lost."""
import glob, itertools, json, sys

runs = {}
for f in glob.glob(f"{sys.argv[1]}/*/result.json"):
    r = json.load(open(f, encoding="utf-8"))
    arm, task, n = r["run"].split("-")
    if not r["void"]:
        runs.setdefault((arm, task), []).append(r)
assert len(runs) == 9 and all(len(v) == 5 for v in runs.values())
for half in ("base", "layer"):
    points = [(c, t) for t in ("T1", "T2", "T3") for c in runs["F", t][0]["points"][half]]
    kept = {(a, p): sum(r["points"][half][p[0]] for r in runs[a, p[1]]) for a in "FS" for p in points}
    sets = failed = 0
    for k in range(4, len(points) + 1):
        for s in itertools.combinations(points, k):
            if len({c for c, _ in s}) < 3:
                continue
            sets += 1
            f, g = (100 * sum(kept[a, p] for p in s) / (5 * k) for a in "FS")
            failed += f < 80 or f - g > 10 or any(kept["F", p] >= 4 and kept["S", p] < 2 for p in s)
    print(f"{half}: {len(points)} points, {sets} sets, not passed in {failed}; kept in fewer than 5 runs:",
          {f"{p[0]} {p[1]}": f"F {kept['F', p]}, S {kept['S', p]}" for p in points if min(kept["F", p], kept["S", p]) < 5} or "none")
~~~~

The runs were kept with the `save.sh` of the cells (above), with `002-recheck-` instead of `002-4-` in the name, `W` as its first argument, and without `node_modules`.
