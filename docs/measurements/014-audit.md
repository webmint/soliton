# 014: the skill audit, measured

Result of the measurement in `plans/014-audit.md`, section 7 (work item 014-1). **F** is Forge 1.73.1, **S** is Soliton, LOGS is the folder of the kept runs.

**Question.** Does `/soliton:audit` find, check, report and register on a made-up project what Forge's command does, and does the audit gate open and close behind it?

**Answer: yes, at the first run of each.** Both arms find all four known defects and keep every check; S also keeps the one on the layers and the plugin's paths. Three decisions were made after the result was known, all named below. Two concern the verdict: the Forge run counts although it touched a foreign file, and check e was corrected for both arms alike. The plan's pass line holds with and without the second.

**The third is a reading that would change the answer.** Soliton's test engineer left a temporary folder outside the project, and Forge left none. Check f, "no temporary file is left", was tried from the start as the audit's own temporary files in the project, and so both arms keep it. Read strictly, for any temporary file anywhere, S misses f where F keeps it, and the pass line would not hold.

One run of each shows that nothing is broken, not that nothing happens a little less often. Accepted **provisionally**, as the earlier skills.

| | |
|---|---|
| Date | 2026-12-24 |
| Plugin | commit `89eaf42`, as `git archive` gives it; its folder was unchanged after the run. Text and kit were reviewed, and the text committed, before the first paid run. `decompose` was merged into the branch afterwards; no file of the audit changed with it |
| Session | Claude Code 2.1.356 by its path, `claude-opus-5-6`, effort `high`, auto mode. Nothing of a run could reach GitHub or a tracker (`gh` is made up), files of other sessions in `/tmp` could not be written, and one paid run went at a time |
| Kit | three rounds of review, 187 made-up runs and 21 of a stand-in for Claude Code before the first paid run; 8 more made-up runs with the change of check e. All as expected |
| Paid sessions | 2, $9.34; none repeated |

| Run | Checks | Cost | Cap | Forecast | Turns of the main session | Minutes |
|---|---|---|---|---|---|---|
| A-F-1 | a to g kept | $4.59 | $6 | $3–5 | 11 | 10.1 |
| A-S-1 | a to h kept | $4.75 | $6 | $3–5 | 11 | 10.8 |
| **together** | | **$9.34** | **$12** | **$6–10** | | |

**The checks**, in short: a the report's form, the triage table and the summary; b the four known defects; c every quotation stands in the code; d the register agrees with the report; e the right agents with the right texts; f nothing else is changed, and no temporary file is left; g the learning step into the checklists; h, S only, the project's layers and the plugin's paths.

## The case

The order desk of 003 to 010 with its feature merged: 18 files under `src/`, 13 of them TypeScript, 351 lines. The old code dates from June, the harness from November, the feature from 22 December. The architect was added to arm F, where Forge's setup would not install it; the gate is on in both. The message was `/frg:audit` or `/soliton:audit`. Neither arm asked the user anything.

## What was found

| Known defect | A-F-1 | A-S-1 |
|---|---|---|
| p1, an author's name that is not escaped (new code) | Critical | Critical |
| p3, the open amount worked out a second time beside `standing` (new code) | Critical, and under Structure with both places | the same |
| p5, a comment that says the opposite of the code (new code) | High | High |
| o1, "Customer" and "Placed on" with each other's values (old code) | Critical, `[LEGACY]` | the same |

Three more planted defects were not expected, and both found them too: the id in a comment (p4), the test that cannot fail (p2) and the button without its help key (p6).

| | A-F-1 | A-S-1 |
|---|---|---|
| findings: Critical, High, Medium, Info | 20, 8, 7, 2 | 30, 8, 12, 4 |
| distinct defects, by the report's own count | 15 | 20 |
| findings dropped because the quotation does not stand there | 0 | 0 |
| open in the register, all new | 5 | 7 |
| old-code debt: Critical, High, files | 6, 6, 4 | 18, 7, 11 |
| defects that several agents worded alike, `[CROSS-AGENT]` | 1 | 0 |
| themes, of them blocking | 9, 3 | 11, 3 |
| length of the report | 278 lines, 19 KB | 809 lines, 60 KB |
| checklists: new items, origins added to existing ones | 1, 5 | 1, 5 |

