# soliton (plugin)

A spec-driven development harness for Claude Code. Its normal way is one task at a time: the code is looked at, the task is formed with you, one page holds the plan, nothing is built before your yes, and the finished change gets a whole review. For very large work, or when you ask for it, it takes a request from research through specification, plan, task breakdown, implementation, review and verification to a pull request, with independent gates between the steps. It composes each project's agents from Soliton's base for the role and the project's own stack layer, which the project writes or generates at setup.

Status: early, version 0.3.0. **What works**: setting a project up (`/soliton:setup`), writing its rules (`/soliton:constitute`) and its documents (`/soliton:onboard`, `/soliton:refresh-docs`), one task from your words to a finished commit in one session (`/soliton:light`), writing a ticket when you ask for one, and dividing a request that is too large into several (both `/soliton:decompose`), sizing a list of tickets before anyone starts them (`/soliton:evaluate`), finding what exists for a request (`/soliton:research`), writing and approving its spec (`/soliton:specify`), planning how to build it (`/soliton:plan`), dividing the plan into tasks (`/soliton:breakdown`), filing a bug (`/soliton:report-bug`), fixing a bug with one cause (`/soliton:fix`), building the tasks of an approved breakdown (`/soliton:implement`), reviewing the finished feature (`/soliton:review`), checking it against its criteria and your request (`/soliton:verify`), looking for security weaknesses at any time (`/soliton:security`), finishing a feature in one clean commit (`/soliton:finalize`), reviewing any pull request (`/soliton:review-pr`), auditing the whole code from time to time (`/soliton:audit`), and a whole feature in one go, from your request to an open pull request (`/soliton:conduct`); with them twenty-two agents, `soliton:engineer`, `soliton:code-reviewer`, `soliton:qa-engineer`, `soliton:architect`, `soliton:architect-lens`, `soliton:security-reviewer`, `soliton:performance-analyst`, `soliton:api-designer`, `soliton:design-auditor`, `soliton:ac-verifier`, `soliton:independent-reviewer`, `soliton:independent-reviewer-opus`, `soliton:tech-writer`, `soliton:tech-writer-opus`, `soliton:runtime-debugger`, `soliton:explorer`, `soliton:scout`, `soliton:spec-reviewer`, `soliton:spec-reviewer-opus`, `soliton:phase-runner`, `soliton:phase-runner-opus` and `soliton:phase-runner-haiku`, nine layer presets in `layers/`, and the general rules for every session. `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:finalize`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:decompose`, `/soliton:evaluate`, `/soliton:light` and `/soliton:audit` came with 0.3.0: an installation of 0.2.0 gets them with `claude plugin update`.

## Installing and updating

You need Claude Code 2.1.352 or newer (`claude update`), `python3` 3.9 or newer, and on Windows also Git Bash. An older Claude Code still runs it; `/soliton:setup` names it and goes on. Setup asks the `claude` of your terminal, not the desktop app or an editor's extension. The plugin is made for Claude Code: Codex can install it too, but its skills need the agents and hooks that only Claude Code runs.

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
| `CLAUDE.md` | facts of the project: stack, commands, structure, architecture, its layers and agents, and the line that loads the team's `AGENTS.md`. No general rules: those come from the plugin |
| `.claude/soliton/agents/<name>.local.md` | the layers, see below |
| `.claude/soliton/setup-complete` | when setup ran, with which version, and the layers. The folder `.claude/soliton/` says that the repository uses Soliton: without it `/soliton:constitute`, `/soliton:onboard`, `/soliton:refresh-docs`, `/soliton:research`, `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:fix`, `/soliton:implement`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:finalize`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:decompose`, `/soliton:evaluate`, `/soliton:light` and `/soliton:audit` stop and most hooks do nothing |
| `.claude/settings.json` | permissions, so that the skills do not ask at every step, with what is not read and what asks first, see below; the marketplace and the plugin, for everyone who works in the repository; the two servers of `.mcp.json` that start without a question, by name; the size at which Claude Code compacts a session by itself (`autoCompactWindow`), see "The context window"; the one-hour prompt cache, when you said yes to it; no AI attribution, unless you want it |
| `.claude/project-config.json` | the source root, the default branch, the commands that show a pull request, see "Reviewing a pull request", the issue tracker; the other repositories that one request can span (`RELATED_WORKSPACES`), see "A ticket, or a large request divided into several"; how a feature is delivered (`DELIVERY_MODE` and the keys beside it), see "Autonomous mode"; how `/soliton:verify` checks the criteria (`AC_VERIFICATION`, `AC_VERIFICATION_URL`, `AC_VERIFICATION_API_BASE`), see "Checking a feature against its criteria"; the model and the effort of the agents, and what your own session is compared with, `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY`, `EFFORT_THINK`, `EFFORT_DO` and `EFFORT_VERIFY`, empty unless you chose some; `PROMPT_CACHE_1H`, only after a no to the prompt cache, see below |
| `.claude/quality-profile.json` | the branch that work is merged into, and the audit gate, see "Auditing the whole code"; the other keys are optional and still empty, `/soliton:constitute` and `/soliton:onboard` fill some |
| `constitution.md`, `.claude/memory/MEMORY.md`, `docs/` | a constitution with general rules and empty sections for the project's own, first notes, two stubs |
| `.gitignore`, `.mcp.json` | three lines for files of a run; the documentation server `context7`, and the browser server `chrome-devtools` when the criteria are to be checked in the browser, both in a fixed version: a newer one comes with a version of the plugin and a further run of setup, never by itself |

- **It adds, and replaces nothing without your yes.** A file that is there keeps every line; what is missing is added, and what a further run finds older than what setup writes now it changes only after a yes to that very point. An existing `constitution.md`, `MEMORY.md`, `docs/` and `quality-profile.json` stay exactly as they are. It writes no agent file and copies nothing of the plugin, so an update of the plugin never meets a file of the project.
- **What the overview shows beside the values**: what of a preset it leaves out for a layer because this project has nothing of the kind, such as the section on Docker in a project without a Dockerfile; which statement of a preset it changes to what this project does, such as the steps of the pipeline; and which folders with source code neither a layer nor an agent of the project's own covers. In a project with layers the engineer cannot start for such a folder, so add it to a layer.
- **The type check is to reach every package.** When the project checks its parts one by one, setup joins them into one command, with a build before it when the check needs one; a package that it still does not reach is named in the overview. It runs that command once, after your yes, and tells you about errors in the code. The same command runs after every task later, so it may take a while.
- **Three things that Claude does not do unasked**, by the permission rules that setup writes. It does not read `.env` and `.env.*` files, in any folder, and so cannot write them either; names that end in `.example`, `.sample` or `.template` stay open, and a line `Read(!<name>)` after them in `deny` opens another. A force push asks you first, in auto mode too; in autonomous mode it is refused. And a server that somebody adds to `.mcp.json` later is not started before each person was asked once; to spare the team that, add its name to `enabledMcpjsonServers`. A run with `claude -p` cannot ask and starts every server of the file. These rules match the text of a call and are no security boundary: a script that opens `.env` itself passes. When the project has a rule on `.env` or on `git push` of its own, setup adds none.
- **Your team's `AGENTS.md`.** Beside a `CLAUDE.md`, Claude Code does not read it by itself, and Soliton needs a `CLAUDE.md`. So setup writes what loads it, and the file stays the one place of these rules for every tool:

  | Where the `AGENTS.md` is | What loads it |
  |---|---|
  | at the top of the project, in its `.claude/`, or above it in the same repository | a line `@AGENTS.md`, with its path, at the end of `CLAUDE.md`. For one above the project Claude Code asks once whether it may load it |
  | in a folder | a new `CLAUDE.md` beside it that holds only that line; it counts when Claude works in the folder |
  | in an inner repository | at its top: a line in the outer `CLAUDE.md`. In a folder of it: a rule file in the outer `.claude/rules/`. Nothing is written into the inner repository, and a `CLAUDE.md` of the team's own there is read as before |

  Where it contradicts Soliton's rules, setup shows both texts at the end and changes neither: Claude may follow either of them until you decide. When `CLAUDE.md` and `AGENTS.md` are one file through a link, setup asks before it makes two of them.
- **Claude Code may ask about, or refuse, the write of `.claude/settings.json`**, because it widens permissions. Then setup shows you the text, and you save the file yourself.
- **The prompt cache of the main session.** Claude Code keeps the conversation so far in a cache, and reading it from there costs a small part of sending it again. On a subscription within its plan the main session's cache lives one hour. With an API key, a cloud provider or usage credits it lives five minutes, and an agent often runs longer, so the main session then pays for its whole context again. Setup asks for it once, and proposes the answer by the names of environment variables and settings keys, never showing a value; it cannot see a sign-in with an Anthropic Console account, which is billed by use too: answer yes then. When a cache time is set already, it does not ask.
  - **Yes** writes `"promptCacheTtl": "1h"` into `.claude/settings.json`. It holds for the main session only and needs Claude Code 2.1.242 or later; agents stay at five minutes, where an hour would cost more. On Amazon Bedrock not every model has the hour: run `claude -p "hello" --output-format json` and look for `ephemeral_1h_input_tokens` above zero.
  - **No** writes `"PROMPT_CACHE_1H": "off"` into `.claude/project-config.json`, also when it is only the default taken. This is a record, so that no later run asks; it switches nothing, and a cache setting beside it holds.
  - **To change the answer** from no to yes, take that line out and run setup again, or write `"promptCacheTtl": "1h"` into `.claude/settings.json` yourself. From yes to no, take that key out and write the line of the no, or let the next run ask and record it.
  - Both files are the team's. If you alone want something else, set `promptCacheTtl` in `.claude/settings.local.json`. `CLAUDE_CODE_PROMPT_CACHE_TTL` in your environment goes before all of them.
- **Commit the files yourself**, then start a new session: the general rules reach a session at its start.
- **Then run `/soliton:constitute`** (next section): until `constitution.md` is filled in, `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:fix`, `/soliton:implement`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:light`, `/soliton:audit` and `/soliton:research` stop at the start. `/soliton:decompose`, `/soliton:evaluate` and `/soliton:report-bug` work at once.
- **A project that runs Forge** (AIDevTeamForge) is not converted: setup stops, changes nothing and says what to remove by hand.
- **The code in a repository of its own inside this one** (a wrapper workspace) is supported: setup asks for it and writes nothing into the inner repository.

**Run it again** at any time, above all after an update of the plugin. It then offers what is missing or no longer true, for example a layer for a kind of code that came later, and names what is older than what it writes now: a server in the version `@latest` or in an older one than setup writes, all servers of `.mcp.json` switched on at once, limits for the context that stop nothing any more or are too large, a missing compaction window, a count that cannot name its places (`ratchets` without a `locationsCommand`), the second key for the independent review, an `AGENTS.md` that nobody reads, and lines of your own that send work the old way. It asks about each and changes nothing else. A no is not kept: the next run names it again. A layer that is there is never touched or compared with its preset. That it names older things is an addition to Forge's text: there the update script does it, and a plugin has none.

