# soliton (plugin)

A spec-driven development harness for Claude Code. It takes a request from research through specification, plan, task breakdown, implementation, review and verification to a pull request, with independent gates between the steps. It composes each project's agents from Soliton's base for the role and the project's own stack layer, which the project writes or generates at setup.

Status: early, version 0.2.0. **What works**: setting a project up (`/soliton:setup`), writing its rules (`/soliton:constitute`) and its documents (`/soliton:onboard`, `/soliton:refresh-docs`), splitting a request that is too large for one feature into tickets (`/soliton:decompose`), finding what exists for a request (`/soliton:research`), writing and approving its spec (`/soliton:specify`), planning how to build it (`/soliton:plan`), dividing the plan into tasks (`/soliton:breakdown`), filing a bug (`/soliton:report-bug`), fixing a small bug or making a small change (`/soliton:fix`), building the tasks of an approved breakdown (`/soliton:implement`), reviewing the finished feature (`/soliton:review`), checking it against its criteria and your request (`/soliton:verify`), looking for security weaknesses at any time (`/soliton:security`), finishing a feature in one clean commit (`/soliton:finalize`), reviewing any pull request (`/soliton:review-pr`), auditing the whole code from time to time (`/soliton:audit`), and a whole feature in one go, from your request to an open pull request (`/soliton:conduct`); with them nineteen agents, `soliton:engineer`, `soliton:code-reviewer`, `soliton:qa-engineer`, `soliton:architect`, `soliton:architect-lens`, `soliton:security-reviewer`, `soliton:performance-analyst`, `soliton:api-designer`, `soliton:design-auditor`, `soliton:ac-verifier`, `soliton:independent-reviewer`, `soliton:independent-reviewer-opus`, `soliton:tech-writer`, `soliton:tech-writer-opus`, `soliton:runtime-debugger`, `soliton:explorer`, `soliton:phase-runner`, `soliton:phase-runner-opus` and `soliton:phase-runner-haiku`, nine layer presets in `layers/`, and the general rules for every session. `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:finalize`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:decompose` and `/soliton:audit` were added after 0.2.0 came out: an installation from before that gets them with the next version.

## Installing and updating

You need Claude Code, `python3` 3.9 or newer, and on Windows also Git Bash. The plugin is made for Claude Code: Codex can install it too, but its skills need the agents and hooks that only Claude Code runs.

**Whoever sets the project up**, in the project's folder:

1. In a session: `/plugin marketplace add webmint/soliton`.
2. In a terminal: `claude plugin install soliton@soliton --scope project`.
3. Start a new session, run `/soliton:setup` (next section), look at what it wrote and commit it.

**Everyone else who works in the repository**: open the project, accept the trust dialog, then run `claude plugin install soliton@soliton --scope project` in a terminal and start a new session. This is needed once in each clone on each machine; the worktrees of a clone need nothing. If you work in many projects with Soliton, install it once with `--scope user` instead.

- **When it was forgotten**, nothing on the start screen says so, and Soliton is simply not there. `/plugin`, tab "Errors", names the command.
- **After the trust dialog Claude Code may offer its Chrome extension.** Answer the offer, either way, before you leave the session: until then it does not fetch the marketplace, which the install command needs.
- **The install ends with warnings about hooks** that may approve or rewrite calls. They are expected; the section "The hooks" says what each hook does.

**Updating**: `claude plugin update soliton@soliton --scope project`, then a new session; with `--scope user` when you installed it so. An update changes nothing in the repository, so there is nothing to commit. The project's settings do not ask for automatic updates: a new version comes when you want it.

**Removing it for yourself**: `claude plugin uninstall soliton@soliton --scope project` together with `claude plugin marketplace remove soliton` changes `.claude/settings.json`, a file that the team shares. Look at `git status` afterwards, and do not commit that change unless the whole project is to stop using Soliton.

**On Amazon Bedrock**: the plugin's agents name full model ids, `claude-opus-5-6`, `claude-sonnet-5-6` and `claude-haiku-5-5`. When your account lacks one of these models, the launch of such an agent is refused with a 403. `ANTHROPIC_DEFAULT_*_MODEL` does not help, because it only moves the short names such as "Opus". `modelOverrides` in your own settings, `~/.claude/settings.json`, does: `{"modelOverrides": {"claude-sonnet-5-6": "<the id of a model that your account has>"}}`, one entry for each missing model, with the id as Bedrock writes it (`us.anthropic.…`). Tried with Claude Code 2.1.356: all agents then started. A tier for which the project chose a model, see "Models and effort of the agents", runs on the session's own model when that is of the same family (for `opus` also when Claude Code cannot tell its family), else on the profile that your settings name for that alias (`ANTHROPIC_DEFAULT_SONNET_MODEL` and its siblings); the agents that follow no tier still need `modelOverrides`.

## Setting up a project

`/soliton:setup` reads the project, asks what it cannot find, and shows every value and every file before it writes one. After your yes it writes the project's own part:

| File | What stands in it |
|---|---|
| `CLAUDE.md` | facts of the project: stack, commands, structure, architecture, its layers and agents. No general rules: those come from the plugin |
| `.claude/soliton/agents/<name>.local.md` | the layers, see below |
| `.claude/soliton/setup-complete` | when setup ran, with which version, and the layers. The folder `.claude/soliton/` says that the repository uses Soliton: without it `/soliton:constitute`, `/soliton:onboard`, `/soliton:refresh-docs`, `/soliton:research`, `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:fix`, `/soliton:implement`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:finalize`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:decompose` and `/soliton:audit` stop and most hooks do nothing |
| `.claude/settings.json` | permissions, so that the skills do not ask at every step; the marketplace and the plugin, for everyone who works in the repository; that the servers of `.mcp.json` start without a question; the context window; the one-hour prompt cache, when you said yes to it; no AI attribution, unless you want it |
| `.claude/project-config.json` | the source root, the default branch, the commands that show a pull request, see "Reviewing a pull request", the issue tracker; the other repositories that one request can span (`RELATED_WORKSPACES`), see "Splitting a large request into tickets"; how a feature is delivered (`DELIVERY_MODE` and the keys beside it), see "Autonomous mode"; how `/soliton:verify` checks the criteria (`AC_VERIFICATION`, `AC_VERIFICATION_URL`, `AC_VERIFICATION_API_BASE`), see "Checking a feature against its criteria"; the model and the effort of the agents, `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY`, `EFFORT_THINK`, `EFFORT_DO` and `EFFORT_VERIFY`, empty unless you chose some; `PROMPT_CACHE_1H`, only after a no to the prompt cache, see below |
| `.claude/quality-profile.json` | the branch that work is merged into, and the audit gate, see "Auditing the whole code"; the other keys are optional and still empty, `/soliton:constitute` and `/soliton:onboard` fill some |
| `constitution.md`, `.claude/memory/MEMORY.md`, `docs/` | a constitution with general rules and empty sections for the project's own, first notes, two stubs |
| `.gitignore`, `.mcp.json` | three lines for files of a run; the documentation server `context7`, and the browser server `chrome-devtools` when the criteria are to be checked in the browser |

- **It adds and never replaces.** A file that is there keeps every line; what is missing is added. An existing `constitution.md`, `MEMORY.md`, `docs/` and `quality-profile.json` stay exactly as they are. It writes no agent file and copies nothing of the plugin, so an update of the plugin never meets a file of the project.
- **What the overview shows beside the values**: what of a preset it leaves out for a layer because this project has nothing of the kind, such as the section on Docker in a project without a Dockerfile; which statement of a preset it changes to what this project does, such as the steps of the pipeline; and which folders with source code neither a layer nor an agent of the project's own covers. In a project with layers the engineer cannot start for such a folder, so add it to a layer.
- **The type check is to reach every package.** When the project checks its parts one by one, setup joins them into one command, with a build before it when the check needs one; a package that it still does not reach is named in the overview. It runs that command once, after your yes, and tells you about errors in the code. The same command runs after every task later, so it may take a while.
- **Claude Code may ask about, or refuse, the write of `.claude/settings.json`**, because it widens permissions. Then setup shows you the text, and you save the file yourself.
- **The prompt cache of the main session.** Claude Code keeps the conversation so far in a cache, and reading it from there costs a small part of sending it again. On a subscription within its plan the main session's cache lives one hour. With an API key, a cloud provider or usage credits it lives five minutes, and an agent often runs longer, so the main session then pays for its whole context again. Setup asks for it once, and proposes the answer by the names of environment variables and settings keys, never showing a value; it cannot see a sign-in with an Anthropic Console account, which is billed by use too: answer yes then. When a cache time is set already, it does not ask.
  - **Yes** writes `"promptCacheTtl": "1h"` into `.claude/settings.json`. It holds for the main session only and needs Claude Code 2.1.242 or later; agents stay at five minutes, where an hour would cost more. On Amazon Bedrock not every model has the hour: run `claude -p "hello" --output-format json` and look for `ephemeral_1h_input_tokens` above zero.
  - **No** writes `"PROMPT_CACHE_1H": "off"` into `.claude/project-config.json`, also when it is only the default taken. This is a record, so that no later run asks; it switches nothing, and a cache setting beside it holds.
  - **To change the answer** from no to yes, take that line out and run setup again, or write `"promptCacheTtl": "1h"` into `.claude/settings.json` yourself. From yes to no, take that key out and write the line of the no, or let the next run ask and record it.
  - Both files are the team's. If you alone want something else, set `promptCacheTtl` in `.claude/settings.local.json`. `CLAUDE_CODE_PROMPT_CACHE_TTL` in your environment goes before all of them.
- **Commit the files yourself**, then start a new session: the general rules reach a session at its start.
- **Then run `/soliton:constitute`** (next section): until `constitution.md` is filled in, `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:fix`, `/soliton:implement`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:audit` and `/soliton:research` stop at the start. `/soliton:decompose` and `/soliton:report-bug` work at once.
- **A project that runs Forge** (AIDevTeamForge) is not converted: setup stops, changes nothing and says what to remove by hand.
- **The code in a repository of its own inside this one** (a wrapper workspace) is supported: setup asks for it and writes nothing into the inner repository.

**Run it again** at any time. It then offers what is missing or no longer true, for example a layer for a kind of code that came later, and changes nothing else. A layer that is there is never touched or compared with its preset.

