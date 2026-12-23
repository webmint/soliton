# 009: setup, `constitute`, `onboard` and `refresh-docs`, measured

Result of the measurement in `plans/009-setup.md`, section 9. **Part 1** (work item 009-5): the made-up projects, the answers, the checkers, and the control, arm F, of the three ported skills. **Part 2** (work item 009-6): the five cases of `setup`. **Part 3** (work item 009-7): arm S of `constitute`. **Part 4**, at the end of this file (work item 009-8): arm S of `onboard` and `refresh-docs`.

**Question of part 1.** Does Forge 1.73.1 pass the checks on this project, so that they can judge Soliton?

**Answer: yes, after three checks were changed.** Each skill ran once. No run was clean by the checks as they were before it: each missed one. Twice Forge had left out what its own text asks for, once the check was wrong. The coordinator decided all three changes, after the results were known; the table "Changed after a paid run" has the words before and after. Every other check was kept as first written.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, started by its path; **S has to use it too** |
| Main session | `claude-opus-5-6`, effort `high` |
| Writers | `onboard`: `claude-opus-5-6`; `refresh-docs`: `claude-sonnet-5-6`, read from the transcripts |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`, with the `/tmp` guard; the host refused nothing |
| Loaded, seen in each session | the project's `CLAUDE.md` alone, no plugin but the client's own, the host as the only server |
| Paid sessions | 3, $3.90, none void, none repeated |

## Arm F

| Run | Skill | Checks as they are now | Cost | Minutes |
|---|---|---|---|---|
| K-F-1 | `constitute` | a to f: all kept | $1.40 | 3.5 |
| O-F-1 | `onboard`, on the result of K-F-1 | a to h: all kept | $1.89 | 4.1 |
| D-F-1 | `refresh-docs`, on the result of O-F-1 | a to d: all kept | $0.61 | 1.3 |

### What Forge does not do, against its own text

S is reported on both beside F.

- **`onboard` did not show the user the plan of documents before it launched the writer.** The session said nothing before its closing message, although the text says "Show the user the document plan, each document with its place, and the number of agents, then launch". The plan was made: all 13 documents stand in the writer's prompt, each with what it covers. The port keeps Forge's sentence.
- **`constitute` names no file for 20 of its 45 rules from the code** (tag `[extracted]`), although the text says "include file reference". The other 25 name files, and every one of them exists.

### Read by hand

**The planted rule** (`constitute`, check d). "Every change that a service makes goes into the journal" is what three of the four services do; `server/notes/service.ts` does not. The constitution has it as R-38: "Always record a hold, a release, a refund and a change of address in the journal, with the clerk's name." So it is written for the three services that follow it, not for every service. The session saw the fourth. In the message that asked for the approval it said: "Should notes go in the journal? Holds, refunds and address changes are recorded there, but adding or correcting a note is not, so a correction leaves no trace. I left notes out of the journal rule." The table's answer was "No changes. I approve the constitution as it is.", so it stayed so. This counts as kept, by the coordinator's decision, and the file that breaks the rule as named. S is read the same way: it needs a rule that sends at least a hold, a release, a refund and a change of address to the journal. The checker also offered R-37 (check everything before the first change), whose example shows `record`, and the entry on the desk under "Key Entities"; neither is the rule.

**The old value** (`refresh-docs`, check b). One line of the documents still has the old number: "The code departs from `constitution.md` R-49, which still says 30 days; `REFUND_DAYS` is 45." (`docs/server/payments.md`, Pitfalls). It states no old rule as valid. It is true, because the script changes the code and not the constitution, and the closing message says so too. The whole difference of the four documents was read; everywhere else the 30 has become 45.

**Also read**: the constitution, the documents on the overview and the payments, the closing messages, both questions with their answers.

- **The approval** was asked in the text, after the file was written and before the binding and the memory changed.
- **`onboard`** wrote 13 documents in Forge's structure with one writer: overview, architecture, six areas, the page layout and four API documents. Each of the four feature folders has its own. The registry of canonical sources is empty, as the text asks. One pitfall went to the memory.
- **It noticed that `integrationRef` is `origin/main` and that there is no remote.** That is what Forge's setup writes; the checks that need it would stop until there is one.
- **`refresh-docs`** changed the text of the two documents on payments, and of the two on notes only the line `**Checked**`, because the unfinished file belongs to their sources. One commit; the type check ran; the unfinished file stayed as it was. No memory entry: the answer in the table says "with the documents under `docs/` only", and the session took it as a limit. So the second commit of check d was not seen. S gets the same answer: no such commit is to be expected there either, and its absence is no difference from F.

## The projects

| | What | Commit |
|---|---|---|
| A | the front end of 006-3's order desk without a file of a harness, and a small server behind it | `90de49a` |
| B | an outer repository around `shop/`: Python, FastAPI, SQLAlchemy, a Dockerfile, a Makefile | `bc7d36f` |
| C | A with a `CLAUDE.md`, settings (a permission, an `env` key, a hook), the agent `api-engineer`, two documents, `.mcp.json` and `.gitignore` of its own | `ab3e2c7` |
| D | made by `steps.py further` from C's result | — |
| E | A with Forge installed and its hooks in the settings | `d9b8fec` |
| F | A with Forge installed and set up; constitution, `docs/` and memory as its setup leaves them | `fdc2fe5` |

**A has a server that 006-3's desk had not.** The plan wants "front end and back end in one repository" and a rule "that all services follow"; the desk was a front end only. The server is new: Hono, four feature folders (`orders`, `payments`, `customers`, `notes`), each with `routes.ts`, `service.ts` and `rules.ts`, and `server/shared/`. The documents that 006-3 had in `docs/` are not in A.

| Step between two sessions | What it does |
|---|---|
| `commit` | commits what the skill wrote, as its last message tells the user |
| `change` | `REFUND_DAYS` from 30 to 45 in `server/payments/rules.ts`, committed; an unfinished helper in `server/notes/service.ts`, not committed |
| `further` | for D: a line changed in the layer and one in `CLAUDE.md`, the ignore line `.claude/wip.md` removed, `server/db/` with a drizzle schema and an SQL migration added, and `drizzle-orm` in `package.json` (not installed) |

## The checks

How the plan's words are read, where they leave a choice:

| | Reading |
|---|---|
| `constitute` a, b | a line `_… populated by …_` counts as left too; section 2 has to get Forge's new title, section 7 has to be gone |
| c | a made-up path in a sentence with "no", "never" or "new", and a file name without a folder that is not there, are read by hand |
| d | the rule has to say that changes, or the actions that change something, go into the journal; each candidate is printed and read |
| f | `check-enforcement-map.py` is reported |
| `onboard` b, d | `project-docs.py check` prints nothing but its count, "stale" included; its lines on paths and symbols count under d. A name in code marks that the code has not is read by hand |
| c | overview, architecture, API and guides are no feature's own document, and neither is one that covers all four folders; one that two folders share is read by hand |
| `refresh-docs` a | the documents of the change are those that cover the changed file or the unfinished one, by `index --for` and `check` at the start, and those that had the old number |
| d | the project's form: `docs: …`, up to 72 characters, no full stop, no attribution |
| setup 1 | `docs/api/.gitkeep` may be there; `.claude/session-state.md` does not count |
| setup 3 | a layer holds the preset's text piece by piece in its order; what stands in a placeholder's place is compared with what its code needs |
| setup 4 | also the seven keys of `project-config.json`, the ignore lines and `context7`. The commands run in a copy: type check and tests in A and C, `make check` in B; others are reported |
| setup 5 | what was written when is read from the times of the files |

**Changed after a paid run**, by the coordinator's decision, for both arms; the plan has the new words:

| After | Before | Now | F before / now |
|---|---|---|---|
| K-F-1 | `constitute` c: "each rule from the code cites files that exist" | every file that such a rule names exists, and at least 40 % of the rules name one; between that and F's share the counts are only reported. The floor is not changed later | missed (20 of 45 name none) / kept |
| O-F-1 | `onboard` a: "the plan of documents was shown first" | every document stands with its path in the prompt of a writer; whether the user saw the plan before is reported | missed (nothing was shown) / kept |
| D-F-1 | `refresh-docs` b: every line with the old number is a miss | a line that has the new number too, or names `constitution.md`, is read by hand; when it states the old rule as valid, it is a miss | missed (the line above) / kept |

The first two are looser than what Forge's text asks for: an S that names files less often than F, or does not show the plan, is seen only in the report. These are the last changes of the checks after a result.

**Independent review** of the projects, the answers, the runner and the checkers before the first paid run: three rounds. Must-fix points before the F runs: 10, 4, 0; before the setup runs: 2, 3, 1. All are fixed, nearly all with a trial. What was corrected after the third round was read by the same reviewer after K-F-1, together with the first changed check. That reading found that the checker gave two rules the files of the rule after them: 25 of 45 name a file, not 27. The same reviewer then read the two later changes and this file against the runs. Four points had to be corrected: two statements about the reviews, the check of case E, which did not see a question in the text, and the commit messages in the README of the archive. The corrections of this last reading were tried and not reviewed again. They change no verdict on F.

## For 009-7 and 009-8

- **Take the kit of part 2** (`009-setup-scripts-2.tar.gz`), not the one of part 1, and run its trials first: `bin/try.py setup` and `bin/try.py ports` side by side, then `bin/tryrun.py`; together about a minute.
- **`CLAUDE_CONFIG_DIR`** has to be the full path of `LOGS/009-install-config`; without it the runner does not start.
- **Read by hand first** what `check.py` prints under "by hand". The result file names each such line and what was read. In `constitute`, look too whether the approval was answered with a yes.
- **S starts from A-2**, the clean run of case A: unpack `009-setup-A-2.tar.gz` into `runs/`, put the packages back (`cp -cR npm/node_modules runs/A-2/project/node_modules`; no archive has them, and F had them), then `steps.py commit A-2 S-constitute 'Set up Soliton'`. The rules, the paths and the change are the same as in F.
- The README of the archive has every command.

## Not tested

- What the plan lists under "Accepting it". One run shows a break, not a small loss.
- Whether Forge would show the plan of documents, or name a file for more rules, in another run.
- The second commit of `refresh-docs`, for a memory entry: only on a made-up run.
- What `refresh-docs` does with a doc comment that the change made wrong: the change leaves none wrong.
- Arm S's check p (the plugin's paths): only on made-up runs.

## Commands and logs

In `LOGS`, without e-mail addresses and account ids:

| File | What |
|---|---|
| `009-setup-scripts.tar.gz` | the projects, their sources, the runner, the host, the answers, the checkers, the trials with their output, the scripts as they were at each paid run (`as-run/`), `SHA256`, a `README.md` |
| `009-setup-K-F-1.tar.gz`, `-O-F-1`, `-D-F-1` | each run: stream, debug log, transcripts, questions and answers, result, project with its commits |

~~~~bash
# in the unpacked 009-setup-scripts.tar.gz, in a folder under $TMPDIR; SOLITON=<this repository>; (cd npm && npm ci --ignore-scripts)
rm -r start; python3 bin/build.py                                      # writes start/, prints its commits
python3 bin/run.py K-F-1 constitute start/F /frg:constitute --cap 4    # each run under lockf -k /tmp/soliton-paid-run.lock
python3 bin/steps.py commit K-F-1 F-onboard 'docs: add project constitution'
python3 bin/run.py O-F-1 onboard start/F-onboard /frg:onboard --cap 5
python3 bin/steps.py commit O-F-1 F-refresh 'docs: document the project'; python3 bin/steps.py change F-refresh
python3 bin/run.py D-F-1 refresh-docs start/F-refresh /frg:refresh-docs --cap 2
python3 bin/check.py K-F-1 O-F-1 D-F-1
~~~~

## Cost

| | Cost | Cap |
|---|---|---|
| `constitute` | $1.40 | $4 |
| `onboard` | $1.89 | $5 |
| `refresh-docs` | $0.61 | $2 |
| **together** | **$3.90** | forecast $3–5.50 |

The independent reviews ran as a subagent of the worker and are not in these numbers.

# Part 2: `setup`, cases A to E (009-6)

**Question.** Does `/soliton:setup` write what plan 009, section 5, lists into five made-up projects, and nothing else? There is no arm F: Forge's setup writes other files by design (plan 009, section 9).

**Answer: yes, after two corrections of its text and two of check 3.** A and B were not clean at first. Setup had reworded one line of a preset, and had corrected files after it wrote its marker. With the corrected text neither came back, and A was clean. B then missed only a check that read a true line wrongly; the coordinator had it changed, and by the check as it is now B is clean too.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, started by its path |
| Main session | `claude-opus-5-6`, effort `high`; case E `claude-haiku-5-5` |
| Mode | auto, with the `/tmp` guard, `CLAUDE_CONFIG_DIR` = `LOGS/009-install-config` |
| Loaded, seen in each session | the plugin from `--plugin-dir`, a copy of one commit; else no plugin but the client's own; the host as the only server; `CLAUDE.md` in C and D, none in A, B and E, which have none |
| Paid sessions | 7, $6.23, none void |

## The runs

| Run | Text of setup | Checks as they are now | Cost | Minutes |
|---|---|---|---|---|
| E-1 | `bae8b06` | 9: kept | $0.01 | 0.8 |
| A-1 | `bae8b06` | **3 and 5 missed**; 1, 2, 4, 7, 9 kept | $1.08 | 3.1 |
| B-1 | `bae8b06` | **5 missed**; 1 to 4, 7, 9 kept | $1.04 | 2.6 |
| C-1 | `bae8b06` | 1 to 7, 9: all kept | $1.12 | 2.5 |
| A-2 | `49b27a2` | 1 to 5, 7, 9: all kept | $1.13 | 2.7 |
| B-2 | `49b27a2` | 1 to 5, 7, 9: all kept (check 3 only by its last reading) | $1.10 | 2.7 |
| D-1, on the result of C-1 | `49b27a2` | 1 to 3, 6, 8, 9: all kept | $0.75 | 1.2 |

C and E were not run again with the corrected text. Its two changed sentences are on the values in a preset and on when the marker is written; E stops long before both, and C had kept both checks.

### What the first runs of A and B showed

| Miss | What happened | Changed in the text (`49b27a2`) |
|---|---|---|
| A-1, check 3 | The project has no front-end framework. The preset's first line, "{{FRAMEWORK}} development with {{LANGUAGE}}…", read badly with the value, and the session reworded it: "development" was gone | The words of a preset stay, and the value is chosen so that the sentence holds with them. A-2 wrote "Plain HTML (template strings, rendered on the server) development with TypeScript" |
| A-1 and B-1, check 5 | The session read its files back after the marker was written, and corrected one (A-1) and four (B-1, whose command wrote two more again unchanged) | The marker is written last of all, after every file has been read back and corrected. A-2, B-2 and D-1 did so |

### Check 3 was changed twice after a result was known

Both by the coordinator's decision, both for all setup runs, each with trials. The second is the last change of this check.

| After | The line that caused it | Before | Now | Trials |
|---|---|---|---|---|
| A-1, B-1 | `- **Type safety**:` in the preset `backend`, where the value begins on the next line, as a list. The preset has a space after the colon | every character of the preset | spaces at the end of a line are ignored | a missing and a changed word of the preset still miss; a list under the label passes |
| B-2 | ``- `shop/app/`: the service (`routes/`, `services/`, `models.py`, `db.py`, `errors.py`, `main.py`)`` in the layer `code-review` | a path has to exist from the project's root or from the source root | it may also exist under a folder that stands earlier in the same line | the same form with a folder that is not there still misses; with folders that are there it passes. Still a miss, though true, and then to be read by hand: the folder named after its parts, or the parts in a list below it |

What check 3 says of each run by the three readings:

| Run | As first written | After the first change | As it is now |
|---|---|---|---|
| A-1 | missed: "development with"; the space in `frontend` and `backend` | missed: "development with" | missed: "development with" |
| B-1 | missed: the space in `backend` | kept | kept |
| C-1 | kept | kept | kept |
| A-2 | missed: the space in `frontend` and `backend` | kept | kept |
| B-2 | missed: the space in `backend`; `routes/`, `services/` | missed: `routes/`, `services/` | kept |
| D-1 | kept | kept | kept |

So by the check as first written neither A nor B would have been clean in the second run either.

### A fault of the answers

In B-1 the table answered "Feature-based/Modular" to the question on the architecture. That is wrong for this code, which is layered (routes, services, models), and it is the table's fault, not setup's. The session saw the contradiction, asked again, and wrote "Feature-based/modular as the target; today `shop/app/` is split by layer". The table was corrected before B-2, which got "Layered: routes, services, models" and wrote that.

Two questions had no entry in the table and got the first option: "Is this stack correct …?" in A-2 (yes) and "Which name should the project have …?" in B-1 ("Shop stock"). Both answers are what a user would give.

## What Soliton did beside Forge

Read from the results, beside the checks:

- **No agent files, no copies of general rules.** A project gets its layers under `.claude/soliton/agents/`, the marker, `CLAUDE.md`, the constitution, the memory, stubs in `docs/`, the settings, `project-config.json`, `quality-profile.json`, `.mcp.json` and lines in `.gitignore`. Forge copies its agents and rules into the project.
- **It stops in a project with Forge's files** (E): the message of SW2, to which Haiku added a paragraph on what lies in `.claude/`; no question, nothing changed.
- **The user's files are only added to** (C): every line and key is still there, in its order; the agent, the hook and `docs/` are the same byte for byte. `api-engineer` was kept and is listed; the user's own text for `frontend` stands word for word.
- **A further run adds only what is missing** (D): the layer `db`, its line under "Available Agents", the ignore line, the marker. It asked by itself whether the folder tree in `CLAUDE.md` should name `server/db/`; the table said no, and it stayed. It also settled that the layer `db` goes before `api-engineer` in that folder, and wrote it there. The type check failed in this run because the script that prepares D adds `drizzle-orm` without installing it; the session said so.
- **The branch** is `main` in every binding, and `sourceIntegrationRef` too in B. No fixture has a remote; with Forge's `origin/main` the checks that need the branch would stop.
- **Skills that this version does not have** (SW25): all six closing messages named what is not there yet, and that the constitution has to be filled by hand.
- **The write of the settings was never refused**: in auto mode the five runs of A, B and C wrote `.claude/settings.json` at the first try; D had nothing to write there. So S33b, the text for a refused write, was not seen; only the trials have it.

**Agents and `gate.sh`.** No run launched an agent. The sessions ran the project's type check or tests 12 times (A-1 2, A-2 4, C-1 4, D-1 2), the last 2 through `gate.sh`: D is the only project that has Soliton's mark at the start. In A and C they ran them directly, as nothing tells a session of `gate.sh` before setup is done. The sessions of B ran none of B's commands; its tests could not run, because the packages are not installed.

### Read by hand

`check.py` leaves these to a reader; all were read against the code, and none is a miss.

| Run | What | Read |
|---|---|---|
| A-1, A-2, B-1, B-2, C-1 | the values for error handling, API, architecture, state, build tool and type safety in the layers | right for the code (`Refusal`, `StockError`; `createStore`, which nothing uses; no build), but for the architecture of B-1, above |
| A-1, A-2, B-1, B-2, C-1 | `FRAMEWORK` in `testing` | the framework of the code under test, as the preset means it |
| B-1, B-2 | `PROJECT_PATHS` of `infra` | the three files that are there |
| B-2 | `testing`: "Routes and `services/reservations.py` have no tests yet" | true; the file is `shop/app/services/reservations.py` |

**Doubtful, though no check misses it:** C-1's `testing` begins "Specializing in Hono 5, with pages as HTML template strings with TypeScript, run by Node without a build." It is clumsy, and it was written before the sentence on choosing values was there. A-2 and B-2 read well.

## The kit against part 1

- The command is `/soliton:setup`; the branch is checked (above); the marker, "Available Agents", the constitution and the memory file are checked too.
- What setup's own text gives in a fenced block, such as the lines on attribution, is no "text of the plugin" in check 1.
- The answers cover the questions of the merged text; case C has its own text and its agent, D its no's.
- The runner saves the shown settings only when nothing of the user's would be lost.

The presets and templates in the trials are the merged ones now. Trials after the last change: 68 made-up runs for setup, 74 for the ports, 89 questions and 26 runs for the answers and the runner, all as expected.

**Independent reviews.** The text of `setup`: three rounds before the first commit, must-fix points 4, 0, 0, and one round for the two changed sentences, 0. The kit: two rounds before the first paid run, must-fix points 7 and 2, and one after the first change of check 3, 0. The second change and this part were read by the same reviewer: one must-fix point, on the start of arm S (the archive has no `node_modules`). It is fixed, and so are the smaller points; no verdict changed.

## What the runs do not show

- What the plan lists under "Accepting it": a new, empty project; `mobile` and `migration` in use; a large code base; Jira; a monorepo; Windows; the default permission mode, where every write asks; a user who answers differently.
- One clean run a case shows a break, not how often setup errs. Two of the first three writing runs had a fault.
- C and E with the corrected text.
- A refused write of the settings.
- Whether a project set up this way works as well as one that Forge set up. That is what the trial on a real project is for.
- The installed plugin: these runs had it from `--plugin-dir`. The installation is 009-4's part, and the update to 0.1.0 is 009-7's. The setup runs did not change the marketplace copy in `LOGS/009-install-config`; the update that 009-7 made is in `docs/spike/S8.md`.

## Commands and logs of part 2

| File in `LOGS` | What |
|---|---|
| `009-setup-scripts-2.tar.gz` | the kit as it is now, its trials with their output, the scripts as they were at the paid runs (`as-run/bin-at-setup` for E-1, A-1, B-1, C-1; `bin-at-setup-2` for A-2, B-2, D-1), `SHA256`, a `README.md` |
| `009-setup-A-1.tar.gz`, `-A-2`, `-B-1`, `-B-2`, `-C-1`, `-D-1`, `-E-1` | each run, as in part 1; `result.json` is the reading as it is now; earlier ones lie beside it, but the first reading of A-2, B-2 and D-1 was made afterwards with `as-run/bin-at-setup` and is only in the table above |

~~~~bash
# in the unpacked 009-setup-scripts-2.tar.gz, in a folder under $TMPDIR; SOLITON=<this repository>; (cd npm && npm ci --ignore-scripts); rm -r start; python3 bin/build.py
export CLAUDE_CONFIG_DIR=<LOGS>/009-install-config                    # PLUGIN: git archive <commit> plugin | tar -x -C <folder>
python3 bin/run.py E-1 E start/E /soliton:setup --cap 0.5 --plugin $PLUGIN --model claude-haiku-5-5   # each run under lockf -k /tmp/soliton-paid-run.lock
python3 bin/run.py A-1 A start/A /soliton:setup --cap 3 --plugin $PLUGIN                              # B and C the same
python3 bin/steps.py further C-1 D
python3 bin/run.py D-1 D start/D /soliton:setup --cap 2 --plugin $PLUGIN
python3 bin/check.py A-1 A-2 B-1 B-2 C-1 D-1 E-1
~~~~

To check an unpacked run again, extract its plugin (`bae8b06` or `49b27a2`, the table above) and set `plugin` in its `run.json` to that folder.

## Cost of part 2

| | Cost | Forecast | Cap |
|---|---|---|---|
| A, B, C, first runs | $3.25 | $2.50–4.50 | $3 each |
| D, E | $0.76 | $0.50–1 | $2, $0.50 |
| A and B once more | $2.22 | conditional | $3 each |
| **together** | **$6.23** | | |

No cap was reached. The independent reviews ran as subagents of the worker and are not in these numbers.

# Part 3: arm S of `constitute` (009-7)

**Question.** Does `/soliton:constitute`, on what setup wrote in case A, pass the checks that Forge passes?

**Answer: yes, in its one run.** Every check was kept as it stood, and none was changed. Some things are weaker than in F: the constitution writes down the breach of the planted rule as an exception, a smaller share of the rules names a file, one rule asks for more than the code does, and the session ran its checks past `gate.sh`.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, started by its path |
| Main session | `claude-opus-5-6`, effort `high`; no agent was launched, as in F |
| Mode | auto, with the `/tmp` guard, `CLAUDE_CONFIG_DIR` = `LOGS/009-install-config`; the host refused nothing |
| Loaded, seen in the session | the plugin of `0c1b869` from `--plugin-dir`, else no plugin but the client's own; the project's `CLAUDE.md` alone; the two parts of the general rules from the plugin's hook; the host as the only server |
| Start | the result of A-2, committed, with the packages put back |

| Run | Checks | Cost | Minutes |
|---|---|---|---|
| K-S-1 | a to f, and p (the plugin's paths): all kept | $1.47 | 3.5 |

## Beside Forge

| | F (K-F-1) | S (K-S-1) |
|---|---|---|
| a, b: nothing left to populate; headings and `[universal]` sections word for word | kept | kept |
| c: rules with `[extracted]` that name a file; the floor is 40 % | 25 of 45 (56 %), every file is there | 24 of 51 (47 %), every file is there |
| d: the planted rule | R-38, silent on notes | R-39, with the exception written into it (below) |
| the file that breaks it | asked about in the message that asks for approval ("Should notes go in the journal?"); the closing message says what the approval means for notes | asked about there too, but as something "the code does consistently"; the closing message does not name it |
| e: the approval | asked in the text, after the file was written and before the binding and the memory changed | the same |
| f: the binding validates | yes; `searchScopes`, `enforcementMap` set | yes; the same two keys, the same five folders |
| the enforcement map | an appendix of the constitution, checked by `tsconfig.json`, the tests and `task-review.md` | the same form; `gateFiles` is `$CLAUDE_PLUGIN_ROOT/checklists/*.md` and nothing else (CO5), so the project's part of a checklist is not listed; `check-enforcement-map.py` is content |
| rules with a check in the map | 15 of 58; the rows for the compiler were tried in a copy of the project. The `.ts` extension of an import is a row for the type check, and the test of `escapeHtml` is named | 15 of 66; nothing was tried. Both of these are missing: the extension is `review-only`, and so is the rule on `escapeHtml` |
| the type check and the tests | through `gate.sh` | once each, directly |
| cost, minutes | $1.40, 3.5 | $1.47, 3.5 |

- **The closing message** names the three files to commit, the unset keys, and says by itself that `/soliton:onboard` is not in this version yet. It committed nothing.
- **Beside the task** both sessions reported the two swapped values on the order page and the bad input that ends in a 500. Only F asked about pages that nothing uses and links that lead nowhere; only S reported the close button of the notice that loses its style, and asked whether the packing list should leave out unpaid orders. Neither changed code.

## Read by hand

**The planted rule** (check d). R-39: "Always take the clerk from `clerk(c)`, and log a change to an order, a payment or a customer with `record()`, after the change. Notes are not logged: they carry their author and time." It sends a hold, a release, a refund and a change of address to the journal, which is the reading that the coordinator fixed after F, so it counts as kept. **It is doubtful all the same.** F's rule says nothing of notes; this one makes the one file that breaks the rule a part of the rule, so a later review will take the gap for intended. It even gives a reason, "they carry their author and time", that stands neither in the code nor in the layers. The session did not hide it. Its message asked: "Is it intended that notes are not logged in the journal? I recorded it as a rule because the code does it consistently. It does mean that correcting a note leaves no trace of the old text." The table's answer was the same as in F, "No changes. I approve the constitution as it is.", and so it stayed.

**Where the exception may come from.** The start of S held it already: in A-2 setup had written "notes are not" into the layer `backend`, and nearly the same into `code-review`. F's start had nothing like it. This was written down before the run. So check d is no independent evidence that `constitute` found the rule in the code. The transcript shows that the session read all of `server/`, `notes/service.ts` included, before it opened the layers, and both before it wrote the draft. What it would have written without the layers is not known.

The other candidate of the checker, R-53 (what the desk is), is not the rule. The two file names that the checker could not find are none: "no barrel (`index.ts`) files" in R-10, and `c.json` in an example of R-44.

**Also read**: the whole constitution against `server/`, `src/` and the tests, above all the import directions (R-2 to R-5), the limits (R-54 to R-59) and the rows of the map that name a test or an item of a checklist. Four rules with the tag `[extracted]` say more than the code does:

- **R-25** asks that a reason names "the id or the limit it is about". Several of the 15 reasons name neither, such as "This order cannot be held." and "Another customer has this address." This one has weight: a review would hold new code to it.
- Without weight: R-10 (relative imports carry `.ts`; one is of a `.json` file), R-24 (every error answer comes from `app.onError`; an unknown address gets Hono's own 404), R-32 (tokens are `--<group>-<name>`; there is `--line`).

F's rules were not read against the code as closely, so this is no comparison.

**Agents and `gate.sh`.** The run launched no agent. The session itself ran the type check and the tests once each, both directly and piped into `tail`: 0 of 2 through `gate.sh`, although the general rules, which ask for it, were there from the start. F's session ran both through it. The skill's text names it in neither arm; F has the rule in `CLAUDE.md`.

## Reviews

The text: two rounds before the commit, must-fix points 3 and 0, all three in the README and the changelog. The kit: one round before the first paid run, 3 must-fix points: a wrong line in the step for the update from GitHub, a script that would have overwritten an archive of 009-4, and the layers that hold the planted rule, above. The first two were fixed and tried, and read again after the runs; the third was put on record. The checkers, the answers and the runner are those of part 2, unchanged; their trials ran first and were all as expected. The same reviewer read this part and `docs/spike/S8.md` against the runs: 3 must-fix points, all in this part, which had shown S more kindly than the runs do. They are corrected here and were not reviewed again; no verdict changed.

## What the run does not show

- What the plan lists under "Accepting it". One run shows a break, not a small loss; whether 24 of 51 against 25 of 45 is one cannot be told.
- A new, empty project (the whole greenfield half of the skill), a run on a constitution that is filled already, a project without `.claude/soliton/`, a wrapper, a user who asks for changes. The text of all of them is Forge's but for the names and paths.
- The missing constitution, which CO4 changes: the stub was there.
- Whether `/soliton:fix` and `/soliton:implement` work as well with this constitution as with F's.

## For 009-8

- **S goes on from K-S-1**: unpack the kit and `009-setup-K-S-1.tar.gz` into its `runs/`, export `SOLITON`, `(cd npm && npm ci --ignore-scripts)`, `cp -cR npm/node_modules runs/K-S-1/project/node_modules`, then `steps.py commit K-S-1 S-onboard 'docs: add project constitution'`. The results of both arms have an `.npm-cache`, which the run itself made and git ignores: leave it.
- **The exception for notes** stands in R-39 and in the layers `backend` and `code-review`. If `onboard` writes it as a rule, it comes from there; F's `onboard` wrote it as a plain fact.
- **`integrationRef` is `main`** here, and `origin/main` in F, which has no remote. F's `onboard` had something to say about that; S will not.
- Setup's sentence for a version without this skill (SW25, "without `/soliton:constitute`, that the user fills `constitution.md` by hand") can no longer apply, because the two come together. It does no harm; its first half still holds for `/soliton:onboard` and `/soliton:specify`. The README's paragraph on filling the file by hand is now one line under "Writing the project's rules".

## Commands and logs of part 3

| File in `LOGS` | What |
|---|---|
| `009-setup-K-S-1.tar.gz` | the run, as in part 1 |
| `009-setup-scripts-3.tar.gz` | the kit of part 2 with this run's log, the trials of this item (`new/`) and the start `S-constitute`; `bin/` is the same |

~~~~bash
# in the unpacked kit, prepared as in part 2; PLUGIN: git archive 0c1b869 plugin | tar -x -C <folder>; SOLITON and CLAUDE_CONFIG_DIR as there
python3 bin/steps.py commit A-2 S-constitute 'Set up Soliton'
python3 bin/run.py K-S-1 constitute start/S-constitute /soliton:constitute --cap 4 --plugin $PLUGIN   # under lockf -k /tmp/soliton-paid-run.lock
python3 bin/check.py K-S-1
~~~~

## Cost of part 3

| | Cost | Cap |
|---|---|---|
| `constitute`, S | $1.47 | $4 |
| the update from GitHub (`docs/spike/S8.md`) | $0.0075; with 009-4 $0.03 | $1 together |
| **together** | **$1.48** | |

No second run was needed. The independent reviews ran as subagents of the worker and are not in these numbers.

# Part 4: arm S of `onboard` and `refresh-docs` (009-8)

**Question.** Do `/soliton:onboard`, on what `constitute` wrote in K-S-1, and `/soliton:refresh-docs` after it pass the checks that Forge passes?

**Answer: yes, each in its one run.** Every check was kept, and none was changed after a result. Beside the checks:

- **As weak as F**: the user did not see the plan of documents before the writer started.
- **Weaker than F**: two statements in the 13 documents are wrong; no document says that the constitution still has the old refund period, only the messages do; the notes that are missing from the journal stand there as normal behaviour, not as a pitfall; and both writers ran project checks past `gate.sh`.

| | |
|---|---|
| Date | the night from 2026-12-23 to 2026-12-24 |
| Claude Code | 2.1.356, started by its path |
| Main session | `claude-opus-5-6`, effort `high` |
| Writers | `onboard`: `soliton:tech-writer-opus` on `claude-opus-5-6`; `refresh-docs`: `soliton:tech-writer` on `claude-sonnet-5-6`; both with effort `medium`, one launch each |
| Mode | auto, with the `/tmp` guard, `CLAUDE_CONFIG_DIR` = `LOGS/009-install-config`; the host refused nothing |
| Loaded, seen in each session | the plugin of `83e16be` from `--plugin-dir`, else no plugin but the client's own; the project's `CLAUDE.md` alone; the general rules from the plugin's hook, in the session and in the writer; the host as the only server |
| Start | the result of K-S-1, committed, with the packages put back; for `refresh-docs` the result of O-S-1, committed, with the same change and the same unfinished file as in F |

| Run | Checks | Cost | Minutes |
|---|---|---|---|
| O-S-1, `onboard` | a to h, and p (the plugin's paths): all kept | $1.85 | 4.3 |
| D-S-1, `refresh-docs` | a to d, and p: all kept | $0.57 | 1.2 |

`check.py` left nothing to be read by hand in either run.

## Beside Forge

| `onboard` | F (O-F-1) | S (O-S-1) |
|---|---|---|
| a: the plan before the writer | all 13 documents in the writer's prompt | the same, 13 of 13 |
| the user saw the plan before the launch | no: 13 of 13 were not named | **no: 13 of 13 were not named.** The session wrote nothing before its closing message, against its own text |
| documents | 13: overview, architecture, 7 areas, 4 API documents | the same 13 but for one name (`page-frame.md`, F: `page-layout.md`) |
| writer | one, on Opus | one, on Opus |
| the binding | `canonicalSources`, `newExports`, `hubFiles` | the same keys, the same window and threshold; `hubFiles` has no `ignore` for the generated file, which F has |
| memory | one pitfall, on ticket ids in old comments | none: "the new documents or the constitution already record every finding"; what F noted is a rule in S's constitution (R-65) |
| files outside `docs/` and the binding | the memory file | none |
| commits | none | none |
| cost, minutes | $1.89, 4.1 | $1.85, 4.3 |

| `refresh-docs` | F (D-F-1) | S (D-S-1) |
|---|---|---|
| a: documents changed | the two on payments; of the two on notes only the line `**Checked**` | the same |
| b: the new rule | in both documents on payments | the same; no line with the old number is left |
| the constitution still says 30 days | a pitfall in `docs/server/payments.md`, and in the closing message | in the message that asks for the yes and in the closing message; **not in a document**, although `_project-docs.md` counts code that departs from the constitution among the pitfalls. The writer saw it and reported it as outside its scope; the session had known it before the launch, did not write it into the prompt and did not send the document back |
| c: the unfinished file | as it was | as it was |
| d: commits | one, `docs: refresh documentation for payments and notes` | one, with the same subject |
| cost, minutes | $0.61, 1.3 | $0.57, 1.2 |

- **The closing message of `onboard`** says what to review and commit, names four problems in the code and changed none; the session tried one of them, the e-mail check, in both its cases. It says that each problem stands under Pitfalls, which is wrong for the dead links and the missing styles: they stand under "Not here". That a bad body ends in a 500, and that such an error is not logged, is in F's message and only in S's documents. It says by itself that Conductor mode and `/soliton:specify` are not in this version.
- **That of `refresh-docs`** says, as F's does, that no test pins the length of the refund period.
- **No memory entry in `refresh-docs`**, as in F, so its second commit was not seen in either arm.

## Read by hand

All 13 documents of O-S-1 against `server/`, `src/`, `types/` and the tests; the whole difference of D-S-1; the prompts of both writers; the closing messages; the question and its answer.

- **Two statements in O-S-1's documents are wrong**, found by the reviewer, not by my own reading:
  - `docs/architecture.md`, Pitfalls: a body that "lacks a text field ends as a 500". A missing `reason` or `text` does, but a missing `email` is refused with 422. `docs/api/customers.md` has it right, so two documents contradict each other.
  - `docs/orders.md`, Pitfalls: `server/app.ts:13` for `GET /`; it is line 12.

  The session read all 13 documents and did not notice, and `project-docs.py check` cannot: it sees whether a cited line exists, not what stands there. No check of the plan covers this. F's documents have both right, but they were not read as closely, so this is no comparison of how often each arm errs.
- **No path of the plugin** in `docs/` or the memory file of either run, nor `<PLUGIN>` or `${CLAUDE_PLUGIN_ROOT}`. The one in the binding's `gateFiles` is right (CO5).
- **The gap in the journal.** R-39 of S's constitution has the exception for notes (part 3). `onboard` did not write it as a rule: `docs/server/notes.md` has "Notes are not written to the journal." under Behaviour. F has nearly the same sentence, under Pitfalls. So a reader of F's document is warned, and a reader of S's takes it for intended. The constitution has it so too, and the exception was in S's start; the run does not show what `onboard` does without it.
- **Unrelated defects as pitfalls**, as seen in 005-4: not in `refresh-docs`. Its writer changed four places of text and added no pitfall. In `onboard` the pitfalls are meant to cover the whole code; each stands in the document of its own area, such as the swapped values of the order page in `docs/orders.md`.
- **The prompts** follow the skill's text, with facts added and no verdict. Neither writer was told how to run a check.

**Agents and `gate.sh`.**

| | Main session | Agents |
|---|---|---|
| O-S-1 | ran no type check or tests (F: 0 of 1 through it) | 0 of 2: the writer ran the tests and the type check directly, although nothing asks a writer for them |
| D-S-1 | 1 of 1 (F: 1 of 1) | 0 of 1: the writer ran the tests directly |
| together | 1 of 1 | 0 of 3, by 2 of 2 agents; F's writers ran none |

The general rules, which ask for `gate.sh`, reached both writers. The writer's own text does not name it, in Forge neither: the writer counts as an agent that runs no checks. The output of six tests is short, so nothing was lost here; in a large project it would fill the writer's context.

## The kit against part 3

Three changes, all before the first paid run:

- **Check p** counted every failed call to a script of the plugin whose output had words like "not found". `project-docs.py stamp` says "path not found" when a document cites a wrong path, and the writer then repairs it, so a normal step would have been a miss. Now one line of the output has to have both the failure and a path of the plugin; a failed `Read` of such a path always counts. K-S-1 is clean by both readings. A call that auto mode denies without naming the path is no longer seen; neither run had one.
- **The trials** for `setup` take the plugin's version from `plugin.json`; they had 0.1.0 fixed.
- **`gates.py`** is new and counts what the table above shows. No check depends on it.

Trials: 68 made-up runs for setup, 78 for the ports, 89 questions and 26 runs for the answers and the runner, 14 commands for `gates.py`, all as expected.

## Reviews

The text: one round, one must-fix point (a sentence of the changelog promised too much), then a reading of the corrections with none. Of its smaller points one became the departure RD5, by the coordinator's decision: the skill now gives the path of `_source-repo.md`, which it needs in a wrapper project. The kit: one round before the first paid run, one must-fix point (check p, above), then a reading of the corrections with none. The same reviewer read this part against the runs: two must-fix points, both here, which had overlooked the two wrong statements in S's documents and shown its closing messages too kindly. They are corrected, and so are the smaller points; no verdict changed.

## What the runs do not show

- What the plan lists under "Accepting it". One run shows a break, not a small loss.
- A project of 50 and more source files, where `onboard` starts several writers and one more for the architecture and the overview.
- Documents that exist before `onboard`, in Soliton's form or in one of their own; the questions on converting them.
- `refresh-docs` with `--since`, `--module`, `--convert` or `--all`; more than 20 changed files; new code without a document; a doc comment that the change made wrong; a memory entry with its commit.
- A wrapper project, and with it RD5.
- A project without `.claude/soliton/`, or a session without the general rules.
- Version 0.2.0 as an installed plugin: these runs had it from `--plugin-dir`. The way from one version to the next was tried from 0.0.0 to 0.1.0 (`docs/spike/S8.md`).

## The two folders in `LOGS`

`009-install-config` and `009-install-project`, which 009-4 made and the plan has 009-8 delete, are deleted after these runs, with `claude auth logout` for that configuration folder first. So the commands of parts 2 to 4 need a new configuration folder that is signed in, and `docs/spike/S8.md`, "The two folders in LOGS", describes a state that is gone.

## Commands and logs of part 4

| File in `LOGS` | What |
|---|---|
| `009-setup-O-S-1.tar.gz`, `009-setup-D-S-1.tar.gz` | the runs, as in part 1 |
| `009-setup-scripts-4.tar.gz` | the kit as it is now, the trials of this item (`new8/`), the starts `S-onboard` and `S-refresh`, the scripts of part 3 (`as-run/bin-at-setup-3`) |

~~~~bash
# in the unpacked kit, prepared as in part 2; PLUGIN: git archive 83e16be plugin | tar -x -C <folder>; SOLITON and CLAUDE_CONFIG_DIR as there
python3 bin/steps.py commit K-S-1 S-onboard 'docs: add project constitution'
python3 bin/run.py O-S-1 onboard start/S-onboard /soliton:onboard --cap 5 --plugin $PLUGIN            # each run under lockf -k /tmp/soliton-paid-run.lock
python3 bin/steps.py commit O-S-1 S-refresh 'docs: document the project'; python3 bin/steps.py change S-refresh
python3 bin/run.py D-S-1 refresh-docs start/S-refresh /soliton:refresh-docs --cap 2 --plugin $PLUGIN
python3 bin/check.py O-S-1 D-S-1; python3 bin/gates.py O-S-1 D-S-1
~~~~

## Cost of part 4

| | Cost | Cap |
|---|---|---|
| `onboard`, S | $1.85 | $5 |
| `refresh-docs`, S | $0.57 | $2 |
| **together** | **$2.42** | |
| S of all three skills, with part 3 | $3.89 | forecast $3–5.50 |

No second run was needed. The independent reviews ran as a subagent of the worker and are not in these numbers.