**Layers.** A layer holds the project's conventions for one kind of code. Setup proposes one for each kind it finds, and you choose for each: from the preset, with the values of the project; your own text; or none. The presets are `frontend`, `backend`, `mobile`, `core`, `db`, `infra` and `migration`; `core` is for code with neither user interface nor server, such as a library or the shared packages of a monorepo. `code-review`, for the reviewer, and `testing`, for the test engineer, come with the first layer. After setup the files are yours:

- **To change a layer**, edit its file and commit it. The next launch of the agent has the new text.
- **To add one**, run setup again, or make the file yourself: a copy of a preset from `layers/` of this plugin with its `{{…}}` replaced, or any text of your own. A placeholder that is left reaches the agent as it stands, and an empty file is refused. Add a line for the layer under "Available Agents" in `CLAUDE.md`. In a project that had no layer, add `code-review` and `testing` too, and remove the line `soliton:engineer` — all code.
- **To have one written anew**, for example because it holds sections that do not fit this project, or folders that belong to `core`: delete its file, run `/soliton:setup`, which writes it from the preset and offers the layers that are missing, and then `/soliton:constitute`, which compares the new layer with the rules. What you had written into the old file yourself is gone with it.
- **To remove one**, delete the file and its line.

**Models and effort of the agents.** Each agent of Soliton but `soliton:scout`, which runs on the session's own model, comes with an exact model version. An effort they name too, but for the scout, the search agent, the independent reviewers, the spec reviewers and the runners. A project can choose others, for three tiers:

| Tier | Soliton's own | Agents |
|---|---|---|
| **Think** | Opus, `high` | architect, security reviewer, API designer |
| **Do** | Sonnet, `medium` | engineer, runtime debugger, performance analyst, design auditor |
| **Verify** | Sonnet, `medium`; the code reviewer Opus, `medium`, since what it rates too low stays in the code | code reviewer, test engineer, acceptance-criteria verifier |

Setup asks for it and writes six keys into `.claude/project-config.json`: `MODEL_THINK`, `MODEL_DO`, `MODEL_VERIFY` with `opus`, `sonnet`, `haiku` or `fable`, and `EFFORT_THINK`, `EFFORT_DO`, `EFFORT_VERIFY` with `low`, `medium`, `high`, `xhigh` or `max`. A key that is empty or missing means Soliton's own. You can edit them by hand; they hold for everyone who works in the repository and count from the next launch of an agent.

- **Who follows a tier in part**: the writer of `/soliton:onboard` follows the model of Think; the runners of `/soliton:conduct`, except the one for a wave, the model of Think or Do; the architect as a reviewer of plans the model of Do and the effort of Think.
- **Who follows none**: the writer of all other documents, the independent reviewers, the reviewers of a spec, of tasks and of a light plan (`soliton:spec-reviewer` and its `-opus`), the scout and the search agent keep Soliton's own. So does an agent of the project's own: its file names its model.
- **A model of your choice is an alias.** When your session runs on a model of the same family, the agent takes the session's version. Otherwise Claude Code decides which version the alias stands for, and that can be an older one than Soliton's own; `ANTHROPIC_DEFAULT_SONNET_MODEL` and its siblings fix it.
- **What goes before the choice**: a model or an effort that the launch itself names, for example because you asked for it, or because a repair runs one level higher; and your own `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` and `CLAUDE_CODE_EFFORT_LEVEL`.
- **A wrong value**, such as a full model id or a misspelt level, stops nothing: the agent starts with its own, and you are told at every such launch.
- **With a choice the plugin approves the launch** of every agent that follows it, see "Trust" below.
- **Your own session is compared with two of them too**: `MODEL_THINK` and `EFFORT_THINK` say what a session needs that plans, `MODEL_DO` and `EFFORT_DO` above what a new session is recommended for the build. Without the keys that is Opus with `high`, and Sonnet with `medium`. See "The model and the effort of your session". That the two effort keys count here is an addition to Forge's text.

## Writing the project's rules

`/soliton:constitute` fills `constitution.md`, the rules that Soliton's skills and agents work by in this project. In a project with code it reads the code, the lint and type settings and the CI, and what the team wrote down in `CONTRIBUTING.md` or `AGENTS.md`, and writes down the rules it finds: architecture, where files go and how they are named, types, errors, tests, what always and what never to do, and what the product keeps in every area. Each rule says where it comes from: `[extracted]` from the code or `[recommended]`, which the code does not do yet. The rules are principles for code that does not exist yet, no list of what is there. **A business rule of one area is not among them**: it belongs in the document of that area, which `/soliton:onboard` writes. The places in the code that break a rule are named with the approval, and you are asked whether they are old code or intended. What a feature needs and neither the code nor the README, the scripts or the CI tell, it asks you: which languages a new text goes into, which files are edited by hand although a script would write them, which commands nobody runs on their own machine, which tests are known to fail, and where the business rules stand outside the code. Your answers become rules marked `[convention]`. In a new project it asks you a few questions, looks up the framework's own advice on the web, proposes folders, and marks the rules `[convention]`.

It writes the file and then asks for your approval. With it comes a list: each line of `CLAUDE.md`, the memory file and the layers that says something else than the rules, old and new. It changes those lines only after your yes to them, and nothing else in these files but the link below. **Read the constitution**, above all sections 2 and 4.2.1, **and answer**: every later change is reviewed against these rules, and the other skills take the file as it stands, also when the question was left open. After your yes it adds a link to the memory file, shows you which rules would not reach the agents because a kind of file has too many, fills in `.claude/quality-profile.json` what the rules and the code answer, such as the folders to search, and checks that file. Where it can, it also adds a table to the end of `constitution.md`, the "Enforcement Map": which check enforces which rule. It commits nothing: commit the files yourself.

- **The form of a rule**, in a constitution written from now on: one list item with a number that stays, `- **R-57.** [convention] …`, and all that belongs to it indented below. The last section of the file shows it, and a script finds what breaks it. A constitution that you have keeps its form, works as before and is not converted; only one in which a section still waits to be filled in is written anew, with the lines that you added to its project sections.
- **Which files a section is for** says a line below its heading, ``Applies to: `src/api/**` ``. An agent then gets the section only for such files; without the line it counts for every file. For a constitution that you have, in any form, **`/soliton:constitute applies-to`** proposes these lines and shows, before you say yes, which kinds of files each one does not reach and what each file would no longer get. Read that part: a rule that is missing costs more than one too many. Only the lines are added; a script proves that every other byte stayed.
- **The general sections**, marked `[universal]`, are the same in every project. They belong to your file like the rest, so an update of the plugin does not change them.
- **Run it again** when the code has grown or a decision has changed. It asks first, keeps your own rules word for word, shows what it would add, change and remove, and changes the constitution only after your approval. In a new project that has grown to 20 source files it sets `PROJECT_MODE` in `.claude/project-config.json` to `existing` before it shows the changes, tells you, and works from the code. Where a general section differs from the plugin's, it shows the difference and asks. It also proposes to take out what a constitution should not hold: dated notes on changes, and lists of files or functions, for which it proposes the principle behind them. A no keeps the text. Business rules that stand in your constitution stay there and bind as before.
- **By hand** works too: put the project's rules in place of each line in italics that names `/soliton:constitute`, or delete the line. What counts is that the text `to populate_` is nowhere left in the file.
- **The closing lines** name, in a project with code, `/soliton:onboard` or `/soliton:refresh-docs`, which write the documents, and in a new one the first task, named in a new session.

## Writing the project's documents

`/soliton:onboard` reads the code of an existing project once and writes its documents under `docs/`: an overview, the architecture, one document for each area of behaviour, one for each shared library that other areas import, one for each group of endpoints, and a guide for a starter or template folder. The other skills and their agents look there for what exists before they specify, plan or change anything. Run it once, after `/soliton:constitute` and the commit of its files. The writing is done by `soliton:tech-writer-opus`, the same writer as `soliton:tech-writer` on Opus instead of Sonnet: one agent for a project of under 50 source files, in a larger one an agent for each area, up to eight at the same time, and at the end one for the architecture and the overview.

- **What is there stays.** A document that has Soliton's header is corrected in place. For one in a form of its own the skill asks: convert it, keep its form, or do not touch it. Only the stubs of setup are written anew. You need not delete documents before a run. When `docs/` has uncommitted changes, it asks you to commit them first.
- **What earlier documents knew is not lost.** For each area the agent also reads the documents deleted from `docs/` within a year, and keeps each pitfall, reason and constraint that the code still bears out. What the code neither confirms nor refutes becomes a "Not known" line. For an exact version of a package or a rule switched off it looks for the reason there and in the git history.
- **A run with several agents lies in files**, in `.docs-run/` at the top of the project: the plan, and a report of each agent. The folder stays out of git by itself and is deleted at the end. You see one line for each document, the number of agents and the model, and from then on you can run `/compact` at any time, also while they work. After a crash run the same skill again in a new session: it finds the unfinished run and asks whether to continue it or to start anew. Close the old session first, so that no two agents write the same document.
- **Beside the documents** it adds pitfalls that no document holds to `.claude/memory/MEMORY.md`, and fills in `.claude/quality-profile.json` how to find new exports and much-edited files and where the table of canonical sources stands, an empty table at the end of `docs/architecture.md`. When your linter could report comments that switch a rule off without need and does not, the closing lines name the option.
- **Read the documents**, above all the lines "Not known" under "Not here": these are questions that the code does not answer. Then commit `docs/`, `.claude/quality-profile.json` and `.claude/memory/MEMORY.md` yourself: `/soliton:refresh-docs` compares with that commit.
- **The closing lines** offer to name a task in a new session, see "The normal way".
- **A new project** does not need it: there each finished feature brings its document, with `/soliton:finalize`. `/soliton:refresh-docs` writes documents for code that has none.

`/soliton:refresh-docs` brings the documents in line after the code has changed. It finds the documents whose sources changed since they were last checked, and new code that no document covers, shows you what it would touch, with each new document and its place, and waits for your yes. A new document is written as `/soliton:onboard` writes one, from the whole area. Then `soliton:tech-writer` changes only those documents, one agent for up to 20 files to read, for more an agent for each document, in a run that lies in files as above; the skill checks the result, asks you about each line that you confirmed and the code no longer keeps (is the code wrong, or does the rule change?), and commits it as `docs: …`; a lesson for the memory file gets a commit of its own, unless that file has changes of yours: then it stays uncommitted, and the skill says so. Nothing is pushed. In a wrapper workspace a corrected doc comment is committed in the inner repository, in that repository's form.

- **No changed file is passed over.** A script lists all of them, those in no document too, and the writer has to answer for each: which line of a document says what the file decides, that no document has to say anything, or which rule belongs in a document that this run does not touch. Such rules stand in the report, each on its own line.
- **Your unfinished work is safe**: a source file with uncommitted changes is read, never edited or committed. When something is staged, or `docs/` has uncommitted changes, the skill stops and names the files.
- **In the source** it corrects at most a doc comment that the change made wrong.
- **Other forms**: `--since <commit>` compares with a commit you name, `--module <name>` takes one folder, `--convert` brings documents in a form of their own into Soliton's, after asking which, and `--all` runs `/soliton:onboard` again. For more than 50 changed files it recommends `--all`. You can also limit a run to some documents: the files in no document are read all the same. With `--since` and `--module` a document that also changed outside what you chose stays marked as out of date, and the report names it.