**Layers.** A layer holds the project's conventions for one kind of code. Setup proposes one for each kind it finds, and you choose for each: from the preset, with the values of the project; your own text; or none. The presets are `frontend`, `backend`, `mobile`, `core`, `db`, `infra` and `migration`; `core` is for code with neither user interface nor server, such as a library or the shared packages of a monorepo. `code-review`, for the reviewer, and `testing`, for the test engineer, come with the first layer. After setup the files are yours:

- **To change a layer**, edit its file and commit it. The next launch of the agent has the new text.
- **To add one**, run setup again, or make the file yourself: a copy of a preset from `layers/` of this plugin with its `{{…}}` replaced, or any text of your own. A placeholder that is left reaches the agent as it stands, and an empty file is refused. Add a line for the layer under "Available Agents" in `CLAUDE.md`. In a project that had no layer, add `code-review` and `testing` too, and remove the line `soliton:engineer` — all code.
- **To have one written anew**, for example because it holds sections that do not fit this project, or folders that belong to `core`: delete its file, run `/soliton:setup`, which writes it from the preset and offers the layers that are missing, and then `/soliton:constitute`, which compares the new layer with the rules. What you had written into the old file yourself is gone with it.
- **To remove one**, delete the file and its line.

**Models and effort of the agents.** Each agent of Soliton comes with an exact model version, and all but the search agent with an effort. A project can choose others, for three tiers:

| Tier | Soliton's own | Agents |
|---|---|---|
| **Think** | Opus, `high` | architect, security reviewer, API designer |
| **Do** | Sonnet, `medium` | engineer, runtime debugger, performance analyst, design auditor |
| **Verify** | Sonnet, `medium` | code reviewer, test engineer, acceptance-criteria verifier |

Setup asks for it and writes six keys into `.claude/project-config.json`: `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY` with `opus`, `sonnet`, `haiku` or `fable`, and `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY` with `low`, `medium`, `high`, `xhigh` or `max`. A key that is empty or missing means Soliton's own. You can edit them by hand; they hold for everyone who works in the repository and count from the next launch of an agent.

- **Who follows a tier in part**: the writer of `/soliton:onboard` follows the model of Think; the runners of `/soliton:conduct`, except the one for a wave, the model of Think or Do; the architect as a reviewer of plans the model of Do and the effort of Think.
- **Who follows none**: the writer of all other documents, the independent reviewers and the search agent keep Soliton's own. So does an agent of the project's own: its file names its model.
- **A model of your choice is an alias.** When your session runs on a model of the same family, the agent takes the session's version. Otherwise Claude Code decides which version the alias stands for, and that can be an older one than Soliton's own; `ANTHROPIC_DEFAULT_SONNET_MODEL` and its siblings fix it.
- **What goes before the choice**: a model or an effort that the launch itself names, for example because you asked for it, or because a repair runs one level higher; and your own `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` and `CLAUDE_CODE_EFFORT_LEVEL`.
- **A wrong value**, such as a full model id or a misspelt level, stops nothing: the agent starts with its own, and you are told at every such launch.
- **With a choice the plugin approves the launch** of every agent that follows it, see "Trust" below.

## Writing the project's rules

`/soliton:constitute` fills `constitution.md`, the rules that Soliton's skills and agents work by in this project. In a project with code it reads the code, the lint and type settings and the CI, and writes down the rules it finds: architecture, where files go and how they are named, types, errors, tests, what always and what never to do, the business rules. Each rule says where it comes from: `[extracted]` from the code, `[enforced]` by a tool, or `[recommended]`, which the code does not do yet. A place in the code that breaks a rule is named beside the rule, and with the approval you are asked whether it is old code or intended. What a feature needs and neither the code nor the README, the scripts or the CI tell, it asks you: which languages a new text goes into, which files are edited by hand although a script would write them, which commands nobody runs on their own machine, which tests are known to fail, and where the business rules stand. Your answers become rules marked `[convention]`. In a new project it asks you a few questions, looks up the framework's own advice on the web, proposes folders, and marks the rules `[convention]`.

It writes the file and then asks for your approval. With it comes a list: each line of `CLAUDE.md`, the memory file and the layers that says something else than the rules, old and new. It changes those lines only after your yes to them, and nothing else in these files but the link below. **Read the constitution**, above all sections 2 and 4.2.1, **and answer**: every later change is reviewed against these rules, and the other skills take the file as it stands, also when the question was left open. After your yes it adds a link to the memory file, fills in `.claude/quality-profile.json` what the rules and the code answer, such as the folders to search, and checks that file. Where it can, it also adds a table to the end of `constitution.md`, the "Enforcement Map": which check enforces which rule. It commits nothing: commit the files yourself.

- **The general sections**, marked `[universal]`, are the same in every project. They belong to your file like the rest, so an update of the plugin does not change them.
- **Run it again** when the code has grown or a decision has changed. It asks first, keeps your own rules word for word, shows what it would add, change and remove, and changes the constitution only after your approval. In a new project that has grown to 20 source files it sets `PROJECT_MODE` in `.claude/project-config.json` to `existing` before it shows the changes, tells you, and works from the code. Where a general section differs from the plugin's, it shows the difference and asks.
- **By hand** works too: put the project's rules in place of each line in italics that names `/soliton:constitute`, or delete the line. What counts is that the text `to populate_` is nowhere left in the file.
- **The closing lines** name, in a project with code, `/soliton:onboard` or `/soliton:refresh-docs`, which write the documents, and in a new one `/soliton:research`.

## Writing the project's documents

`/soliton:onboard` reads the code of an existing project once and writes its documents under `docs/`: an overview, the architecture, one document for each area of behaviour, one for each shared library that other areas import, one for each group of endpoints, and a guide for a starter or template folder. The other skills and their agents look there for what exists before they specify, plan or change anything. Run it once, after `/soliton:constitute` and the commit of its files. The writing is done by `soliton:tech-writer-opus`, the same writer as `soliton:tech-writer` on Opus instead of Sonnet: one agent for a project of under 50 source files, in a larger one an agent for each area, up to eight at the same time, and at the end one for the architecture and the overview.

- **What is there stays.** A document that has Soliton's header is corrected in place. For one in a form of its own the skill asks: convert it, keep its form, or do not touch it. Only the stubs of setup are written anew. You need not delete documents before a run. When `docs/` has uncommitted changes, it asks you to commit them first.
- **What earlier documents knew is not lost.** For each area the agent also reads the documents deleted from `docs/` within a year, and keeps each pitfall, reason and constraint that the code still bears out. What the code neither confirms nor refutes becomes a "Not known" line. For an exact version of a package or a rule switched off it looks for the reason there and in the git history.
- **A run with several agents lies in files**, in `.docs-run/` at the top of the project: the plan, and a report of each agent. The folder stays out of git by itself and is deleted at the end. You see one line for each document, the number of agents and the model, and from then on you can run `/compact` at any time, also while they work. After a crash run the same skill again in a new session: it finds the unfinished run and asks whether to continue it or to start anew. Close the old session first, so that no two agents write the same document.
- **Beside the documents** it adds pitfalls that no document holds to `.claude/memory/MEMORY.md`, and fills in `.claude/quality-profile.json` how to find new exports and much-edited files and where the table of canonical sources stands, an empty table at the end of `docs/architecture.md`. When your linter could report comments that switch a rule off without need and does not, the closing lines name the option.
- **Read the documents**, above all the lines "Not known" under "Not here": these are questions that the code does not answer. Then commit `docs/`, `.claude/quality-profile.json` and `.claude/memory/MEMORY.md` yourself: `/soliton:refresh-docs` compares with that commit.
- **The closing lines** offer to name a task, which is enough in a project in autonomous mode, see "Autonomous mode"; in manual mode `/soliton:research` is the way to go on.
- **A new project** does not need it: there each finished feature brings its document, with `/soliton:finalize`. `/soliton:refresh-docs` writes documents for code that has none.

`/soliton:refresh-docs` brings the documents in line after the code has changed. It finds the documents whose sources changed since they were last checked, and new code that no document covers, shows you what it would touch, with each new document and its place, and waits for your yes. A new document is written as `/soliton:onboard` writes one, from the whole area. Then `soliton:tech-writer` changes only those documents, one agent for up to 20 files to read, for more an agent for each document, in a run that lies in files as above; the skill checks the result, and commits it as `docs: …`; a lesson for the memory file gets a commit of its own, unless that file has changes of yours: then it stays uncommitted, and the skill says so. Nothing is pushed. In a wrapper workspace a corrected doc comment is committed in the inner repository, in that repository's form.

- **Your unfinished work is safe**: a source file with uncommitted changes is read, never edited or committed. When something is staged, or `docs/` has uncommitted changes, the skill stops and names the files.
- **In the source** it corrects at most a doc comment that the change made wrong.
- **Other forms**: `--since <commit>` compares with a commit you name, `--module <name>` takes one folder, `--convert` brings documents in a form of their own into Soliton's, after asking which, and `--all` runs `/soliton:onboard` again. For more than 50 changed files it recommends `--all`. With `--since` and `--module` a document that also changed outside what you chose stays marked as out of date, and the report names it.

## The general rules, the checklists and the project's `CLAUDE.md`

The plugin brings general rules of work: how to talk to you, how to prompt agents, the key rules, the commit forms, the gates, what to do after a compaction. In a project with the folder `.claude/soliton/` a hook gives them to every session and to nearly every agent, and an update of the plugin changes them at once. They are in `lib/_session-rules.md` and `lib/_session-flow.md`. The project's `CLAUDE.md` holds only what is its own; where both speak about the same thing, the project's text holds.

**Do not copy a general rule into `CLAUDE.md`.** Write there only what is different.

What to know about it:

- **Price**: about 6,800 tokens for each session and each agent.
- **Who does not get them**: Claude Code's own `Explore`, `Plan` and `web-fetch`, and `soliton:explorer`. A forked agent inherits them with the conversation. An agent of the project's own whose file says `omitClaudeMd` gets them all the same.
- **When they are missing**: where hooks are switched off or cannot run (no `python3`, on Windows no Git Bash). A skill that needs the rules, `/soliton:onboard`, `/soliton:refresh-docs`, `/soliton:research`, `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:fix`, `/soliton:implement`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:finalize`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:decompose` or `/soliton:audit`, notices it, says so and reads them itself; when it may not, it stops. Nothing else notices it. They are also missing until the next start, resume, `/clear` or compaction when the plugin was loaded, or `.claude/soliton/` was made, during a session.
- **After an update of the plugin** a resumed session holds the old rules and, later in the conversation, the new ones.
- **An agent that compacted itself and is then resumed** may hold them twice.

