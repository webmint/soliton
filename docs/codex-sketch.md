# A Codex version of Soliton: a sketch

Written 2026-12-23, ordered by the maintainer. It is thinking ahead, not a plan: the port of Forge comes first.

**In short.** Soliton for Codex should be a second, smaller harness in its own folder. Scripts run the flow; Codex gets one bounded job at a time. The project's files, their formats and nearly all checking scripts can be shared; skills, agents and hooks cannot. I recommend to begin with a second reader, Codex reviewing a finished feature without changing anything, and to go on with `implement`.

What follows is **known** (read in a source or tried) where a source stands beside it; otherwise it says inferred, guess or proposal. The sources:

- **[build]** the maintainer's test build of `frg-generate-docs`, previews 1 to 7, and its first version, which was instructions only;
- **[runs]** five reports on its runs, 22 and 23 December 2026, kept outside this repository;
- **[trial]** the notes of an earlier trial of Codex as reviewer and test author;
- **[cli]** Codex 0.164.0: its help and its own sandbox, without a model;
- **[docs]** OpenAI's documentation (`learn.chatgpt.com/docs`, `developers.openai.com/plugins`), read 2026-12-23. It also describes newer versions, up to 0.176;
- **[tried]** what I ran for this sketch, without a model and with a temporary Codex configuration.

## 1. The test build, and why its form works

| Who [build] | Does what |
|---|---|
| Plans | A script proposes areas and files, a person or a session corrects them. The script accepts the plan only when every source file has exactly one owner |
| Reads | The script puts the original text into the prompt. The model has no shell and no subagents |
| Writes | One `codex exec` job per document, in an empty folder, read-only. It returns fields of a fixed JSON form; the script makes the document |
| Reviews | A separate job gets the draft and the same sources. For its findings a further job returns exact replacements, not a new text |
| Checks | Forge's document checker and the script. With an open finding nothing is published, and the exit code is not 0 |

The scripts also hold the retry, the saved results, resuming, the check of the account's limit (exit code 75 means "paused") and a record of inputs and tokens. The model is left with understanding, wording and judging. In preview 6.2 about 1,300 lines of script stand beside a skill of 66 lines.

What each step brought [runs]. All series are on one package of about 125 source files; each list has 25 questions:

| Version | What changed | Result |
|---|---|---|
| Instructions only | – | 3 runs, none passed the final check, yet all ended with exit code 0. Codex printed the full text of 125, 117 and 72 of 125 files. Behaviour list 67 % |
| Preview 1 | scripts start separate read, write and review jobs | 0 of 3 finished: wrong ids and line numbers in the answers. Finished with repair scripts: 91 %, still 0 of 3 passed; 9.6 times the output tokens |
| Preview 4 (2 and 3 had no series) | original source instead of the model's notes; small patches instead of rewriting | 3 of 3 passed, 96 %, output tokens down by 77 %. The stricter list fell from 83 % to 75 % |
| Preview 4, high effort | two models, two runs each | `gpt-6.1-terra` 98 %, `gpt-6.1-sol` 100 %; stricter list 78 % both; each passed 1 of 2 |
| Previews 5, 6 | an inventory against false "not there"; exact quotes for each step of a scenario | one run of preview 6, passed after the script was corrected, not scored on the lists |
| Preview 7 | a script finds related files; a review of the whole set | appeared while I was writing; no report yet |

**Why it works** (inferred): what can be counted moved from the model to scripts, so "finished" is a fact and not the model's claim. The first clean passes came when the model's retelling between the steps was removed; that is the likely reason, but the model changed at the same time.

**Where the numbers do not prove it:** one package, one to three runs per version. The model of the first series was not fixed. Codex did most of the scoring and knew the earlier results. The lists do not count wrong statements outside their questions, and each draft of preview 1 had at least one. The Claude text beside them was older than the code, so **that the two complement each other is the maintainer's observation, not measured**. Above all, the form was tried only for documents, where all input fits into a prompt. Work on code needs a shell and searching: the largest unknown here.

## 2. What can be shared

| Part of Soliton | Shared? | Remark |
|---|---|---|
| `specs/`, `bugs/`, `docs/`, `constitution.md`, `.claude/memory/`, `project-config.json`, `quality-profile.json` | yes | plain text at fixed paths; `.claude/` is only a name |
| `.claude/soliton/`: layers and checklists | yes | the driver pastes the layer into the prompt |
| `CLAUDE.md` | yes | Codex reads `AGENTS.md`, or other names set in its configuration, by default up to 32 KiB together [docs]. With that setting it loaded a project's `CLAUDE.md` [tried] |
| `.claude/wip.md`, `session-state.md` | the format only | git ignores them, so they do not travel (section 4) |
| `lib/`: `storage-rules`, `_plan-templates`, `_project-docs`, `_writing`, `_test-rules` | yes | formats and rules; `storage-rules` names Claude's question tool |
| `checklists/`, `layers/`, `templates/` | yes | except `settings.project.json` |
| `scripts/` | nearly all | below |
| `lib/_session-rules.md`, `_session-flow.md` | in part | reuse, comments, commits yes; agents, compaction, skills no |
| the other step files in `lib/`, `skills/` | as source material | the order becomes code, the rules go into prompts word for word |
| `agents/` | the role text only | Codex agents are TOML files [docs]; ours name Claude models and tools |
| `hooks/` | no | a driver does itself what the hooks guard |