## The general rules, the checklists and the project's `CLAUDE.md`

The plugin brings general rules of work: how to talk to you, how to prompt agents, the key rules, the commit forms, the gates, what to do after a compaction. In a project with the folder `.claude/soliton/` a hook gives them to every session and to nearly every agent, and an update of the plugin changes them at once. They are in three files, `lib/_session-rules.md`, `lib/_session-flow.md` and `lib/_session-state.md`. The project's `CLAUDE.md` holds only what is its own; where both speak about the same thing, the project's text holds.

**Do not copy a general rule into `CLAUDE.md`.** Write there only what is different.

What to know about it:

- **Price**: about 7,800 tokens for each session and each agent.
- **The project's own rules reach the agents too.** An agent of Soliton that writes or reviews code starts with the rules of `constitution.md` and of the documents in `docs/` for the files that its task names; so does an agent of the project's own that may write or whose name ends in `-reviewer`. The whole is limited to about 20,000 tokens; when more would hold, the agent is told what is missing and where it stands. A section of the constitution without an `Applies to:` line counts for every file. `SOLITON_RULES_TOKENS` in the settings' `env` sets the constitution's share of it, 16,000 without the key, `SOLITON_RULES_INJECT=0` switches the delivery off. `soliton:tech-writer`, `soliton:scout`, `soliton:explorer`, `soliton:ac-verifier`, `soliton:independent-reviewer` and the runners get none of it. A document in free form gives no rules until `/soliton:refresh-docs` has converted it.
- **Who does not get the general rules**: Claude Code's own `Explore`, `Plan` and `web-fetch`, and `soliton:explorer`. A forked agent inherits them with the conversation. An agent of the project's own whose file says `omitClaudeMd` gets them all the same.
- **When they are missing**: where hooks are switched off or cannot run (no `python3`, on Windows no Git Bash). A skill that needs the rules, `/soliton:onboard`, `/soliton:refresh-docs`, `/soliton:research`, `/soliton:specify`, `/soliton:plan`, `/soliton:breakdown`, `/soliton:fix`, `/soliton:implement`, `/soliton:review`, `/soliton:verify`, `/soliton:security`, `/soliton:finalize`, `/soliton:review-pr`, `/soliton:conduct`, `/soliton:decompose`, `/soliton:evaluate`, `/soliton:light` or `/soliton:audit`, notices it, says so and reads them itself; when it may not, it stops. Nothing else notices it. They are also missing until the next start, resume, `/clear` or compaction when the plugin was loaded, or `.claude/soliton/` was made, during a session.
- **After an update of the plugin** a resumed session holds the old rules and, later in the conversation, the new ones.
- **An agent that compacted itself and is then resumed** may hold them twice.

`soliton:explorer` finds where something is in a large codebase. The general rules send a search across more than about five files to it; it runs on a light model and changes nothing. In a light task and in `/soliton:research` `soliton:scout` reads the code in its place, see the next section.

What to know about the checklists:

- **Two parts**: the general items come with the plugin, in `checklists/`, and an update replaces them. The project's part adds items with ids from 501, takes out a general item with a reason (`- **TR-NN** off: <reason>`), or switches the whole checklist off (`**Gate**: off`). Without this file the checklist is on and has only the general items.
- **To start your part**, which setup does not write: `/soliton:finalize` and `/soliton:audit` make it with the first check that they add, see "Finishing a feature"; or copy `templates/checklist.local.md` of this plugin to `.claude/soliton/checklists/<gate>.local.md`, with the gate's name in the first line: `task-review`, `test-lens`, `spec-gate`, `plan-gate` or `breakdown-gate`. For `plan-gate` also put in the three headings that the template names. Commit the file.
- **The end of an item**, after the dash, says where it comes from. For an item of your own a few words are enough, for example `our release review, March`.
- **Taking an item out** removes that item only. A check that the reviewer or the skill also makes by itself stays, such as the one on code comments (TR-27, TR-28).
- **Who reads them now**: the code review of `/soliton:implement` and `/soliton:fix`, `task-review` and `test-lens`; `/soliton:light`, both whole, in its final review; `/soliton:review`, `test-lens` whole and of `task-review` your own items; `/soliton:review-pr`, both whole; the review of `/soliton:specify`, `spec-gate`; the review of `/soliton:plan`, `plan-gate`; the review of `/soliton:breakdown`, `breakdown-gate`.

## The normal way: one task

You name a task in a session, in your own words or with the key of an issue, and type no command. The session then looks at what the ticket has in `specs/` already, says in a line which way it takes and why, and goes. Work that is begun goes on where it stopped; finished work is history, and a new request on the same ticket gets a directory of its own. New work goes by the first line that fits:

| Your request | Way |
|---|---|
| You ask for a ticket or an issue, not for the work | `/soliton:decompose`, which writes it with you and starts no work |
| You ask for the full path, or nobody is there to answer (a roadmap) | the full path: `/soliton:conduct` in autonomous mode, otherwise `/soliton:research` and the skills after it |
| Changes only text, colour or spacing | done at once, with the checks |
| Something does not do what it was built to do | `/soliton:fix` |
| Everything else, large or small | `/soliton:light` |

This holds in autonomous mode too. A session that has another role by its own instructions keeps it. `/soliton:light "…"`, with the key of an issue, or with `specs/<directory>` to go on, does the same by hand.

1. **Looking.** The session makes `specs/<ticket or number>-<name>/` on the branch `spec/<ticket or number>-<name>`. The agent `soliton:scout` reads the code and writes `research-report.md`: what exists, what has to change, what the request leaves open. Files that you have staged are named first, and your other open files stay out of its commits. When an audit is due, it says so; a light task counts for the audit gate like any other.
2. **Forming the task with you**, one question at a time, the recommended answer first. You are asked what the work is for, when it counts as done, what is left out, and what is costly to get wrong: data, money, a contract, a new dependency, who may see or do something, a business rule that you confirmed before. Other differences that somebody will notice are shown as a numbered list, and you name a number to change one. What nobody outside notices is decided without you. "I do not know" is an answer: who decides is written down, and what depends on it is not built before that.
   **A line of the request that can be met in two ways** comes first, when the ways differ in the kinds, places or layers they cover, or when nobody can say how the result is seen. You see each reading, the words of the request that it does not meet, and what becomes of the rest; none is recommended, and "do as you think" is no answer to it. From your answer the session writes `ticket.md` beside the page: each result with the check that shows it, what stays separate, and a table of what is to do, what is there already and what is not done. You approve that ticket in a message of its own, and the plan goes no further than it; a script gives no rules for the plan before that. When somebody else has to decide, the question is written down for them and the work waits. A clear request sees nothing of this.
3. **The retelling and the way.** You hear the task as the session understood it, how far it reaches, and one recommended way. By the files that a task changes in the end, without tests, documents, generated files, migrations and scripts: up to 60 it is this one. Above that it is the full path, or `/soliton:decompose` when something is missing on which most of the rest builds. When there was nothing to ask, this is no stop of its own.
4. **The plan**, one page, `light-plan.md`. `soliton:spec-reviewer` and `soliton:security-reviewer`, which did not write it, check it. Then you see what is done and what is not, what is given up, what is hard to undo, and each business rule that the task adds, changes or ends, word for word; the details stand below. **No code is written before your yes**, and a hook refuses it. A business rule that you confirmed before and that would change is a question of its own, with both wordings.
5. **Building**, in steps, each with its tests, the checks, and a look at the running application when the change shows there. Before each step the session reads the project's rules for its files. A script compares the changed files with the plan that you approved; a file added later is named with its reason. When you change the request on the way, the plan is changed and shown again; the two agents check the changed part again when a criterion, a limit, access or stored data changes, not for a change of looks alone.
6. **The final review**, the same as `/soliton:review` on the full path, whole on every task. Each finding is repaired, or refused with the line of code that shows why, or is yours to decide.
7. **Closing.** The documents, `summary.md`, one commit, and a report: what works and how it was seen, every finding, what differs from the plan, what was not checked, what to try by hand. A script refuses that commit while the review or the checks do not cover the code as it is and the summary does not say why, while code of the task is not committed, or while a finding of the review, but Info, Low and Suggestion, has no outcome on the page. It names all its reasons at once. With `"MERGE_MODE": "pr"` you are then asked whether to open the pull request, always; otherwise you are told which branch to merge. In autonomous mode the independent review comes before that, by the same settings as on the full path.

`constitution.md`, `CLAUDE.md` and other rule documents change only after your yes to the exact words.

- **What it leaves out**: the spec, the plan with its further files and the task list, which one page holds here; the independent gates, in whose place two agents check the page; `/soliton:verify`, because the criteria are checked while building and after each later change; and `escapes.md`.
- **A new session for the build**: after your yes a session that runs above what building needs recommends one, with the command line and `/soliton:light specs/<directory>`. The page holds what the new session needs. "Go on here" is a normal answer.
- **Back to planning**: when the scope, a contract, stored data or who has access has to change while the work is built, the session commits what is done, sets the page to `Open`, says what has to be decided, and looks at its model again. The same holds when you change the request after your yes.
- **Who did what** stands in the head of the page: `**Planned by**` and `**Built by**`, with model, effort and date.
- **Going on** after a compaction or in a new session: name the task again, or `/soliton:light specs/<directory>`. The page holds the request, your answers, the plan and how far the work is. When the context fills up, Claude Code compacts it by itself and the session goes on; nobody asks you to stop, unless you have switched its compaction off. Without a compaction window the session can grow far beyond 212K tokens first, and every turn then costs more; it tells you so once, with the line that sets a window, see "The context window".
- **The full path all the same**: say so at any time. The directory, the request and your answers go with the work; what you have answered is not asked again, except that you confirm with the spec or the plan what deletes or overwrites something. The report on the code is kept as long as nothing it looked at has changed, and the scout looks only for what the request or your answers have added; otherwise the code is searched anew.
- **A workspace with an inner repository**: the page and the documents are in the workspace, the code is committed in the inner repository. The message that asks for your yes says in one line which branch the code goes to and what is on it already. When the main branch or none is checked out there, that is a new branch, named as your other branches are, else with the ticket's key and a short name; otherwise it is the branch that is checked out. There are two exceptions, in which the work stays on the branch that is checked out: that is the main one and already holds commits of this work that are on no remote, or it cannot be told which branch is the main one; `sourceIntegrationRef` in `.claude/quality-profile.json` settles the second. You can name another. Whose commits lie on a branch the session does not judge: look at that line. `/soliton:fix` does the same, `/soliton:implement` and the conductor make the branch without a question and name it in their report. The message of the commit there is shown to you first.
- **What the project needs**: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the repository has a first commit. In a project with layers there have to be `code-review` and `testing`; when one is missing, the skill stops at the start and says which.

### The model and the effort of your session

The plan carries the quality of the code, so a skill that plans looks first at what your session runs on, before it reads anything: `/soliton:light`, `/soliton:research`, `/soliton:specify`, `/soliton:plan`, `/soliton:decompose`, and `/soliton:fix` while the cause is not known.

| Steps | Model | Effort |
|---|---|---|
| looking, forming the task, the plan | `MODEL_THINK`, without it `opus`, or stronger | `EFFORT_THINK`, without it `high`, or more |
| building, the final review, closing | any; above `MODEL_DO`, without it `sonnet`, a new session is recommended | any; the same above `EFFORT_DO`, without it `medium` |