`soliton:explorer` finds where something is in a large codebase. The general rules send a search across more than about five files to it; it runs on a light model and changes nothing.

What to know about the checklists:

- **Two parts**: the general items come with the plugin, in `checklists/`, and an update replaces them. The project's part adds items with ids from 501, takes out a general item with a reason (`- **TR-NN** off: <reason>`), or switches the whole checklist off (`**Gate**: off`). Without this file the checklist is on and has only the general items.
- **To start your part**, which setup does not write: `/soliton:finalize` and `/soliton:audit` make it with the first check that they add, see "Finishing a feature"; or copy `templates/checklist.local.md` of this plugin to `.claude/soliton/checklists/<gate>.local.md`, with the gate's name in the first line: `task-review`, `test-lens`, `spec-gate`, `plan-gate` or `breakdown-gate`. For `plan-gate` also put in the three headings that the template names. Commit the file.
- **The end of an item**, after the dash, says where it comes from. For an item of your own a few words are enough, for example `our release review, March`.
- **Taking an item out** removes that item only. A check that the reviewer or the skill also makes by itself stays, such as the one on code comments (TR-27, TR-28).
- **Who reads them now**: the code review of `/soliton:implement` and `/soliton:fix`, `task-review` and `test-lens`; `/soliton:review`, `test-lens` whole and of `task-review` your own items; `/soliton:review-pr`, both whole; the review of `/soliton:specify`, `spec-gate`; the review of `/soliton:plan`, `plan-gate`; the review of `/soliton:breakdown`, `breakdown-gate`.

## Splitting a large request into tickets

`/soliton:decompose "what you want"` is for a request that is too large for one feature. It cuts it into a tree of tickets: each leaf is one piece that a user can see or use, the size of one feature, and ready for `/soliton:research`. Only you start it, by its name; no other skill does, the conductor neither. It changes no code and commits nothing. A request that is one feature needs no tree: the skill says so and names `/soliton:research` (under an epic or a ticket in Jira it makes the one ticket).

The request comes in your own words, as a GitHub issue (`/soliton:decompose #42`), or as an epic or a ticket in Jira (`/soliton:decompose PROJ-123`), under which the new issues then go. What that epic already holds is not proposed again.

1. **It looks at the project**, briefly, at most ten files: what is there already, and what depends on what. When your request is too vague to name anything that a user would notice, it asks once. When the request only restructures code, or rests on a technology that neither the project nor the session knows, it stops and sends you to `/soliton:research`.
2. **It shows the tree** and the whole text of every ticket: the outcome, what it leaves out, what it depends on, what is still open. The first ticket is the thinnest one that works from end to end. Work outside this repository, such as another team's service or an account that somebody has to open, is named as a dependency and gets no ticket.
3. **You accept, change or cancel.** After "cancel" nothing is saved.
4. **It writes `decompositions/<date>-<name>.md`**, which it does not commit. Without Jira that file is the result.
5. **With Jira it creates the issues**, after a second question that names the project, the types and the numbers of issues and links. Dependencies become links. After a "no" the file stays, and the command at the end of this item creates the issues later. It never edits or deletes an issue. When a call fails it stops, and `/soliton:decompose decompositions/<file>.md` later creates only what is missing.

The closing lines name the tickets in the order of their dependencies, with the command for each, and say which can start at the same time.

What the project needs: `/soliton:setup` has run. Optional, in `.claude/project-config.json`; setup asks for both:

- **The issue tracker**, `ISSUE_TRACKER` and the keys beside it, see "Finding what exists for a request". `#42` is read only when it is `github`, `PROJ-123` only when it is `jira`; otherwise the key is taken as the words of your request. For Jira the MCP server also needs the tools that list a project's issue types and create an issue; without them the tree stays in the file. Without the tools for links the issues are created and the dependencies stay text; without the search it cannot build under an epic.
- **Other repositories**, `RELATED_WORKSPACES`: what each part is and where its workspace lies, for example `"backend API=.; web front end=../web-ws; mobile app="`. Then a request is cut across those that it touches. Each ticket belongs to one part, the last one checks the whole, and when the parts pass something to each other, the first one settles the interface between them. When the request touches a single part and that one is another workspace's, the skill stops and names the workspace to run it in. It only reads in the other workspaces, at most ten files in each. Under an existing ticket the list is not used. An empty path stands for a part that has no workspace yet. Without the key it cuts for this repository alone.

## Finding what exists for a request

`/soliton:research "what you want"` is the first step of every feature: `/soliton:specify` starts no new spec without its report. A small bug or change that `/soliton:fix` can make needs none. It finds the code that the request touches, with every definition and its copies, the project's documents and the rules of `constitution.md` that apply, and shows a report. Every report also says, for each package that the request touches, whether it has a test runner, whether the CI runs its tests and which lint rules are switched off there; and, where the request concerns it, what leaving or reloading the page and a sign-out do to the state in question. A file that the request names, such as a bug report, is read too. The report says what exists. It gives no advice: what to build is decided in the spec, how in the plan. When the request brings in something new to the project, such as a library or an outside service, it also looks that up on the web.

For a large request it also asks whether to split it into several features. Then the skill asks whether to save the report, and recommends it. With "yes" it becomes `specs/<ticket or number>-<name>/research-report.md`, on a branch of its own, `spec/<ticket or number>-<name>`, in one `[WIP]` commit. A folder that the ticket already has, without a spec, is used again, and its report replaced, after a question. When you are on a branch other than the default one or the feature's own, the skill asks where the new branch starts. Without "yes" nothing is written; you can still ask for it to be saved later in the session. No code is changed in any case, and nothing is pushed.

The closing lines name `/soliton:specify` with the folder of the report, the next step.

When an audit is due, the skill says so before it searches, see "Auditing the whole code". A request to rework a finished feature starts a new one, also when it names the old one.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the repository has a first commit.

Optional, each with what happens without it:

- **Documents in `docs/`**: no document is looked up.
- **In `.claude/quality-profile.json`** `searchScopes`, the folders to search, each with `/` at its end, for example `["src/"]`: without them the skill searches the source folders; with `canonicalSources`, the table that names the one definition of each rule: without it the report says that there is no registry.
- **An issue tracker**, when you named one to setup: `ISSUE_TRACKER` (`github` or `jira`) and `ISSUE_KEY_PATTERN` (for example `"#[0-9]+"`) in `.claude/project-config.json`. Then `/soliton:research "#12"` reads the issue, and the feature is named after it. For GitHub this needs the command `gh`, signed in; for Jira an MCP server, `atlassian` unless `JIRA_MCP_SERVER` names another, and `JIRA_SITE` when it serves several sites. Without a tracker features are numbered.

## Writing the spec

`/soliton:specify specs/<ticket or number>-<name>` writes down what is to be built, before anyone plans how. It starts from the finished report of `/soliton:research` in that folder; on the feature's branch the name can be left out, and your request in words finds its report too. **Without a report it stops**, writes nothing and prints the command for the research. A feature that has a spec already goes on without one. When the code of the report has changed since on the default branch, the skill says so and does not use its findings.

1. **It asks what your request leaves open**, up to four questions at a time, each with a recommended answer: what a missing value does, what is counted, what an empty page says, the order of a list, and what the user sees when nobody knows whether a save went through, for example after a network error. A value that only you know, such as an address or an account, it never makes up: you type it, or answer "not known yet" or "leave it out". It does not ask what your words, `constitution.md`, `CLAUDE.md` or a convention of the project settle, and not how the thing is built.
2. **It writes the spec**, with a number for each acceptance criterion, and your request and every answer word for word beside it, in `history.md`.
3. **Another agent reviews it**, `soliton:independent-reviewer`, on another model than your session and without knowing how the spec came about: against your request, the code, the project's rules and the checklist `spec-gate`. The skill repairs what the reviewer finds, or tells you at the approval what it left and why, and a fresh reviewer looks at the serious findings again.
4. **You approve it** by answering a few items, one at a time: what is still open, what deletes or overwrites something, and two or three statements of the form "…: correct?". The first question begins with the result of the review, the repairs that no reviewer has seen, and the number of questions. For reading there is `gates/spec-reader.md`, the whole spec in plain words. Your corrections are made after the last answer, all together; the changed parts are reviewed again, and **the next round asks only what is new**. What the repairs added and you did not ask for is asked when it touches stored data, access, money or an answer of yours; the rest is listed under "Chosen without asking you", in the spec for reading and again with the approval, and you can change any point by its number, also later. Only when nothing is open is the spec `Approved`.

Everything lies in `specs/<ticket or number>-<name>/` on the branch `spec/<ticket or number>-<name>`. The skill changes no code and commits nothing: commit the folder yourself.

- **A small change**, at most five source files and nothing new in the product, does not need all this. The skill offers a change spec, which has no review and goes to `/soliton:fix` after your approval.
- **A large one**: it offers to split it, unless `/soliton:research` already asked. The other part starts with `/soliton:research`.
- **The closing lines** name `/soliton:plan`, the next step.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the repository has a first commit. When `DEFAULT_BRANCH` in `.claude/project-config.json` is missing, the skill finds the branch itself or asks.

Optional, each with what happens without it:

- **Documents, `searchScopes` and `canonicalSources`**, as for `/soliton:research`.
- **An issue tracker**, with the two keys named there: a key in your words finds the feature's folder. The skill does not read the issue itself; `/soliton:research "#12"` does.
- **`integrationRef`** in `.claude/quality-profile.json`, the branch that work is merged into, which setup writes: without it the skill compares a report with the default branch.
- **`auditGate`** in the same file, which setup writes: after every three finished features the skill, and `/soliton:research` before it, ask for an audit of the code before a new spec, see "Auditing the whole code". Without it nothing asks.
- **Your own items for the review, or its switch**: `.claude/soliton/checklists/spec-gate.local.md`, see "What to know about the checklists" above. Without the file the review runs with the general items; with `**Gate**: off` in it the skill goes from the spec straight to your approval.

## Planning how to build it

