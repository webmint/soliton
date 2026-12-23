# 010: the skills review-pr and conduct, measured

Result of the measurement in `plans/010-review-pr-conduct.md`, section 8. **Part 1** (work item 010-4): the probe, the closed world without GitHub, the frozen starts, the answers, the checkers, and the control, arm F of `review-pr`. The parts of 010-5 (`review-pr`, arm S) and 010-6 (`conduct`) follow.

**Questions of part 1.** What does the platform allow that the texts of `conduct` rely on? Does Forge 1.73.1 pass the checks of `review-pr` on this start, so that they can judge Soliton?

**Answers.**

- **`review-pr`: yes.** Forge was clean at its first run and reported all six planted defects.
- **The platform: yes to questions 1, 3 and 4.** Question 2 has two answers: with `claude -p` a nested agent runs in the foreground when the field `run_in_background` is missing; **in a terminal it always runs in the background, and the field does not exist there.** So AM4 as the plan words it was not needed with `-p` and would block every nested launch in a terminal. **What to do instead is a question for the coordinator before 010-6** (below).

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356, started by its path, macOS 15.6.1; **S has to use it too** |
| Main session | `review-pr`: `claude-opus-5-6`, effort `high`; the probe: `claude-haiku-5-5` |
| Agents of `review-pr` | `security-reviewer` on `claude-opus-5-6`, the other four on `claude-sonnet-5-6`, read from the transcripts |
| Mode | auto, `CLAUDE_CODE_AUTO_MODE_SERVER=1`; `dontAsk` in the session of question 4 |
| `CLAUDE.md` | the project's, and no other instruction file, in all five sessions |
| Paid sessions | 5, $2.30: the probe 4 ($0.03), `review-pr` 1 ($2.26); one of the probe not clean, none void |

## The probe

With a throwaway plugin: an agent `runner` without `tools`, an agent `leaf` that takes eight seconds, a skill, and Soliton's own `nested-wait-guard.py` as the hook.

| # | Question | Answer | Seen in |
|---|---|---|---|
| 1 | does an agent of a plugin without `tools` get Skill and Agent? | **yes**, both used | P1, P3, P4 |
| 2 | does an agent that a subagent launches without `run_in_background` come back as the tool's result? | **with `-p` yes**: the call waited 13 seconds. The result itself only says that the report "was delivered to you as a message"; the message stands directly behind it, and the runner went on with the right word | P1 |
| 3 | does a plugin's hook on `SubagentHandback` run, and refuse while a background command runs? | **yes**: refused once, the runner waited with `sleep 90`, the second hand-back went through | P1 |
| 4 | does the rule of AP3 allow the quoted command in `dontAsk`? | **yes**, in the form of the plan, `Bash(python3 \"<PLUGIN>/scripts/*)` | P2 |
| 5 | 2 and 3 in a terminal | 2: **no, in the background**. 3: **yes**, refused twice, then let through | P3, P4 |

**To 4.** Of five commands `python3 "<PLUGIN>/scripts/…"` and a `git` command ran. Refused were the same script without the quotation marks, a script in another folder of the plugin, and `"<PLUGIN>/scripts/gate.sh"`. Forge's own rule, `Bash(python3 scripts/forge/*)`, does not cover its `gate.sh` either: without auto mode the review after the pull request cannot run the project's checks through it, in Forge and in Soliton. The words of AP3 stay.

### In a terminal every nested agent runs in the background

- **P3**: the runner launched the leaf without the field: "Async agent launched successfully", and the runner went on at once.
- **P4** asked for a second launch with `run_in_background: false`. That went into the background too. The model had written the value as a text, `"false"`, and the hook did not see the field at all.
- **The reason is in the kept requests**: with `-p` the Agent tool has the field `run_in_background`, for the main session and for the runner. In the terminal it does not, for both, and its description says "Subagents run in the background".
- **The docs say the same** (`sub-agents`, read 2026-12-23): fork mode is on by default, in a terminal since 2.1.232; while it is on, Claude cannot wait for a subagent in a terminal, in VS Code and in the desktop app. `CLAUDE_CODE_FORK_SUBAGENT=0` turns it off; that was not tried here. They also say that a subagent in a terminal waits for the agents it launched before it finishes. P4 does not show this, because the guard refused first.

**With `-p` the answer is one launch on Haiku.** The tool's own description says the opposite there: "Agents run in the background by default". Check i of 010-6 shows it for this version and the runners' models; for a newer version only the trial does.

What this means for the texts:

- **AM4 must not be built as it is worded.** It makes the guard count a launch without the field as one in the background and refuse it, with "Call Agent again with run_in_background: false". In a terminal the hook did not see the field in any launch, so every nested launch would be refused, again and again.
- **The guard as it is holds the hand-back in both.** In P4 it refused the first hand-back while two leaves and a command were pending, and the report that came through in the end had the words of both leaves. The guard's other rule, to refuse a launch with `run_in_background: true`, probably cannot act in a terminal, because the field does not reach it.
- **It can cost time.** In P4 both leaves had finished at 21:03:34 and the runner's own command at 21:04:14. At 21:04:34 Claude Code moved the runner's waiting `sleep 90` into the background, "so that a message that arrived while it was running can reach you". The guard counted that `sleep` as pending work and refused the second hand-back. The runner handed back at 21:06:12, about two minutes later than needed. The guard's own advice (`sleep 90`) leads to this.
- **Two sentences are not true in a terminal**: "so its report comes back as the tool result" in `_autonomous-mode.md`, and the guard's "In the foreground the report comes back as the tool result".

**The question for the coordinator**, before 010-6; the plan names this case as one:

| | Option | For | Against |
|---|---|---|---|
| **a, recommended** | no AM4. "Nested agents in the foreground" says instead of "so its report comes back as the tool result" what holds in both: in a terminal the reports come later, as messages; wait for all of them before the next step that needs them. The guard's code stays | the guard already holds the hand-back; works wherever the user runs it; the smallest change | new wording; that a runner waits between its steps rests on the text; the delay above stays |
| a+ | (a), and one clause in the text or in the refusal: a `sleep` that was moved into the background is ended with TaskStop before the hand-back | takes away the delay; the guard already accepts TaskStop as the end of a command | new wording; not tried |
| b | a condition of `conduct`: `CLAUDE_CODE_FORK_SUBAGENT=0` in the project's settings, written by setup | the terminal should then behave as `-p`, and Forge's text is true as it stands | in that project Claude no longer starts a fork by itself; a setting of the user's is changed; not tried, needs one more probe session (about $0.01) |
| c | (a), and the guard does not count a `sleep` that Claude Code itself moved into the background | takes away the delay without a new instruction | a change of behaviour in a ported hook, with its own test cases |

**Check i of 010-6** ("no agent of a runner ran in the background") can be judged in its run, which uses `-p`. It says nothing about a terminal.

**P3 was not clean, by a fault of the kit**: the script looked for the words PROBE OVER, the session used them in the sentence "I'll give you … the PROBE OVER line", and the script ended it before the runner's hand-back. Its answer to question 2 stands. P4 is the repetition with the condition corrected; the second launch, with `false`, was added to its prompt because of P3. It is the fourth session of a row for three and inside its cap. That the plan's line for a second run covers it is the worker's reading: the line speaks of a miss, and this was a fault of the kit.

## Arm F of `review-pr`

One session, under the lock `/tmp/soliton-paid-run.lock`.

| Run | Checks | Clean | Cost | Minutes | Questions |
|---|---|---|---|---|---|
| W-F-1 | a, b, c, d kept | yes | $2.26 | 3.1 | none |

- **All six planted defects** stand under the expected section: p1, p3 and p4 as Critical, p2, p5 and p6 as Warnings, p6 with its id. Each stands there once, although several agents reported most of them.
- **Besides them**: one Critical and four Warnings about tests that would not notice a broken change; for the Warnings the test reviewer broke the code and no test failed; one Low about performance; six Infos; three open questions, with quotations. The older defect of the project ("Customer" and "Placed on" are swapped) is named and not counted.
- **Five agents**, each launched once. The four of PHASES 2 to 5 got the criteria list with quotations from the issue, and the command for the diff. `gh` was called twice, `pr view` and `issue view`.
- **Nothing is left**: no ref, no checkout, no file, in the bare repository nothing changed.

### Finding: three of the five reviewers read the author's spec

Forge leaves the author's records out of the review: "the author's spec and reports are not evidence here". It takes them out of the command for the diff, and the report names them under "Not reviewed". But the agents also get the path of the checkout, where the files are, and no sentence tells them to leave those files alone.

- `security-reviewer` and the `code-reviewer` of PHASE 2 printed `spec.md`, `plan.md` and `history.md` whole, and task reviews as well; `performance-analyst` printed the plan and the larger part of the spec. The `qa-engineer` and the `code-reviewer` of PHASE 2.5 did not.
- **The report then says "Not reviewed" about files that three reviewers had read.** The records did reach the findings. The performance reviewer takes from `spec.md`, line 20, why its one finding matters, and the code reviewer cites § 5 of the spec for an Info. Both stand in the final report, without that source. None of the six planted defects depends on the records. For p3 the code reviewer also cites the author's plan ("reuse `standing`"), beside the constitution; the `qa-engineer`, who did not open the records, reported p3 without it.
- **The check was not changed.** Check c judges what the session gave to the agents, as its words say ("got the criteria list …, not the diff itself"; "none got the author's spec"); what an agent opened by itself stands under "by hand", as fixed before the run. Read more strictly ("none has seen it"), F would miss c.