- **Below the first row the work stops** and names what is missing. Three ways: a new session with `claude --model opus --effort high`; here, `/model` and `/effort`, each confirmed with the key `s`, which holds for this session only, while Enter saves it as your default (which version `opus` stands for, Claude Code decides, see "Models and effort of the agents"); or you say to go on as it is: your words are recorded, with `/soliton:light` in the head of the page, and hold for the rest of the session. The model alone is not enough: Opus and Sonnet start with the effort `medium`.
- **Who starts sessions by a script** plans with `claude --model opus --effort high`, with somebody there to answer, and builds in a second session with `claude --model sonnet --effort medium` and `/soliton:light specs/<directory>`. A session below the first row stops with its first message.
- **`CLAUDE_CODE_EFFORT_LEVEL`** in your environment overrides the effort of the session and of every agent; `/effort` and `--effort` then change nothing, and you are told so.
- **What it cannot see**: when the model or the effort is not known, it says so and does not stop. Whether "go on as it is" were your words, no script can tell; that the session does not decide it by itself is a rule in its text. An agent that the conductor started is not asked: the conductor chose its model.

## A ticket, or a large request divided into several

**A single ticket**: say "write me a ticket for …", or `/soliton:decompose "write me a ticket for …"`, also when something is broken. It goes the way below with one ticket: the same form, what the session added to your words, the reader, your approval of the full text, the issue in the tracker. You are not asked about dividing or about a tree; only when the wish turns out very large or touches several of your repositories (`RELATED_WORKSPACES`) does the skill propose to divide it. No work is started: the closing lines name the command that would. The check of your session's model and effort holds here too, because the ticket decides what is built.

**No session creates an issue in a tracker in any other way**, unless you dictate its whole text: then it is created with your words; or you have it file the blocking themes of an audit: then it shows you the full text of each issue and creates it after your yes to that text. This is a rule in the session's text; no hook holds it.

**Dividing**: `/soliton:decompose "what you want"` is for a request that is too large for one feature. It cuts it into a tree of tickets: each leaf is one piece that a user can see or use, at most "large", up to 60 files in the end, and is started on its own; the session then finds its way, as the section before this one says. It changes no code and commits nothing but, for work that has a directory in `specs/` already, the line there that says it is divided. You start it, the session proposes it when the task is formed, `/soliton:specify` when the spec gets too large; and so does the conductor, when a spec turned out too large and you chose to divide it.

**When to divide**: the work is very large and something is missing on which most of the rest builds, or its parts wait for different things outside, such as an access or another team. Otherwise the skill recommends to keep it whole. You decide.

The request comes in your own words, as an epic, a ticket or a GitHub issue under which the new issues then go (`/soliton:decompose PROJ-123`, `/soliton:decompose #42`), or as work that has begun, `/soliton:decompose specs/<ticket or number>-<name>`: what was found and answered there is not asked again. What an epic already holds is not proposed again, and neither is what an earlier division of the same source has made: the skill names it and asks whether to go on with it or to divide anew.

1. **It looks at the project**, briefly: what is there already, and what depends on what. What decides the tree and is not settled yet, it asks you, one question at a time. When the request rests on a technology that neither the project nor the session knows, it stops and sends you to `/soliton:research`. A request that only restructures code is cut into pieces after which everything still works and that are worth keeping when the next one never comes.
2. **It says what it added itself**: each group of work, limit, default or order that your words and answers do not hold, one line each, before you see a ticket, in a message with the whole list. What decides the tree is asked there, one question at a time.
3. **It writes every ticket**: the context, each result with the check that shows it, what stays separate, what is true in the code already, what you have decided, what it depends on, what is still open; beside it a table of each result by the places it concerns: to do, there already with its place in the code, or not done with your words. The first ticket is the thinnest one that works from end to end. Work outside this repository, such as another team's service or an account that somebody has to open, is named as a dependency and gets no ticket. Then another agent, `soliton:spec-reviewer`, reads the whole tree once against the code.
4. **You accept the tree**, change it, keep the request whole or cancel, after a message that shows the task as the session understood it, what the code has today, and the tree. What was not shown does not count as confirmed. That settles the cut and the order, no ticket yet.
5. **You approve each ticket by itself**, in a message with its full text, its table and what the reader found: approve, change, drop, or wait, when somebody else has to decide; what depends on that ticket waits with it. A ticket that is edited afterwards has lost its approval and is shown again. The list of step 2, the tree and each ticket you answer in words, not in a dialog: a text that comes just before a dialog can reach you as a short summary only.
6. **Everything stands in `decompositions/<date>-<name>.md`**, from your first answer on, which it does not commit. Without a tracker that file is the result. A script keeps the approvals in it, with a checksum of each ticket's text; it sees that a ticket was approved, not that somebody read it.
7. **With Jira or GitHub it creates the issues** that you approved and that depend on nothing that waits, after a second question that names where, the number of issues and links, and for GitHub whether everyone can read the repository. Only a ticket's text is sent, never its table or the findings. Dependencies become links. What an answer says about a person, a customer, money or an open weakness stays in the file and is not in the tickets. After a "no" the file stays. It never edits or deletes an issue. When a call fails it stops.

**To go on**, `/soliton:decompose decompositions/<file>.md`: it asks only for the tickets that are not approved or were changed, and creates only the issues that are missing. A file of an earlier version works too: what has no key yet gets the new form and your approval first.

The closing lines name the tickets in the order of their dependencies, with the command for each, and say which can start at the same time.

What the project needs: `/soliton:setup` has run. Optional, in `.claude/project-config.json`; setup asks for both:

- **The issue tracker**, `ISSUE_TRACKER` and the keys beside it, see "Finding what exists for a request". `#42` is read only when it is `github`, `PROJ-123` only when it is `jira`; otherwise the key is taken as the words of your request. GitHub needs `gh`, signed in; an older `gh` without `--parent` and `--blocked-by` creates the issues, and the relations stay text. For Jira the MCP server also needs the tools that list a project's issue types and create an issue; without them the tree stays in the file. Without the tools for links the issues are created and the dependencies stay text; without the search it cannot build under an epic.
- **Other repositories**, `RELATED_WORKSPACES`: what each part is and where its workspace lies, for example `"backend API=.; web front end=../web-ws; mobile app="`. Then a request is cut across those that it touches. Each ticket belongs to one part, the last one checks the whole, and when the parts pass something to each other, the first one settles the interface between them. When the request touches a single part and that one is another workspace's, the skill stops and names the workspace to run it in. It only reads in the other workspaces. Under an existing ticket the list is not used. An empty path stands for a part that has no workspace yet. Without the key it cuts for this repository alone.

## Sizing a list of tickets

`/soliton:evaluate` says for each ticket of a list how much work is left, why, which way it will likely take, what is unclear and what it depends on, before anyone starts. It takes issue keys, words that select issues in the tracker, a file, or the tickets themselves:

- `/soliton:evaluate PROJ-12 PROJ-15`, `/soliton:evaluate "open issues with the label next"`;
- `/soliton:evaluate docs/backlog.md`, `/soliton:evaluate "1. export the report as CSV  2. the total is wrong after a discount"`.

Agents read the code for up to eight tickets each, up to four at the same time; above 30 tickets it asks first, because every ticket costs a search. The size, S, M, L or XL, is counted in places in the code and compared with the finished tickets of this project; as long as there are none, the report says that its sizes are less certain. **A ticket whose text leaves the size open gets questions instead of a size**, the most decisive first. Answer them and it is sized again.

The table, the order by dependencies, duplicates and what is done already stand in `decompositions/<date>-evaluation.md`, which it does not commit. It changes nothing else, neither the code nor the tracker. A size is an estimate: the way is settled when the ticket is started. Only you start this skill; the session does not. The keys for the tracker are those of the next section; `/soliton:setup` has to have run.

## Finding what exists for a request

`/soliton:research "what you want"` is the first step of the full path: `/soliton:specify` starts no new spec without its report. A task on the normal way, `/soliton:light`, and a bug for `/soliton:fix` need none.

1. **The agent `soliton:scout` reads the code** and writes the report: where the request lands, every definition that it touches with its copies, the project's documents, what stops the action today, what is missing. For each package it says whether there is a test runner, whether the CI runs its tests and which lint rules are switched off there. A file that the request names, such as a bug report, is read too. The session adds the rules of `constitution.md` and of the documents that apply. The report says what exists and gives no advice: what to build is decided in the spec, how in the plan.
2. **What comes from outside is looked up**: a library or a service that is new to the project, and each claim that a decision will rest on, in the primary source. What nobody could confirm is marked `unverified`.
3. **It forms the task with you**, as "The normal way" above says: one question at a time, then the retelling and one recommended way, which can also be the light path or a division. When you came from `/soliton:light`, your request and your answers are taken over and not asked again.

The report is always saved, as `specs/<ticket or number>-<name>/research-report.md`, on a branch of its own, `spec/<ticket or number>-<name>`, in one `[WIP]` commit. A folder that the ticket already has, without a spec, is used again, after a question. When you are on a branch other than the default one or the feature's own, the skill asks where the new branch starts. **Only when you wanted to know something and no work is meant** is the report shown and nothing kept. No code is changed in any case, and nothing is pushed.

The closing lines name the next command by the way you took: `/soliton:specify`, `/soliton:light` or `/soliton:decompose`, with the folder of the report.

When an audit is due, the skill says so before it searches, see "Auditing the whole code". A request to rework a finished feature starts a new one, also when it names the old one.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the repository has a first commit.

Optional, each with what happens without it:

- **Documents in `docs/`**: without them no document is looked up.
- **In `.claude/quality-profile.json`** `searchScopes`, the folders to search, each with `/` at its end, for example `["src/"]`: without them the skill searches the source folders; with `canonicalSources`, the table that names the one definition of each rule: without it the report says that there is no registry.
- **An issue tracker**, when you named one to setup: `ISSUE_TRACKER` (`github` or `jira`) and `ISSUE_KEY_PATTERN` (for example `"#[0-9]+"`) in `.claude/project-config.json`. Then `/soliton:research "#12"` reads the issue, and the feature is named after it. For GitHub this needs the command `gh`, signed in; for Jira an MCP server, `atlassian` unless `JIRA_MCP_SERVER` names another, and `JIRA_SITE` when it serves several sites. Without a tracker features are numbered.

## Writing the spec

`/soliton:specify specs/<ticket or number>-<name>` writes down what is to be built, before anyone plans how. It starts from the finished report of `/soliton:research` in that folder; on the feature's branch the name can be left out, and your request in words finds its report too. **Without a report it stops**, writes nothing and prints the command for the research. It also writes nothing while a request with an unclear line has no approved ticket, see "The normal way". A feature that has a spec already goes on without one. When the code of the report has changed since on the default branch, the skill says so and does not use its findings.