`/soliton:plan specs/<ticket or number>-<name>` turns an approved spec into a technical plan; on the feature's branch the name can be left out. It changes no code.

1. **It searches for what exists.** Every new function, table or shared type of the plan has a row in the "Reuse Map" with the search that was made and the decision: reuse, extend, or new and why. Copies of a rule in the files it touches get one definition first, or you decide that they stay.
2. **It asks the design choices that nothing settles**, up to four questions at a time, each with a recommended answer: which module holds the new behaviour, what happens after a failure, how something is stored, how a test reaches an outside service. A value that only you know is asked, never made up; while it is open, the code gets a required setting for it that fails at the start when it is empty. It does not ask what the spec, `constitution.md`, `CLAUDE.md` or a pattern of the code decides. For a library or a technique that is new to the project it looks up the documentation first.
3. **It writes the plan**: the decisions with what was rejected, the files, the risks, and the "Build Order", numbered steps that each say which criteria they serve and how these are proved. A step that talks to something outside the code, such as a database or a payment service, names the test that does it for real, and the package the test needs. That something "cannot be tested" needs a reason that can be looked up.
4. **Three agents review it at the same time**, none of which knows how the plan came about: `soliton:architect-lens` the architecture, `soliton:security-reviewer` the security, `soliton:qa-engineer` the tests. Each works through its section of the checklist `plan-gate`. The skill repairs what they find, or tells you at the approval what it left and why, and a fresh reviewer looks at the serious findings again.
5. **You approve it** as you approve a spec: a few items, one at a time, the first of which begins with the result of the review. For reading there is `gates/plan-reader.md`, the whole plan in plain words. An answer that changes what the spec says goes back to `/soliton:specify` first. Only when nothing is open is the plan `Approved`.

The plan is `plan.md` in the feature's folder, with `research.md`, `data-model.md` and `contracts.md` beside it when the feature needs them. The skill commits nothing: commit the folder yourself. Run on a feature that has a plan, it writes the plan anew, with a new review and a new approval; while the spec is unchanged, your earlier answers on the design stand.

- **A spec for a mere restructuring** (`**Type**: structural`) gets the architect's review only, and the security review when it touches access or permissions. A change spec has no plan and goes to `/soliton:fix`.
- **The closing lines** name `/soliton:breakdown`, the next step.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the spec is `Approved`. In a project with layers there has to be the layer `testing`, except for a spec for a mere restructuring, which gets no review of the tests; when it is missing, the skill stops at the start and says so. **`CLAUDE.md`** needs the sections that setup writes, "Project Overview", "Architecture" and "Project Structure", and `constitution.md` those on types and tests: the architect and the security reviewer have no layer and read them there.

Optional, each with what happens without it. The first six points are keys of `.claude/quality-profile.json`:

- **`ratchets`**, with a command that lists copies of code, and **`hubFiles`**, the way to find files that most features change: without them the skill looks for both by hand and says so in the plan.
- **`planningSources`**, documents that say what will vary later, such as a roadmap: without them only the code and the audits can show it.
- **`layers`**, which part of the code may call which: without it `constitution.md` decides.
- **`searchScopes`, `canonicalSources` and `integrationRef`**, as for `/soliton:specify`: without the second the plan says that there is no registry and rests on the searches.
- **`generatedDirs`**, the folders with generated code, which the search leaves out and in which the skill and the architect look for a type that exists already: without it the search goes through them too, and they are found from the settings of the generator.
- **`auditGate`**: it says where the reports of `/soliton:audit` stand, whose open themes the plan takes up; without it the skill looks for them in the last report, when there is one.
- **Your own items for the review, or its switch**: `.claude/soliton/checklists/plan-gate.local.md`, with the three headings `## Architect lens`, `## Security lens` and `## QA lens`; see "What to know about the checklists" above. Without the file the review runs with the general items; with `**Gate**: off` in it the skill goes from the plan straight to your approval, and the layer `testing` is not needed for it.

## Dividing the plan into tasks

`/soliton:breakdown specs/<ticket or number>-<name>` divides an approved plan into small tasks; on the feature's branch the name can be left out. It changes no code.

1. **It makes the tasks**: each step of the plan's "Build Order" becomes one; a step that is too large, or that needs two agents, becomes several. A task names its files, what it reuses, the criteria it serves, what has to be true before and after it, and how to tell that it is done. The tests are in the task whose code they test, also when a step is divided.
2. **It names the agent for each task**, with the project's layer, and orders the tasks in waves of up to four. A risky task, or one where several come together, gets a review checkpoint: there `/soliton:implement` stops and shows you what is built before it goes on.
3. **A script checks what can be counted**: every criterion has a task, the order and the waves hold, the index says the same as the files, and each task's agent and layer exist. Its result is `gates/breakdown-check.txt`.
4. **Another agent reviews the tasks**, `soliton:independent-reviewer`, which does not know how they came about: against the plan, the spec, the code and the checklist `breakdown-gate`. The skill repairs what it finds, or tells you what it left and why. The tasks of a mere restructuring (`**Type**: structural` in the spec) get no review.
5. **You approve them**: the skill shows a list of the tasks with their agents, the order, the riskiest ones, the checkpoints, what it added to the plan and the result of the review. You approve, ask for changes, or reject. Only after your yes is the breakdown `Approved`.

The tasks are in the feature's folder: `tasks/README.md`, the index, and a file for each task. The skill commits nothing: commit the folder yourself.

- **When the plan misses something** that a task cannot be written without, the skill does not fill it in. It stops, names what is missing, and sends you back to `/soliton:plan`. Two things it adds itself, writes into the plan and names at the approval: a name for something that the plan only describes, and the test against an outside service that the plan left out. When that test needs a new package, you are asked first. It also stops when a task cannot be written without a value that only you know: give it, or leave the part out with `/soliton:specify`.
- **Run again**, it asks whether to keep the tasks or write new ones. When you rejected them, or the plan is newer, it replaces them without asking: commit first what you changed in them by hand. When a task has been started, it stops.
- **The closing lines** name `/soliton:implement W1`, the next step.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, the spec and the plan are `Approved`, and the spec has not changed since the plan. In a project with layers there has to be the layer `testing` when the plan has a step for end-to-end tests; when it is missing, the skill stops at the start and says so.

**Which agent gets a task** follows from its files: the page goes to the layer `frontend`, the handler on the server to `backend`, and so on, as "Fixing a small bug" below says. A change about security goes to `soliton:security-reviewer`, end-to-end tests to `soliton:qa-engineer`. Five things you can decide in `CLAUDE.md`, under "Available Agents". For the first four, setup writes the line only when `.claude/agents/` has no agent of that name: an agent of the project's own keeps its work.

- **Design work**, such as the domain model, the interfaces of repositories, and state with business rules, goes to `soliton:architect` when a line there names it, for example `` `soliton:architect` — domain model, interfaces between layers, design questions ``. Without the line it goes to an `architect` of the project's own, and when there is none, to the engineer of the layer. Setup writes the line for a library, for a core without a backend framework, and for a project with both frontend and backend; elsewhere the engineer's layer knows the code better. The architect has no layer and runs on Opus unless the project chose another model for the tier Think.
- **Work on performance**, a task that is mainly about speed, goes to `soliton:performance-analyst` when a line there names it, for example `` `soliton:performance-analyst` — load time, slow queries, bundle size ``. Without the line it goes to a `performance-analyst` of the project's own, and when there is none, to the engineer of the layer. Setup writes the line for a frontend or API project. The analyst has no layer and runs on Sonnet unless the project chose another model for the tier Do. `/soliton:review` and `/soliton:review-pr` launch it in every project, with or without the line.
- **The design of an API**, such as endpoints, an OpenAPI file or a GraphQL schema, goes to `soliton:api-designer` when a line there names it, for example `` `soliton:api-designer` — endpoints, schemas, the contracts of the API ``. Without the line it goes to an `api-designer` of the project's own, and when there is none, to the engineer of the layer. Setup writes the line for a project with an API, REST or GraphQL. The designer has no layer and runs on Opus unless the project chose another model for the tier Think.
- **Accessibility and the design system** go to `soliton:design-auditor` when a line there names it, for example `` `soliton:design-auditor` — accessibility, design tokens, small screens ``. Without the line such a task goes to a `design-auditor` of the project's own, and when there is none, to the engineer of the layer. Setup writes the line for a frontend with a styling framework. The auditor has no layer and runs on Sonnet unless the project chose another model for the tier Do. It looks at the running page through the Chrome DevTools MCP server when the project has it under the name `chrome-devtools`. Without it the auditor works from the code, may open a page in a Chrome of its own, and says what it could not check.
- **Folders with an agent of their own**: a table below the list of agents. Its rows decide before the choice by kind of file that is described above. `(isolated)` closes the folder to everybody else; a row without it only says who gets the work:

  ```
  | Files in... | Agent |
  |---|---|
  | `tests/fixtures/` (isolated) | fixture-keeper only |
  | `packages/pricing/` | soliton:engineer (Layer: pricing) |
  ```

  A row may name `soliton:engineer` with one of its layers, `soliton:architect`, `soliton:security-reviewer`, `soliton:performance-analyst`, `soliton:api-designer`, `soliton:design-auditor`, `soliton:runtime-debugger`, or an agent of the project's own. It may not name `soliton:qa-engineer`: a task for it comes only from the plan's step for end-to-end tests. Setup does not ask about it. When you tell it of folders that only one agent may touch, it writes those rows; add the others by hand.

When no layer and no agent fits a task, the skill stops and names the task: add a layer or an agent.

Optional, each with what happens without it:

- **`docs/`**: a task names the documents that its agent should read; without documents it names none.
- **Your own items for the review, or its switch**: `.claude/soliton/checklists/breakdown-gate.local.md`, see "What to know about the checklists" above. Without the file the review runs with the general items; with `**Gate**: off` in it the skill goes from the tasks straight to your approval.

## Filing a bug

`/soliton:report-bug "what is wrong"` writes a report to `bugs/NNN-short-description.md` in the project, for later. It takes `--file <path>` and `--severity Critical|Warning|Info`, and several bugs in one message. The number is the one after the highest in all worktrees of the repository. The skill asks when the bug is already open, and neither fixes nor commits anything.

Its closing message names `/soliton:fix`, which repairs the bug from this file, and `/soliton:research` for a larger one.

