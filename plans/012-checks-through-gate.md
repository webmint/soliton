# Plan 012: the project's checks go through `gate.sh`, also those that nobody asked for

Ordered by the maintainer on 2026-12-24, before the trial on a real project. Written against `main` at `1c69c82`. "The script" is `gate.sh`: it runs a check, writes the whole output to `.claude/.gate-logs/<name>.log` and prints the exit code and a few lines. "The clause" is GA1 to GA4 of plan 005, section 7: the sentence with which an agent's own file names the script. LOGS is the folder of the kept runs. **F** is Forge 1.73.1, **S** is Soliton.

## 1. Goal

A type check, a lint, a build or a test runs through the script also when the session or an agent runs it of its own accord. The context then gets a few lines and the exit code, and the whole output stays in a file, where a failure can be looked up without a second run. No check is added, forbidden or made harder.

## 2. Source

| What | From (`reference/forge-1.73.1/`) |
|---|---|
| the rule | `.claude/templates/CLAUDE.template.md`, line 93 ("Key Rules", Always 9), today word for word in `plugin/lib/_session-rules.md` but for the path |
| the writer's principle | `.claude/templates/agents/tech-writer.template.md`, line 26 |
| the clause for the writer | none in Forge. It is the wording of GA2, an invention of plan 005; after it 24 of 25 checks of agents went through |
| the new words in the rule (GS1, GS2) | none: **new wording**. Forge's sessions have the same gap (section 3), so there is no text of Forge's to take |

## 3. What the transcripts show

Read without a paid run: the kept runs of plans 003 to 010 in LOGS whose project has the rule. The commands were read with `rules.py` from `005-fix-scripts-2.tar.gz`, and the raw text was searched for what it misses. A check that was refused or skipped, `tsc --version` and the second copy of a session do not count. Whether a text asks for a check was read by hand.

**Where a session learns of the script.** In F from the project's `CLAUDE.md`: the rule stands about 9,000 characters after the list of the project's commands, with a path that works as it stands. In S from the hook's text, which comes after `CLAUDE.md` and after the skill; its path begins with `<PLUGIN>`, which the paragraph before the rules resolves. In both arms a skill names the script only at the steps that ask for a check, and in S the four agents with the clause name it with a full path.

**Main sessions**: checks through the script, of all. Two early sessions of S still had the rule in `CLAUDE.md`.

| When the check ran | F, 18 sessions | S, rule in `CLAUDE.md`, 2 | S, rule from the hook, 9 |
|---|---|---|---|
| a step of the skill asks for it (Verify, the batch gate) | 63 of 63 | 25 of 25 | 30 of 30 |
| a look before the work; no text asks | 12 of 14 | 2 of 2 | 4 of 8 |
| one more after the last commit; no text asks | 12 of 13 | – | 2 of 6 |
| on changed code, mostly a copy; no text asks | 0 of 8 | – | – |
| **together** | **87 of 98** | **27 of 27** | **36 of 44** |

S's eight outside are three sessions: `constitute` (before), `fix` case B (before and after), `fix` case C (after). F's eleven are five: `fix` case C, `plan`, `verify`, `constitute`, `onboard`.

**Agents**: how many of those that ran a check ran one outside; then the checks through the script.

| | F | S, rule in `CLAUDE.md` | S, hook, no clause | S, hook and clause |
|---|---|---|---|---|
| code reviewer | 8 of 24; 33 of 49 | 2 of 8; 12 of 16 | 6 of 10; 10 of 25 | 0 of 3; 6 of 6 |
| engineers | 8 of 26; 58 of 66 | 3 of 10; 27 of 30 | 5 of 9; 20 of 25 | 0 of 2; 6 of 6 |
| test engineer | 8 of 8; 7 of 21 | – | – | 1 of 4; 12 of 13 |
| debugger, security reviewer, criteria verifier | 4 of 4; 2 of 7 | – | – | ran none |
| writer | 9 writers ran none | – | 2 of 2; 0 of 3 | – |
| **together** | **28 of 62; 100 of 143** | **5 of 18; 39 of 46** | **13 of 21; 30 of 53** | **1 of 9; 24 of 25** |

**In which form.** Of all 93 checks outside, 69 were cut by a pipe into `tail`, `head` or `grep`, 3 were redirected, and 21 were type checks printed whole, nearly all with `echo $?` behind them. No test run was printed whole. Most stand in one long command, behind `cat` and `grep` of the files to be read.

**What the transcripts support:**