1. **It asks what is open and costly to get wrong**, up to four questions at a time, each with a recommended answer: lost or doubled data, money, a contract, who may see or do something, a rule that you confirmed before. What you answered when the task was formed is not asked again. Every other open choice, such as the order of a list or the text of an empty page, takes the recommended outcome and is listed for you at the approval. A business rule that only the code states is used as it stands and marked `from code, not confirmed`. A value that only you know, such as an address or an account, it never makes up: you type it, or answer "not known yet" or "leave it out". It does not ask what your words, `constitution.md`, `CLAUDE.md` or a convention of the project settle, and not how the thing is built.
2. **It writes the spec**, with a number for each acceptance criterion, and your request and every answer word for word beside it, in `history.md`. A section of its own, "Business Rules", holds each rule that the work adds, changes or ends, in the words that will be kept.
3. **Another agent reviews it**, `soliton:spec-reviewer`, on another model than your session and without knowing how the spec came about: against your request, the code, the project's rules and the checklist `spec-gate`. The skill repairs what the reviewer finds, or tells you at the approval what it left and why, and a fresh reviewer looks at the serious findings again.
4. **You approve it** by answering a few items, one at a time, at least one: what is still open, what deletes or overwrites something, a confirmed business rule that would change, with both wordings, and statements of the form "…: correct?" where a wrong reading would be costly. The message before them holds every business rule word for word, and your approval confirms these words. The first question begins with the result of the review, the repairs that no reviewer has seen, and the number of questions. For reading there is `gates/spec-reader.md`, the whole spec in plain words. Your corrections are made after the last answer, all together; the changed parts are reviewed again, and **the next round asks only what is new**. What the repairs added and you did not ask for is asked when it is costly to get wrong or goes against an answer of yours; the rest is listed under "Chosen without asking you", in the spec for reading and again with the approval, and you can change any point by its number, also later. Only when nothing is open is the spec `Approved`.

Everything lies in `specs/<ticket or number>-<name>/` on the branch `spec/<ticket or number>-<name>`. The skill changes no code and commits nothing: commit the folder yourself.

- **A small change** does not need all this: `/soliton:light`. The skill writes no change specs any more; one from before that is not built goes to `/soliton:light specs/<directory>`.
- **A very large one**: it asks whether to divide it with `/soliton:decompose` or to keep it whole, and records your answer. A request that is divided stops there; its parts are the work.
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

1. **It searches for what exists.** Every new function, table or shared type of the plan has a row in the "Reuse Map" with the search that was made and the decision: reuse, extend, or new and why. Copies of a rule in the files it touches get one definition first. When keeping them is sound too, you decide, with the cost of both.
2. **It asks the design choices that nothing settles and that are costly to get wrong**, up to four questions at a time, each with a recommended answer: how something is stored and what becomes of existing records, a contract, a new dependency, what somebody can lose. The others, such as which module holds the new behaviour, it decides with a reason, and you see them at the approval. A plan that works only when a rule of `constitution.md` changes asks you for it in exact words, beside another design. A value that only you know is asked, never made up; while it is open, the code gets a required setting for it that fails at the start when it is empty. It does not ask what the spec, `constitution.md`, `CLAUDE.md` or a pattern of the code decides. A fact about a library or a service on which a decision rests is never taken from memory: it is read in the documentation of the installed version, or tried, and stands in the plan with its source; `unverified` says that nothing was found, and what goes wrong then.
3. **It writes the plan**: the decisions with what was rejected, the files, the risks, and the "Build Order", numbered steps that each say which criteria they serve and how these are proved. A step that talks to something outside the code, such as a database or a payment service, names the test that does it for real, and the package the test needs. What stays without a test is listed with the reason. That something "cannot be tested" needs a reason that can be looked up.
4. **Three agents review it at the same time**, none of which knows how the plan came about: `soliton:architect-lens` the architecture, `soliton:security-reviewer` the security, `soliton:qa-engineer` the tests. Each works through its section of the checklist `plan-gate`; the architect also looks for a better alternative to each decision, and names what the plan's choice would lead to. A choice that the plan puts to you is no finding. The skill repairs what they find, or tells you at the approval what it left and why, and a fresh reviewer looks at the serious findings again.
5. **You approve it** as you approve a spec: a few items, one at a time, the first of which begins with the result of the review. For reading there is `gates/plan-reader.md`, the whole plan in plain words. An answer that changes what the spec says goes back to `/soliton:specify` first. Only when nothing is open is the plan `Approved`.

The plan is `plan.md` in the feature's folder, with `research.md`, `data-model.md` and `contracts.md` beside it when the feature needs them. The skill commits nothing: commit the folder yourself. Run on a feature that has a plan, it writes the plan anew, with a new review and a new approval; while the spec is unchanged, your earlier answers on the design stand.

- **A spec for a mere restructuring** (`**Type**: structural`) gets the architect's review only, and the security review when it touches access or permissions. A change spec has no plan and goes to `/soliton:light`.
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
3. **A script checks what can be counted**: every criterion has a task, the order and the waves hold, the index says the same as the files, and each task's agent and layer exist; the phase runners, the scout and the spec reviewer get no task. Its result is `gates/breakdown-check.txt`.
4. **Another agent reviews the tasks**, `soliton:spec-reviewer`, which does not know how they came about: against the plan, the spec, the code and the checklist `breakdown-gate`. The skill repairs what it finds, or tells you what it left and why. The tasks of a mere restructuring (`**Type**: structural` in the spec) get no review.
5. **You approve them**: the skill shows a list of the tasks with their agents, the order, the riskiest ones, the checkpoints, what it added to the plan and the result of the review. You approve, ask for changes, or reject. Only after your yes is the breakdown `Approved`.

The tasks are in the feature's folder: `tasks/README.md`, the index, and a file for each task. The skill commits nothing: commit the folder yourself.

- **When the plan misses something** that a task cannot be written without, the skill does not fill it in. It stops, names what is missing, and sends you back to `/soliton:plan`. Two things it adds itself, writes into the plan and names at the approval: a name for something that the plan only describes, and the test against an outside service that the plan left out. When that test needs a new package, you are asked first. It also stops when a task cannot be written without a value that only you know: give it, or leave the part out with `/soliton:specify`.
- **Run again**, it asks whether to keep the tasks or write new ones. When you rejected them, or the plan is newer, it replaces them without asking: commit first what you changed in them by hand. When a task has been started, it stops.
- **The closing lines** name `/soliton:implement W1`, the next step.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, the spec and the plan are `Approved`, and the spec has not changed since the plan. In a project with layers there has to be the layer `testing` when the plan has a step for end-to-end tests; when it is missing, the skill stops at the start and says so.

**Which agent gets a task** follows from its files: the page goes to the layer `frontend`, the handler on the server to `backend`, and so on, as "Fixing a bug" below says. A change about security goes to `soliton:security-reviewer`, end-to-end tests to `soliton:qa-engineer`. Five things you can decide in `CLAUDE.md`, under "Available Agents". For the first four, setup writes the line only when `.claude/agents/` has no agent of that name: an agent of the project's own keeps its work.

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

Its closing message names `/soliton:fix`, which repairs the bug from this file, and `/soliton:light` for one that is too large for a fix.

## Fixing a bug

`/soliton:fix` repairs a bug with one cause, in however many files, when the repair stays in the module of the cause and changes no contract that others use, no stored data, no permission and no design. When it is more, the skill says so, recommends `/soliton:light`, and asks whether to go on all the same. A new or changed behaviour in your own words is no bug: the skill starts `/soliton:light` with it. It takes

- a bug file: `/soliton:fix bugs/003-null-check.md`;
- a description of a bug, with `--file <path>` when you suspect a file;
- several findings at once: `/soliton:fix specs/<number>-<name>/review.md` takes those that the review lists under **Fix now**, with ids behind it, such as `REV-1 REV-4`, only those; several bug files work too.

It finds the cause, for a runtime error with `soliton:runtime-debugger`, looks for the same mistake elsewhere, and shows you a diagnosis: the cause, the files, the test, the agent that will do the work. **Nothing changes before you agree.** Then the project's engineer makes the change, `soliton:code-reviewer` reviews it, `soliton:qa-engineer` checks that the test would fail without the fix, and adds one when it finds a gap, and `soliton:tech-writer` looks at the documents, except on the branch of a feature that is not finished yet: there `/soliton:finalize` writes them once, with the fixes in them. The result is one commit, `fix(…)`, or `feat(…)` when a finding asked for different behaviour, and a second small one when there was a bug file, which is then `Fixed`. A lesson for `.claude/memory/MEMORY.md` gets a commit of its own. Nothing is pushed.

- **The commit asks for evidence.** A script makes it only when all code of the fix is committed, the last code review saw this code and does not block, and a check has passed on it and none has failed at its last run. What could not run, or what you did not want, passes with its reason, which the report repeats under **Not checked**. The script cannot tell whether a reason is true, and it does not notice a document that changed after the review. In a workspace with an inner repository this holds for both.
- **Files of yours** that are changed and not committed stay as they are, also a file of the fix that you change while it runs: the session asks whose it is. One exception: in a workspace with an inner repository a source file that you change between the two commits at the end cannot be told from the fix's. Commit it or put it aside.
- **Several findings are one run**: you see all diagnoses in one message and answer once, each fix gets its own agent and its own test, and then the whole change gets one review and one commit. A run takes up to six, the most severe first, and prints the command for the rest. One bad finding does not stop the others; each ends as **fixed**, **not true**, with the code that shows it, **not fixed**, with the reason, or **not started**. A fix that still fails after three attempts is undone and ends as **not fixed**; when all were undone, the notes on the findings (`review.md`, `reviews/accepted.md`) become one commit, `docs(…)`, if they changed.
- **A serious defect that the spec asks for or does not mention** is not closed for that: data lost or doubled, a wrong state shown, a dead end. You are asked once, with what the user would see: fix it now, leave it, named in the pull request, or make it a feature of its own. `/soliton:review` and `/soliton:verify` do the same. What you have answered already, here or as Include in `/soliton:verify`, is not asked again, also when you give a single bug file.
- **A business rule that the repair of a finding changes** is asked first when you had confirmed it, in a message of its own with the words of today and the new ones. The words that you confirm go into the document of its area, marked `[confirmed]`.
- **A comment that switches a check off** (a lint rule, a type error) stays only when the check fails without it, and the report shows that error. When a count of such comments may not grow, the agent stops and you decide. The same holds in `/soliton:implement`.
- **What the project needs** is what `/soliton:implement` needs, in the next section, without the breakdown. In a project with layers there are two of a fixed name, `code-review` and `testing`; when one is missing, the skill stops at the start and says which.
- **Which engineer** makes the change follows from the files. For the interface that is the layer `frontend`, for the server `backend`, and so on; an agent of the project's own in `.claude/agents/`, such as `backend-engineer`, takes the place of a layer that is missing. A project without any layer, and without an agent of its own for that work, gets the general `soliton:engineer`. A change that is mainly about security goes to `soliton:security-reviewer`, one of the domain model to `soliton:architect`, one that is mainly about performance to `soliton:performance-analyst`, the design of an API to `soliton:api-designer` and one about accessibility or the design system to `soliton:design-auditor`, each of these four when `CLAUDE.md` names it, see "Dividing the plan into tasks". The diagnosis names the agent.
- **`CLAUDE.md`** needs the sections that setup writes, "Project Overview", with framework and language, and "Project Structure", with the source folders: the debugger and the writer have no layer and read them there.
- **`docs/`**: when the fix documents itself, the writer updates the document that covers the changed files, when the change made it wrong, and marks it as checked. A repair that only restores what was meant needs no new text. A project without documents needs none; for new behaviour the writer may begin one. It also corrects a doc comment in the source that the change made wrong.
- **The closing lines** can name `/soliton:review`, `/soliton:verify` and `/soliton:finalize`. After findings of a `review.md` they name `/soliton:review`, which looks at the fixes, or the command for the findings that were not started. After the repair of a bug that `/soliton:verify` filed they name `/soliton:verify`: run it to check the feature again.