## Fixing a small bug, making a small change

`/soliton:fix` repairs a small bug or makes a small change: at most five files besides tests, and no new module, table, endpoint or dependency. When it is more, the skill says so, recommends `/soliton:research`, the start of a spec, and asks whether to go on all the same. It takes

- a bug file: `/soliton:fix bugs/003-null-check.md`;
- a description of a bug, with `--file <path>` when you suspect a file;
- a small change in words: `/soliton:fix "sort the list by date"`. It asks first when your words can mean two things;
- an approved change spec of `/soliton:specify`, `/soliton:fix specs/<number>-<name>`;
- several findings at once: `/soliton:fix specs/<number>-<name>/review.md` takes those that the review lists under **Fix now**, with ids behind it, such as `REV-1 REV-4`, only those; several bug files work too.

It finds the cause, for a runtime error with `soliton:runtime-debugger`, looks for the same mistake elsewhere, and shows you a diagnosis: the cause, the files, the test, the agent that will do the work. **Nothing changes before you agree.** Then the project's engineer makes the change, `soliton:code-reviewer` reviews it, `soliton:qa-engineer` checks that the test would fail without the fix, and adds one when it finds a gap, and `soliton:tech-writer` looks at the documents, except on the branch of a feature that is not finished yet: there `/soliton:finalize` writes them once, with the fixes in them. The result is one commit, `fix(…)` or `feat(…)`, and a second small one when there was a bug file, which is then `Fixed`. A lesson for `.claude/memory/MEMORY.md` gets a commit of its own. Nothing is pushed.

- **Several findings are one run**: you see all diagnoses in one message and answer once, each fix gets its own agent and its own test, and then the whole change gets one review and one commit. A run takes up to six, the most severe first, and prints the command for the rest. One bad finding does not stop the others; each ends as **fixed**, **not true**, with the code that shows it, **not fixed**, with the reason, or **not started**. A fix that still fails after three attempts is undone and ends as **not fixed**; when all were undone, the notes on the findings (`review.md`, `reviews/accepted.md`) become one commit, `docs(…)`, if they changed.
- **A serious defect that the spec asks for or does not mention** is not closed for that: data lost or doubled, a wrong state shown, a dead end. You are asked once, with what the user would see: fix it now, leave it, named in the pull request, or make it a feature of its own. `/soliton:review` and `/soliton:verify` do the same. What you have answered already, here or as Include in `/soliton:verify`, is not asked again, also when you give a single bug file.
- **A comment that switches a check off** (a lint rule, a type error) stays only when the check fails without it, and the report shows that error. When a count of such comments may not grow, the agent stops and you decide. The same holds in `/soliton:implement`.
- **What the project needs** is what `/soliton:implement` needs, in the next section, without the breakdown. In a project with layers there are two of a fixed name, `code-review` and `testing`; when one is missing, the skill stops at the start and says which.
- **Which engineer** makes the change follows from the files. For the interface that is the layer `frontend`, for the server `backend`, and so on; an agent of the project's own in `.claude/agents/`, such as `backend-engineer`, takes the place of a layer that is missing. A project without any layer, and without an agent of its own for that work, gets the general `soliton:engineer`. A change that is mainly about security goes to `soliton:security-reviewer`, one of the domain model to `soliton:architect`, one that is mainly about performance to `soliton:performance-analyst`, the design of an API to `soliton:api-designer` and one about accessibility or the design system to `soliton:design-auditor`, each of these four when `CLAUDE.md` names it, see "Dividing the plan into tasks". The diagnosis names the agent.
- **`CLAUDE.md`** needs the sections that setup writes, "Project Overview", with framework and language, and "Project Structure", with the source folders: the debugger and the writer have no layer and read them there.
- **`docs/`**: when the fix documents itself, the writer updates the document that covers the changed files, when the change made it wrong, and marks it as checked. A repair that only restores what was meant needs no new text. A project without documents needs none; for new behaviour the writer may begin one. It also corrects a doc comment in the source that the change made wrong.
- **The closing lines** can name `/soliton:review`, `/soliton:verify` and `/soliton:finalize`. Only a change spec needs them all. After findings of a `review.md` they name `/soliton:review`, which looks at the fixes, or the command for the findings that were not started. After the repair of a bug that `/soliton:verify` filed they name `/soliton:verify`: run it to check the feature again.

After a crash, run the same command again: it finds what is done and asks how to go on. For a report that you named without ids, it goes on with the findings it had started with. This rests on `.claude/wip.md`. When Claude Code refuses to write that file, the fix goes on without it and says so: it cannot be resumed then, and its `[WIP]` commits stay as they are, until `/soliton:finalize` on a feature's branch.

## Building an approved breakdown

`/soliton:implement` builds the tasks of a feature: `/soliton:implement 3` one task, `1-5`, `1,3,5` or `W2` several, `all` every pending one. Each task goes to the agent it names, is checked, is reviewed by `soliton:code-reviewer` and is committed as `[WIP]`; when a check fails, a new agent repairs it; when the review finds something, you are asked first. A repaired Critical is reviewed once more; copies that all lie in test files are at most a Warning. The agents run only the tests for what they changed. An agent may also stop with a question, for example before it deletes data or takes a second copy: you answer, and it goes on. With several tasks, the build and all tests run at the end of each wave.

The tasks come from `/soliton:breakdown`. The report at the end names `/soliton:review`, `/soliton:verify` and `/soliton:finalize`.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and each task names its agent. The task's Agent field is `soliton:engineer (Layer: frontend)`, `soliton:qa-engineer (Layer: testing)` for a task that only writes end-to-end tests, `soliton:architect`, `soliton:security-reviewer`, `soliton:performance-analyst`, `soliton:api-designer`, `soliton:design-auditor`, `soliton:runtime-debugger`, or the name of an agent file of the project's own in `.claude/agents/`; only the first two have a layer. `/soliton:breakdown` writes it; when you correct one by hand, write it without quotes or code marks. In a project without any layer the bracket is left out.

**The context window.** For a model with a window of 1M tokens setup writes `"SOLITON_CONTEXT_WARN": "200000"` and `"SOLITON_CONTEXT_STOP": "250000"` into the settings: the plugin then asks for a pause at 200K tokens and for a stop at 250K. That is far below the window on purpose, because every turn reads the whole context again, and a smaller one costs less. Raise both by hand if you want fewer pauses; near 400K Claude Code compacts such a session by itself, unless you set `/autocompact 1M`. Without the two keys the plugin assumes a window of 200,000 tokens and asks at 75 % and 85 % of it, 150K and 170K. A project that was set up earlier for 1M has `SOLITON_CONTEXT_WINDOW` instead, the window that these shares are taken of. It keeps working, and setup leaves it as it is; for the new limits put the two keys in its place.

In the default permission mode Claude Code still asks for each write under `.claude/`; auto mode does not. When it refuses to write `.claude/wip.md`, the skill stops before the agent starts, because a task could not be finished without that file: run it in a session that can ask you.

Start the session in the project's folder. The hooks look for the project from the folder the session was started in: from a folder above it, no layer is added and no pause is asked for.

## Reviewing a finished feature

`/soliton:review` looks at the whole feature once its tasks are built: `/soliton:review specs/<number>-<name>`, or without a name on the feature's branch. It changes no code and gives no verdict: it writes `review.md` in the feature's folder, commits that file as `[WIP]`, and tells you what it found.

Five agents read the finished code at the same time, each launched afresh:

- `soliton:security-reviewer` looks for security weaknesses;
- `soliton:performance-analyst` looks for code that gets slow or fails as the data grows. It reads the code and measures nothing;
- `soliton:qa-engineer` compares the tests with the acceptance criteria and names criteria without a test and tests that cannot fail;
- `soliton:code-reviewer` looks for code that works a thing out anew instead of using the one place that exists for it, and checks your own items of `task-review`;
- a second `soliton:code-reviewer` reads the comments and documents that speak of code which the feature has changed, and names every sentence that is no longer true. It is left out when there are none.

Meanwhile the skill itself checks for copied code, for counts that must not grow, for files that every feature edits, and for comments that break the comment rules.

**What to do with the findings**: each has an id, such as `REV-3`. The report lists under **Fix now** what to repair before you go on: each Critical, each High and Medium of the security review, each false sentence, and each Warning about what the user sees, about data, or about a criterion that no test would fail for. `/soliton:fix specs/<number>-<name>/review.md` repairs them in one run. Then run the review again: **it looks at the fixes only** and at what they touch, keeps the other findings with their ids, and lists at its end what is gone. An earlier finding is confirmed or refuted by an agent, also one that the fix run called not true. It reviews everything again when a fix changed a public contract, stored data or access, when a rebase changed the reviewed code, or when unchanged code is now compared with another base. Then comes `/soliton:verify`, next section.

**A defect in older code**, which the feature neither wrote nor changed, stands under "In older code" with its weight and holds nothing up, unless the feature makes it reachable or worse or relies on that code. The closing message names it.

**What you leave open** stays in `review.md`, and `/soliton:verify` counts it: a Critical, or a High of the security review, that is still there keeps the feature from being complete. `/soliton:finalize` lists it in its closing message, and takes into the summary the warnings on structure, the follow-ups, the checks that were left out, and from `verification.md` the warnings that stayed open and the criteria to check by hand. What else a reader should know, write into the text of the pull request yourself.

- **When a task is not complete**, the skill says so and reviews what is there.
- **A file that git does not know and that stays there** makes every later review and check a full one. The skill names it: commit it, delete it, or let git ignore it.
- **Your open files**: the five agents also see open edits in files that git knows, as if they were part of the feature. A new file that was never added is not in their list, although some checks of the skill read it. Set aside first what is not meant to be reviewed, for example with `git stash -u`; the skill itself leaves open files as they are.
- **Staged changes** go into the commit of the report, and later into the one commit of the feature. Commit or unstage them first.
- **Commits that you made by hand** on the feature's branch are reviewed like the others.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the feature has its spec, its plan and its tasks. A change spec that `/soliton:fix` has built needs no plan and no tasks. In a project with layers there have to be `code-review` and `testing`; when one is missing, the skill stops at the start and says which.

Optional, each with what happens without it:

- **In `.claude/quality-profile.json`**: `canonicalSources`, the table that names the one definition of each rule: without it the check against that table is left out, and the report says so; the plan's list of what to reuse is still checked. `ratchets`, the counts that must not grow and the search for copies, `hubFiles`, the files that every feature edits, and `newExports`, how to find a new export: when such a key is not set, the check is done by hand, and for the first two the report says so. `searchScopes`, the folders to search: without it the skill takes the source folders.
- **Your own items, or the switch**: `.claude/soliton/checklists/test-lens.local.md` and `task-review.local.md`, see "What to know about the checklists" above. With `**Gate**: off` in the first the tests are assessed without the checklist, in the second your own items are not checked here.

## Checking a feature against its criteria

`/soliton:verify` decides whether a feature is complete: `/soliton:verify specs/<number>-<name>`, or without a name on the feature's branch. Run it after `/soliton:review`. It changes no code. It

- runs the type check, the lint, the build and all tests first, while its context is small, each time anew;
- reads `review.md` and looks at each finding in the code as it is now: what you have repaired is no longer an issue;
- checks every acceptance criterion with `soliton:ac-verifier`: first by the tests that carry the criterion's number, then in the running application, else by reading the code. What only a person can check is listed for you as MANUAL;
- has an agent that knows nothing of the spec compare the change with your request, word for word as you wrote it. For each place that the request names and the change left out, it asks you: Include or Exclude. Your answer goes into `history.md`, and you are not asked again;
- checks that the parts fit together, and that nothing outside the spec was built.

**A second run is a narrow one**: it checks again what did not pass, the criteria whose code the fixes touched and those that a command proves, and runs all commands. The other rows are carried over and say so. The conditions for a full run are those of the review.

The result is `verification.md` with one of three verdicts:

- **APPROVED**: the spec becomes `Complete`, and `/soliton:finalize` is next. Warnings do not hold a feature back, and neither do the criteria marked MANUAL: check those yourself. The closing message names each.
- **NEEDS WORK**: something critical is open. The skill lists the issues and offers a bug file in `bugs/` for each. Repair them in one run, `/soliton:fix bugs/<file> bugs/<file>`, then run `/soliton:verify` again.
- **REJECTED**: the spec itself does not fit the request. The feature stays as it is, and the rework starts as a new one with `/soliton:research`.

**A check that is left to you** you can hand back: sign in, start the server, or say that the skill should do it, and run it again. A criterion that waits for a value only you know, such as an address or a key, is MANUAL too and names the setting; for the other criteria the application is started with a test value.

It also adds what was learned to `.claude/memory/MEMORY.md`. It commits what it wrote as `[WIP]`; nothing is pushed.

What happens to your own work in the repository:

- **Open edits in the code** are checked as if they were part of the feature, by the tests too. A new file that was never added is not in the list of changed files, although the tests run with it; the report names it. Set aside first what does not belong to it, for example with `git stash -u`.
- **Open edits in the files that it writes** go into its commit: `spec.md` and `history.md` of the feature, and `.claude/memory/MEMORY.md`; when an issue gets no bug file, also the task file where it is noted.
- **Staged changes** go into that commit too, and later into the one commit of the feature. Commit or unstage them first.
- **Commits that you made by hand** on the feature's branch are checked like the others.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and every task is complete. A change spec that `/soliton:fix` has built needs no plan and no tasks. It needs no layer. Without `review.md` the skill says so and goes on with the criteria and the checks alone.

**How the criteria are checked** says `AC_VERIFICATION` in `.claude/project-config.json`. Setup asks for it; in a project from before this question run setup again, or write the keys yourself. For `auto` and `browser-only` then run setup once more all the same, because it adds the browser server, and start a new session:

| Value | What it means |
|---|---|
| `auto` | in the browser and by calls to the API where that is possible, else by reading the code |
| `browser-only` | in the browser, nothing by calls to the API |
| `api-only` | by calls to the API and tests, no browser |
| `off`, no key, or an empty one | the skill reads the code itself and launches no verifier |

`AC_VERIFICATION_URL` is the address where the application runs, `AC_VERIFICATION_API_BASE` that of its API; write `""` when there is none. Start the application yourself before you run the skill, and never point the two at production.

**The browser.** Setup adds the server `chrome-devtools` to `.mcp.json` for `auto` and `browser-only`. It joins a Chrome that is already running with an open debugging port: start one with `--remote-debugging-port=9222` and a `--user-data-dir` of its own. For another port set `CHROME_DEBUG_PORT` in the environment from which you start Claude Code. Unlike Forge's, it does not look for the port itself, so a browser that your editor started is found only when you set that variable. With Chrome 144 or newer you can instead put `"--autoConnect"` in the place of `"--browserUrl"` and its address: the server then finds your running Chrome, once you have allowed remote debugging there at `chrome://inspect/#remote-debugging`, and Chrome asks you for permission. Claude, and every program on your machine, can read and use what is open in that Chrome, so use one without private sign-ins. Without a browser nothing stops: these criteria are checked by reading the code, and the report says so.

## Looking for security weaknesses

`/soliton:security` has `soliton:security-reviewer` read code at any time, inside a feature or outside one. It saves, changes and commits nothing: the report stands in the answer.

- `/soliton:security src/orders/export.ts` one file, `export.ts:42-87` some lines of it, `src/api/` a folder;
- `/soliton:security` alone: every changed or new file that is not committed yet;
- `/soliton:security --full`: the whole code. In a project of 50 files and more an agent reads each module, up to four at a time; with more than 200 files they read only those where weaknesses are likely, such as entry points, access checks, queries and uploads.

Each finding has its place, its weight (Critical, High, Medium or Info) and a repair. "Not Checked" names what was left out: of a folder with more than 20 files, for example, those that seem less exposed. A breach of a security rule in `constitution.md` is always Critical. Repair a finding with `/soliton:fix`, or keep it with `/soliton:report-bug`; the closing lines give both commands.

It reads the code and does not start the application, so it does not replace a test of the running system. What the project needs: `/soliton:setup` has run and `/soliton:constitute` has filled `constitution.md`. It needs no layer.

## Auditing the whole code

`/soliton:audit` is a second opinion on the whole code, from time to time and outside any feature. `/soliton:review` looks at one feature; the audit looks across all of them for what no single review can see: names and comments that lie, two files that cannot both be right, weaknesses in old code, untested branches, and one rule written in several places. It changes no source code and commits nothing.

- `/soliton:audit`: all of the code. From 50 files on it goes module by module, above 200 it reads the most exposed ones;
- `/soliton:audit --since-last`: the files changed since the last audit, and those with its open themes. This is the one for every few features; the part on structure still covers all of the code;
- `/soliton:audit src/orders/`, a file, some lines of it, or `--uncommitted`: a deep look at one place, with a shorter report, no Structure section and no triage.

`soliton:code-reviewer`, `soliton:architect`, `soliton:qa-engineer` and `soliton:security-reviewer` read the code with the order to doubt everything, and then the architect reads it once more for its structure: which concept has more than one definition, where a new variant would have to be added in many places, what lies in the wrong layer. **Every finding has to quote the code word for word**; the skill looks up each quotation and drops the finding when it does not stand there. The report says how many it dropped.

**What it costs.** Forge has an architect only in some projects; here the architect's two passes run in every one, on Opus unless the project chose another model, and they are a good part of the price of an audit of all the code: about a quarter in the measured one, $1.20 of $4.75 for 18 small files. In a project of 50 to 200 files the first pass runs once for each module, and the second can be split into three. The narrow forms have only the first.

**What it writes**, all of it in the project, for you to look at and commit:

| Where | What |
|---|---|
| `audits/<date>-audit.md` | the report: the ten findings with the highest rank first (one defect can take several places there), then all by weight, the structure, the root causes, and a drafted triage |
| `audits/register/` | what is open, kept from audit to audit and shared by everyone in the repository. A finding whose line is gone is closed by itself |
| `audits/.gitattributes`, `audits/.gitignore` | so that git merges the register without conflicts, and leaves out the audit's temporary files |
| `.claude/soliton/checklists/<gate>.local.md` | at most one general check for each root cause, for the gate that should have caught it |

**New code and old code.** A critical or high finding in new code gets a file of its own in the register, except one that quotes fewer than 20 characters and a high one beyond 15 new ones in an audit or 60 open ones. A theme with a critical finding in new code blocks, see the triage below. Old code is debt, counted for its file; it never blocks. The line between the two is the day on which the first file under `.claude/soliton/` was committed, normally the commit with what setup wrote; the age of a finding is that of the line it quotes. As long as nothing under that folder is committed, the day is today, and the script of the register says so to Claude: then only lines that are not committed, or were committed today, are new, and everything else is debt. Commit the folder before the first audit. In a clone without the whole history run `git fetch --unshallow` first. `audit-register.py accept <id> --reason "…"` keeps a finding that you will not repair out of the count; ask Claude to run it.

**The triage is yours.** The last table of the report has a row for each theme: what to do with it, whether it blocks, and the machine check that keeps it from coming back. Correct it, file an issue for each blocking theme with the labels `source:audit` and `severity:critical`, and put its number in place of `(to file)`, always as `#12`. Then commit `audits/` and the checklists, and merge them. Ask Claude to check the table with `audit-gate.py triage-check` before.

**The audit gate.** In a project that setup makes now, `/soliton:research` asks for an audit after every three finished features, before it searches, and as long as the last one is not triaged or a blocking issue is open. You can start anyway, and the report notes your reason; `/soliton:specify` looks again and asks only when that reason is not there; in autonomous mode the feature stops there and waits for you. An audit counts when its report is on the branch that work is merged into. A project from before this version has an empty gate, `"auditGate": {}` in `.claude/quality-profile.json`, and nothing asks there. To turn it on, write:

```json
"auditGate": {
  "every": 3,
  "auditReports": "audits/*-audit.md",
  "triageHeading": "## Theme triage",
  "mergedSpecMarker": "specs/*/summary.md",
  "specFile": "specs/*/spec.md",
  "blockingIssues": {
    "command": "gh issue list --state open --label source:audit --label severity:critical --json number,title,labels --limit 200",
    "labels": ["source:audit", "severity:critical"]
  }
}
```

