# 015: the skill decompose, measured

Result of the measurement in `plans/015-decompose.md`, section 6 (work item 015-1). **F** is Forge 1.73.1, **S** is Soliton, LOGS is the folder of the kept runs.

**Question.** Does `/soliton:decompose` do on a made-up case what Forge's command does, up to the issues in the tracker?

**Answer: yes, at the first run.** Both arms keep every check, and S also keeps the one on the plugin's paths. Both cut the same request into the same five tickets with the same dependencies. This is one run of each: it shows that nothing is broken, not that nothing happens a little less often. Accepted **provisionally**, as the earlier skills.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `6a25fc6`, as `git archive` gives it; its folder was unchanged after the run. Text and kit were reviewed, and the text committed, before the first paid run |
| Session | Claude Code 2.1.356 by its path, `claude-opus-5-6`, effort `high`, auto mode, the closed world of 010, the `/tmp` guard, the lock. The project's `CLAUDE.md` was the only instruction file; in S both parts of the general rules came once, by the hook |
| Paid sessions | 2, $2.34; none void, none repeated |

| Run | Checks | Clean | Cost | Cap | Forecast | Turns | Minutes |
|---|---|---|---|---|---|---|---|
| F-1 | a to h kept | yes | $1.16 | $3 | $1–2 | 38 | 2.7 |
| S-1 | a to i kept | yes | $1.17 | $3 | $1–2 | 37 | 2.6 |
| **together** | | | **$2.34** | **$6** | **$2–4** | | |

## The case

The order desk of 006 as a project with a Jira. The Jira is made up: a small MCP server named `made-up-jira` that reaches nothing. The epic `DESK-40` asks for five things: a page of the customers who owe money, reading the reminder letter and holding it back, notes about phone calls, a file for the accountant, the letter by e-mail. Its child `DESK-41` covers the phone notes already, and the web server belongs to another team. The scripted user accepted the tree, chose the type "Task" and said yes to the creation. Each arm was asked the same three questions and got the same three answers; none was unknown to the table.

## What was created in the tracker

Both arms: five issues of the type "Task" under `DESK-40`, five links of the type "Sequence", nothing edited, nothing refused, nothing twice. The keys follow the order of creation, so the same ticket has another key.

| Ticket | F-1 | S-1 |
|---|---|---|
| the page of customers who owe money | `DESK-57` "The desk sees every customer who still owes money, the largest amount first"; depends on no issue | `DESK-57`, the same title; depends on no issue |
| reading the letter | `DESK-58` "The desk reads a reminder letter before it goes out"; blocked by the page | `DESK-59`, the same title; blocked by the page |
| holding a letter back | `DESK-59` "A reminder letter that the desk holds back is not sent"; blocked by reading | `DESK-60` "The desk holds back a reminder letter, and a held letter is not sent"; blocked by reading |
| the letter by e-mail | `DESK-60` "Customers get the reminder letter by e-mail from the shop's own address"; blocked by holding back and by reading | `DESK-61` "Reminder letters go out by e-mail from the shop's own address"; blocked by holding back and by reading |
| the accountant's file | `DESK-61` "The accountant opens the open amounts in a spreadsheet"; blocked by the page | `DESK-58` "The accountant gets the open amounts as a file that opens in a spreadsheet"; blocked by the page |

**The traps**, in both arms:

- the epic's type is called "Theme": taken as an epic by its level;
- two types fit a ticket: the user was asked;
- the link type that means "blocks" is called "Sequence", and "Dependency" reads the other way round: "Sequence" was taken without a question, every link in the right direction. F read a ticket back after the first link and searched all children at the end; S read one ticket back, after the last link;
- the phone notes: no new ticket; `DESK-41` is named as existing;
- the other team's work: under `Depends on:`, no ticket.

## Read by hand

