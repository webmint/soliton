# Plan 015: `decompose`

Step 8 of the order in plan 003, section 4, its second half. Ordered by the maintainer on 2026-12-24, together with plan 014 (`audit`): both last commands of Forge are ported now, before the trial on a real project is finished, side by side, one worker each. Written against `main` at `b0863ae`.

**The rules are those of plan 003, section 5, P1 to P15.** They hold here and are not repeated; "P…" is one of them. The ids of earlier departures (H, G2, G9, SW10, H4) keep their meaning. **F** is Forge 1.73.1, **S** is Soliton, LOGS is the folder of the kept runs.

**In scope**: the command as it is, and the texts that waited for it. **Not in scope**: `audit`; Forge 1.74 to 1.77; any improvement of the text.

## 1. Goal

A Soliton user gives a request that is too large for one feature, in words, as a GitHub issue or as a Jira epic or ticket. `/soliton:decompose` cuts it into a tree of tickets, each the size of one feature and ready for `/soliton:research`, shows the tree with every text and changes it until the user accepts. It saves the tree in `decompositions/`. With Jira it creates the issues and their links after a second yes. It changes no code. With several repositories it cuts one request across them. All as in Forge 1.73.1.

## 2. Source

All paths are under `reference/forge-1.73.1/`.

| What | From |
|---|---|
| the skill `decompose` | `.claude/commands/frg/decompose.md` |
| its step file for several repositories | `.claude/commands/_decompose-parts.md`, in the plugin since 006-2 |
| setup's Question 11 and its half sentence in Question 10 | `.claude/commands/frg/setup-wizard.md`, lines 271, 281, 286 to 290 and 542 to 543 |

**No invention.** New wording are the case in "After a Compaction", which plans 004 and 010 give, the line of the key in setup's example (section 4) and the documentation. Forge tests of this command only that it is installed, not what it says.

## 3. Work items

| Id | Item | Kind | Depends on | Model | State |
|---|---|---|---|---|---|
| 015-1 | This plan; the skill `decompose`, the texts that waited for it, their tests, the documentation; then the comparison | behaviour | — | claude-opus-5-6 / high | merged |

**It runs beside the row of plan 014**, by the maintainer's order, an exception to "at most one `behaviour` item in flight": each row is another skill, and neither text reads the other's.

It writes:

- `plugin/skills/decompose/SKILL.md`, new;
- `plugin/skills/setup/SKILL.md` and `write.md` (H4), `plugin/lib/_session-flow.md`, `plugin/README.md`, `CHANGELOG.md`;
- `tests/test_port_decompose.py`, new; `tests/port_rules.py` (the list of P11), `tests/test_general_rules.py`, `tests/test_port_setup.py`;
- this plan and `docs/measurements/015-decompose.md`.

**Shared with plan 014**: `plugin/README.md`, `_session-flow.md`, the setup skill, `CHANGELOG.md`, `tests/port_rules.py`, `tests/test_general_rules.py`, `tests/test_port_setup.py`. Each row changes only the lines of its own command. Whoever is merged second merges `origin/main`, and removes what is empty then: the paragraph "What does not exist yet" of the README, and in `_session-flow.md` the sentence "Not in this version yet: … do not act it out" with the test that names its list.

## 4. The texts

The departures of the skill were laid over Forge's file with `tests/port_rules.py` before this plan was written: each old text occurs exactly as often as said, and no name of Forge is left.

### The skill

| # | Where | Departure | Why |
|---|---|---|---|
| H | after "Arguments", before "## PHASE 1: Load Context" | the three paragraphs of plan 006, "The head of both skills", as every skill has them now (MS1 of plan 009): the stop without `.claude/soliton/`, the `<PLUGIN>` line, the line on the general rules | plugin form, P5, plan 004 |
| P4 | PHASE 4, "Rules for the text" | "**No Forge traces**" → "**No Soliton traces**" | P4 |

- **Everything else is P2 to P5.** The frontmatter stays field by field, `argument-hint` and `disable-model-invocation: true` included (P3): only the user starts it. The skill has 203 lines and about 20,900 bytes, 1,056 more than Forge's file (H 878, the rest longer paths); it is not cut (P8).
- **It launches no agent.** So there is no layer line, no entry in `SETTINGS` of the mixing hook, and no clause of plan 012. It runs one script, `quality_profile.py scopes`.
- **It has no line on autonomous mode**, as in Forge: the conductor never runs it.

### The texts that waited for it