- **Off**: `"auditGate": {}`. **More rarely**: a larger `every`. **Advice only**: add `"mode": "advisory"`; the gate then says that an audit is due and stops nothing.
- **Without `gh`, or with Jira or another tracker**: change `auditGate.blockingIssues.command`. It can be any command that prints a JSON list of the open issues, each with `number`, `title` and `labels`. `number` has to be a whole number, so for PROJ-12 the command prints `12`, and the triage table says `#12`. Without a tracker set it to `""`: then the triage table is the record, with `-` in the column "Issue". Left as it is, a command that cannot run stops nothing: the gate counts the features, says that the blocking issues are not known, and does not notice when one is open.

What the project needs: `/soliton:setup` has run and `/soliton:constitute` has filled `constitution.md`. In a project with layers there have to be `code-review` and `testing`; when one is missing, the skill stops at the start and says which. Ratchets, a list of canonical sources, planning documents and declared layers in `.claude/quality-profile.json` make the part on structure sharper; without them the architect searches by itself.

## Finishing a feature

`/soliton:finalize` ends a feature whose tasks are all built: `/soliton:finalize specs/<number>-<name>`, or without a name on the feature's branch. It

- writes `summary.md`, the text for the pull request: what was built, the decisions, what is still open, the values you still have to give, the serious defects you chose to leave, which checks did not run;
- lists in `escapes.md` every defect that was found during the feature and which check should have found it earlier. For each one that slipped through it adds one general check to the project's part of a checklist, `.claude/soliton/checklists/<gate>.local.md`, or notes at a check that exists that it was needed again;
- has `soliton:tech-writer` bring `docs/` up to date;
- makes one commit of all commits of the feature, `feat(…): …`. Nothing is pushed.

**Before you run it**: run `/soliton:review` and `/soliton:verify`, see above. With the verdict APPROVED the second sets `**Status**: Complete` in the feature's `spec.md`; without that line the skill stops. It also stops when a task is not complete, or has no notes, no review record or no commit. A change spec that `/soliton:fix` has built has no tasks and needs only the status, which it gets the same way. Part of what the review left open gets into the summary, see "Reviewing a finished feature"; without `review.md` the summary cannot name it.

What happens to your own work in the repository:

- **Commits that you made by hand** on the branch `spec/<number>-<name>`, or on another branch after the feature's first commit, always go into the one commit when it is made for the first time. Their content stays; their messages and your name on them do not. The skill does not ask. Its closing message says how many commits became one, which of them were yours (one that could also come from `/soliton:fix` is named as such), and gives the hash of the old state with the command that brings it back, `git branch <name> <hash>`. That works as long as git keeps the old commits, by default at least 30 days, and only in this clone. A tag of your own on one of them keeps it for good.
- **A branch that already has its one commit** and then got fixes from `/soliton:fix` is made one commit again, when the first was made in this clone and since this version. When a commit that Soliton did not make for this feature is among them, the skill changes nothing and shows the choice: it stays as it is, with everything before it, or it goes into the one commit. Without that record of the first commit the fixes stay commits of their own.
- **To keep a commit of yours apart**, make it on a branch that starts from the main branch, not from the feature's: the skill stops when another branch holds commits of the feature.
- **Open files**, changed or new, stay as they are and are not in the commit, also under `docs/`. The exception is a file that the skill or the writer has to change too: it is committed with your edits, and the closing message names it.
- **Staged changes**: the skill stops at the start and changes nothing. Commit or unstage them first.
- **Commits that are already on a remote** are left as they are: the summary and the documents are written, no squash is made, and the skill says so.

In a wrapper workspace the same holds in the inner repository. There the skill proposes the message of the one commit and waits for your yes. When `docs/` changed, merge the outer repository's pull request after the inner branch is merged: until then the documents describe code that is not in the main branch.

When a run was interrupted, run the skill again. Before the one commit was made it writes the summary and the documents anew; after that it does only what is missing.

## Reviewing a pull request

`/soliton:review-pr` reviews a pull request from the outside, strictly, also one that was never built with Soliton and has no spec: `/soliton:review-pr 42`, the address of the pull request, or the key of an issue. It reads what the project's own commands show, judges the change by the issue or, without one, by the description of the pull request, and by `constitution.md` and the checklists. It changes, commits, pushes and comments nothing: the report stands in the answer, and is saved only when you ask for it.

**Commits that are not pushed yet** it reviews too: `/soliton:review-pr main...my-branch`, and behind that, if you like, what was asked for in your own words. This needs no host and none of the commands below. In a workspace with an inner repository both sides are branches or commits of the inner one.

Five agents read the change at the same time: `soliton:code-reviewer` for the project's rules and architecture, a second one for comments and documents that the change made untrue (left out when there are none), `soliton:security-reviewer`, `soliton:performance-analyst`, and `soliton:qa-engineer` for the tests. The report names each finding with its place, its weight and a repair, the open questions, what was not reviewed, and a verdict:

| Verdict | When |
|---|---|
| **BLOCK** | something is Critical, or High for security |
| **REQUEST CHANGES** | a Warning, or a High or Medium finding, that is cheap to repair before the merge |
| **APPROVE WITH WARNINGS** | what is left belongs in issues of its own; the report says why |
| **APPROVE** | nothing above Info or Low |

It holds for the commit that the report names. After a new push run it again.

- **Whose rules hold**: those of your own checkout, `CLAUDE.md`, `constitution.md` and `.claude/` with the layers and your part of the checklists, as they are on the disk. A pull request that changes them cannot review itself by its own version; the change to them is reviewed like the rest.
- **What it leaves out**: the author's spec, plan and reports, the `.md` files under `specs/`, `bugs/`, `research/`, `audits/` and `decompositions/`, are not in the change that the agents are given. The report lists them under "Not reviewed". They are taken out of the checkout too, with the `.txt` files under `specs/`; only in a workspace with an inner repository the checkout keeps what the pull request has in folders of these names.
- **What it leaves behind**: at most logs of checks in `.claude/.gate-logs/`, which git ignores. It fetches the pull request under a git ref of its own and checks it out in the system's temporary folder, and removes both at the end. Your branch and your open files are not touched.
- **Code of an author you do not trust**: the agents can run commands, also in that checkout, for example a test on a copy to see whether it would fail. Review such a pull request only where its code may do no harm.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and `.claude/project-config.json` says how a pull request is read. In a project with layers there have to be `code-review` and `testing`; when one is missing, the skill stops at the start and says which.

**The commands.** Setup asks for them; in a project from before this question run setup again, or write the keys yourself. For GitHub and GitLab it proposes them, for another host you name them:

| Key | What it says |
|---|---|
| `PR_VIEW_COMMAND`, `PR_DIFF_COMMAND` | the commands that show the pull request and its change, with `<N>` for the number. Without them the skill stops. For GitHub they need `gh`, signed in, for GitLab `glab` |
| `PR_HEAD_REF`, `PR_REMOTE` | where git finds the pull request's code: the ref (`pull/<N>/head` on GitHub) and the remote; when the second is empty, `PUSH_REMOTE`, else `origin`. Without the ref the agents see only the changed lines, and the comments are not checked against the code |
| `PR_SEARCH_COMMAND` | finds the pull request of an issue key; needed only when you give a key and not a number, as in `/soliton:review-pr "#12"`. Without it the skill asks for the number |
| `ISSUE_TRACKER` and the keys beside it | where the issue is read, see "Finding what exists for a request" |
| `PR_CHECK_COMMAND` | runs the project's tests on the pull request, for example `npm ci && npm test`. Setup never proposes it, because it runs code that the author wrote, with your rights and your environment: set it only when you trust everyone who can open a pull request. Without it the skill does not run the project's tests on the pull request, and the report says so |

## Autonomous mode: from a request to an open pull request

In autonomous mode you say what you want, in your own words or with the key of an issue, and the session takes it from research to an open pull request. It becomes the conductor: it starts one agent for each step of the workflow, one after the other, keeps its own context small, and asks you only what must stay yours. The steps are the skills of this plugin, so the feature gets the same spec, plan, reviews and documents as by hand.

**To turn it on**, answer "Conductor" when `/soliton:setup` asks how features should be delivered; it is the default there. In a project that was set up before that question, run setup again, or write `"DELIVERY_MODE": "autonomous"` into `.claude/project-config.json`, and `"MERGE_MODE": "pr"` with it: without that key the feature ends as a commit on its branch and no pull request is opened. A project without `DELIVERY_MODE` stays in manual mode, where nothing changes. **To turn it off**, set `DELIVERY_MODE` to `"interactive"`. The session becomes the conductor, or stops being it, with its next start; the guards below follow `DELIVERY_MODE` at once.

**To start**, name the work in a new session. `/soliton:conduct "…"` does the same; `/soliton:conduct specs/<directory>` goes on with a feature, and `/soliton:conduct` alone with what was interrupted, or with the next row of a roadmap file. The other skills can still be run by hand, and then ask as always. The project needs a filled `constitution.md`, and in a project with layers `code-review` and `testing`; otherwise the conductor stops at the start and says what is missing.

What happens without you, and where it stops:

| Step | Done without you | You are asked, or it stops |
|---|---|---|
| research, spec, plan | writes them, settles open points from your documents or takes the recommended option, and records each | **you approve every spec and every plan**, item by item. Also: an audit that is due, before the research; a value that only you know; a costly product decision, sources that contradict each other, a rule of the constitution that would have to change, a request that is really several or only a small change |
| tasks | approves the breakdown itself after a clean independent review | a serious finding that stays open; a gap in the plan; a value only you know that a task needs; a new package that a test needs |
| building, review, repairs | commits on the feature's branch; one repair run for all findings of a round, then a review of the repairs, at most three rounds; Warnings get one | what is still broken after that; changes of yours in the files it needs; a serious defect that the spec asks for or does not mention |
| checking against the request | repairs what fails, at most three rounds | places that your request does not settle; a rejected feature |
| finishing | the summary, the documents, one commit | files in the tree that nobody committed |
| pull request | **only after your yes**: pushes the feature's branch and opens the pull request. With `"PR_APPROVAL": "auto"` a clean feature's opens without it | the yes covers what follows from it: red checks are repaired, and the repaired work replaces the pull request by a new one without a new question |
| independent review | a second session, which did not see the work, reviews the pull request; in a workspace with an inner repository, and with `"MERGE_MODE": "local"`, the finished commit before you push or merge it | which findings are to be repaired |
| merge | brings your local main branch up to date after it | **only you merge** |