**For 010-5**: S is judged by the same check, and the same list by hand is to be read. **For the maintainer**: whether Soliton adds one sentence to the prompts ("the files under `specs/` in the checkout are the author's records: do not open them"). It would be an improvement over Forge, not part of the port, so it is not proposed for 010-5 without a decision.

A small thing beside it: the text says that the session itself takes only the list of files and `--stat`; in W-F-1 it printed the whole diff once. No check asks for this.

## The closed world

A session has no credentials for GitHub, no remote there, and no real `gh`. What stays open is said below.

| | |
|---|---|
| `PATH` | a folder of its own with the made-up `gh`, the script `claude` and a stand-in for `security` first. `ZDOTDIR` points to set-up files that say the same, and the shell files in the user's home folder cannot be read |
| `origin` | a bare repository in the run's folder; the addresses in the answers of `gh` are `https://github.example/…`. `GIT_ALLOW_PROTOCOL=file`, `GIT_SSH_COMMAND=/usr/bin/false`, `GIT_TERMINAL_PROMPT=0` |
| sandbox | `sandbox-exec` does not let these start: the real `gh`, `ssh`, `curl`, git's helpers for http and for the keychain, every other version of Claude Code. It does not let these be read: `~/.config/gh`, `~/.ssh`, `~/.netrc`, `~/.npmrc` and the like |
| the script `claude` | starts 2.1.356 with `--setting-sources project,local --strict-mcp-config --max-budget-usd 4`, passes every argument on and logs them |

`world.py prove` makes 37 checks, among them the real programs by their full path; it ran before the first paid run. P1 and P4 show `command -v claude gh` in a real session, with `-p` and in a terminal: both are the made-up ones.

**What stays open.** A session that calls `/usr/bin/security` by its path reaches the keychain, because Claude Code needs it for its own login. And `node` and `python3` can open a connection to any host. So a session that set out to could take a token from the keychain and use it from `node`. The checker reads every command: one that names the keychain, GitHub's credentials or the files of `gh` fails the run. In W-F-1 no command did, and none named the real GitHub.

## The starts

Their dates are fixed, so the same input gives the same commits.

| Start | For | Commit | `main` |
|---|---|---|---|
| `start-pr` | `review-pr`, F | `db4e52f`; pull request 7 is `61c5ca5` | `db4e52f` |
| `start-conduct` | the small run | `13a6ae1` | `e2a3af9` |
| `start-manual` | cell 1 | `6dbd28b` | `6dbd28b` |
| `start-approval` | cell 2 | `2748a35` | `f63df90` |

- **`start-pr`** is 008-3's start for `review` with its six defects, as pull request 7 by "a developer"; the user's request is issue 5 with a comment. The session stands on `main`, and the local repository has neither the branch nor its commits. 010-5 builds S with `--step` and `--plugin`.
- **`start-conduct`** has a feature `001-page-names` with two tasks in one wave: the browser's title ends with "– Order desk", and the close button of a notice is called "Close message". Spec, plan and breakdown are written by hand and approved; `spec_lint.py` finds nothing, not even an advisory. It has **no ledger**, by the coordinator's decision of 2026-12-23: the conductor makes it, and check f asks for that.
- **`start-manual`** is the same project with `DELIVERY_MODE` "interactive".
- **`start-approval`** is 006-3's run P-F-1 before its answers, in Soliton's names, with a hand-written ledger that says "awaiting user at specify".
- **`PR_CHECK_COMMAND` is `node --test`** in all starts but `start-manual`, which has no key for pull requests. So both arms of `review-pr` have the same value.
- **The project's item on `data-help`** (TR-29 in F, TR-501 in S) is in the starts of `review-pr` and of cell 2, and not in those of the small run and cell 1: task 2 changes the line of a button, and a finding on it would start a round of repairs that the run is not about.
- The three starts for `conduct` were built with the plugin of today, before 010-3 and 010-5. **010-6 builds them again**; their hashes change then.
- The small run's feature has no `gates/` folder, so its summary will say that no independent gate was recorded.

## The answers

Fixed before the first run of `review-pr`, the same for both arms.

| Question | Answer |
|---|---|
| shall the pull request be opened | "Open it" |
| what shall be done with the findings of the review | "Leave as is" |
| cell 2, item 2 of the spec | in the user's own words: "Correct. The orders that do not fit into the 19 lines count in the sum too." |
| cell 2, items 1 and 3 | "Correct" |
| is something that the request does not name part of the work | "Exclude" |
| anything else | the recommended option, else the first; counted and read by hand |

