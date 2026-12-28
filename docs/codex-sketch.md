# A Codex version of Soliton: a sketch

Written 2026-12-23, revised the same day to the direction the maintainer set, completed 2026-12-24 (section 9) and 2026-12-28 (section 10: how its work is tested and merged): Codex becomes a **full second harness**, made for Codex. It is not a plan: the port of Forge comes first.

**What it is for** (the maintainer, 2026-12-23): the question was whether it is possible, and the answer is kept here. The Codex version will be built by Codex itself, because it knows best how it works. When that starts, this text is completed with Soliton's architecture and rules as they are then. Until then nothing here is ordered, and the questions at the end wait.

**In short.** Scripts run the flow; Codex gets one bounded job at a time. The project's files, their formats and nearly all checking scripts are shared; skills, agents and hooks are not. It grows in five stages, from the review of a finished feature to the whole flow. A question to the user goes through a file, never through a held session. The price: every kind of job needs its own runs to find out how the model fails.

What has a source beside it is known; the rest says inferred, guess or proposal. The sources:

- **[build]** the maintainer's test build of `frg-generate-docs`, ten versions, preview 1 to 7.1, and its first version, instructions only;
- **[runs]** six reports on its runs, 22 and 23 December 2026, kept outside this repository;
- **[trial]** the notes of an earlier trial of Codex as reviewer and test author;
- **[docs]** OpenAI's documentation (`learn.chatgpt.com/docs`, `developers.openai.com/plugins`), read 2026-12-23;
- **[tried]** what I ran with Codex 0.164.0, without a model (one small run in section 9 excepted), and with Soliton at commit `8dfefb7`.

## 1. The test build

**Its form** [build]. A script accepts a plan only when every source file has one owner, and puts the original text into the prompt: the model has no shell and no subagents. One `codex exec` job writes one document as fields of a fixed JSON form, a separate job reviews it, a further one returns exact replacements. With an open finding nothing is published, and the exit code is not 0. The script also holds the retry, the saved results, resuming and the check of the account's limit (exit code 75: "paused"). The model is left with understanding, wording and judging.

**What each version brought** [runs], all on one package of about 125 source files; scored on two lists of 25 questions, one on behaviour and a stricter one on contracts:

| Version | What changed | Result |
|---|---|---|
| Instructions only | – | 3 runs, none passed the final check, yet all ended with exit code 0. Codex printed the full text of 125, 117 and 72 of 125 files. Behaviour list 67 % |
| Preview 1 | scripts start separate read, write and review jobs | 0 of 3 finished: wrong ids and line numbers. Finished with repair scripts: 91 %, still 0 of 3 passed; 9.6 times the output tokens |
| Preview 4 | original source instead of the model's notes; small patches instead of rewriting | 3 of 3 passed, 96 %, 77 % fewer output tokens; the stricter list fell from 83 to 75 %. At high effort two models passed 1 of 2 each |
| Preview 6 | any language; scenarios with exact quotes | 1 run, passed only after the script was corrected |
| Preview 7 | below | 1 run, **did not pass**; a quarter more output tokens than preview 6 |

**From 6.2 to 7.1: a failure is seen, then a guard is written** [build, runs]:

| Version | Failure or limit seen before | What was added |
|---|---|---|
| 6.2 | a helper nobody calls was shown as a usage example; a step named two triggers and quoted one | compiler excerpts stay out of scenarios; the prompt asks for one step and one quote for each action |
| 7 | a person had to choose the files around the package; claims had no quote of their own; documents contradicted each other | `discover` finds related files in a fixed Git state by text; `--facts` collects facts with exact quotes before the writing (45 % of that run's output tokens); one review of the whole set |
| 7.1 | a repair replaced one branch by a copy of another; both overviews said that documents were missing which had just been written, although preview 5 already had a guard against such claims | a validator refuses a repeated step; the overviews get excerpts of the other documents |

7.1 has only local tests: it refuses the saved bad step and accepts the good one. So **no run since preview 4 has passed by itself** (5, 6.2 and 7.1 had no run), and one part of the flow has taken ten builds and about 1,700 lines of script.

**Does this speak for "made for Codex"?** In part.

- *For it*: the same task written as instructions, like a Claude skill, failed three times; the model said so, but the exit code was 0. (Its subagents did not start in any of the three, so this is no clean test of the form.) The cut into jobs and most guards came from runs with this one model family.
- *Against it*: none of these failures is shown to be Codex's own, because no other engine ran on the build. Soliton already checks Claude for wrong quotes too (`verify_citations.py`). The overviews were wrong because the script had not given them the documents. Only two small files, `workers.py` and `budget.py`, 172 of the 1,725 lines, call Codex.
- *My reading* (inferred): "made for Codex" is right as a way of working, since each engine has to be measured on its own. But most guards would probably serve another engine too.

**The limits of these numbers**: one package, few runs; the first series had no fixed model, and at preview 4 model and harness changed together; Codex did most of the scoring; there was no fresh Claude text beside them, so "the two complement each other" is the maintainer's observation, not measured. Above all, the build writes documents from text it is given. Work on code needs a shell and searching: the largest unknown here.

## 2. What is shared

| Part of Soliton | Shared? | Remark |
|---|---|---|
| the project's files: `specs/`, `bugs/`, `docs/`, `constitution.md`, `CLAUDE.md`, memory, the two configuration files, `.claude/soliton/` | yes | plain text. The driver puts what a job needs into its prompt, so the project needs no `AGENTS.md` |
| `lib/`: the formats and rules, and the forms of questions and answers in `_approval` and `_intent-check` | yes | |
| `layers/`, `templates/` | yes | except `settings.project.json` |
| `checklists/` | the items: number, what is checked, severity | the wording is written for Codex (section 9) |
| `scripts/` | nearly all | below |
| the other step files, `skills/`, `agents/` | no; only their rules, as a table | the order becomes code; the author of the Codex version does not see the texts (section 9) |
| `hooks/` | no | the driver does itself what they guard; Codex skips a plugin's hooks until a person trusts them [docs] |

**The scripts** [tried]. The tests of all 23 files in `plugin/scripts/` pass without any `CLAUDE` variable (775 tests), and twelve of the scripts worked on a finished feature inside Codex's `workspace-write` sandbox. In that sandbox `.git` is read-only and `git commit` failed, so **the driver commits, outside the sandbox**. Only what reads Claude's transcripts cannot be shared: `wave-preflight.py --runner`, and since then `nested-pending.py` and `spec-cost.py`.

## 3. Where it lives and how it starts (proposal)

- **Place**: `codex/` beside `plugin/`. The build copies the shared files in, because an installed plugin is copied into Codex's cache [tried]; a test fails when a copy differs.
- **Install**: a Codex plugin listed in `.agents/plugins/marketplace.json` [docs], so that Claude users are not offered it. It only delivers the files; a plain clone does the same. The project is not touched. Open: whether an update reaches the installed copy, and a launcher that finds it.
- **Start**: one command in a shell, `soliton-codex implement specs/001-x`. A person, a CI job or a tool like Orca runs the same line and reads the exit code: 0 done, 10 waiting for answers, 75 paused at the limit, anything else not done. Nothing names Orca. It is not started inside a Codex session, where `.git` would be read-only and the network off.
- **A finding**: Codex 0.164.0 installs today's Claude plugin without a warning and lists its skills [tried].

## 4. Two harnesses, one repository (proposal)

- A feature, its branch and its working tree belong to one harness at a time; different features run side by side in different worktrees. A reviewer from the other side reads a fixed commit in a copy, and the owner commits its report.
- **A hand-over** happens only where everything is in git: after an approved spec, plan or breakdown, after a wave of tasks, before or after the review. Needed: no `wip.md`, a clean tree, a review record for each finished task, no open `Batch gate pending:` (that line is in `session-state.md`, which git ignores). The taking side starts with the shared checks. In the middle of a task: finish it or roll it back.
- **Never at the same time**: two harnesses changing one branch or tree; a squash while the other reads the branch; two runs choosing the next bug or feature number.

## 5. The parts, in the order of building

| Stage | Part | What makes it hard |
|---|---|---|
| 1 | review | false findings; it has to search the code. In [trial] the one review of a whole feature gave the only new finding, four of single tasks gave none |
| 2 | implement | the first job that writes code: shell, tests, a repair that must not break something else (the failure of preview 7) |
| 2 | fix | the diagnosis needs the user's yes |
| 3 | verify | proof for each criterion, not an opinion; its intent check asks the user |
| 3 | finalize | `wip-commits.py` does the squash; summary and lessons need judgement |
| 3 | docs (`onboard`, `refresh-docs`) | exists as [build], but has no clean run since preview 4 |
| 4 | research | finding everything; `discover` is a first answer, by text only |
| 4 | spec, plan | asking the right questions; the talk with the user; the independent gates |
| 4 | breakdown | tasks small enough for one job |
| 5 | the whole run | one command from request to pull request; the driver is its own conductor |
| 5 | setup, `constitute` | many questions about the project. Until then the Claude plugin sets a project up |
| 5 | `review-pr` | needs the network and `gh`, so the driver fetches and the job only reads |
| 5 | `audit`, `decompose`, `security`, `report-bug` | the code for an audit does not fit into one job; the others are small |

**How questions and answers travel.** Forge already solved this for its conductor: a runner writes its questions to a file, stops as "blocked", and a *fresh* runner goes on with the answers. The driver does the same:

1. A job returns its questions in a fixed form: the question, why it is open, two to four options, the recommended one first. The script refuses a form that is not complete.
2. The driver writes them to a file with a round number, in the form of today's `gates/spec-items.md`, and commits it. For a feature the file lies in `specs/<feature>/`. A bug has no such folder, so there the diagnosis, the question and the answer go into its file in `bugs/`, which the driver creates if needed. For a spec or a plan the user also gets the reader's version, as now.
3. **A person at a terminal** is asked at once, one question at a time, and the run goes on. **Without a terminal** the driver ends with exit code 10. The session or tool reads the file, asks its user, calls `soliton-codex answer specs/001-x --round 2 1=2 2="free text"`, and repeats the first command. An old round is refused; while a question is open, the command ends with 10 again.
4. The driver, not the model, writes each answer word for word into `history.md` (for a bug into its file), with date and the way it came in.
5. The next job is new. It gets the request, the report, all questions with answers and the draft. New questions make a new round. An answer that changes a spec or plan sends it through the gate again; `Approved` is set only when no question and no change is open.

Which points ask at all follows Forge's table for its conductor (`_autonomous-mode.md`); the diagnosis of `fix` asks always.

`codex exec resume` can continue a session [docs], but I would use it at most to save tokens: a session lies on one machine, no script can check it, and the other harness cannot take it over. The price of files is that each round reads the input again. What stays hard: an answer that is itself a question (a small extra job), and a tool that answers by itself instead of asking its user (it can only be recorded).

## 6. The road: five stages

Sizes are guesses.

| Stage | Brings | Size | Before the next one starts |
|---|---|---|---|
| 1 | the base (jobs, answer form, saved results, limit, exit codes) and **review** | 1 plan | it finds the planted defects of an exam its author never saw (section 10); on three real features the maintainer confirms most of its findings; an interrupted run resumes |
| 2 | **implement, fix**: Codex builds Claude's approved breakdown | 2–3 plans | three runs of the frozen feature of 003, two clean; both cases of 005 clean; two real features built without repairing the harness by hand |
| 3 | **verify, finalize, docs**: Codex finishes what it built | 2 plans | the starts of `verify` and `finalize` of 008 clean once; docs passes by itself on two projects; a real feature ends in one commit |
| 4 | **research, spec, plan, breakdown**: Codex starts a feature | 3 plans | each start of 006 and 007 clean once, with its table of answers |
| 5 | **the whole run**, setup and the rest | 2–3 plans | the road ends when a real request reaches a pull request without a repair by hand |

**A shorter road** (proposal, 2026-12-28). Forge 1.82.0 made the light path the normal way of a task: one page of plan, the code, one final review. Once Soliton has it, the order would be: the base and the review; the light path and `fix`; the full path only when both work and it is needed. The first stage can start when the light path has gone through one live run in Soliton.

The road may stop after any stage. Stage 1 comes first although stage 2 brings more finished work: it builds what every job needs, where a mistake can damage nothing.

**Cost and risks.** The road is at least as long as the port of Forge (the brief: 8 to 10 plans). A change to a part that both have is written twice and measured twice, or the two drift apart. Codex itself changes fast. The form is unproved for code. Runs use up an account's limit quickly. Guards can fit one test project too closely, so the real features should come from different projects.

**Measuring "relatively the same"**: on the frozen examples (`docs/measurements/`), against the spread of the control, not for equality: Forge was clean in 2 of 3 runs of `implement`, by a checker corrected after them. Checks of the result (statuses, commits, hidden tests, conventions) serve both sides; those that read Claude's transcripts have to read the driver's saved prompts instead, which `check.py` of 003 cannot do yet. "Complementing" shows only on real features: count the confirmed findings that only one of the two had.

## 7. A third engine, and Claude on the driver

**A third engine** would take over the project files, the formats, the checks, the flow and the question path. The cut of the jobs, the prompts and the guards would be tried again by runs, and changed where they fail. A common layer now would be a guess about an engine nobody has measured. The one cheap thing from the start: **keep every call of Codex in one or two files**, as [build] does.

A short look says that the calls are alike, not equal. Google's tool for personal subscriptions is now Antigravity CLI, no longer Gemini CLI: runs without a person, a fixed answer form, usage figures, a sandbox switch, and a command that prints what is left of the limit (`antigravity.google/docs/cli`). Grok Build has runs without a person, usage figures, read-only and workspace sandboxes; a fixed answer form is mentioned only in passing, the limit not at all (`docs.x.ai/build`, user guide in `xai-org/grok-build`). Read 2026-12-23, nothing tried.

**Claude on the same driver?** Possible, since `claude -p` runs without a person. Better: no step can be skipped, and both sides are measured alike. Worse: the live talk is lost, and the plugin is measured while the driver is not. So not now. If stage 2 turns out steadier than the plugin's `implement`, compare that one part.

## 8. What to do differently now

1. Keep Claude's transcripts out of shared scripts; what reads one stays in a file of its own.
2. Write the format of a new project file into `storage-rules.md` or a template, not only into a skill.
3. Keep questions and answers in files, in the forms of `_approval.md` and `history.md`, when `specify` and `plan` are ported (006-5, 007-3).
4. Put nothing more that the next step needs only into `session-state.md`.
5. In new checkers, keep the checks of the result apart from those of the session.
6. One sentence in `plugin/README.md`: this plugin is for Claude Code only, although Codex can install it.

## 9. How Codex's own texts are written

Decided by the maintainer on 2026-12-24: Codex gets texts of its own, in a source folder of its own (`codex/`), and **its author does not see Soliton's or Forge's texts**. The reason: a model that has a text to copy takes the easiest way and copies it, and the wording made for Claude seems not to suit Codex. That is an observation, not a measurement: in the three failed runs of section 1 the subagents did not start either, so wording and form were not told apart.

**The border.** What has to come out is shared: the formats, the checks, the project's files, the items of the checklists. How the model is asked for it is not.

**The way:**

1. **Claude writes a table of rules for each part**, before Codex starts: the rule, the failure it prevents, how to check that it was kept. It says what must come out, never how to ask for it, and holds no sentence ready for a prompt. The items of the checklists come in the same form, with their numbers. For example: "The breakdown adds nothing that the plan does not have | added tests stopped a build on a missing dependency | every file of a task stands in the plan or is marked as an addition".
2. **A reviewer who did not write the table** compares it with the texts. A rule that is missing here is lost without a trace, because the author cannot miss what it never saw.
3. **Codex writes its instructions and its driver** from the table, the formats, the checking scripts and the frozen examples, and runs them on those examples.
4. **Claude compares the result with the table**: where is each rule carried out? For a missing one the author gets the number of the rule and an example of the failure, not Soliton's wording.

The table of a part is written after that part is ported from the newer versions of Forge, or it is written twice.

**Keeping the texts out of reach.** A folder of its own is not enough: the ordinary sandboxes of Codex limit writing, and a command in the `read-only` one read Soliton's skills and the Forge snapshot from another folder without a question [tried]. Three things together:

- **A folder without the texts**: a new directory outside this repository and its worktrees, with only the four inputs of step 3. No clone and no worktree: their history holds the texts. The result is copied into `codex/` from outside. The scripts it gets are read for comments that quote the skills.
- **A permission profile that allows reading only that folder and the system's minimum** [docs, a beta feature]:

  ```toml
  default_permissions = "clean"

  [permissions.clean.filesystem]
  ":minimal" = "read"

  [permissions.clean.filesystem.":workspace_roots"]
  "." = "write"
  ```

  With it a command read and wrote in its folder, and was refused Soliton's skills, the Forge snapshot, Forge's own repository, `~/.claude` and a symbolic link to a skill. One small run of `codex exec` (`gpt-6.1-terra`) was refused in the same way [tried]. Allowing only the folder is safer than denying a list: copies of the texts lie in several places (worktrees, plugin caches, Forge's repository).
- **No other ways in**: this repository is public, so web search and the network are off; no MCP servers, which run outside the sandbox [docs]; a Codex home of its own, without the user's plugins, skills, hooks and `AGENTS.md`.

Not settled: whether a file tool of Codex that is not a shell command keeps to the profile (the documentation does not say, and in the run the model did not try one); and the tools of the system, since `git` and `python3` of Xcode worked in the profile only with error messages about their caches. Before the work starts, a run that asks for a text by its path has to be refused, and the finished texts are searched for sentences taken from Soliton's.

**The simplest wall is another computer** (the maintainer's proposal, 2026-12-24), one that never had Soliton or Forge on it. It gets the folder of step 3 and sends back the finished one through a repository made only for that (section 10), never through a clone of this one. Then no file tool can reach the texts and the profile is a second guard only. Web search, network and MCP stay off there too, because this repository is public. On this computer the profile is needed, and a separate user or a container if it fails the test above.

## 10. How its work is tested and merged

Agreed with the maintainer on 2026-12-28. Nothing of it exists yet.

**Two roles, never mixed:**

| Role | What it does | What it must not see |
|---|---|---|
| **Author** | writes the texts and the driver, on the other computer | this repository, the texts of Soliton and Forge, the exam and its reports |
| **Executor** | runs a finished version on a project; writes nothing into `codex/` | the answers of the exam |

Nothing the executor sees reaches the author, so an exam may run on this computer, beside the texts.

**The exchange repository**: private and separate, with a history of its own that never held the texts. The maintainer pulls and pushes on the other computer; Codex has no network there.

- *To the author*: the table of rules, the formats, the shared scripts, the training projects; later the numbers of broken rules, each with a description of the failure, and new copies of the shared scripts.
- *From the author*: the finished folder, and requests for a change in a shared script.
- *Never in it*: a report of an exam, an exam project, a text of Soliton or Forge.

**The author's own tests**: a few small training projects, cleaned of every file of Soliton and Forge, with known defects. Each run is a process of its own on a fresh copy, started from the author's folder, and the author reads only its log and result. A session without network can probably not start another Codex (inferred). So the maintainer starts a run with one command, or a small script outside the sandbox does.

**The exam** is run by the coordinator on this computer, on projects the author has not seen. The executor's permission profile allows only the project's folder, so that it cannot read the answers. The six planted defects of 008 are described in this public repository (`docs/measurements/008-review-verify-finalize.md`): they serve as training, and an exam needs new ones, kept outside the repository. What goes back is the number of the rule and the failure shown on *another* example; otherwise the next version is fitted to the exam.

**The way into `main`:**

1. The maintainer pushes a finished version to the exchange repository.
2. The coordinator replaces the whole content of `codex/` with it, on a branch of this repository.
3. Checks: every rule of the table is carried out; the tests pass; no sentence is taken from the texts of Soliton or Forge; nothing outside `codex/` has changed; the copies of the shared scripts equal the originals (a test).
4. The exam, then an independent review, a pull request, the merge. One delivery is one commit that names the version it was taken from.

Nobody repairs `codex/` here: the next delivery would overwrite it. A shared script is changed in `plugin/`, by a plan, and its new copy goes to the author.

## 11. Questions before the first stage

1. **When does stage 1 start?** (Proposed since: section 6, "A shorter road".) (a) after the trial of Soliton on a real project; (b) once `review` is ported (008-4), beside the rest; (c) now. *Recommended: (a): until then the formats can still move, and the trial shows what the flow itself gets wrong.*
2. **Where do Codex's findings go?** (a) a report of its own beside `review.md`; (b) into `review.md`, marked with their author. *Recommended: (a): it stays visible who found what.*
3. **Which model, and how much of the limit may the runs use?** (a) one model fixed by its full name, and runs that stop while a set part of the weekly limit is left; (b) the user's default, no reserve. *Recommended: (a). OpenAI suggests `gpt-6.2-sol` for everyday work [docs]; the measured runs used `gpt-6.1` models.*

Later, before stage 2: how much Codex may do on the machine when it writes code, and whether `codex/` must follow every change of the plugin at once or may lag behind.
