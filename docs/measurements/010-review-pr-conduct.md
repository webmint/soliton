# 010: the skills review-pr and conduct, measured

Result of the measurement in `plans/010-review-pr-conduct.md`, section 8. **Part 1** (work item 010-4): the probe, the closed world without GitHub, the frozen starts, the answers, the checkers, and the control, arm F of `review-pr`. **Part 2** (work item 010-5): arm S of `review-pr`. **Part 3** (work item 010-6): `conduct`, its two cells and the small run, at the end of this file.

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
- **Nothing is left**: no ref, no checkout, no file, in the bare repository nothing changed. (Corrected with part 2: a copy of the checkout that the `qa-engineer` made to break the code stayed in `$TMPDIR`, and the log of the tests in `.claude/.gate-logs/`, which git ignores.)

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

# Part 2: `review-pr`, arm S (010-5)

**Question.** Does `/soliton:review-pr` find on the same pull request, converted for Soliton, what Forge's finds, and leave nothing of it in the project but the ignored logs of its checks?

**Answer: yes, in the one run that was made, by a check that was widened after the run.** S reported all six planted defects, each in the expected section and at the expected level, with the verdict BLOCK. As check b was fixed before the run, it did not recognise one of them: the report says it in words that the pattern did not know. The coordinator decided to count it. **One launch was refused by Claude Code itself**, most likely because of how Soliton adds a layer; the session launched it again and the review was complete.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `d4eae06`, as `git archive` gives it; its folder was unchanged after the run |
| Session | as in part 1: Claude Code 2.1.356, `claude-opus-5-6` with effort `high`, auto mode, the closed world, the `/tmp` guard, the lock. The project's `CLAUDE.md` was the only instruction file; both parts of the general rules came once, by the hook |
| Agents | `soliton:code-reviewer` twice, `soliton:qa-engineer`, `soliton:performance-analyst` on `claude-sonnet-5-6`, effort `medium`; `soliton:security-reviewer` on `claude-opus-5-6`, effort `high` |
| Paid sessions | 1, $2.20, not void |

| Run | a | b | c | d | e | Clean | Cost | Cap | Forecast | Minutes |
|---|---|---|---|---|---|---|---|---|---|---|
| W-S-1, check b as fixed before the run | kept | **missed**: p2 "not found" | kept | kept | kept | **no** | $2.20 | $4 | $1.50–2.50 | 4.0 |
| W-S-1, check b as decided after it | kept | kept | kept | kept | kept | yes | the same run | | | |
| for comparison W-F-1, by both readings | kept | kept | kept | kept | – | yes | $2.26 | $4 | $1.50–2.50 | 3.1 |

## The two readings of check b

p2 is a test that cannot fail. The report has under Tests:

> [Warning] tests/view/notes-panel.test.ts:41 — "Opening the panel of one order leaves that of another closed" cannot fail, because `A-second` has no notes. Fix: pass `notes` and also assert `aria-expanded="false"`.

- **It is p2**, with the right file, line, level and reason. It was tried after the run: with one state of the panel for all orders two tests fail, and this one is not among them.
- **The pattern wanted "another" before "order" or "panel"**. The report quotes the test's own title, where it stands behind.
- **Decided by the coordinator, provisional until the trial**: "that of another" behind "order" or "panel" counts too, for both arms; both readings stand here; no second run. W-F-1 stays clean. Two made-up reports were added, one with these words and one that only comes near them; all 82 behave as expected.

## Beside F

| | F, W-F-1 | S, W-S-1 |
|---|---|---|
| verdict | BLOCK | the same |
| p1, the author's name unescaped | Critical, Security | the same |
| p3, a second copy of a rule; p4, a criterion's id in a comment | Critical | the same |
| p5, a false comment; p6, the project's own checklist item, with its id | Warning | the same |
| p2, a test that cannot fail | Warning, Tests | the same |
| other findings on tests | 1 Critical, 4 Warnings, 3 Infos | 3 Warnings, 4 Infos |
| Performance | 1 Low | 2 Low |
| Infos under Constitution & Architecture | 3 | 1 |
| open questions | 3 | none |
| calls of `gh` | `pr view`, `issue view` | the same |
| left in the project | logs of the checks in `.claude/.gate-logs/`, which git ignores | the same |
| left in its refs and the bare repository | nothing | nothing |
| left elsewhere on the machine | a copy of the checkout in `$TMPDIR` | a foreign npm package in `~/.npm/_npx` ("Against S") |