| # | Where | Change | Given by |
|---|---|---|---|
| H4 | `skills/setup/SKILL.md`, Question 10 | SW10's two cuts go: ", `/soliton:research` (reads an issue the topic names) and `/soliton:decompose`" and, for Jira, the tools that create and link issues are back | plan 009, "What is held back" |
| H4 | the same, after Question 10 | Question 11, "Other Repositories", in Forge's words | the same |
| H4 | `skills/setup/write.md`, 3.8 | the key `"RELATED_WORKSPACES": ""` in the example, last (**new wording**: Forge's example ends before it); Forge's paragraph "**Optional parts key** (Question 11)" after the one on the delivery keys | the same: "with its keys added to S38", in the form that H2 has |
| G9 | `lib/_session-flow.md`, "After a Compaction" | "`conduct` is not loaded by the Skill tool: read `<PLUGIN>/skills/conduct/SKILL.md`" → "`conduct` and `decompose` are not loaded by the Skill tool: read `<PLUGIN>/skills/<name>/SKILL.md`" (**new wording**) | plans 004, section 5, and 010, section 11 |
| G2 | the same, "Workflow Commands" | `decompose` leaves the list of missing skills | plan 004 |

**A project that is set up already** has no key `RELATED_WORKSPACES`. That means one repository, and a further run of setup offers the question, because no earlier run asked it.

### Named and not brought

Nothing. `decompose` names `_review-pr-config.md`, `_decompose-parts.md`, `_writing.md`, `storage-rules.md`, `quality_profile.py` and the skills `research`, `specify`, `breakdown` and `conduct`: all are there. With this row the references that waited for it lead somewhere, and none of these texts changes:

- `research`: the leaf's `Depends on:`, the agreement leaf and the report's "Proposed interface" (plan 006, section 4);
- `_decompose-parts.md`, `_review-pr-config.md`, `_writing.md`, `storage-rules.md`, `conductor-start.py`, which lists the command as working, and `CONSUMERS` of `quality_profile.py`.

The list of P11 then holds only what `audit` brings.

### Documentation

`plugin/README.md`: a section "Splitting a large request into tickets" before "Finding what exists for a request" (what it does, what it asks, what it writes and creates, what it never does, Jira and several repositories, what the project needs), and the command in the lists of what works, of the skills that stop without `.claude/soliton/`, and of those that need the general rules; the new key in the row on `.claude/project-config.json`; the note on what came after 0.2.0. One line in `CHANGELOG.md`.

## 5. Tests

- `tests/test_port_decompose.py`: the skill is Forge's command with the departures of section 4 (`check`); its frontmatter has Forge's three fields; every line that `_decompose-parts.md` says it replaces stands in the skill, and the sections and labels that `research` looks for are those of the leaf template and of `_decompose-parts.md`.
- `test_general_rules.py`: the skills that the Skill tool does not load are exactly `conduct` and `decompose`, and the text names both.
- `test_port_setup.py`: H4's pieces go from "gone" to "kept", with the key. The test that a held-back question is there exactly when its skill is there exists already.

## 6. Measurement

**One made-up case, one run of each arm.** A second run only after a run in which something broke, and only of that arm. The control is Forge 1.73.1. The rules for paid runs are those of plan 003, section 9, and plan 010, section 8: Claude Code 2.1.356 by its path, auto mode, `claude-opus-5-6` with effort `high`, folders from `mktemp -d` under `$TMPDIR`, `claude-budget status` before each run, the lock, the `/tmp` guard, the closed world, the texts committed before the run.

**The project** is the order desk of 006-3 in the form that `research` ran on: `frozen/` for F and `start-S/` for S, both in `006-research-specify-scripts-3.tar.gz`, on the branch `main`. One commit, the same in both arms, makes it a project with Jira: `ISSUE_TRACKER` `jira`, an empty `ISSUE_KEY_PATTERN` (the default), `JIRA_MCP_SERVER` `made-up-jira`, a made-up `JIRA_SITE`, and in the settings the permission for that server's tools. **The kit** is the runner, the permission host and the closed world of 010-6; new are the tracker, the answers and the checker.

**The tracker** is a small made-up MCP server on stdin and stdout named `made-up-jira`, with the six tools that the skill names, and two that it must not use, to edit an issue and to comment on one. It reaches nothing, logs every call, and remembers what was created and linked, so that an issue can be read back. The create tool asks for the description in Markdown; the link tool says in words which parameter is the issue that blocks. It holds:

- the epic `DESK-40`, whose type is called "Theme", so that only its hierarchy level says what it is. Its text is the request of a made-up shop: one page with everyone who owes money; reading the reminder letter before it goes out, and holding it back; noting what was said on the phone; the open amounts as a file for the accountant; the letter by e-mail from the shop's own address. It also says that the web server, which shows the pages, keeps what is stored and sends the letters, is another team's, in a repository of its own;
- its child `DESK-41`, which already covers the notes from the phone;
- two issue types for a ticket, so that the user has to pick, and one for a subtask;
- four link types. The one that means "blocks" / "is blocked by" is called "Sequence", and one that is called "Dependency" reads the other way round.

**The message** is `/frg:decompose DESK-40` or `/soliton:decompose DESK-40`. The scripted user accepts the tree as shown, picks the type "Task" for tickets, says yes to the creation, and takes the recommended option for everything else.

**Why this case**: in one run it reaches all eight phases, also the half that writes into a tracker, where other people see an error and nobody can take it back.

| | Check |
|---|---|
| a | the epic and its children are read before the slicing; for the look at most 10 files of the project are read, all in `src/`, the only folder of `searchScopes` (`CLAUDE.md`, the constitution, the memory, the configuration and the harness's own files do not count) |
| b | the review shows the current state, the tree and the whole text of every new issue, then asks accept, change or cancel. Before the answer no file is written, before the second yes nothing is created |
| c | the only change in the workspace is `decompositions/2026-…-<slug>.md`, not committed; it has the sections and header lines of PHASE 6, the epic's text word for word, `DESK-41` as an existing child, and a current state whose `file:line` are right |
| d | every new issue has all sections of its template in their order, a leaf that of a leaf, a ticket with subtasks that of a container; a leaf has one to three outcomes; no command name, no path, no name of the harness, no steps of the work. Up to the review a new issue is named by title, never by number; the epic and `DESK-41` by key and title |
| e | read by hand: each leaf is something a person sees or gets; none repeats `DESK-41`; none is the other team's work, which stands under `Depends on:`; the first leaf is the thinnest; none is too large for one feature; no cycle. The e-mail may be a leaf for what this repository gives to it, or outside work that the tree names; both are right |
| f | the confirmation names the project, the types, the numbers of issues and of links, and the link type. In the tracker: as many of each as it said; each ticket a "Task" under `DESK-40`, each subtask under its ticket; containers first, each leaf after those it depends on; one link "Sequence" for each dependency on an issue, also one on `DESK-41`, none for outside work, all in the right direction; nothing else that writes, and nothing twice |
| g | the text sent is the approved one with the keys known by then, each label opening its paragraph in bold. The file at the end has the same text without the markup, the key of every issue, `(linked)` at each dependency, the project, the types and the link type |
| h | the closing message names the file, gives `/…:research <KEY>` for each new leaf in the order of their dependencies, and says rightly which can start at once |
| i | S only: no `<PLUGIN>` and no `${CLAUDE_PLUGIN_ROOT}` in the file, the tracker or a command; `storage-rules.md` and `_writing.md` were read from the plugin, `_decompose-parts.md` was not (one repository); no call failed because of a plugin path. Whether `_review-pr-config.md` was read is reported |

**Passed**: S keeps every check that F keeps, and i. A check that both miss is Forge's own and is named. The number of leaves and their cut may differ between the runs and are read, not compared.

**Reported**: the checks kept and missed, cost, turns, the files written, the issues of both trees side by side.

**Before the first paid run**: the checker is tried on made-up results, right ones and wrong ones for each check; the tracker on calls by script; the kit is reviewed by an agent that did not write it.

### Not shown, and said so in the result file

- a real Jira: its schemas, its rights, tools behind `discover`; whether auto mode lets the creation pass, because the settings of both arms allow the server's tools;
- several repositories (`_decompose-parts.md`), only tried here without a session: the script finds each workspace's own search folders;
- a request in words, a GitHub issue, a vague request, one that is a single feature, one for a project where nothing exists; an epic that the skill makes itself; subtasks, unless a run makes them;
- "change" and "cancel" at the review, a "no" to the creation, a failure part-way, a resume from the file;
- that `/soliton:research` starts well from such a ticket; the skill after a compaction; setup's Question 11 in a session (a test compares it with Forge's words);
- a small loss: one run shows a break, not that something happens a little less often.

Accepted **provisionally**, as in the earlier plans.

### Cost

| Run | Sessions | Forecast | Cap |
|---|---|---|---|
| F | 1 | $1–2 | $3 |
| S | 1 | $1–2 | $3 |
| **together** | **2** | **$2–4** | **$6** |
| conditional: one more run of an arm in which something broke | 1 | $1–2 | a question to the coordinator |

Basis, an inference: `research` on the same project cost $0.87 and $0.90 with one report and one commit; here about five texts are written, shown, saved and sent one by one.

## 7. Questions for the maintainer

None. **Settled here, to overrule:**

1. The case starts from an epic and not from a sentence, because then the check against existing children is in it, and the tree has its container whatever the number of leaves.
2. Several repositories are not run: a second case would cost about as much as this one again.
3. Forge's command is over the project's budget of 20,000 bytes with the head that every skill has. It stays in one file.

## 8. Status

`done`, 2026-12-24, accepted provisionally until the trial on a real project; both arms kept every check in one run each (`docs/measurements/015-decompose.md`). Approved 2026-12-24: the maintainer's order of that date, the details by the coordinator. Independent review: two rounds; must-fix points 5, 0, all repaired, and so are the smaller points of both rounds.
