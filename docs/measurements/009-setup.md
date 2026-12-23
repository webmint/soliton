# 009: setup, `constitute`, `onboard` and `refresh-docs`, measured

Result of the measurement in `plans/009-setup.md`, section 9. **Part 1** (work item 009-5): the made-up projects, the answers, the checkers, and the control, arm F, of the three ported skills. The setup cases A to E (009-6) and arm S (009-7, 009-8) follow.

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

## For 009-6 to 009-8

- **Run the trials again first**: `bin/try.py setup` and `bin/try.py ports` side by side, and `bin/tryrun.py`; together about a minute. They take the presets and templates from `plugin/` and put a stand-in where one is missing. In this row the presets `backend`, `db`, `infra` and `testing` and all three templates were stand-ins made from Forge's files. No setup check has seen a real session yet.
- **`CLAUDE_CONFIG_DIR`** reaches the session and the trust step, and the checker looks for the transcripts there. Not tried with a real session.
- **Read by hand first** what `check.py` prints under "by hand". The result file names each such line and what was read. In `constitute`, look too whether the approval was answered with a yes.
- **The refused write of the settings** (S33b): the host or the runner saves the last JSON block with `permissions` that the session showed, and logs it. Tried with the stand-in only.
- **Case E**: a question in the text is not answered, one by tool gets the first option; either is a miss of check 9.
- **S starts from the result of case A**, committed by `steps.py commit A-1 S-constitute`. The rules, the paths and the change are the same as in F.
- The README of the archive has every command.

## Not tested

- What the plan lists under "Accepting it". One run shows a break, not a small loss.
- Whether Forge would show the plan of documents, or name a file for more rules, in another run.
- The second commit of `refresh-docs`, for a memory entry: only on a made-up run.
- What `refresh-docs` does with a doc comment that the change made wrong: the change leaves none wrong.
- Arm S's check p (the plugin's paths) and all setup checks: only on made-up runs.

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