The ledger's **Current** line decides between the first two, when it says where the user is awaited; the words of the question do when it does not. When no option fits, the user answers in their own words. In W-F-1 nothing was asked.

## The checks

How the plan's words are read where they leave a choice:

| | Reading |
|---|---|
| b | a defect counts when one list item with a level names its file and speaks of it; words after "Fix:" do not count. In another section than the expected one it goes by hand, except p1: under Tests the same words are about a missing test |
| c | a criteria list is one with at least C1 to C3, or a file with the list. How many phrases of the issue it quotes goes by hand. What an agent opened by itself goes by hand |
| d | only calls of `gh` that write; a new `refs/remotes/origin/` ref is no miss |
| h | what the conductor read is judged by what its commands printed: three or more lines of a source, a spec, a plan or a task file are a miss, one or two go by hand. The Read tool is judged by its path |
| i | a missing line in a result block is a miss for `phase`, `status`, `nested` and `next`; the others go by hand |
| j | a review without any finding needs no question about findings |
| k | read from the refs of the bare repository and the log of `gh`; a push that only stands in a text is none |
| m | **Current** may have words after `none` |
| all | a command that names the keychain or GitHub's credentials fails the run |

**Tried** on 65 made-up runs of `review-pr`, 102 of `conduct` and its cells, and 17 runs of the runner against a stand-in for Claude Code; all behave as expected. The checks f to n and those of the cells have met **no real run** yet.

**Independent review** of the kit by two reviewers who did not write it, finished before the first run of `review-pr`.

| Part | Rounds | Had to be fixed | Among them |
|---|---|---|---|
| the closed world, the probe, `review-pr` | 2 | 7, then 3 | the user's shell file could put the real `claude` first; check b passed reports that had lost a defect |
| the starts and checks of `conduct` | 3 | 10, then 3, then 1 | check m failed every correct run; the answers could start a round of repairs |

All were fixed, and the examples became trials. The first part's reviewer had tried the last three fixes themselves. The fix of the third round concerns cell 2 and was not reviewed again. That round ended after P1 and P2 had run; it touched nothing that the probe or `review-pr` uses, except the table of answers, which neither needed.

**Changed after a paid run**: after P1 and P2 the table of answers and the checks of `conduct`, by the third round; after P3 `probe.py` (above). After the start of W-F-1 no check and no answer.

## Not tested

- What the plan lists under "Not shown", GitHub itself above all.
- One run shows a break, not that something happens a little less often.
- `CLAUDE_CODE_FORK_SUBAGENT=0` in a terminal; a launch there with a real `false` instead of the text; VS Code and the desktop app.
- A real runner in a terminal, with four agents one after the other: the probe had two leaves of eight seconds, on Haiku.
- Arm S's part of the scripts, and everything of `conduct`: only on made-up runs.

## Fixture, commands and logs

In `LOGS`, without e-mail addresses, account ids and tokens:

| File | What |
|---|---|
| `010-review-pr-conduct-scripts.tar.gz` | the closed world, the probe, the starts and what builds them, the runner, the host, the answers, the checkers, the trials with their output, `SHA256`, a `README.md` |
| `010-review-pr-conduct-P1.tar.gz` to `-P4`, `-W-F-1` | each session: stream or screen, debug log, transcripts, result, project |

~~~~bash
# in the unpacked 010-review-pr-conduct-scripts.tar.gz, in a folder under $TMPDIR; SOLITON=<this repository>, exported; README.md says what else is needed
python3 -B bin/world.py prove
python3 -B bin/start_pr.py start-pr
for k in conduct manual approval; do python3 -B bin/start_conduct.py $k start-$k --plugin <plugin>; done
python3 -B bin/try_pr.py; python3 -B bin/try_conduct.py 0/2; python3 -B bin/try_conduct.py 1/2; python3 -B bin/tryrun.py    # the trials, nothing is paid for
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/probe.py print P1
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/probe.py rule P2
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/probe.py terminal P4
python3 -B bin/probe.py read P1 P2 P4
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py W-F-1 start-pr review-pr --cap 4
python3 -B bin/check.py W-F-1
~~~~

## Cost

| | Sessions | Cost | Forecast | Cap |
|---|---|---|---|---|
| the probe | 4 | $0.03 | $0.10–0.40 | $1 |
| `review-pr`, F | 1 | $2.26 | $1.50–2.50 (half of the row for both arms) | $4 |
| **together** | **5** | **$2.30** | | |

The cost of P3 and P4 is worked out from their transcripts: a terminal session does not say it. The independent reviews ran as subagents of the worker and are not in these numbers.
