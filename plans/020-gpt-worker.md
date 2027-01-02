# Plan 020: GPT as a second worker

Soliton today runs on one maker's models. The maintainer's order of 2026-12-30: with the plugin installed, a coordinator gives one ticket to a worker on Claude and another ticket to a worker on GPT, and both bring it to a pull request by the same rules. Written against `main` at `4dceef1`. The way was agreed earlier and tried since: `docs/codex-sketch.md`, sections 2, 5, 6, 9 and 10. Where this plan differs from the sketch, section 6 says so. On 2026-12-31 the maintainer added: a version that uses GPT alone is wanted as well as mixtures of both makers, and each job may go to the model that fits it.

## 1. Goal

A user with both Claude Code and Codex installs Soliton once for each of them, from the same repository. The work on a ticket is four jobs, and **each job is given to a model**:

| Job | Claude alone | GPT alone | Mixture A | Mixture B |
|---|---|---|---|---|
| Task and plan | Opus | Astra | Opus | Astra |
| Approval | a person | a person | a person | a person |
| Code from the approved plan | Claude | Sol | Sol | Claude |
| Review | Claude | Astra | Claude | Claude |
| Close, up to the pull request | Claude | GPT | Claude | Claude |

The files, their formats and the checks are the same, so a job is handed over by the branch and the plan file, whose `Next` line names the step to do. Which Claude model plans, builds and reviews on Claude's side is not changed by this plan. Nothing changes for a user who has only Claude Code.

Why: two makers' models fail in different places and have separate limits, and each has a strong model for thinking and a cheaper one for writing. That their reviews complement each other is a hope and not measured; section 4 measures it.

## 2. Source

None in Forge: this is an **invention**. The rules come from Soliton's own texts, as tables; the wording for GPT is written by Codex, which never sees Soliton's or Forge's texts (sketch, section 9).

What exists:

- **The skeleton**: a folder of its own outside this repository, with contracts, tables of rules, copies of the check scripts, a training project with its answers, and a permission profile that lets Codex read that folder only. An independent reviewer compared the tables with `plugin/`; what was missing was added.
- **A prototype of part 1, the build from an approved plan**, from a trial: two GPT models each wrote a driver from a short table of requirements, and a hidden exam on one small JavaScript project judged the code.

  | Driver by | Code by | Exam | Time of a run |
  |---|---|---|---|
  | `gpt-6.3-astra` | `gpt-6.3-astra` / high | 3 of 3 | 8 to 10 min |
  | `gpt-6.3-astra` | `gpt-6.1-sol` / high | 3 of 3, no repair round | 11 to 17 min |
  | `gpt-6.1-sol` | `gpt-6.1-sol` / high | 2 of 2 finished; one more stopped at the usage limit, in one more the driver refused its own failing tests four times and gave up | 12 to 17 min |

  No run touched a file outside the plan. So the driver comes from Astra and the code model is Sol. Claude passed the same exam in a quarter of Astra's time.

  **The prototype is not moved in as it is.** It was written before the full table (`requirements/01-build.md`, 81 rules by now) and the contracts, and does not keep them. The review of this plan found: it does not start in a Git worktree or without `AGENTS.md`; it does not write `Next`, so Claude would build again instead of going on at the review; its commits lack `[WIP]`, so the close stops at them; its checks leave no trace in the log of `gate.sh`; its exit codes differ from the contract; it runs the project's tests outside the sandbox; it refuses plans that the plan's form allows (a criterion checked by hand, one tested in two steps, a pattern under Files, files under `Not mine`). Astra delivers part 1 anew against the full table; the prototype is its own starting point.