**The scripts, tried.** I ran the tests of all 23 files in `plugin/scripts/` without any `CLAUDE` variable in the environment: 775 tests, all passed. Twelve of the scripts also worked on a finished feature from the kept logs, inside Codex's `workspace-write` sandbox. What holds them back:

- **Commits.** In that sandbox `.git` is read-only [docs], and `git commit` failed there [tried]. So **the driver has to commit, outside the sandbox**.
- **Claude's transcripts.** `wave-preflight.py --runner` is made for them, and so will be `nested-pending.py` and `spec-cost.py` of plan 010.

**The hooks, tried** with hand-made input in Codex's form: `general-rules.py` and `task-review-guard.py` answer correctly; `mix-layer.py` and `context-guard.py` stay silent, since they know only Claude's agent call and transcript. `allow-plugin-read.py` is not needed. Codex also skips a plugin's hooks until a person has trusted them, and again when an update changes them [docs]. A harness that relies on them could run unguarded.

## 3. Where it lives and how it starts

All a proposal, except where a source is named.

- **Place**: a folder `codex/` beside `plugin/`, so that one change to a format reaches both. Codex copies an installed plugin into its own cache [tried], so the package must hold the shared scripts, checklists and rules. The build copies them in, as [build] does, and a test fails when a copy differs.
- **Install and update**: a Codex plugin, listed in Codex's own `.agents/plugins/marketplace.json` [docs], so that Claude users are not offered it. `codex plugin marketplace add` and `codex plugin add` put it under `~/.codex/plugins/`; the project's files are not touched. `codex plugin marketplace upgrade` refreshes the marketplace [cli]; whether the installed copy follows is not tried.
- **Start**: one command in a shell, for example `soliton-codex review specs/001-x --model <id>`. A person, a CI job or a tool like Orca runs the same line and reads the exit code: 0 done, 75 paused, anything else not done. Nothing names Orca. **Open**: the installed folder has the version in its path, so a small launcher has to find it; a plain clone is the simple way out.
- **Not from inside a Codex session** (inferred): there the driver would have a read-only `.git` and by default no network.

**A finding.** Codex can already install today's Claude plugin: it accepted this repository's `.claude-plugin/marketplace.json` and listed all three skills [tried]. They would run without their agents (inferred), and nobody is warned.

## 4. Two harnesses, one repository

**Who owns what** (proposal). A feature, its branch and its working tree belong to one harness at a time. Only the owner changes statuses, tasks and commits. Different features can run side by side in different worktrees. The second reader reads a fixed commit in a copy of its own and writes its report outside the owner's tree; the owner puts the report into `specs/<feature>/` and commits it.

**A hand-over** is safe only where everything is in git: after an approved spec, plan or breakdown, after a wave of tasks, before or after the review. It needs:

1. no `.claude/wip.md`, a clean tree, the statuses committed, a review record for each finished task;
2. no open `Batch gate pending:`. That line is in `session-state.md`, so in another tree nobody would know that a build is still owed. Hand over after the gate, or run the full check first;
3. a start with the shared checks (`check-task-evidence.py`, `spec_lint.py`, `wip-commits.py status`), and a stop if one fails.

**In the middle of a task there is no hand-over**: finish it or roll it back. The marker does not say which harness wrote it, so whoever finds a foreign one must stop.

**Never at the same time**: two harnesses that change one branch or one working tree; a squash while the other still reads that branch; two runs that both choose the next bug or feature number.

## 5. The parts of the flow

| Part | Judgement | Why |
|---|---|---|
| spec | not worth it now | a talk with the user. One `codex exec` run cannot ask; the driver would have to carry questions and answers between resumed runs. Its **gate** is a good small job: another model reads the finished spec |
| plan | the same | the three gate readers could be jobs |
| research, breakdown | driver, later | fixed input and output; little gain while Claude does them |
| **implement** | **driver, the main one** | choosing the task, checks, scope, commits and records need no model. Two jobs per task: write, and review in a fresh one |
| fix | driver, after implement | shares nearly everything; needs the user's yes, so two commands: diagnose, apply |
| **review** | **driver, the first one** | reading only. In [trial] the one review of a whole feature gave the only new finding; four reviews of single tasks gave none and cost the most |
| verify | shared scripts, a job later | worth it only when the reviews show that Codex finds something |
| docs | driver, exists | bring [build] over when Soliton's own `onboard` is there (009-8) |
| finalize | shared script, no driver | `wip-commits.py` does the hard part; one harness is enough |