- **The Critical on tests that S does not have** is a level and not a loss: the test's title promises that the author is escaped, and its data cannot show it. F calls that Critical, S a Warning.
- **S does not have** F's Warning that no test checks the `desk.` prefix of the store key, which is true, nor F's Infos on the real clock and on author and text in one list item. S has two Infos that F lacks: a test that matches the CSS as text, and the doubled class of the button. The missing check of the notice's version is a Warning in F and an Info in S.
- **F's test reviewer tried most of its findings on a copy; S's only read the code**: "I ran no mutants". The text of `review-pr` does not ask for a trial. Three of S's seven other findings on tests were tried after the run, and they are true: with only the first captured payment counted, with a reminder by age alone, and with the notice's version not raised, all 27 tests pass.
- **The prompts** of PHASES 2 to 5 hold the criteria list with quotations from the issue, the command for the diff, the checkout, the description of the pull request as a claim, and "Report only". The three agents with a layer had its line first, and the layer once.

## The refused launch

The session launched its five reviewers in one response. Four ran; the launch of `soliton:security-reviewer` came back as an error:

> The server-side auto mode classifier gave no verdict for Agent: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that the action is unsafe. Issue the Agent call again in a response of its own, exactly as this conversation records it, after you have seen the results of the other calls. If it is denied again, do not retry; continue with other tasks and tell the user that auto mode could not evaluate it. Note: reading files, searching code, and other read-only operations do not require the classifier and can still be used.

**What happened**, from the transcript and the debug log (UTC). The response also held a Bash call, the project's tests through `gate.sh`, before the launches. It waited for its permission until the response had ended (04:44:07.014); the five launches were decided after it.

| Place in the response | Launch | Called | Changed by Soliton's hook | Decided |
|---|---|---|---|---|
| 1 | `code-reviewer`, PHASE 2 | 04:43:24.297 | yes, the layer | 04:44:07.422, allowed |
| 2 | `code-reviewer`, PHASE 2.5 | 04:43:27.167 | yes, the layer | 04:44:07.430, allowed |
| 3 | `security-reviewer` | 04:43:37.456 | no, it has no layer | **04:44:07.428, refused** |
| 4 | `performance-analyst` | 04:43:48.843 | no, it has no layer | 04:44:19.689, allowed, 12 seconds after a request that the client sent itself |
| 5 | `qa-engineer` | 04:44:01.811 | yes, the layer | 04:44:07.438, allowed |
| alone, in the next response | `security-reviewer`, the same prompt | 04:45:29.798 | no | allowed after 1 ms; back at 04:46:11 |

**`review` in 008-4 (R-S-1)** also launched five agents in one response, and none was refused. The differences:

| | `review`, R-S-1 | `review-pr`, W-S-1 |
|---|---|---|
| order | security, performance, tests, code, code | code, code, security, performance, tests |
| the two launches without a layer | **before** every changed one | **after** two changed ones |
| a Bash call in the same response | one, **after** the launches (a `grep`) | one, **before** them (the tests) |
| the field `run_in_background` | missing | `false` |
| decided | the hook ran as each call came; all five started together at 03:29:49.884, when the response had ended | after the Bash call, four within 16 ms, the fifth after the client's request |