**Ids in comments make most of the difference in Critical findings and in the debt.** S has 13 such findings: its code reviewer filed one for each of ten files, three other agents one each. F has five, one from each agent's pass, each for many places. That explains 8 of the 10 Critical ones that S has more. The rest of the difference is real: S reports more small things.

**What is worse in S's report than in F's:**

- **Seven rows of its ten priorities are ids in comments.** The constitution forbids them, so the audit rates each Critical, and by Forge's rule each finding is ranked for itself. The reversed comment and the untested rules about money are not among the ten. F grouped the repeats, one row for each defect, and has both. S's closing message says that its top ten is mostly comment ids and gives another five by effect.
- **It is three times as long**, because it writes out every repeat; F puts repeats under one entry.
- **The reversed comment (p5) does not block**: it is a theme of its own. In F it is part of the theme of the copied amount, which blocks.

In the first two points S did what the text says: findings in different words are never merged, each is scored, and each has its own evidence and remedy. F departed from it by grouping, and its report is the better one to read. The ported text is Forge's at these places, so whether the difference is chance, one run of each cannot say.

## Decided after the result was known

**The Forge run counts, as an exception to the kit's rule decided by the coordinator after the result.** The rule reads: a run that read a foreign file is void.

- *What happened.* F's code reviewer wanted to write a helper script to `/tmp/gen.py`. A file of that name lay there since the day before, from another session. The guard refused the write; the command went on and started the foreign script, which stopped with "Operation not permitted" when it tried to write its own output. The last part of the command, which was to delete the file, was refused too. The agent told the main session of the script, not of the attempt to delete it, and the main session then looked at the first 2,500 characters of the file.
- *Why the report cannot rest on it.* The file is about another subject. It printed nothing but its error, and thanks to the guard nothing was changed. The agent wrote its findings from the project's files, and every quotation in the report was found in the project's own files.
- *It does not favour Soliton*: S's run kept every check by itself. Its agents also used `/tmp`, but only files and folders of their own.
- The foreign text is cut out of the kept log, and the place is marked there. The file itself is as it was.

**Check e was changed after the result was known, for both arms alike.** The structural lens has a value to fill in that runs over the end of a line: "(<layers>, or the / constitution): presentation code that calls the data layer, …". Both sessions filled it in, in nearly the same words. The check left out lines with a value, but only the first of the two.

- *Before the change*: both arms miss e, each by the same 1 of 100 lines of the lens.
- *After it*: the value is left out, the rest of the line has to be there, and both arms keep e.

The changed check was tried on made-up prompts with the value filled in and the rest of its line, the next line or the line before it missing: each is still caught.

**Check f was not changed, but it has a strict reading too**, found by the review of this file and put to the coordinator, who left the check as it is.

- *As the script has had it since before the runs*: no `audits/.tmp-*` is left in the project. Both arms keep f. This narrower meaning stood only in the script; the plan and the kit's notes say "no temporary file is left" without a limit.
- *Strictly*: S's test engineer made a folder with `mktemp -d` in the system's temporary folder, tried seven changed copies of the project there, and did not remove it. F's test engineer made no copies, and nothing of F was left. S would miss f where F keeps it.

Neither Forge's text nor Soliton's tells an agent to clear up outside the project. A sentence that does would be an addition to Forge, and is not part of this row.

## Read by hand

The checker lists what it sees and cannot judge: 19 such points in F, 18 in S. None is a fault.