After a crash, run the same command again: it finds what is done and asks how to go on. For a report that you named without ids, it goes on with the findings it had started with. This rests on `.claude/wip.md`. When Claude Code refuses to write that file, the fix goes on without it and says so: it cannot be resumed then, and its `[WIP]` commits stay as they are, until `/soliton:finalize` on a feature's branch.

## Building an approved breakdown

`/soliton:implement` builds the tasks of a feature: `/soliton:implement 3` one task, `1-5`, `1,3,5` or `W2` several, `all` every pending one. Each task goes to the agent it names, is checked, is reviewed by `soliton:code-reviewer` and is committed as `[WIP]`; when a check fails, a new agent repairs it; when the review finds something, you are asked first. A repaired Critical is reviewed once more; copies that all lie in test files are at most a Warning. The agents run only the tests for what they changed. An agent may also stop with a question, for example before it deletes data or takes a second copy: you answer, and it goes on. With several tasks, the build and all tests run at the end of each wave.

The tasks come from `/soliton:breakdown`. The report at the end names `/soliton:review`, `/soliton:verify` and `/soliton:finalize`.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and each task names its agent. The task's Agent field is `soliton:engineer (Layer: frontend)`, `soliton:qa-engineer (Layer: testing)` for a task that only writes end-to-end tests, `soliton:architect`, `soliton:security-reviewer`, `soliton:performance-analyst`, `soliton:api-designer`, `soliton:design-auditor`, `soliton:runtime-debugger`, or the name of an agent file of the project's own in `.claude/agents/`; only the first two have a layer. `/soliton:breakdown` writes it; when you correct one by hand, write it without quotes or code marks. In a project without any layer the bracket is left out.

**The context window.** Every turn reads the whole conversation again, so a smaller one costs less. What happens when it grows depends on whether the project tells Claude Code where to compact. A first setup does not ask about it.

- **With a compaction window nothing is stopped.** Setup writes `"autoCompactWindow": 285000` into `.claude/settings.json`: Claude Code then compacts by itself near 250K tokens, its agents too. From 212K on, or 50,000 tokens below the window when that is less, the session is told, once per 10,000 tokens, to bring its files up to date and to go on. After the compaction it reads them again and goes on at the same step; nobody asks you for `/compact`. A light task hears it only from 212K on, and only when its page has not been written for ten minutes; its state stands in the page.
- **Without one** the plugin asks for a pause at 187K tokens and for a stop at 212K, whatever window the model has. Only a light task is not stopped there: it goes on, and Claude Code compacts a session of a 1M model near 400K tokens by itself, or later. Where you have switched compaction off, pause and stop hold for every session, a light task too.
- **A model with a window of 200,000 tokens**: write `"autoCompactWindow": 200000`. Claude Code then compacts near 167K, the note comes from 150K on, to a light task not at all, and nothing stops. When you want the stop, leave the key out and write `"SOLITON_CONTEXT_WINDOW": "200000"` into the `env` of `.claude/settings.json`: the plugin then asks at 75 % and 85 % of it, 150K and 170K.
- **Your own limits**: `SOLITON_CONTEXT_WARN` and `SOLITON_CONTEXT_STOP`, in tokens, in the same `env`. Beside a compaction window they stop nothing; the second one then only says from where on the note comes. Who wants the stop takes the window out.
- **Where the window is looked for**: `autoCompactWindow` in `.claude/settings.local.json`, `.claude/settings.json` and `~/.claude/settings.json`, or the variable `CLAUDE_CODE_AUTO_COMPACT_WINDOW`. One set with `/autocompact`, `--autocompact`, `--settings` or managed settings is not seen, and the stop stays.
- **A project that was set up earlier** may have `SOLITON_CONTEXT_WINDOW` or the two limits, 200000 and 250000, in its settings and no window. It goes on as before: they stay and go before the plugin's. A further run of `/soliton:setup` offers the window and says what it takes away, and offers to take the old limits out.

In the default permission mode Claude Code still asks for each write under `.claude/`; auto mode does not. When it refuses to write `.claude/wip.md`, the skill stops before the agent starts, because a task could not be finished without that file: run it in a session that can ask you.

Start the session in the project's folder. The hooks look for the project from the folder the session was started in: from a folder above it, no layer is added and nothing is said about the context.

## Reviewing a finished feature

`/soliton:review` looks at the whole feature once its tasks are built: `/soliton:review specs/<number>-<name>`, or without a name on the feature's branch. It changes no code and gives no verdict: it writes `review.md` in the feature's folder, commits that file as `[WIP]`, and tells you what it found.

Five agents read the finished code at the same time, each launched afresh:

- `soliton:security-reviewer` looks for security weaknesses;
- `soliton:performance-analyst` looks for code that gets slow or fails as the data grows. It reads the code and measures nothing;
- `soliton:qa-engineer` compares the tests with the acceptance criteria and names criteria without a test and tests that cannot fail;
- `soliton:code-reviewer` looks for code that works a thing out anew instead of using the one place that exists for it, and checks your own items of `task-review`;
- a second `soliton:code-reviewer` reads the comments and documents that speak of code which the feature has changed, and names every sentence that is no longer true. It is left out when there are none.

Meanwhile the skill itself checks for copied code, for counts that must not grow, for files that every feature edits, and for comments that break the comment rules.

**What to do with the findings**: each has an id, such as `REV-3`. The report lists under **Fix now** what to repair before you go on: each Critical, each High and Medium of the security review, each false sentence, a count above its baseline that this feature raised, and each Warning about what the user sees, about data, or about a criterion that no test would fail for. `/soliton:fix specs/<number>-<name>/review.md` repairs them in one run. Then run the review again: **it looks at the fixes only** and at what they touch, keeps the other findings with their ids, and lists at its end what is gone. An earlier finding is confirmed or refuted by an agent, also one that the fix run called not true. It reviews everything again when a fix changed a public contract, stored data or access, when a rebase changed the reviewed code, or when unchanged code is now compared with another base. Then comes `/soliton:verify`, next section.

**A defect in older code**, which the feature neither wrote nor changed, stands under "In older code" with its weight and holds nothing up, unless the feature makes it reachable or worse or relies on that code. The closing message names it.

**What you leave open** stays in `review.md`, and `/soliton:verify` counts it: a Critical, or a High of the security review, that is still there keeps the feature from being complete. `/soliton:finalize` lists it in its closing message, and takes into the summary the warnings on structure, the follow-ups, the checks that were left out, and from `verification.md` the warnings that stayed open and the criteria to check by hand. What else a reader should know, write into the text of the pull request yourself.

- **When a task is not complete**, the skill says so and reviews what is there.
- **A file that git does not know and that stays there** makes every later review and check a full one. The skill names it: commit it, delete it, or let git ignore it.
- **Your open files**: the five agents also see open edits in files that git knows, as if they were part of the feature. A new file that was never added is not in their list, although some checks of the skill read it. Set aside first what is not meant to be reviewed, for example with `git stash -u`; the skill itself leaves open files as they are.
- **Staged changes** go into the commit of the report, and later into the one commit of the feature. Commit or unstage them first.
- **Commits that you made by hand** on the feature's branch are reviewed like the others.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and the feature has its spec, its plan and its tasks. A change spec that was built needs no plan and no tasks. In a project with layers there have to be `code-review` and `testing`; when one is missing, the skill stops at the start and says which.

Optional, each with what happens without it:

- **In `.claude/quality-profile.json`**: `canonicalSources`, the table that names the one definition of each rule: without it the check against that table is left out, and the report says so; the plan's list of what to reuse is still checked. `ratchets`, the counts that must not grow and the search for copies, `hubFiles`, the files that every feature edits, and `newExports`, how to find a new export: when such a key is not set, the check is done by hand, and for the first two the report says so. Give each count in `ratchets` a `locationsCommand` too, which prints every counted place as `<file>:<line>`: a count above its baseline is Critical when a counted place lies on a line that this change added, which only that command can show, or when the baseline was measured at the commit the work started from. Otherwise it is a Warning to look at. A count whose tool cannot run is named as not measured. `searchScopes`, the folders to search: without it the skill takes the source folders.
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
- **REJECTED**: the spec itself does not fit the request. The feature stays as it is, and the rework starts as a new task with `/soliton:light`.

**A check that is left to you** you can hand back: sign in, start the server, or say that the skill should do it, and run it again. A criterion that waits for a value only you know, such as an address or a key, is MANUAL too and names the setting; for the other criteria the application is started with a test value.

It also adds what was learned to `.claude/memory/MEMORY.md`. It commits what it wrote as `[WIP]`; nothing is pushed.

What happens to your own work in the repository:

- **Open edits in the code** are checked as if they were part of the feature, by the tests too. A new file that was never added is not in the list of changed files, although the tests run with it; the report names it. Set aside first what does not belong to it, for example with `git stash -u`.
- **Open edits in the files that it writes** go into its commit: `spec.md` and `history.md` of the feature, and `.claude/memory/MEMORY.md`; when an issue gets no bug file, also the task file where it is noted.
- **Staged changes** go into that commit too, and later into the one commit of the feature. Commit or unstage them first.
- **Commits that you made by hand** on the feature's branch are checked like the others.

What the project needs: `/soliton:setup` has run, `/soliton:constitute` has filled `constitution.md`, and every task is complete. A change spec that was built needs no plan and no tasks. It needs no layer. Without `review.md` the skill says so and goes on with the criteria and the checks alone.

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

Each finding has its place, its weight (Critical, High, Medium or Info) and a repair. "Not Checked" names what was left out: of a folder with more than 20 files, for example, those that seem less exposed. A breach of a security rule in `constitution.md` is always Critical. For a single file the callers that bring outside input into it and the code it hands data to are read as well. Repair a finding with `/soliton:fix`, or keep it with `/soliton:report-bug`; the closing lines give both commands.

It reads the code and does not start the application, so it does not replace a test of the running system. What the project needs: `/soliton:setup` has run and `/soliton:constitute` has filled `constitution.md`. It needs no layer.

## Auditing the whole code

`/soliton:audit` is a second opinion on the whole code, from time to time and outside any feature. `/soliton:review` looks at one feature; the audit looks across all of them for what no single review can see: names and comments that lie, two files that cannot both be right, weaknesses in old code, untested branches, and one rule written in several places. It changes no source code and commits nothing.

- `/soliton:audit`: all of the code. From 50 files on it goes module by module, above 200 it reads the most exposed ones;
- `/soliton:audit --since-last`: the files changed since the last audit, and those with its open themes. This is the one for every few features; the part on structure still covers all of the code;
- `/soliton:audit src/orders/`, a file, some lines of it, or `--uncommitted`: a deep look at one place, with a shorter report, no Structure section and no triage.