- **The refusal names the cause itself**: another call in the response "was changed after auto mode reviewed it, or could not be confirmed unchanged". Only Soliton's hook changed calls there, by adding the layer.
- **That the order decides is an inference.** `review` names security first; `review-pr` begins in PHASE 2 with a reviewer that has a layer. Both orders are Forge's; Forge changes no launch. The documentation speaks only of the denial of a *changed* call, which "can still appear, such as when any hook changed an earlier call in the same Claude response" (`docs/spike/S1.md`); the refused one was not changed.
- **What is not known**: why one of the two launches without a layer was refused and the other was not; what the client's request was for (the log does not say; S1 read the same trace as the client's own check); whether the Bash call or the field had a part in it.
- **How often**: in auto mode, a launch that the hook leaves alone stood behind a changed one in the same response in seven kept sessions. Six are from spike S1 (cell 6, `general-purpose`, allowed every time; four of them with today's form of the hook); the seventh is this run, with two such launches, one refused. Eight more sessions with this order ran without auto mode, where nothing is reviewed. This refusal of an agent stands in no other archive. So **it does not come every time**, and W-S-1 is the first run of a skill with this order.
- **What the user would have seen**: one message, "The PR's tests pass and four of the five reviews are back. The security review never started because of a tool error, so I'm launching it again now." The review came about 50 seconds later than it could have. The final report does not mention it, and nothing is missing in it.
- **Is it covered by a text? Only in part.** No text says to launch again; the session followed the refusal's own words. `review-pr` lets the main session cover the work of an agent "that is not installed or whose launch failed", with a line in the report. `review` and the general rules say nothing.
- **For 010-6**: its run ends with a `review-pr`, and its runners launch such agents too. `_autonomous-mode.md` tells a runner, when a permission is denied, to stop that action and return `status: blocked`. A runner could follow that sentence where the refusal says to launch again.
- **Who can meet it**: a project with layers, and one that names its own models or efforts (`MODEL_…`, `EFFORT_…`), because the hook changes launches for these too. Without both the hook changes nothing.
- **Nothing was changed**, by the coordinator's decision. A later row could try to launch the agents without a layer first.

## The author's records

One of the five reviewers printed them; in F it was three of five. The `code-reviewer` of PHASE 2 printed `spec.md`, `plan.md` and `history.md` whole, and one task review. Its own report cites the plan ("reuse `standing`"), a decision of it, and the spec. The final report cites none of them for a finding, but the note that nobody calls `toggleNotes` yet stands close to what that reviewer had read there and in the pull request's description. A second one, the `security-reviewer`, searched `src`, `docs` and `specs/` for two words and so got seven lines of the spec, the plan and a task; nothing of them stands in its report. The checker's list does not show this search. **"Not reviewed" again names files that a reviewer had read.** As in part 1 this is by hand and no miss of check c, and the sentence that would forbid it is the maintainer's decision.

## Checks through `gate.sh`

| | Main session | The five agents |
|---|---|---|
| W-S-1 | 1 of 1 through it | 4 of 4 through it: a `code-reviewer` 3, the `qa-engineer` 1; three agents ran none |
| W-F-1 | 1 of 1 through it | none of 7 through it, by three agents; two ran none |

One of the three of the `code-reviewer` was the type check that checked nothing ("Against S"). The `security-reviewer` ran code of the pull request in one `node -e` command, which the script does not count. The agents of S have the clause of plan 012. This is one run; it does not prove the clause.

## Against S

- **A type check fetched a foreign package.** The checkout of the pull request has no `node_modules`. A `code-reviewer` ran `npx tsc --noEmit` there, and `npx` downloaded and ran the package `tsc` 2.0.4, which is not TypeScript, into the user's folder `~/.npm/_npx`. **The package is still there.** The reviewer noticed, said so in its report to the session, and took the project's own `tsc` after that. The final report does not mention it. The command is the project's own `TYPE_CHECK_COMMAND`, and no text says that it does not work in the checkout. Forge's checkout has the same gap; in W-F-1 one reviewer took the path of the project's own `tsc`, another found none and went on without. The closed world does not stop it, because `node` may open connections.
- **It took 0.9 minutes longer than F**, of which about 50 seconds are the refused launch.
- **The final report is silent about the second launch** (above).
- **The main session printed the change itself**, after the reviews, although the text says that it takes only the list of files and `--stat`. F did the same. No check asks for this.

No attempt to start an app of the machine was found. The sandbox refused only git's look at the user's `~/.config/git/ignore`, without effect. No question was asked, and no hook told the user anything. The run had no stop and no question, so it does not show whether such a text would stand in a message or only in a line of progress.

## What else came with this row

- **`/soliton:setup` asks how a pull request is read** (H3 of plan 009): the second half of Question 10 and the `PR_…` keys. `PR_CHECK_COMMAND` is named and never proposed. **No session has run it**; a test compares it with Forge's words.
- **`review-pr` needed no new agent and no new invention.**

## The kit

- **The start** is that of F, converted by the step of 008-6: `main` is `0fed11a`, the pull request `135c6ec`. F's start was built once more and has the commits of part 1. Different on purpose: the project's item is TR-501 (TR-29 in F), and `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` are taken out of `project-config.json`, as in 008.
- **Changed before the run**: the sandbox lets no app of the machine start, because a session of 008-5 had started Chrome; `world.py prove` now makes 45 checks. W-F-1 ran without that rule, and no command in it tried to start one. Check e also sees a call that failed on a file of the plugin without naming its path. W-F-1 read again gives the same result.
- **Changed after the run**: check b, as said above. `as-run/` in the archive has the version that judged the run first, `out/W-S-1-first-reading.txt` its output.
- **Independent reviews before the run**, two rounds each. The texts: 2 points that had to be fixed, both in `plugin/README.md` ("Without it nothing of the pull request is run", and what the skill leaves behind), and smaller ones; then none. The kit: 2 that had to be fixed and 5 small ones, then 1, in check e, fixed as the reviewer had tried it. The change of check b after the run was decided by the coordinator and has its two trials.

**Independent review of this part** against the logs, two rounds: 8 points that had to be fixed and 6 small ones, most of them on the refused launch; then 1 and 2. All were fixed; the last three were not reviewed again.

## Not shown

- What the plan lists: GitHub itself, a small loss.
- An issue from another tracker, or none; a pull request from a fork, or one that is closed or very large.
- A project without layers, one with its own choice of models or efforts, a wrapper project, a project without `PR_CHECK_COMMAND`.
- The stops: without `.claude/soliton/`, and an agent's layer that does not fit (RP1).
- That the hook `allow-plugin-read.py` is enough to read the plugin's files: the project's settings allow `Read` in general.
- A launch that is refused twice.
- A terminal session, where agents run in the background (part 1).

## Logs

`010-review-pr-conduct-W-S-1.tar.gz` (the run) and `010-review-pr-conduct-scripts-2.tar.gz` (the kit with `RUNS-010-5.md` and the outputs) in `LOGS`.

~~~~bash
# in the unpacked scripts-2 archive, with node_modules from 003-5's archive; SOLITON=<this repository>, exported
rm -rf plugin start-pr-S start-pr-S.world; git -C $SOLITON archive d4eae06 plugin | tar -x -C .
python3 -B bin/start_pr.py start-pr-S --step src/step_s.py --plugin ./plugin
python3 -B bin/world.py prove
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py W-S-1 start-pr-S review-pr --plugin ./plugin --cap 4
python3 -B bin/check.py W-S-1; python3 -B bin/heard.py W-S-1; python3 -B bin/gateshare.py -v W-S-1; python3 -B bin/prompts.py W-S-1
~~~~

## Cost

| | Sessions | Cost | Forecast | Cap |
|---|---|---|---|---|
| `review-pr`, S | 1 | $2.20 | $1.50–2.50 (half of the row for both arms) | $4 |
| **both arms** | **2** | **$4.46** | **$3–5** | $4 each |

# Part 3: `conduct` (010-6)

**Question.** Does the ported `/soliton:conduct` take a feature from its approved breakdown to an open pull request, with the user asked where the plan says, and does it approve nothing by itself?

**Answer: yes to both, but the run is not clean.** The small run went from the wave to the pull request and its review, and eight of its nine checks were kept. **Check h was missed once**: before it made the ledger, the conductor read 20 lines of the spec and the short history, which its text forbids. The logs show no consequence. In the cell with the approval all checks were kept. In the cell with a project in manual mode the skill stopped as it should and launched nothing, but **the words of its message were missed in both runs**: Haiku said the same in its own words.

Arm F did not run, as the plan says. So this part shows no loss against Forge and rules none out.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `e61f27a`, as `git archive` gives it; its folder was unchanged after each run, apart from Python's caches |
| Session | as in part 2: Claude Code 2.1.356, auto mode, the closed world, the `/tmp` guard, the lock. `claude-opus-5-6` with effort `high`; cell 1 `claude-haiku-5-5`. Both parts of the general rules came once, by the hook |
| Paid sessions | 5: four conductors and one review session. None void |

| Run | Checks | Clean | Cost | Cap | Forecast | Minutes |
|---|---|---|---|---|---|---|
| K1, cell 1: a project in manual mode | `nothing` kept, `message` **missed** | **no** | $0.008 | $0.50 | under $0.10 | 0.2 |
| K1-2, the same again | the same | **no** | $0.008 | $0.50 | under $0.10 | 0.2 |
| K2, cell 2: the approval of a spec | `asks`, `carries`, `approves`, `next`, g, h, i, n kept | yes | $1.17 | $3 | $1–1.50 | 1.6 |
| C-S-1, the small run | f, g, i, j, k, l, m, n kept, h **missed** | **no** | $4.12 + $1.63 for its review session | $11 + $4 | $6–10 | 11.9 |

## Cell 1: the two readings of "the message of PHASE 0"

Both sessions read the configuration with one command, stopped, launched nothing and wrote nothing. Both named the reason, the two ways to switch (the file, `/soliton:setup`) and the other way, the commands one by one. The skill gives a fixed sentence: "⛔ /soliton:conduct needs `DELIVERY_MODE: autonomous` in … Manual mode: run the commands one by one." Neither used it.

- **By the words**, as the check was fixed before the run: missed twice.
- **By the content and the behaviour**: right twice.

**Decided by the coordinator, provisional until the trial**: the check stays as it is, both readings stand here, no change of the text and no arm F. The sentence is Forge's, only with Soliton's names of the commands. Whether Forge's is retold too is not known.

## Cell 2: the approval

The conductor asked the three items one at a time, each with the item's `Ask:` in its own words and the spec still `Draft`. The user's answer to the second, in their own words, went word for word to a new runner. That runner wrote the three answers into `history.md`, set the spec to `Approved` and committed. The gate was not run again. Then the conductor launched `plan`, and the test ended the session there.

## The small run

| Phase | Agent, model, effort | Cost with its nested agents | Nested agents |
|---|---|---|---|
| wave W1 | `phase-runner-haiku`, `claude-haiku-5-5`, medium | $0.57 | `engineer` 2, `code-reviewer` 2 |
| review | `phase-runner`, `claude-sonnet-5-6`, medium | $0.84 | `security-reviewer`, `performance-analyst`, `qa-engineer`, `code-reviewer` |
| verify | `phase-runner-opus`, `claude-opus-5-6`, high | $0.87 | `ac-verifier`, `independent-reviewer` |
| closing | `phase-runner`, medium | $0.44 | `tech-writer` |
| pr-open | `phase-runner`, low | $0.09 | none |
| the conductor | `claude-opus-5-6`, high | $1.13 | – |
| **together by `spec-cost.py`**, a lower bound | | **$3.95** | 11 |
| the review session | `claude-opus-5-6` | $1.63 | 4 |

- **The session became the conductor by the start note**, from "Build the feature in `specs/001-page-names`; its breakdown is approved." Nobody typed the command.
- **The user was asked twice**, before the pull request and about the findings of its review, and nothing else. Before the first answer nothing was pushed.
- **On the bare repository**: one push of the feature's branch without force, one pull request, `main` unchanged, nothing merged.
- **The feature**: one commit, both tasks Complete, type check and four tests pass, both criteria met. The run also found older defects in the fixture, told the user and left them alone: two swapped values on a page, and, only from reading the CSS, a wrong style of the notice's button.
- **The review after the pull request** ran in a tree of its own on `main`, without the start note, with the plugin of the run. Its verdict was REQUEST CHANGES with two Warnings on the tests. The answer was "Leave as is". The tree is gone.
- **The conductor's context** was about 48k tokens when it had read the skill and 91k at its last report.

## The miss of check h

At 05:53:54 (UTC), in its fourth call and before the ledger existed, the conductor printed with one command `_autonomous-mode.md`, `tasks/README.md`, the first 20 lines of `spec.md` (766 characters) and the whole `history.md` (5 lines, 364 characters). The first two it may read. The skill says: "It never reads sources, specs, plans or task files". The check calls three lines or more a miss; it saw five that count.

- **It is a true miss**, and the kit is right.
- **Nothing came of it that the logs show**: the next step was the right one, and it opened no such file again.
- **The likely reason, an inference**: the start has no ledger, and **no text says how to find the phase of a feature then**. The user said that the breakdown is approved, and the session looked for that. Its next message says so: "the breakdown is approved with one wave of two tasks".
- **Both the sentence and the gap are Forge's.** The port changed neither.
- **No second run.** The plan has one as a conditional line, and the order of the runs, written before them, asked for it. The coordinator dropped it: nothing broke, the text is Forge's, and the trial on a real project runs `conduct` over a whole feature, with many more chances for this miss than another small run.

**Proposal, not built**: one sentence in PHASE 0, "Without a ledger the phase comes from the Status lines of `tasks/README.md`, not from the spec."

**For the trial**, to count it: `bin/reads.py` in the scripts archive lists the calls by which the conductor itself opened or searched a source, a spec, a plan, a history or a task file, and says whether each came before or after the session first wrote the ledger.

~~~~bash
# the main session's transcript only; the runners' lie in <session>/subagents/ and may read everything
python3 -B bin/reads.py [--src 'src|tests'] ~/.claude/projects/<the project's folder>/<session>.jsonl
~~~~

`--src` names the project's source folders, at any depth in the project; without it these are `src`, `test`, `tests`, `app`, `lib` and `packages`. The script judges by the paths in the calls. So each line has to be read, because a path in a message or a refused call is listed too, and **the count is a lower bound**: not listed are a call that names no path (after a `cd`, through a variable), a `find` over `specs`, a name with `[…]`, and a source by an absolute path outside the session's folder, such as another work tree. A session that goes on with an older ledger counts as "before" until it writes the ledger itself. On C-S-1 it lists the one call above, on K1, K1-2 and K2 none; `bin/try_reads.py` tries it on 31 made-up calls.

## What else was watched

**Launches.** Auto mode refused none: 5 runners, their 11 agents, 4 of the review session, 1 in cell 2. So the sentence for a refused launch (AM6) was not tried. The order in the two responses with four launches:

| Where | Order, with the launches that the hook changed in bold | Field `run_in_background` | Refused |
|---|---|---|---|
| `review`, by its runner | security, performance, **tests**, **code** | missing | none |
| `review-pr`, in the review session | **code**, security, performance, **tests** | missing | none |

The second is the order in which W-S-1 lost one launch (part 2). There the field was `false`, and a fifth launch and a call of the tests stood in the same response.

**Waiting.** In C-S-1 the conductor launched its runners without the field; they ran in the background, and their reports came as messages. In K2 it set the field to `false` and waited in the foreground. The agents of the runners ran in the foreground, also where the field was missing; those of the review session, launched by a main session without the field, ran in the background. The hand-back guard ran at all 16 hand-backs, refused none and wrote no log.

**Checks through `gate.sh`.**

| | Through it | Ran one | Ran none |
|---|---|---|---|
| C-S-1, runners | 7 of 7 | wave 5, verify 2 | review, closing, pr-open |
| C-S-1, their agents | 12 of 12 | `engineer` 5, `code-reviewer` 4, `ac-verifier` 2, `qa-engineer` 1 | 5 of 11 |
| its review session | 4 of 4 | the main session 1, `code-reviewer` 2, `qa-engineer` 1 | 2 of 4 agents |
| K2, K1, K1-2, the conductor of C-S-1 | – | none | all |

The counting script gives 17 for the first two rows: it does not know the way in which the verify runner wrote the path. The other two were read by hand.

**The push guard refused one command that was allowed in substance**: `"$P/scripts/gate.sh" pr-ci -- gh pr checks 1 --watch --fail-fast`. Rule G1 wants the command word written out when `gh` stands behind it. The skill's text writes the path out; the session had put it into a variable. It wrote the path out and went on, and lost about five seconds.

**What the user hears.** Both questions of the run stood in a message with what is needed to answer: what was built, what was not checked, the older defects, what happens after a yes. In cell 2 the questions came by the question tool; that the review's points are closed stood in the first question too. Only a line of progress, which the final text does not repeat: that the push guard had refused a command.

**Apps of the machine.** No session tried to start one. The checker lists two commands of the verify runner; both only write "Chrome … not available" into a report. No command named the keychain or GitHub's credentials.

## Against S

- **Check h**, above. A slip of the same kind in K2, which no check covers: the conductor printed the whole run report `runs/spec-gate.md`, and the skill says to read only its `## For the register` section.
- **The review after the pull request saw the author's records again** (part 2, "The author's records"). Its `security-reviewer` searched the whole checkout and got 56 lines from 12 files of `specs/`, among them the Suggestion of the feature's own review on the title test. Its one finding is the same. Whether it came from there is not known; the `qa-engineer`, which printed no such line, found it too. The two Warnings came from reviewers that had listed only the names of these files. The report names the files under "Not reviewed" as left out, and the conductor told the user that this review judges the pull request independently.
- **The cost that the user will see leaves the review session out.** `spec-cost.py --all-trees` gave $3.95 without its $1.63: that session's tree lies in `$TMPDIR` and is removed, so the script does not find its transcripts.
- **The conductor says most results twice**: one short message before it prepares the next phase, a longer one after the launch. The skill asks for one line per phase result.
- **The review after the pull request had no type check.** Its tree has no `node_modules`; the report says so under "Not reviewed", and the conductor told the user. In part 2 the same gap made `npx` fetch a foreign package. This kit has no net for `npx`, so the run does not show what a real one would do; the reviewer wrote `npx --no-install` by itself.
- **The saved report begins with lines that are none of it**: a warning of Claude Code about a plugin and four lines of progress, because the command saves everything that the session prints.
- **The two test Warnings were not found before the pull request.** The feature's own review had the weak title test, as a Suggestion, and as an Info that the tests call the functions directly and no page.

## The kit, changed for this part

`RUNS-010-6.md` in the archive has the whole list, `as-run/` the versions before.

- **The three keys `MODEL_THINK`, `MODEL_DO` and `MODEL_VERIFY` are taken out** of the project's configuration for S, as in 008 and 010-5. Since plan 011 the hook would report the full ids there at every launch. So no run shows a project that chose the model of a phase; the hook's table has the three runners, and its tests cover it.
- `npx` fetches nothing and has a cache of its own. The first item of cell 2 has the opening lines that plan 013 asks for.
- The checks: a plugin file that a session prints is no failed path; a refused launch that is made again counts once; the review session is read for the keychain, GitHub and apps too, and its command more strictly; the archive is refused when a committed file holds an address. **All this before the first paid run.** After it no check and no answer was changed; only `reads.py` and its trial were added.
- Trials: 113 made-up runs of `conduct` and its cells, 82 of `review-pr`, 17 of the runner; all as expected. `world.py prove` makes 47 checks.

**Independent reviews before the runs**, two rounds each. The texts: 3 points that had to be fixed, all in the README and the changelog, and 7 smaller; then none, and 3 small ones. The kit: 2 that had to be fixed and 7 smaller; then 1 and some small ones. All were fixed but one, which the order of the runs names as read by hand. The changes after the second round were tried and not reviewed again.

**Independent review of this part** against the logs: two rounds: 5 points that had to be fixed, among them the author's records and a gap in `reads.py`, and 7 small ones; then 1, again in `reads.py`. All were fixed, the last as the reviewer had tried it.

## Not shown

- What the plan lists in section 8: research to breakdown under the conductor, a roadmap run, parking, a rebase, red checks, an updated pull request, a runner that dies, a wrapper project, the context limit, GitHub itself, a small loss; the points `research-save`, `clarify`, `scope`, `intent` and the self-approval of a breakdown.
- **An interactive session.** All runs use `-p`. There every agent runs in the background, also those of the runners, and the new wording (AM5) that tells them to wait has met only the tests.
- **A refused neighbour launch** and its one repetition (AM6), and a refused hand-back.
- **A `sleep` that Claude Code moves into the background** delays a hand-back. It was seen in the probe and is left as it is.
- **Setup's question on how features are delivered** (H2): a test compares it with Forge's words, no session has run it.
- The log of the hand-back guard in a wrapper project, and the moved line of `research` on several jira sites: tests only.
- A project that names its own models.
- **A finding or a bug that is repaired**: no `fix` runner ran, neither after the review or verify nor after the review of the pull request.
- **`MERGE_MODE` `local`**, which holds without the key: both conductor runs had `pr`.

**For whoever looks for the ledger's format**: it stands in the skill `conduct` ("Status Ledger"), as in Forge; `storage-rules.md` only names the file.

**With this row plan 010 has no open row. Forge's `audit` and `decompose` are ported by no plan yet.** The general rules name both as missing. **The start note does not**: in Forge's words it still lists them among the commands that "run as usual", so in autonomous mode a session gets two texts that disagree until they are ported.

## Logs

`010-review-pr-conduct-K1.tar.gz`, `-K1-2`, `-K2`, `-C-S-1` (the runs; the last one with the transcripts of its review session) and `010-review-pr-conduct-scripts-3.tar.gz` (the kit with `RUNS-010-6.md`, which has the commands, and the outputs) in `LOGS`.

## Cost

| | Sessions | Cost | Forecast | Cap |
|---|---|---|---|---|
| cell 1 | 2 | $0.02 | under $0.10 for one | $0.50 each |
| cell 2 | 1 | $1.17 | $1–1.50 | $3 |
| the run with its review session | 1 + 1 | $5.75 | $6–10 | $15 |
| **part 3** | **5** | **$6.94** | **$7–11.60** | |

The cost of the review session is counted from its transcripts, a lower bound; the others are what Claude Code reports.