- **The plan carries the quality.** On one real ticket, two blind readers put code that a cheaper Claude model wrote from an Opus plan close to code by Opus alone (8 against 8.5 of 10), and well above the same cheaper model working from its own plan (5.5). One ticket only. That is why a GPT worker that builds an approved plan comes first.
- **Tried on 2026-12-30** (Codex 0.164.0): one folder can be a Claude plugin and a Codex plugin; each lists only its own skills. A driver started from an ordinary shell starts `codex exec`; from inside Codex's sandbox it cannot, and Orca cannot be reached from there either.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 020-1 | The ground and part 1: the second manifest and marketplace, the place `plugin/codex/`, the tests that guard it, the build as Astra delivers it | mechanical | part 1 passed its exam | claude-opus-5-6 / medium | draft |
| 020-2 | The command, first version: `prepare` for a project, `work` for a branch with an approved plan. It builds, asks through a file, and hands back at the review. Beside it, outside the plugin, a guide for a project whose coordinator starts it through Orca | behaviour | 020-1 | claude-opus-5-6 / high | draft |
| 020-3 | The first real ticket by **mixture A**, measured; the maintainer decides whether the plan goes on | mechanical | 020-2 | claude-opus-5-6 / high | draft |
| 020-4 | Review of a finished change | behaviour | 020-3, exam | claude-opus-5-6 / medium | draft |
| 020-5 | Forming the task with the user, and the plan: two jobs, each to be called by itself. **Mixture B works** | behaviour | 020-4, 021-1, exam | claude-opus-5-6 / medium | draft |
| 020-6 | The close (documents, summary, one commit, the pull request), and `work` over all jobs. **GPT alone works** | behaviour | 020-5, 021-1, exam | claude-opus-5-6 / high | draft |
| 020-7 | Fixing a bug | behaviour | 020-6, exam | claude-opus-5-6 / medium | draft |

- **The parts are written by `gpt-6.3-astra` / high, in the skeleton, before their row.** The coordinator writes the table and has it compared with our texts, the maintainer starts Codex there, the coordinator holds the exam. The model in the table above is that of the worker who moves the delivery into `plugin/codex/`, adds the tests of section 5 and opens the pull request.
- **One part at a time**, as `plans/README.md` asks for `behaviour` rows.
- **Nobody repairs a delivery here.** A fault goes to the author as the number of the rule and an example other than the exam's; the next delivery replaces the part whole.
- **When**: deliveries and real tickets wait for the larger Codex subscription (January 2027), see section 7, limits.

### What each row writes

| Row | Files |
|---|---|
| 020-1 | `plugin/.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`, `plugin/codex/build/` with its `RULES.md`, `plugin/codex/README.md`; `plugin/scripts/close-lacks.py` (from the skeleton, with its test: the contracts need its exit code); `tests/` (section 5); `scripts/dev/check.sh`; `plugin/README.md`, `README.md`, `CLAUDE.md` ("Layout"), `CHANGELOG.md` |
| 020-2 | `plugin/codex/command/`, templates of the project files `.codex/config.toml` and `.codex/rules`, `plugin/codex/skills/work/SKILL.md`, which names the command to Codex (a door of a few lines, written here); its tests; `docs/orca.md` (a heading of its own, "GPT workers in a project that uses Soliton"); `.claude/harness/coordinator.md` (only the rule about a silent coordinator); `docs/measurements/020-gpt-worker.md`, `plugin/README.md`, `CHANGELOG.md` |
| 020-3 | `docs/measurements/020-gpt-worker.md` |
| 020-4, -5, -7 | `plugin/codex/<part>/` (020-4 also `plugin/codex/common/` and test 1 of section 5), its line in `plugin/codex/README.md`, `docs/measurements/020-gpt-worker.md`, `CHANGELOG.md` |
| 020-6 | as 020-4, and `plugin/codex/command/`, `docs/orca.md` |

### The command (020-2)

The plugin does not know Orca (`docs/BRIEF.md`, item 13): it holds a command that anybody can start in a terminal, as `contracts/worker.md` of the skeleton describes it. What Orca needs stands only in `docs/orca.md`, in a guide for the coordinator of **a project that uses Soliton**: the permission to switch, the lines for `.codex/rules`, how a worker is started on a branch, what the coordinator answers. The development of Soliton itself goes on without GPT workers: its rows have no `light-plan.md`.

- **`prepare`**, run once per project by a person. It says in one sentence that the project's code will go to OpenAI; going on is the yes of D9. It checks that Codex is there, its version (0.164.0 or newer), the sign-in and that the project is trusted, installs the launcher, writes the two `.codex` files (the rule there lets out the launcher and nothing else) and leaves the commit to the person. The first call is made from the installed plugin; `plugin/README.md` and the skill give it. Without Codex it ends with a message; nothing else in Soliton changes.
- **`work`**, on a branch with an approved plan. The project was not prepared: it does not start. Before each job it reads the account's limit (`account/rateLimits/read` of `codex app-server`, seen working on 2026-12-31) and ends with 75 when 85 % or more of a window is used; `--limit <percent>` sets another share.
- **The launcher**, `~/.local/bin/soliton-gpt`, lies outside every workspace, at a path without a version, and finds the installed plugin itself: the path of the plugin's cache holds the version, so a rule that named the driver there would break with each update. It takes no option that carries a command.
- **What the session may do outside the sandbox**: this launcher. Who works with Orca adds by hand, from `docs/orca.md`, the subcommands of `orca orchestration` for asking, reading messages and reporting, and no others. The rule tried on 2026-12-30 allowed all of `orca orchestration`, starting workers included: too wide.
- **The project's checks run confined too** (`codex sandbox`, which needs no model): tests that GPT has just written are code nobody has read. A check that needs a port or a database cannot run there. The caller names it beforehand (`--not-here <name of the check>`, a name and never a command); the run goes on without it, and both the report and the plan's `Next` name it as still to run. A project whose only test command needs a port is refused before the start, with this reason: neither the failing-first proof nor the check before a commit would be possible.
- **Not covered**: a project with a second repository inside. The command refuses it.