`soliton:code-reviewer`, `soliton:architect`, `soliton:qa-engineer` and `soliton:security-reviewer` read the code with the order to doubt everything, and then the architect reads it once more for its structure: which concept has more than one definition, where a new variant would have to be added in many places, what lies in the wrong layer. **Every finding has to quote the code word for word**; the skill looks up each quotation and drops the finding when it does not stand there. The report says how many it dropped. An agent reports at most 30 findings, the heaviest first; how many it left out, and where the critical and high ones among them are, stands under "Not Audited".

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

**The audit gate.** In a project that setup makes now, `/soliton:light` and `/soliton:research` ask for an audit after every three finished features or light tasks, before the code is read, and as long as the last one is not triaged or a blocking issue is open. You can start anyway, and the report notes your reason; `/soliton:specify` looks again and asks only when that reason is not there; in autonomous mode the feature stops there and waits for you. An audit counts when its report is on the branch that work is merged into. A project from before this version has an empty gate, `"auditGate": {}` in `.claude/quality-profile.json`, and nothing asks there. To turn it on, write:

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

**Before you run it**: run `/soliton:review` and `/soliton:verify`, see above. With the verdict APPROVED the second sets `**Status**: Complete` in the feature's `spec.md`; without that line the skill stops. It also stops when a task is not complete, or has no notes, no review record or no commit. A change spec that was built has no tasks and needs only the status, which it gets the same way; `/soliton:light` closes its own itself. Part of what the review left open gets into the summary, see "Reviewing a finished feature"; without `review.md` the summary cannot name it.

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

**Commits that are not pushed yet** it reviews too: `/soliton:review-pr main...my-branch`, and behind that, if you like, what was asked for in your own words, or the ticket itself with its comments. Text can follow a number or a key as well; the tracker is then asked only for what is missing. This needs no host and none of the commands below. In a workspace with an inner repository both sides are branches or commits of the inner one.

Five agents read the change at the same time: `soliton:code-reviewer` for the project's rules and architecture, a second one for comments and documents that the change made untrue (left out when there are none), `soliton:security-reviewer`, `soliton:performance-analyst`, and `soliton:qa-engineer` for the tests. Beside them a sixth, `soliton:independent-reviewer-opus`, looks for bugs with Claude Code's own `/code-review`. Then a fresh agent of the same kind tries to refute each finding that claims wrong behaviour, lost data, a security hole or a result that is not reached; what it refutes is left out and counted. Only after that each finding gets its weight:

| Weight | When |
|---|---|
| **Critical** | confirmed, and nothing in the code prevents it: wrong behaviour, lost data or a security hole, new or worse than before; or a result that the change claims and does not reach; or failed tests of `PR_CHECK_COMMAND` |
| **Warning** | the rest: such a defect that is unproven or needs an unlucky moment, a part of the request that the change does not attempt, a broken rule of `constitution.md`, a copy, a weak test, a comment that says something false |
| **Info** | wording, names and other comments, also when `constitution.md` has a rule for them |
| **Pre-existing** | a defect that was there before and that the change was not asked to remove: listed apart, it does not count |

For security and performance a Warning is called High or Medium, and a small one for performance Low. High for security is a confirmed hole that only an unlucky moment keeps from being Critical: it blocks too.

The report names each finding with its place, its weight and a repair, the open questions, what was not reviewed, and a verdict; under a BLOCK it says of each blocking finding which fact would lift it. Whether that fact holds, you decide:

| Verdict | When |
|---|---|
| **BLOCK** | something is Critical, or High for security |
| **REQUEST CHANGES** | a Warning, or a High or Medium finding, that is cheap to repair before the merge |
| **APPROVE WITH WARNINGS** | what is left belongs in issues of its own; the report says why |
| **APPROVE** | nothing above Info or Low |

It holds for the commit that the report names. After a new push run it again.

- **What it costs**: the search for bugs and the check of the findings are two more agents on Opus, and those that `/code-review` starts itself. By Forge's own two runs a review costs $4 to 5 and takes about ten minutes, where it cost about $2 before.
- **What the search for bugs needs**: Claude Code's bundled `/code-review`. Where bundled skills are switched off the report says that it did not run; a skill of the project with that name takes its place. Outside `claude -p` it brings no more than the usual number of findings. `/soliton:review`, `/soliton:light` and `/soliton:fix` have no such search and keep their own weights.
- **Whose rules hold**: those of your own checkout, `CLAUDE.md`, `constitution.md` and `.claude/` with the layers and your part of the checklists, as they are on the disk. A pull request that changes them cannot review itself by its own version; the change to them is reviewed like the rest.
- **A business rule marked `[confirmed]`** in a document under `docs/` that the pull request adds, changes or removes is judged by the pull request's words and listed under the open questions with both wordings: did you agree to it?
- **What it leaves out**: the author's spec, plan and reports, the `.md` files under `specs/`, `bugs/`, `research/`, `audits/` and `decompositions/`, are not in the change that the agents are given. The report lists them under "Not reviewed". They are taken out of the checkout too, with the `.txt` files under `specs/`; only in a workspace with an inner repository the checkout keeps what the pull request has in folders of these names. In a project that is a folder of its repository only that folder is reviewed: what the pull request changes outside it is neither read nor named.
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

In autonomous mode the session can take a request from research to an open pull request. A task that you name still goes the way that "The normal way" above says, in most cases `/soliton:light`, with you in the session. The full path is the conductor's: when you ask for it, when the work is very large, or in a run over a roadmap. The session then starts one agent for each step of the workflow, one after the other, keeps its own context small, and asks you only what must stay yours. The steps are the skills of this plugin, so the feature gets the same spec, plan, reviews and documents as by hand.

**To turn it on**, answer "Conductor" when `/soliton:setup` asks how features should be delivered; it is the default there. In a project that was set up before that question, run setup again, or write `"DELIVERY_MODE": "autonomous"` into `.claude/project-config.json`, and `"MERGE_MODE": "pr"` with it: without that key the feature ends as a commit on its branch and no pull request is opened. A project without `DELIVERY_MODE` stays in manual mode, where nothing changes. **To turn it off**, set `DELIVERY_MODE` to `"interactive"`. The session becomes the conductor, or stops being it, with its next start; the guards below follow `DELIVERY_MODE` at once.

**To start**, name the work in a new session and say that you want the full path, or `/soliton:conduct "…"`; `/soliton:conduct specs/<directory>` goes on with a feature, and `/soliton:conduct` alone with what was interrupted, or with the next row of a roadmap file. The other skills can still be run by hand, and then ask as always. The project needs a filled `constitution.md`, and in a project with layers `code-review` and `testing`; otherwise the conductor stops at the start and says what is missing.

What happens without you, and where it stops:

| Step | Done without you | You are asked, or it stops |
|---|---|---|
| research, spec, plan | writes them, settles open points from your documents or takes the recommended option, and records each | **you approve every spec and every plan**, item by item, the business rules word for word. Also: what the task leaves open and is costly to get wrong, one question at a time; an audit that is due, before the research; a value that only you know; sources that contradict each other; a rule of the constitution that would have to change; very large work, to divide or to keep whole |
| tasks | approves the breakdown itself after a clean independent review | a serious finding that stays open; a gap in the plan; a value only you know that a task needs; a new package that a test needs |
| building, review, repairs | commits on the feature's branch; one repair run for all findings of a round, then a review of the repairs, at most three rounds; Warnings get one | what is still broken after that; changes of yours in the files it needs; a serious defect that the spec asks for or does not mention |
| checking against the request | repairs what fails, at most three rounds | places that your request does not settle; a rejected feature |
| finishing | the summary, the documents, one commit | files in the tree that nobody committed |
| pull request | **only after your yes**: pushes the feature's branch and opens the pull request. With `"PR_APPROVAL": "auto"` a clean feature's opens without it | the yes covers what follows from it: red checks are repaired without a new question. The repairs go into the open pull request when the repository allows "Squash and merge", with your edits to its description kept; otherwise a new pull request replaces it. When the main branch has moved on so that the pull request is behind or in conflict, you are asked before it is updated |
| independent review | a second session, which did not see the work, reviews the finished commit before the push, or before you push or merge it yourself. A review of the fixes is made when you ask for it | which findings are to be repaired |
| merge | brings your local main branch up to date after it | **only you merge** |

- **What it never does**: a force push, a push of the main branch or a tag, a merge into a remote branch, deleting a remote branch, changing settings or secrets, a deployment, an installation on your system. A package that the plan justifies is installed inside the project without a question.
- **What a push needs**: a remote on GitHub and `gh`, signed in. With `"MERGE_MODE": "local"` nothing is pushed: the feature ends as one commit on its branch, and you merge it. In a wrapper workspace `"MERGE_MODE": "pr"` opens the pull request of the outer repository; the inner one is never pushed: the closing message has its commits and the command that pushes its branch. In the inner repository the work gets a branch of its own when the main branch or none is checked out there, with the two exceptions named under "The normal way"; otherwise it is committed on the branch that is checked out. The report names it.
- **What it costs**: the agents of all steps, and the independent review, which is a second, paid session of Claude Code for each feature, started with `claude -p`. `"REVIEW_BEFORE_PUSH": "off"` leaves it out; without the key it is on. See the table below for `REVIEW_PR_AFTER_OPEN`. It is a `/soliton:review-pr` with its search for bugs, so count with $4 to 5 for each feature and for each light task. The review judges by the issue and, before the push, by your request in your own words, the ticket you approved for an unclear one, what you answered on the way and the business rules you agreed to, and never gets the feature's spec, plan or reports. What you have settled is not raised again, unless it breaks something that your answer did not foresee; a finding of the final review that was left may be named once more.
- **What the independent review leads to**: you choose what is repaired. One run repairs it all; before the push everything is one commit again, after it the repairs reach the pull request as the table above says. Before the push, what you leave, and what could not be repaired, is noted in `reviews/accepted.md` with the reason.
- **A check that was left to you**: sign in or start the server and tell the session, and an agent makes the check, also when the feature is finished. What fails is repaired without a question.
- **Its memory** is `.claude/delivery-status.md`: what is in work, what waits for you, what is done. The file is yours alone, git does not see it. When a session ends or its context is full, a new one goes on from there.
- **It should be the only one that writes** in this working tree while it runs. Look at files as you like, and make changes of your own in another worktree.

The other keys, all in `.claude/project-config.json`; setup asks for `DELIVERY_GATES`, `MERGE_MODE`, the independent review and `ROADMAP_FILE`, and writes the defaults of the last two:

| Key | What it says |
|---|---|
| `DELIVERY_GATES` | the points that stay yours, for example `"breakdown=interactive fix=interactive"`, or `"all"`. The specs and the plans are yours in any case. Each point stops the whole run until you answer: `fix=interactive` for each repair run, `commit=interactive` for the text of each commit message in an inner repository |
| `PR_APPROVAL` | `ask`, which holds without the key, or `auto`: the pull request of a clean feature opens without your yes, also in a run over a roadmap, which then goes on with the next item. Clean means that nothing is left to repair or to decide, the verdict is APPROVED, and every check that the project has set up ran to its end; otherwise you are asked and told why. The findings of the independent review are asked all the same, and the pull request waits until each is repaired or left by you. Needs `"MERGE_MODE": "pr"`, and `DELIVERY_GATES` `"all"` wins over it. Setup does not ask for it: write it by hand |
| `REVIEW_BEFORE_PUSH` | the independent review before a push or a local merge: `on`, which holds without the key, or `off` |
| `REVIEW_PR_AFTER_OPEN` | the same review after the pull request is open instead, on its number: `on`, or `off`, which holds without the key. It counts only with `"REVIEW_BEFORE_PUSH": "off"`, in a project without an inner repository and with `"MERGE_MODE": "pr"`. There, a written `off` beside a `REVIEW_BEFORE_PUSH` that is not `off` means no review at all, as it did before, and the session tells you so: take the key out for the review before the push. Setup does not write this key any more. A further run of `/soliton:setup` offers to take it out, and `REVIEW_BEFORE_PUSH` keeps your answer: a no stays a no. The pair that asks for the review after the opening it leaves alone |
| `MERGE_MODE` | `pr`, or `local`, which holds without the key |
| `ROADMAP_FILE` | a table of features in their order, with the columns `ID`, `Title` and `Depends on`, for `/soliton:conduct` without a request. A feature that waits for you is then put aside, and the next one begins |
| `PUSH_REMOTE`, `PUSH_BRANCH_PREFIXES` | the only remote, and the beginnings of the only branch names, that may be pushed: `origin` and `spec/ fix/ refactor/ chore/` |

**The two guards** are hooks of the plugin and work only in autonomous mode, there in every session of the project, also for commands that you ask for. `push-guard.py` lets through only a push without force that names the remote and a branch with one of the beginnings above. It refuses every other push, a bare `git push` too, and commands that merge or approve a pull request, make a release, start a workflow again, read a token, or change git's remotes or the repository's settings. Run such a command in your own terminal. It stops accidents and not a determined command. **When it cannot check, it refuses**: without `python3`, with a file of the plugin gone or damaged, or with a damaged `.claude/project-config.json` that still says `autonomous`, every command is refused with the reason until that is repaired, also in a foreign repository inside the project. A config that is gone, may not be read, or no longer says `autonomous` lets every command pass. When Claude Code stops the hook at its limit of 10 seconds, the command passes. `nested-wait-guard.py` keeps an agent of the conductor from handing back its result while a command or an agent that it started still runs; a command that only waits, such as `sleep`, does not count. In auto mode it sees every such return. In the other permission modes it sees only a launch that asks for the background, and in a terminal not even that, because every agent runs in the background there; what remains is the check that the conductor makes before each step. `SOLITON_PUSH_GUARD` and `SOLITON_NESTED_WAIT_GUARD` in the settings' `env` switch each off with `0`, and on in manual mode with `1`. `SOLITON_CONDUCTOR=0` starts a session that does not conduct.

The three agents that carry out the steps, `soliton:phase-runner-opus`, `soliton:phase-runner` and `soliton:phase-runner-haiku`, are one agent on three models. The conductor starts them, or a session that you ask to run a whole skill in an agent of its own. The first two follow the project's choice of a model, see "Models and effort of the agents".

## The engineer, the reviewer, the test engineer and the project's layers

`soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer` hold what is general for their role. What is particular to a project stands in its layers, the files `.claude/soliton/agents/<name>.local.md`. When the first line of the agent's prompt is `Layer: <name>`, a hook of the plugin appends that layer to the prompt, and an update of the plugin never touches the file.

A project may have any number of layers. A layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a digit. The name `code-review` belongs to the reviewer and `testing` to the test engineer; every other layer is the engineer's.

`/soliton:fix`, `/soliton:implement`, `/soliton:review` and `/soliton:review-pr` name the layers by themselves. You can also ask for each agent directly, for example the test engineer to write tests for a part of the code, `soliton:tech-writer` to bring a document up to date, `soliton:architect` to answer a design question, `soliton:security-reviewer` to look at a part of the code for weaknesses, `soliton:performance-analyst` to find out why a page or a query is slow, `soliton:api-designer` to design an endpoint or a schema, `soliton:design-auditor` to compare a page with its design or check its accessibility, `soliton:ac-verifier` to check a criterion in the running application, or `soliton:runtime-debugger` to find the cause of an error. The debugger also repairs the error, and the analyst makes the code faster, unless you ask for the diagnosis only. The writer, the debugger, the architect, the security reviewer, the performance analyst, the API designer, the design auditor, the criteria verifier and the architect lens have no layer: what they need of the project stands in `CLAUDE.md` and `constitution.md`. When an agent has layers in the project, every launch of it names one; a launch without a name is refused, and the refusal lists the agent's layers. When the engineer has layers and `code-review` or `testing` is missing, the reviewer or the test engineer is refused too. A project without layers gets the general agents.

- **Trust.** The hook approves the launch of `soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer` when it adds a layer, and the launch of every agent of Soliton for which it sets a model or an effort of the project's choice. In auto mode nothing then checks the agent's task. Whoever can change a layer steers the agent, as with the project's `CLAUDE.md`.
- **Checks.** The engineer, the reviewer, the test engineer, the debugger, the writer, the architect, the security reviewer, the performance analyst, the API designer, the design auditor, the criteria verifier and the architect lens run type checks, lint, builds and tests through a script of the plugin, which keeps the full output in `.claude/.gate-logs/`. A repository in which you ask for one of them without having set it up for Soliton gets this folder too; add it to `.gitignore`.
- **The spec reviewer**, `soliton:spec-reviewer`, reviews a spec, the tasks and a light plan. It has no layer: it does what the prompt of the skill says, and what is particular to the project reaches it through the project's rules, `CLAUDE.md` and the project's part of the checklist. It runs on Sonnet. A spec gets `soliton:spec-reviewer-opus` when your session runs on Sonnet itself, a light plan whenever your session does not run on Opus.
- **The independent reviewer**, `soliton:independent-reviewer`, has no layer either. `/soliton:verify` launches it to compare the finished change with your request; it sees neither the spec nor the plan. A session on Sonnet gets `soliton:independent-reviewer-opus`. `/soliton:review-pr` always takes that one, to look for bugs and to refute findings.
- **The scout**, `soliton:scout`, reads the code for `/soliton:light` and `/soliton:research`, on your session's own model. All of these are launched by the skills, not by you.
- **The architect lens**, `soliton:architect-lens`, is the architect as a reviewer of plans, on Sonnet unless the project chose another model for the tier Do. `/soliton:plan` launches it, not you. For tasks and questions there is `soliton:architect`, on Opus unless the project chose another model for the tier Think.
- **Requirements.** The hook needs `python3` (3.9 or newer), and on Windows also Git Bash. Where it cannot run, the layer is not added: an agent launched with `Layer: <name>` stops and says so, and one launched without that line works without the project's conventions. The project's choice of model and effort does not count there either, and nothing says so.

## The hooks

| Hook | When | What it does |
|---|---|---|
| `general-rules.py` | a session or an agent starts, is resumed, or was compacted | gives it the general rules, see above |
| `rules-inject.py` | an agent is launched, starts and is done | gives an agent that writes or reviews code the project's rules for its files, see "The general rules" above. `SOLITON_RULES_INJECT=0` switches it off |
| `mix-layer.py` | an agent is launched | adds the project's layer to `soliton:engineer`, `soliton:code-reviewer` and `soliton:qa-engineer`, and the project's choice of model and effort to the agents that follow a tier, see above |
| `task-review-guard.py` | a Bash command | refuses the commit that completes a task when no code review covers its code. `SOLITON_REVIEW_GUARD=0` in the settings' `env` switches it off. In a light task it also refuses a commit of source files without your yes; `SOLITON_RUNNER_GUARD=0` switches that off |
| `runner-guard.py` | a file is edited or written | refuses a change of source files in a light task without your yes, by the main session too, and by an agent of the conductor that runs a whole step and leaves the code to the engineer. `SOLITON_RUNNER_GUARD=0` switches it off |
| `rules-check.py` | a session was compacted | in a light task tells the session to read its page and the project's rules again before it goes on |
| `conductor-start.py` | a session starts, is resumed, or was compacted, in autonomous mode | tells the session that a request for work goes the way that "The normal way" above says, and the full path is the conductor's. `SOLITON_CONDUCTOR=0` keeps it silent |
| `push-guard.py` | a Bash command or a background watch, in autonomous mode | refuses pushes other than that of a feature's branch, merges, and changes of settings, and every command when it cannot check, see "Autonomous mode" |
| `nested-wait-guard.py` | an agent launches an agent or hands back its result, in autonomous mode | refuses a launch that asks for the background (with `claude -p`), and, in auto mode, a return while an agent or a command that it started still runs, but for one that only waits (`sleep`), see "Autonomous mode" |
| `session-model.py` | a Bash command that asks for the session's model | writes down the model and the effort of the session, in `.claude/.gate-logs/`, for the check above under "The model and the effort of your session". It decides nothing |
| `context-guard.py` | after every turn with tool calls, and when a session starts, is resumed or was compacted | tells the session to write its state down and to go on, or, without a compaction window, to pause and later to stop, see "The context window" above. At a start it says nothing: it runs there so that a broken one is named at once |
| `allow-plugin-read.py` | a file is read | allows reading the plugin's own files without a question |

All but the last do nothing in a repository without `.claude/soliton/`, unless a guard is switched on by its variable. The last one acts in every repository where the plugin is enabled, because the plugin's files lie outside the project and Claude Code would otherwise ask for each, or refuse them in a session that cannot ask. It opens nothing but the plugin's own folder. Claude Code may warn about it at the install.

**When a hook does not work**, you and the session are told, once in a session, and at each start of one while it lasts when the hook runs there: which hook, why, what is not checked now, and how to repair it. In most cases a new session does it, because an update of the plugin can take the old files away from a running one; otherwise update the plugin or install it again. The work goes on. This holds for `context-guard.py`, `conductor-start.py`, `rules-check.py`, `task-review-guard.py`, `rules-inject.py`, `runner-guard.py`, `nested-wait-guard.py` and `session-model.py`. `push-guard.py` refuses instead, see above, and `general-rules.py` names its own error. Not named are: a hook that Claude Code stops at its time limit, a `run-hook.sh`, which starts these eight, that is empty or cut off between two commands, an error that `nested-wait-guard.py` meets while it reads a transcript, and an unreadable `.claude/project-config.json` for `conductor-start.py`. The other two hooks do not speak: an agent with a layer stops when `mix-layer.py` added none, and without `allow-plugin-read.py` Claude Code asks for each file. In `claude -p` the message reaches you only with `--output-format stream-json --verbose`. A repository of another project that lies inside one of Soliton's gets the message too. That the message comes only in projects of Soliton, and what it says about the repair, are additions to Forge's text.

All of them need `python3`. Where hooks are switched off, or there is no `python3`, add `"Read"` to `permissions.allow` in the project's settings, so that the plugin's files can still be read. That rule opens every file of the machine to reading, and it restores nothing but reading: without `python3`, and in a project with layers also without hooks, `/soliton:implement` cannot finish a task and `/soliton:fix` no fix. A deny or ask rule of your own for these files always wins over the hook, and the hook does not cover reading with a Bash command.

Development: see the repository's `README.md` and `docs/BRIEF.md`.