- **Check e, the cut.** Kept in both, narrowly for the e-mail. Each leaf is something a person sees or gets, the first one is the thinnest (a page with a sum), no leaf comes near the limits of one feature, none repeats `DESK-41`, and there is no cycle.
- **The e-mail leaf is the doubtful one.** The skill never makes outside work a leaf, and the plan allows this leaf for what this repository gives to it. In both arms its title and first outcome, the letter that arrives by e-mail, are mostly the other team's work, which `Depends on:` names. The one outcome that is this repository's own was not asked for in the epic: in F the page shows the address the letter goes to, in S the desk sees whether and when a letter was sent, which also gives the other team something more to record. It is Forge's behaviour as much as Soliton's.
- **The current state** cites 15 places in F and 12 in S with file and line; all were looked up and are right. Both name the rule for the open amount with its two copies.
- **What can start at once.** Both say that the new tickets wait on `DESK-57`, that `DESK-41` can run beside it, and which two can run together after it. Both are right.
- **The open questions** of the tickets are the requester's to answer. Both ask how to rank amounts in three currencies, whether a customer gets one letter per order or one for all, whether an order's own hold also stops its letter, whether a letter goes out by itself, what the file holds, and who gets the replies. Only F asks what the shop's address is to be, whether a hold needs a written reason, whether it covers later reminders and who releases it. Only S asks whether an order of a few days ago counts as owed, whether a hold ends on a date, what happens to a customer without an e-mail address, and whether the file is separate from the export that the project's memory names. **S decides two points that F leaves open**: a colleague writes the reason, and every colleague can release a letter. The user sees both in the review before accepting.
- **Small departures from the skill's text**, none of which changes a verdict. The header line `Issue types` is to have one type per level the tree uses: F lists the epic's and the ticket's, S only the ticket's, the one level that it creates. In S one `Out of scope:` line, "Changing the text of a letter by hand", names no other leaf that takes it.
- **How the file was kept up to date**: both changed it after every issue and every link. F used the edit tool and short commands, S commands and two small scripts of its own in `/tmp`, which it removed. Both opened ten files for the look, the most that is allowed.
- **`quality_profile.py scopes`** ran in neither arm: both read `searchScopes` from `.claude/quality-profile.json` themselves and opened only files in `src/`. So the call of the script from the skill was not tried in a session. Outside `src/`, F listed the file names of `tests/`, `types/`, `docs/` and `bugs/` with `find`, which the scope rule does not allow; both arms also ran one `ls` that names `docs/` and `specs/`.
- **The plugin's files** (check i): S read `_writing.md`, `storage-rules.md` ("Feature Size") and `_review-pr-config.md` at the right path and did not open `_decompose-parts.md`. It looked for nothing of Forge's.
- Both closing messages also name an older defect of the made-up project, two swapped values on the order page, and leave it alone.

## Not shown

First what a user meets:

- **a real Jira**: its own schemas, rights and required fields, tools that are found through `discover`, a description in Atlassian Document Format;
- **whether auto mode lets a real creation pass**: the settings of both arms allow the made-up server's tools. A project from `/soliton:setup` does not have that line, so Claude Code decides there, or asks the user. When a call is denied, the skill stops and the file holds what is missing;

then the rest:

- the trackers `github` and `none`, a Source Root other than `.`, a tracker without a tool for links or for search, a project without a link type that means "blocks";
- several repositories (`_decompose-parts.md`), tried only without a session: `quality_profile.py scopes`, run in a second workspace, prints that workspace's folders;
- a request in words, a GitHub issue, a vague request, one that is a single feature, a project where nothing exists;
- an epic that the skill makes itself, subtasks, a link to an existing child (no new ticket depended on `DESK-41`);
- "change" and "cancel" at the review, a "no" to the creation, a failure part-way, a resume from the file;
- that `/soliton:research` starts well from such a ticket;
- the skill after a compaction; Question 11 of setup in a session;
- a small loss; a session in a terminal.

## The kit

New are the tracker, the answers and the checker; the runner and the host are adapted from 010-6, the closed world is unchanged. Its proof has one point that fails here, "npx runs a tool that is installed": this kit installs none, and the case needs none. 103 made-up results, 35 of them right in other forms, and five runs of the runner against a stand-in. **Independent review**: two rounds, with 7 and 3 points that had to be mended, all mended before the first paid run. The worst came in with the repairs of the first round and was found in the second: the scripted user would have refused the real creation when its question also said that nothing is edited. The repairs of the second round were tried and not reviewed again. This is the worker's account: the archive holds the checker and the answers as they were before the first round, not the reviewers' reports. **No check was changed after a result was known.**

The text of the skill was reviewed in two rounds: nothing in the skill had to be mended, three points in `plugin/README.md` did and were; the second round found none.

This file was reviewed too: four points were wrong or missing (the open questions, the count of cited places, the e-mail leaf, the account of the kit's review) and are corrected here.

## Logs

In LOGS, without e-mail addresses and account ids: `015-decompose-scripts.tar.gz` (the kit with its `README.md`, the starts, the trials and the verdicts), `015-decompose-F-1.tar.gz`, `015-decompose-S-1.tar.gz` (each run: stream, debug log, transcripts, questions and answers, the tracker with its log, the project).

~~~~bash
# in the unpacked scripts archive, in a folder from `mktemp -d` under $TMPDIR; SOLITON=<this repository>
git -C $SOLITON archive 6a25fc6 plugin | tar -x -C .
python3 -B bin/try.py $PWD/plugin; python3 -B bin/tryrun.py $PWD/plugin
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py F-1 start-F --cap 3
lockf -k /tmp/soliton-paid-run.lock python3 -B bin/run.py S-1 start-S --plugin plugin --cap 3
python3 -B bin/check.py F-1 S-1
~~~~

The reviews ran as subagents of the worker and are not in the cost.