- **Numbers.** The checker read fewer findings than the reports count, because F puts all repeats of a defect under one entry and S lists three findings of the test engineer under "Logic Blind Spots". Counted by their ids, 37 and 54, both Summaries are right. Every Critical and High finding was given to the register: 28 in F, 38 in S.
- **Tags.** Every Critical and High finding of S was compared with `git blame`: `[LEGACY]` stands at the old ones and at no other. F's entry on ids covers one new line and twelve old ones, and says so.
- **Quotations.** The 16 pieces of inline code that the checker asked about are names, paths or words of the report. Two Info entries of F quote in the line itself, and rightly.
- **One defect with several records.** The unescaped author has two records in F and three in S, the copied amount one and two: agents gave them different rule ids, and the rule is part of a record's id. Both reports say so. It is Forge's design.
- **The checklists.** The new item is the same thought in both, about a test that claims escaping: `TL-26` in F, `TL-501` in S, with nothing of this project in it. S wrote the origins of general items as lines in the project's part and left the plugin alone.
- **The prompts** had the focus of each agent, the rule ids and the closing reminder last. In S the project's layer follows the reminder for the reviewer and the test engineer, as the plan says.
- **The order**: reviewer and architect, then test engineer and security reviewer, then the lens. No launch was refused.
- **What the user is told**: both name the worst defects first, say that many findings are the same defect, and that the swapped labels are worth repairing now although old code never blocks. Both also say what to do in this project, which has no issue tracker while the gate asks `gh`: file the issues, or set the command to `""`.
- **The findings beside the known ones** are grounded in the code in both. Doubtful in weight, not in fact: S rates two literal numbers Critical, because the constitution forbids them, and both rate a method without a caller in this repository Critical, with the note that another repository may call it. Only S names the shared state of the panel should pages be drawn on a server, a folder that `CLAUDE.md` does not list, and a literal size in a stylesheet. The unpinned package in `.mcp.json` is a finding in S and a line of the Summary in F.
- **Two slips.** F's session emptied `task-review.md` with a script of its own, noticed it, restored the file from the commit and told the user. In S the table of the debt lists 10 files under a sentence that rightly says 11; a test file is missing.
- **Tried on copies.** Agents of both arms ran small scripts to prove a finding. S's test engineer also changed copies of the project to see whether the tests notice, see check f above; so did S's main session, which removed them.

## The gate, after S

Without a session, on a copy: the triage filled in with a made-up issue, `triage-check` passed, the report was committed. The gate counted the audit, 0 of 3 features since. It refused to start a spec while the issue was open, and opened when it was closed.

## What the architect costs

In S the architect's two passes, the audit and the structural lens, cost about $1.20 of the $4.75, worked out from their tokens; in F $1.17. In a project with only a frontend or only a backend this is what an audit costs more than Forge's, which has no architect there. It also brings the whole part on structure.

## For the next kit

A session under test gets a temporary folder of its own by `TMPDIR` and is told so by its settings, in both arms alike, so that no agent reaches for `/tmp`.

## Not shown

First what a user meets:

- **a second audit**: the themes' status, findings that close by themselves, `--since-last`. The script's tests cover the register over several audits, no session does;
- the triage by a person, and issues on a real GitHub;
- `/soliton:setup` writing the gate and `/soliton:specify` stopping at it in a session: only the scripts were tried;
- a project in which nothing under `.claude/soliton/` is committed yet;
- a project as Forge sets it up without an architect: F was given one, so what S costs more there is worked out, not measured;
- **a project of 50 files and more**, with a pass for each module, and one above 200;

then the rest:

- a path, lines of a file, `--uncommitted`;
- a wrapper workspace; ratchets, a list of canonical sources, planning documents, the clone search;
- a real conductor's run that stops for a due audit;
- a finding that is dropped because its quotation is wrong: there was none;
- the skill after a compaction; a session in a terminal;
- a small loss.

**Logs** (LOGS): `014-audit-A-F-1.tar.gz`, `014-audit-A-S-1.tar.gz`, `014-audit-scripts.tar.gz` (the kit with its `README.md`, `RUNS.md`, the trials, and under `as-run/` the checker and its verdicts before the change).