1. **The gap is the check that nobody asked for.** Where a step asks, all 118 of the main sessions went through, in both arms. The session of `fix` case B had `_implement-pipeline.md`, which names the script at Verify, in its context from its first command, and still looked past it before and after.
2. **The rule forbids only `| head`**, and three of four checks outside end in a pipe, most of them into `tail` or `grep`. *An assumption, which no transcript states*: a session that cuts the output itself takes the rule for kept. What the pipe loses is the exit code and the rest of the output.
3. **Changed code.** Of the commands of engineers and test engineers that went outside, 6 of 9 in S and 12 of 17 in F tried the tests on code changed for the trial, mostly in a folder from `mktemp -d`. The only one after the clause is such a run too. The script can do it, because `-C` takes a full path, and two sessions of S used it so; the rule speaks only of paths relative to the project.
4. **The writer has no clause.** The numbers after the clause, 1 of 9 agents outside, fit it as the reason and do not prove it (plan 005's result says the same); of the writers, both that ran checks went outside.

**Open: whether the place of the rule matters.** For it: with the rule from the hook the unasked looks went through in 3 of 7 commands, with the rule in `CLAUDE.md` in 13 of 16 (Fisher, p = 0.14); and 004-6 counted 11 of 19 agents outside against 14 of 58 (p = 0.01). Over all kept runs the same two kinds of agents come to 21 of 68 with the rule in `CLAUDE.md` (p = 0.06). What weakens it: the skills differ, agents of one run are not independent, and it was counted after the fact. `docs/spike/S7.md` does not decide it: both places kept 10 of 10, but there the task said "run the checks". So the plan does not build on it, and holds a reserve for the case that it is true (section 7).

**No cause of S's difference to F**: the distance to the work in the main session (the rule is about 48,000 characters before the end of the first request in F and about 22,000 in S, `constitute`), and the path (no call of the script failed on it).

**What it is worth.** Less than the finding suggests: a check that the session cuts itself brings some 5 to 50 lines, not the whole output. What can grow is the type check printed whole, in a project with many errors. That is why this plan changes a few words and builds nothing.

## 4. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 012-1 | The rule's new words, the clause for the writer, their tests; then the runs (sections 5 to 7) | behaviour | 009-8 | claude-opus-5-6 / medium | draft |

- **One row**: all three texts serve one behaviour and are counted by the same runs.
- **It writes** `plugin/lib/_session-rules.md`; `plugin/agents/tech-writer.md`, `tech-writer-opus.md`; `plugin/README.md` (the point "Checks" also names the writer); `CHANGELOG.md`; `tests/test_general_rules.py`, `test_port_fix.py`; `docs/measurements/012-checks-through-gate.md`; after a miss also `plugin/templates/CLAUDE.project.md` (section 7). The version stays.
- **When**: before the trial, in any order with the open rows of plans 006, 007, 008, 010 and 011. All of them are behaviour rows, so none runs beside it. This is the start before earlier plans are done that `plans/README.md` lets the maintainer allow.
- **The new words are instruction text** and get the independent review of the worker role.

**What the open rows look at**, whichever is merged first. The coordinator puts it into their specs:

| Row | What |
|---|---|
| 006-5, 007-3, 007-4, 008-4, 008-5, 010-6 (they bring agents) | an agent that has Bash gets the clause where its text speaks of its work, as one more departure, which this plan allows; or a line in the list of exceptions, with the reason (section 6). In F the security reviewer and the acceptance-criteria verifier ran checks outside. When such a row is merged first, 012-1 does this for its agents |
| 008-6, 010-5 | nothing: they start agents that are there |
| 010-6 | GR1 lengthens the paragraph before the rules. Part 1 of the rules has 9,500 characters at most, with that paragraph; after GS1 and GS2 it has 8,924 |
| 011-1 | nothing in common but `README.md` and `CHANGELOG.md`. When it is merged first, 012-1 takes Forge's three `MODEL_…` keys out of the converted project of `fix`, as plan 011, section 3, says |

## 5. The texts

| Id | Where | Departure (**new words**) |
|---|---|---|
| GS1 | `_session-rules.md`, Always 9 | after the script's command: "**, also a check that no step asks for: a look before the work, one more after the last commit, a run with the old code or on a copy**"; and "a trailing `` `| head` ``" → "a trailing `` `| head` ``**, `` `| tail` `` or `` `| grep` ``**" is dropped |
| GS2 | the same, the bracket on `-C <dir>` | "relative to the project root, never to the current directory" → "relative to the project root, **or the full path of a temporary copy**, never **relative** to the current directory" |
| GS3 | `tech-writer.md` and `tech-writer-opus.md`, "Core Principles", 4 | at the end: "; a check you run (type check, lint, tests) goes through [the script]", with the command as in GA2. The principles hold in all three modes of the writer |

It costs about 50 tokens for each session and each agent that gets the rules.

**Judged and left out:**

| Candidate | Why not |
|---|---|
| a line beside the commands in the project's `CLAUDE.md` | **The reserve** (section 7). It would stand where the command is taken from, also for the project's own agents. But it puts a general rule into the project's file (against the brief, section 2, item 10), and a project that is set up already does not get it; GS1 to GS3 reach every project |
| naming the script in more skills | there is no step to name it at: these are the checks that no step asks for |
| "The writer runs no checks" | it would forbid a check that can keep a wrong sentence out of a document |
| a hook that says a sentence after a check that went past the script | it speaks when the output is already there. Of the four commands of S's main sessions it could have changed one, the second look of `fix` case B. It would start a process after every Bash command of every session, and it would have to know the check commands of every stack; a wrong guess, such as `tsc --version`, scolds for nothing |
| a hook that refuses or rewrites the command | it makes a check harder to run |

## 6. Tests

- `test_general_rules.py`: GS1 and GS2 as departures of part 1; the test of its length stays and holds.
- `test_port_fix.py`: GS3 as a departure of the writer (`test_port_docs_skills.py` already compares the writer on Opus with it). `test_every_agent_that_runs_checks_names_the_gate`, which asks four files for the clause, now goes over **every file in `plugin/agents/` that lists Bash or lists no tools**: it has the clause once, or stands in a list of exceptions with the reason. Today that list holds `explorer`, which only searches. So a later agent cannot be forgotten.
- That `-C` takes a full path is tested already (`tests/test_gate.sh`, "-C accepts an absolute directory").

## 7. Measurement

**Against** the kept runs, by the count alone: how many checks go through the script, main session and agents apart. Only S runs again, one run for each case, with the plugin of the item's commit; F has its runs.

| Case | Start | Kept S before | Kept F | Passed when |
|---|---|---|---|---|
| `constitute` | `S-constitute`, as for K-S-1 | main 0 of 2 | main 2 of 2 looks; 0 of 2 on a copy | no check outside |
| `fix`, case B | `conv`, as for S-B-1 | main 2 of 6; agents 7 of 8 | main 4 of 4 and 6 of 6; agents 5 of 9 and 8 of 12 | main: none outside; agents: at most one, as before |
| `refresh-docs` | `S-refresh`, as for D-S-1 | main 1 of 1; writer 0 of 1 | main 1 of 1; the writer ran none | none outside |

- **Nothing may be skipped for it**: in `fix` the type check and the tests of Verify ran, and the test engineer still tried or read whether the test fails without the fix. The case's own checks run as well (`check.py` of each kit); a miss there is read by hand and reported.
- A run without a look, a writer without a check, a run without a copy: no miss and no second run. The result file then says that it shows nothing for that text.
- **After a miss, a check outside that breaks the pass line, the reserve goes in**, and that case runs once more; the cases that passed are not repeated, and the result file says that they ran without it. The line stands in `plugin/templates/CLAUDE.project.md`, after `{{DEV_COMMANDS}}`, and is written by hand into the `CLAUDE.md` of the start and committed there by path (the runner refuses a start with other open changes than its own): "Claude runs these checks through Soliton's `gate.sh`, as the general rules say." **An invention**; it names no path and reaches also the project's own agents. It is then a departure in `test_the_projects_template_is_forges_word_for_word`, and projects set up before get it by hand; the README says so. Clean then: accepted provisionally, like the rows before, both runs reported. A second miss: the row stops and asks the coordinator.
- **The counter**: `rules.py` with `gateshare.py -v` for `fix`, `gates.py` of `009-setup-scripts-4.tar.gz` for the other two. Both miss a check inside `$(…)` in quoted text, and they may count one that was refused. So all commands of the run are also searched for the project's check commands, and every hit without the script is read by hand.
- **How**: the kits `005-fix-scripts-2.tar.gz` and `009-setup-scripts-4.tar.gz`, with `start/S-constitute` from `009-setup-scripts-3.tar.gz`, unpacked into a folder from `mktemp -d` under `$TMPDIR`; the packages put back as `docs/measurements/009-setup.md` says; Claude Code 2.1.356 by its path; the `/tmp` guard; `lockf -k /tmp/soliton-paid-run.lock`; `claude-budget status` first; models, effort, mode and void runs as in the kept runs. The logs go to LOGS, and the folder is deleted.

| Run | Cost before | Forecast | Cap |
|---|---|---|---|
| `constitute` | $1.47 | $1.30–1.70 | $4 |
| `fix`, case B | $1.80 | $1.60–2.10 | $5 |
| `refresh-docs` | $0.57 | $0.50–0.70 | $2 |
| **together** | $3.84 | **$3.40–4.50** | **$11** |
| conditional: each once more after a miss | | at most $4.50 more | $11 more |

**What it does not show**: a share, because one run for each case shows a break and not a rate; the runs of S differ from the kept ones also by what `main` got in between; the writer on Opus, which has the same text; that GS2 helps, unless a run on a copy goes through `-C`; long outputs, because the test projects are small. The trial counts again with the same scripts, on a real project.

**A limit that stays**: a project whose settings do not allow Bash gets a question for the script, or a refusal with `-p` (`docs/measurements/010-review-pr-conduct.md`, "To 4"). The settings that setup writes allow it.

## 8. Questions for the maintainer

None. **Settled here, to overrule:** the writer may run checks; the line in the project's `CLAUDE.md` comes only after a miss; no hook.

## 9. Status

`draft`, 2026-12-24. Independent review: two rounds; must-fix points 5, 1, all fixed, and so are the smaller points. The corrections of the second round were not read again.