## 4. Measurement

- **Each part, before its row**: a hidden exam on a project the author has not seen, three runs with one version. The author's training project does not count.
  - Build: the hidden tests pass, and the run starts in a Git worktree of a project that Soliton set up, without `AGENTS.md`; then a Claude session goes on from its result at the review and closes without a complaint of `light-step.py` or `wip-commits.py`.
  - Review: planted defects and traps. Pass: in each run every planted Critical is found, at most one finding is untrue, no trap is reported as Critical. Claude's review runs on the same change; its numbers stand beside.
  - Task and plan: the plan passes `light-step.py` and the check scripts, asks about each planted open point, and Claude's build from it passes the hidden tests.
  - Close: `close-lacks.py` is silent, one commit, the documents say what the code does.
  - Bug: the cause is the planted one, and a test fails without the repair.
- **The models**: the driver is measured with each model that is to run in it. Another model or version is a new measurement.
- **The command** (020-2): the whole hand-over on a small made-up project, through Orca: Claude plans, GPT builds and asks one question, Claude reviews and closes. Three runs. This is its pass line; no real ticket is needed for the merge.
- **Mixture A** (020-3): one real ticket with one approved Opus plan, built by Sol and by Claude's code model from the same commit. The same tests on both, a blind review, time without waits, tokens, price on Claude's side and share of the limit on GPT's. Pass: the readers put Sol's code no more than one point below.
- **Mixture B** (020-5): two plans of one ticket, by Astra and by Opus, each checked by a fresh reader of its own maker and repaired; blind readers compare them, and Claude's code model builds from Astra's when it is no more than one point below.
- **GPT alone** (020-6): one real ticket against Claude alone, judged in the same way.
- **Claude's side stays as it is**: no file under `plugin/` that Claude reads changes, which a test shows (section 5). So there is no comparison with Forge 1.73.1, which knows no GPT part.

## 5. What the tests guard

1. The commit that takes a delivery in changes files only under its part's folder and, from 020-4 on, `plugin/codex/common/`. Everything else of the row is in commits of its own.
2. No run of eight or more words from `plugin/` or `reference/` in the texts of `plugin/codex/`, formats and code apart.
3. The scripts are **not** copied: Codex installs the whole folder `plugin/`, so a part calls `plugin/scripts/`. It finds them through the one setting the contract names (`HARNESS_SCRIPTS`), which the command sets, so a delivery is moved without an edit. A test runs each part's own tests against these and not against the skeleton's copies.
4. Every number of a part's table is named in its `RULES.md`.
5. Both manifests have the same name and version, and each lists only its own skills.
6. A part's own tests, with a made-up model: they need no network and no login.

## 6. Decisions

| | Decision | Against the sketch |
|---|---|---|
| D1 | It lies in `plugin/codex/`, because an installed plugin is that folder only | the sketch had `codex/` beside `plugin/`, with copies of the shared files |
| D2 | A job is given to a model, not a ticket to a maker. A worker takes the jobs it is given, one or all; the hand-over is the branch and the plan file, and the one who hands over has committed and left a clean tree | new; the maintainer, 2026-12-31 |
| D3 | The jobs that write code, and the project's checks, run in Codex's sandbox. The driver around them commits, which the sandbox refuses | as the sketch, "the driver commits, outside the sandbox"; the checks are new |
| D4 | The driver puts the project's rules into each job's input. No hook of Codex is needed, so the user has none to trust | as the sketch |
| D5 | Setup, constitution and project documents from scratch stay with Claude. *Until 2027-01-02 also the full path; plan 021 takes it out* | as the sketch |
| D6 | Model and effort are always passed; no default. The driver takes them per job: Astra for task, plan and review, Sol for code; `work` takes one pair for thinking and one for code | as the sketch; the models by the maintainer, 2026-12-31 |
| D7 | Astra works in the skeleton only and never in this repository. A worker moves the finished part, the coordinator holds the exam | the maintainer, 2026-12-30 |
| D8 | A person reads and approves every ticket and every plan, whichever model wrote it. No GPT part sets `Approved` | the maintainer, 2026-12-31 |
| D9 | The project's code goes to another maker when a GPT worker starts. So the project's owner says yes to that once, by running `prepare`, and nothing starts without it | new |
| D10 | The command looks at the limit of the subscription before each job and stops between two, not in the middle, when too little is left | new |