- **What it never does**: a force push, a push of the main branch or a tag, a merge into a remote branch, deleting a remote branch, changing settings or secrets, a deployment, an installation on your system. A package that the plan justifies is installed inside the project without a question.
- **What a push needs**: a remote on GitHub and `gh`, signed in. With `"MERGE_MODE": "local"` nothing is pushed: the feature ends as one commit on its branch, and you merge it. In a wrapper workspace `"MERGE_MODE": "pr"` opens the pull request of the outer repository; the inner one is never pushed: the closing message has its commits and the command that pushes its branch. Check out a branch for the feature in the inner repository before the run, because its work is committed on the branch that is checked out there.
- **What it costs**: the agents of all steps, and the independent review, which is a second, paid session of Claude Code for each feature, started with `claude -p`. `"REVIEW_PR_AFTER_OPEN": "off"` leaves out the one after a pull request, `"REVIEW_BEFORE_PUSH": "off"` the one before the push or the merge; without a key it is on. In a project from before `REVIEW_BEFORE_PUSH` a further run of `/soliton:setup` offers the missing key with the value that `REVIEW_PR_AFTER_OPEN` has. The review judges by the issue and by your request in your own words, and never gets the feature's spec, plan or reports.
- **What the independent review leads to**: you choose what is repaired. One run repairs it all; after a pull request a new one replaces it, before the push everything is one commit again. Before the push, what you leave, and what could not be repaired, is noted in `reviews/accepted.md` with the reason.
- **A check that was left to you**: sign in or start the server and tell the session, and an agent makes the check, also when the feature is finished. What fails is repaired without a question.
- **Its memory** is `.claude/delivery-status.md`: what is in work, what waits for you, what is done. The file is yours alone, git does not see it. When a session ends or its context is full, a new one goes on from there.
- **It should be the only one that writes** in this working tree while it runs. Look at files as you like, and make changes of your own in another worktree.

The other keys, all in `.claude/project-config.json`; setup asks for `DELIVERY_GATES`, `MERGE_MODE`, the independent review and `ROADMAP_FILE`, and writes the defaults of the last two:

| Key | What it says |
|---|---|
| `DELIVERY_GATES` | the points that stay yours, for example `"breakdown=interactive fix=interactive"`, or `"all"`. The specs and the plans are yours in any case. Each point stops the whole run until you answer: `fix=interactive` for each repair run, `commit=interactive` for the text of each commit message in an inner repository |
| `PR_APPROVAL` | `ask`, which holds without the key, or `auto`: the pull request of a clean feature opens without your yes, also in a run over a roadmap, which then goes on with the next item. Clean means that nothing is left to repair or to decide, the verdict is APPROVED, and every check that the project has set up ran to its end; otherwise you are asked and told why. In a workspace with an inner repository the findings of the review before the push are then not asked either, unless they block or the review has a gap: they come with the pull request's address. Needs `"MERGE_MODE": "pr"`, and `DELIVERY_GATES` `"all"` wins over it. Setup does not ask for it: write it by hand |
| `REVIEW_PR_AFTER_OPEN`, `REVIEW_BEFORE_PUSH` | the independent review after a pull request, and before a push or a local merge: `on`, which holds without the key, or `off` |
| `MERGE_MODE` | `pr`, or `local`, which holds without the key |
| `ROADMAP_FILE` | a table of features in their order, with the columns `ID`, `Title` and `Depends on`, for `/soliton:conduct` without a request. A feature that waits for you is then put aside, and the next one begins |
| `PUSH_REMOTE`, `PUSH_BRANCH_PREFIXES` | the only remote, and the beginnings of the only branch names, that may be pushed: `origin` and `spec/ fix/ refactor/ chore/` |

**The two guards** are hooks of the plugin and work only in autonomous mode, there in every session of the project, also for commands that you ask for. `push-guard.py` lets through only a push without force that names the remote and a branch with one of the beginnings above. It refuses every other push, a bare `git push` too, and commands that merge or approve a pull request, make a release, start a workflow again, read a token, or change git's remotes or the repository's settings. Run such a command in your own terminal. It stops accidents and not a determined command, and lets a command pass when it fails itself. `nested-wait-guard.py` keeps an agent of the conductor from handing back its result while something that it started still runs. In auto mode it sees every such return. In the other permission modes it sees only a launch that asks for the background, and in a terminal not even that, because every agent runs in the background there; what remains is the check that the conductor makes before each step. `SOLITON_PUSH_GUARD` and `SOLITON_NESTED_WAIT_GUARD` in the settings' `env` switch each off with `0`, and on in manual mode with `1`. `SOLITON_CONDUCTOR=0` starts a session that does not conduct.

The three agents that carry out the steps, `soliton:phase-runner-opus`, `soliton:phase-runner` and `soliton:phase-runner-haiku`, are one agent on three models, and only the conductor starts them. The first two follow the project's choice of a model, see "Models and effort of the agents".

## The engineer, the reviewer, the test engineer and the project's layers

`soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer` hold what is general for their role. What is particular to a project stands in its layers, the files `.claude/soliton/agents/<name>.local.md`. When the first line of the agent's prompt is `Layer: <name>`, a hook of the plugin appends that layer to the prompt, and an update of the plugin never touches the file.

A project may have any number of layers. A layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a digit. The name `code-review` belongs to the reviewer and `testing` to the test engineer; every other layer is the engineer's.

`/soliton:fix`, `/soliton:implement`, `/soliton:review` and `/soliton:review-pr` name the layers by themselves. You can also ask for each agent directly, for example the test engineer to write tests for a part of the code, `soliton:tech-writer` to bring a document up to date, `soliton:architect` to answer a design question, `soliton:security-reviewer` to look at a part of the code for weaknesses, `soliton:performance-analyst` to find out why a page or a query is slow, `soliton:api-designer` to design an endpoint or a schema, `soliton:design-auditor` to compare a page with its design or check its accessibility, `soliton:ac-verifier` to check a criterion in the running application, or `soliton:runtime-debugger` to find the cause of an error. The debugger also repairs the error, and the analyst makes the code faster, unless you ask for the diagnosis only. The writer, the debugger, the architect, the security reviewer, the performance analyst, the API designer, the design auditor, the criteria verifier and the architect lens have no layer: what they need of the project stands in `CLAUDE.md` and `constitution.md`. When an agent has layers in the project, every launch of it names one; a launch without a name is refused, and the refusal lists the agent's layers. When the engineer has layers and `code-review` or `testing` is missing, the reviewer or the test engineer is refused too. A project without layers gets the general agents.

- **Trust.** The hook approves the launch of `soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer` when it adds a layer, and the launch of every agent of Soliton for which it sets a model or an effort of the project's choice. In auto mode nothing then checks the agent's task. Whoever can change a layer steers the agent, as with the project's `CLAUDE.md`.
- **Checks.** The engineer, the reviewer, the test engineer, the debugger, the writer, the architect, the security reviewer, the performance analyst, the API designer, the design auditor, the criteria verifier and the architect lens run type checks, lint, builds and tests through a script of the plugin, which keeps the full output in `.claude/.gate-logs/`. A repository in which you ask for one of them without having set it up for Soliton gets this folder too; add it to `.gitignore`.
- **The independent reviewer** has no layer: it does what the prompt of the skill says, and what is particular to the project reaches it through `CLAUDE.md`, `constitution.md` and the project's part of the checklist. A session on Sonnet gets `soliton:independent-reviewer-opus`, every other one `soliton:independent-reviewer`, on Sonnet; the review of tasks always runs on `soliton:independent-reviewer`. Both are launched by the skills, not by you.
- **The architect lens**, `soliton:architect-lens`, is the architect as a reviewer of plans, on Sonnet unless the project chose another model for the tier Do. `/soliton:plan` launches it, not you. For tasks and questions there is `soliton:architect`, on Opus unless the project chose another model for the tier Think.
- **Requirements.** The hook needs `python3` (3.9 or newer), and on Windows also Git Bash. Where it cannot run, the layer is not added: an agent launched with `Layer: <name>` stops and says so, and one launched without that line works without the project's conventions. The project's choice of model and effort does not count there either, and nothing says so.

## The hooks

| Hook | When | What it does |
|---|---|---|
| `general-rules.py` | a session or an agent starts, is resumed, or was compacted | gives it the general rules, see above |
| `mix-layer.py` | an agent is launched | adds the project's layer to `soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer`, and the project's choice of model and effort to the agents that follow a tier, see above |
| `task-review-guard.py` | a Bash command | refuses the commit that completes a task when no code review covers its code. `SOLITON_REVIEW_GUARD=0` in the settings' `env` switches it off. In a light task (the light path comes with a later version) it also refuses a commit of source files without your yes; `SOLITON_RUNNER_GUARD=0` switches that off |
| `conductor-start.py` | a session starts, is resumed, or was compacted, in autonomous mode | tells the session that it is the conductor, see "Autonomous mode". `SOLITON_CONDUCTOR=0` keeps it silent |
| `push-guard.py` | a Bash command or a background watch, in autonomous mode | refuses pushes other than that of a feature's branch, merges, and changes of settings, see "Autonomous mode" |
| `nested-wait-guard.py` | an agent launches an agent or hands back its result, in autonomous mode | refuses a launch that asks for the background (with `claude -p`), and, in auto mode, a return while something still runs, see "Autonomous mode" |
| `context-guard.py` | after every tool call | asks for a pause, and later for a stop, when the session's context has grown to the limits of "The context window" above |
| `allow-plugin-read.py` | a file is read | allows reading the plugin's own files without a question |

All but the last do nothing in a repository without `.claude/soliton/`, unless a guard is switched on by its variable. The last one acts in every repository where the plugin is enabled, because the plugin's files lie outside the project and Claude Code would otherwise ask for each, or refuse them in a session that cannot ask. It opens nothing but the plugin's own folder. Claude Code may warn about it at the install.

All of them need `python3`. Where hooks are switched off, or there is no `python3`, add `"Read"` to `permissions.allow` in the project's settings, so that the plugin's files can still be read. That rule opens every file of the machine to reading, and it restores nothing but reading: without `python3`, and in a project with layers also without hooks, `/soliton:implement` cannot finish a task and `/soliton:fix` no fix. A deny or ask rule of your own for these files always wins over the hook, and the hook does not cover reading with a Bash command.

Development: see the repository's `README.md` and `docs/BRIEF.md`.