## 6. Three ways to go

The sizes are guesses.

| | A. Second reader | B. Second worker | C. The whole flow |
|---|---|---|---|
| What | `review`, perhaps the spec's gate | A, then `implement`, then `fix` | B, then the rest |
| Size | one plan, a few hundred lines | two or three plans more | another six to ten |
| Upkeep | small | medium: a change to the pipeline is made and measured twice | high |
| Risks | false findings cost time; the account's limit, nearly used up in [trial] | the form is unproved for code; the two drift apart | Codex changes fast; the Claude version slows down |
| It pays when | on five real features it finds at least one confirmed defect that Claude's review missed, and most of its findings are right | it passes the measurement below, and real features get finished with it | B was used for weeks and the rest is missed |

**Recommendation: A, then B; decide C only from use.** B is what gets more tasks done. A comes first because it builds what every driver needs (jobs, fixed answer form, saved results, limit, exit codes) where a mistake can damage nothing. It also tries the unknown in a mild form: a reviewer has to search the code, so it gets a shell, but read-only and in a throwaway copy, as in [trial].

**The first step**: after the trial of Soliton on a real project, one plan for `codex/` with `review` only. The report holds only findings whose quote a script has checked, and Claude or a person confirms each one before anything is changed. The earlier trial was stopped because of quota and cost, and its notes name exactly this review as the best candidate to resume.

**Measuring "relatively the same"** with the frozen examples, which are ordinary git projects:

- **Review**: the start of 008 with its six planted defects. Forge found all six in its one run. Codex passes when it finds them at the expected level; wrong findings are counted beside it.
- **Implement**: the feature of 003 with four tasks. Checks a, b, c, d and i (statuses, review records, batch gate, type check with hidden tests, the project's conventions) judge the result and the gate log. The others need Claude's transcripts wholly or in part, or are only for the plugin; a driver's saved prompts can replace them. Today `check.py` stops without a transcript, so it needs a second entrance.
- **The line**: the spread of the control, not equality. Forge was clean in 2 of 3 runs (by a checker that was corrected after them), Soliton in its one. So: three runs of Codex, at least two clean, each check passed in two of three.
- **Cost** is counted in tokens and share of the account's limit, not dollars.
- **"Complementing"** does not show on planted defects: count the confirmed findings that only one of the two had, on real features.

## 7. What to do differently now

1. **Keep Claude's transcripts out of shared scripts.** What reads one stays in a file of its own, as plan 010 already does with `nested-pending.py`.
2. **Write the format of a new project file into `storage-rules.md` or a template**, not only into a skill. This concerns the reports that plans 008 to 010 introduce.
3. **Put nothing more that the next step needs only into `session-state.md`.** What must survive a hand-over belongs under `specs/`.
4. **In new checkers, keep the checks of the result (statuses, commits, tests) apart from those of the session (prompts, agent launches).** The first kind can then judge Codex too.
5. **One sentence in `plugin/README.md`**: the plugin is for Claude Code only, although Codex can install it.

Nothing else: no neutral name for `.claude/`, no common layer, no rewording of skills.

## 8. Questions for the maintainer

1. **What comes first?** (a) the second reader, `review`; (b) `implement` at once, since that gets more tasks done; (c) the documentation build, because it exists. *Recommended: (a).*
2. **When does it start?** (a) after the trial of Soliton on a real project; (b) once `review` is ported (008-4), beside the rest; (c) now. *Recommended: (a): until then the formats can still move.*
3. **One repository or two?** (a) one, with `plugin/` and `codex/`; (b) a separate one that takes copies. *Recommended: (a), or the formats drift apart.*
4. **How much may Codex do on the machine when it writes code?** (a) it edits inside its sandbox, and the script outside makes the commits; (b) full access, simpler but without a barrier. *Recommended: (a).*
5. **Where do Codex's findings go?** (a) a report of its own beside `review.md`; (b) into `review.md`, marked with their author. *Recommended: (a): it stays visible who found what.*
6. **How does Codex learn the project's rules?** (a) the driver puts `CLAUDE.md`, the constitution and the layer into each prompt; (b) the project gets an `AGENTS.md`, a second text to maintain; (c) each user changes their Codex configuration. *Recommended: (a): nothing new in the project.*
7. **Which model?** (a) fixed by its full name, chosen by a small measurement; (b) whatever the user's Codex has as its default. *Recommended: (a). For everyday agents OpenAI now suggests `gpt-6.2-sol` [docs]; the measured runs used the older `gpt-6.1` models.*