## 7. Not settled

- *Settled 2026-12-31:* **the sandbox of a Codex worker in Orca.** With Orca's permission for Codex set to `own` (per agent; the maintainer has set it) and the two `.codex` files in a trusted project, a worker that Orca started ran inside the sandbox: the driver, the question and the answer worked; a write to the home folder and `git add` were refused, a write in the project passed. With Orca's full access the files have no effect; no command sets the permission, so `docs/orca.md` tells the user what to switch.
- **The close by GPT.** The skeleton's contract leaves summary, documents, the one commit and the pull request to the caller, and its map has no part for them. *The contract and a table for that part are written before 020-6; until then the caller closes.*
- **Trust in a new worktree.** The files worked in a project that Codex trusted. *Whether a fresh worktree inherits that is to be tried first in 020-2.*
- **A coordinator that is silent.** Question and answer work both ways between a Codex worker and the coordinator. When the coordinator ends its turn without a reply, Orca tells the worker to decide itself. With the reply "hold: the maintainer decides" and a line in the spec that forbids deciding, the worker waited. *To write into the role files, for workers on Claude as well.*
- *Settled 2026-12-31:* **a build that gives up.** That was a fault of the other driver. The prototype chosen looks whether the named test failed, not for a literal text, and tells the model what is missing; three more runs with Sol went through.
- Tests of a project that open a port fail in Codex's sandbox. Allowing them opened the network as well.
- **Limits.** On the present subscription one small build by Sol takes about a tenth of a five-hour window. A plan by Astra for a middle-sized real ticket, with its check, is estimated at about one whole window and a seventh of the week (from token counts, rough). So the maintainer put off every GPT run on a real ticket to the larger subscription. *To measure there: the share of a window for each job.*

## 8. Decided by the maintainer's approval of this plan

1. **The order**: a worker that builds an approved plan first, the version with GPT alone as the aim (020-6).
2. **The sandbox of the worker's own session is on**, with only the launcher and the named subcommands of `orca` let out (works from the project's settings; needs the mode `own` for Codex in Orca). The jobs that write code are inside in any case.
3. **The GPT part may lag** behind a change of Soliton; its table of rule numbers shows what is missing.
4. **No comparison with Forge 1.73.1**, against the general rule of `CLAUDE.md`: Claude's side does not change and Forge has no GPT part. Section 4 compares with Claude instead.
5. **Bugs last**: until 020-7 a bug stays with Claude.

## 9. Status

`approved`, 2026-12-31, by the maintainer, with the decisions of section 8. Reviewed by an independent reviewer (5 Critical, 8 Warning, 2 Info) and read again by the same reviewer: fit after six more repairs (1 Critical, 5 Warning). All are worked in; the last six have not been read again. Plan 019 comes first and needs nothing from here. Every row stays `draft` until its delivery has passed the exam.

## 10. Changed on 2027-01-02, with the approval of plan 021

The maintainer approved five changes; the reasons stand in plan 021, section 10. No row that has begun is touched.

1. **A shared folder**, `plugin/codex/common/`, for what every part needs: starting a job, the sandbox, the limit, questions, report, calls of the checks. The order of 020-4 asks for it; `build/` changes over when 021-1 replaces it.
2. **The repairs after a review** (B-69 to B-74 of table 1) come with 021-1. So 021-1 follows 020-4, and 020-5 and 020-6 come after it.
3. **020-5 is two jobs, each to be called by itself**: forming the task, which ends with the research report in its full form and the choice of the way; and the plan.
4. **The tables of 020-4 and 020-6 say "the agreement" and where it stands**: on the light path the light plan, on the full path spec, plan, tasks and `history.md`. The reader of 020-4 can be called for a part of a change.
5. **Before the table of 020-5 the skeleton's contracts and scripts are brought up to the plugin of that day**; they are those of 0.3.0.
