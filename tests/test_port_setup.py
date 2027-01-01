"""The skill setup is Forge's setup-wizard where plans/009-setup.md, section 5, keeps it: PIECES holds Forge's file cut at
the lines of that section's table. A kept piece is Forge's text with its departures (SW1 to SW24), a piece that is gone
has its reason here, and between two kept pieces stands a new text, word for word the plan's block. So no line of Forge's
gets lost in silence, and nothing stands in the skill that neither Forge nor the plan has. SW13 has H6, which came with the
architect (007-4), and H7, which came with the performance analyst (008-4); its last words, on these two in a project
without layers, are an addition: without them "one line" left them out. The other tests hold the skill to the files it
names. Question 8 (H1) came with the skill verify (008-5), and with it the file was cut by P8: SKILL.md ends where STEP 3
began, and write.md holds the rest, in the form of a step file. The two together are compared. The half of Question 10 on
pull requests (H3) came with the skill review-pr (010-5), with its keys and SW24's three tokens, and Question 9 (H2) with
the skill conduct (010-6), with its keys, Forge's paragraph on them and two sentences of the summary. Question 11 and what
Question 10 says of the skill decompose (H4) came with that skill (015-1), with the key and Forge's paragraph on it. H8 and H9
(the API designer and the design auditor) and H10 (an agent of the project's own goes before Soliton's of the same name, in the
list for all four) are plans/016-last-agents.md's. ST1 to ST8 are
plans/013-checked-claims.md's, section 4: the skill counts before it claims, and the type check reaches every package.
What came with Forge 1.81 are the question on the prompt cache, with U3 and U4 of
plans/017-forge-1.81.md, section 7 (a further run asks it too, and a No is recorded), and the key REVIEW_BEFORE_PUSH, which a
further run offers with the answer that the project has already (U9). plans/018-forge-1.85.md, sections 6 to 8, brought Forge
1.85.0: no question on the context window, `AGENTS.md` (SW26), the permission rules, the servers by name and in fixed
versions, one key for the independent review, and what a further run names as older (V14, an invention).

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import unittest

from tests.port_rules import PLUGIN, REPO, SKILL_LINE, Departure, forge_file, port, read
from tests.test_repo import exists, plugin_files

SOURCE = ".claude/commands/frg/setup-wizard.md"
SKILL, WRITE = "skills/setup/SKILL.md", "skills/setup/write.md"
ROOT = "${CLAUDE_PLUGIN_ROOT}"
PLACEHOLDER = re.compile(r"\{\{([A-Z_]+)\}\}")
_spec = importlib.util.spec_from_file_location("mix_layer", os.path.join(PLUGIN, "hooks", "mix-layer.py"))
hook = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hook)
PROFILE = " --profile .claude/quality-profile.json"


class Kept:
    def __init__(self, first, last, *departures):
        self.lines, self.departures = (first, last), departures


class Gone:
    def __init__(self, first, last, reason):
        self.lines, self.reason = (first, last), reason


def block(plan, section, after, n=1):
    """The n-th block after the words `after` in a section of a plan."""
    text = read(os.path.join(REPO, "plans", plan)).split(f"\n{section}\n", 1)[1].split(after, 1)[1]
    return re.findall(r"^~~~~markdown\n(.*?)^~~~~\n", text, re.M | re.S)[n - 1]


class Cut:
    """Here the file is cut (P8): the last line of SKILL.md, which says to read on; what follows stands in write.md."""
    lines = None

    def __init__(self, text):
        self.text = text


class New:
    """A text of the plan: the n-th block after the words `after` of section 5, or `text` as it stands here. A later plan
    that changes it adds its departures here."""
    lines = None

    def __init__(self, id, after=None, n=1, text="", end="\n", departures=()):
        self.id, self.after, self.n, self.text, self.end, self.departures = id, after, n, text, end, departures

    def __str__(self):
        text = self.text
        if self.after:
            text += block("009-setup.md", "### Section by section", self.after, self.n) + self.end
        for id, old, new, times in self.departures:
            if text.count(old) != times:
                raise AssertionError(f"{id}: its old text occurs {text.count(old)} times, not {times}: {old!r}")
            text = text.replace(old, new)
        return text


def later(after):
    """A text of plans/011-agent-models.md, section 6."""
    return block("011-agent-models.md", "## 6. The texts", after)


def checked(id):
    """A text of plans/013-checked-claims.md, section 4."""
    return block("013-checked-claims.md", "## 4. The texts", f"\n{id}:\n")


def forges_pr_keys():
    """The keys of a pull request in Forge's example of project-config.json, and PR_REMOTE, which it only lists."""
    keys = re.findall(r'^  "PR_[A-Z_]+": ".*",\n', read(forge_file(SOURCE)), re.M)
    if len(keys) != 4:
        raise AssertionError(f"Forge's example has {len(keys)} keys PR_…, not 4")
    return "".join(keys) + '  "PR_REMOTE": "",\n'


def forges_delivery_keys():
    """The keys of Question 9: those in Forge's example of project-config.json, and the three that it only lists, with the
    defaults of the question."""
    keys = re.findall(r'^  "(?:DELIVERY_[A-Z]+|MERGE_MODE|REVIEW_BEFORE_PUSH)": ".*",\n', read(forge_file(SOURCE)), re.M)
    if len(keys) != 4:
        raise AssertionError(f"Forge's example has {len(keys)} delivery keys, not 4")
    return "".join(keys) + ('  "ROADMAP_FILE": "",\n  "PUSH_REMOTE": "origin",\n'
                            '  "PUSH_BRANCH_PREFIXES": "spec/ fix/ refactor/ chore/",\n')


# The question on the context window, as plan 009 has it: MT1 took its place.
WINDOW_OF_009 = block("009-setup.md", "### Section by section", "\nSW7, for").splitlines(True)[-1]
# What ST4 and ST6 of plan 013 replace, as plan 009 has it.
FIRST_POINTS_OF_009 = "".join(line for line in block("009-setup.md", "### Section by section", "\nS30:").splitlines(True)
                              if line.startswith(("- the values, ", "- each layer: ")))
[PRESERVE_OF_009] = [line for line in block("009-setup.md", "### Section by section", "\nS32, up to").splitlines(True)
                     if line.startswith("- **Preserve ALL preset content**")]
# U3 of plan 017, section 7: an invention, for the plugin form.
NO_TO_THE_CACHE = (
    "**The No to the prompt cache** (Question 7): `\"PROMPT_CACHE_1H\": \"off\"`. The key has this one value and is written "
    "only on No, in a first run too, also when it is only the default taken. With it no run asks again. It is a record and "
    "switches nothing: Claude Code does not read it. On Yes, and when a cache name was found, leave the key out, not even as "
    "`\"\"`. Never record a No as `\"promptCacheTtl\": \"5m\"`: that shortens the hour of a subscription.\n\n")
# U9 of plan 017, section 7, with the table of plan 018, section 7: what a further run offers for the key that setup no
# longer writes. The user's No stays a No, also where Forge's rule for the two keys would bring the review back.
REVIEW_ALREADY_ANSWERED = (
    "- `REVIEW_PR_AFTER_OPEN` in `.claude/project-config.json`: one key, `REVIEW_BEFORE_PUSH`, now says whether each finished "
    "feature gets an independent review. The user has answered that already, so settle the new key by the old one first, and "
    "then take the old one out. `REVIEW_BEFORE_PUSH` is missing: it gets the value of the old key, not `on`. It is `on` and the "
    "old one `off`: it becomes `off` in a standalone project with `MERGE_MODE` `pr`, where that `off` alone means no review, "
    "and stays `on` everywhere else. One pair stays and is not named: `off` with the old key `on`, in a standalone project with "
    "`MERGE_MODE` `pr`. It asks for the review after the pull request is open;\n")
# V14 of plan 018, an invention, for the plugin form: it takes the place of what Forge's `update.sh` prints at its end.
WHAT_IS_OLDER = (
    "Then what is there and older than what STEP 3 writes now. Name each point that applies, with the old text, the new one and "
    "what changes, and ask about each by itself. A no changes nothing and is not recorded: the next further run names it "
    "again.\n\n"
    "- `.mcp.json`: the package of `context7` or `chrome-devtools` ends in `@latest` or in an older version than "
    "step 3.10 or Question 8 names. That version takes its place; nothing else of the entry changes;\n"
    "- `.claude/settings.json`: `\"enableAllProjectMcpServers\": true`. `enabledMcpjsonServers` takes its place, with the "
    "template's servers and all that `.mcp.json` names, so that one added later is asked about. On a no do not add the new key beside it;\n"
    # From 018-5 on what Forge's `update.sh` says since 1.88.0, but for the `200000`.
    "- the context, in `.claude/settings.json`; a value in `.claude/settings.local.json` counts too, but there only name it. With a "
    "compaction window (`autoCompactWindow`, a number from `100000` on, or `CLAUDE_CODE_AUTO_COMPACT_WINDOW` in `env`) Claude Code "
    "compacts a session by itself, and the context guard stops nothing. A window in the user's own `~/.claude/settings.json` does "
    "the same for this user: name it, and that the stop is gone for this user already. Never change that file. Below only a window in the "
    "project's two files counts: without one the project is offered its own, which holds for everybody who works on it. Where compaction is switched off "
    "(`autoCompactEnabled` `false`, or `DISABLE_COMPACT` or `DISABLE_AUTO_COMPACT` in `env`), pause and stop hold with a window "
    "too: say so, and offer nothing of this point:\n"
    "  - no window: offer `\"autoCompactWindow\": 285000`, also beside a `SOLITON_CONTEXT_*` value of the project's "
    "(a `SOLITON_CONTEXT_WINDOW` of `200000`: the next point). Say what it "
    "brings: long work goes on without a stop, and Claude Code compacts near 250k tokens, in this project only. Beside "
    "any `SOLITON_CONTEXT_*` value say also what it takes away: the stop that this value sets, for every session but a light "
    "task, which has none and without a window can grow far beyond it. Who wants to keep the stop says no;\n"
    "  - `SOLITON_CONTEXT_WINDOW` `200000`, without a window or beside a larger one: it stands for a model with a window of 200k. "
    "Offer `\"autoCompactWindow\": 200000` in the place of both: Claude Code then compacts near 167k. Without a window say also what it brings and takes away, as above. "
    "With a larger one the note to write the state down comes too late for such a model; one in `.claude/settings.local.json` goes "
    "before the project's, so the user has to change it there;\n"
    "  - a `SOLITON_CONTEXT_WINDOW` above `250000`, which an earlier setup wrote for a larger session: offer to take it out. "
    "Without a window the context guard then has its own limits, 187k and 212k; beside one the note comes from 212k on again;\n"
    "  - `SOLITON_CONTEXT_WARN` or `SOLITON_CONTEXT_STOP` beside a window, also one that the user has just accepted: they stop nothing any more, the stop value only says from "
    "where on Claude is told to write its state down. Offer to take them out; who wants the stop back takes the window out instead;\n"
    "- `.claude/quality-profile.json`: `ratchets` without a `locationsCommand`. Name each. A count above its baseline is held "
    "against a task when a counted place lies on a line that the task added, which only this command can show, or when the "
    "baseline was measured where the work began. Otherwise it is only a warning to look. The command prints one `<file>:<line>` for each counted place, for example the tool of the "
    "ratchet's `countCommand` with its list as the output. Write only a command that the user gives or confirms;\n"
    + REVIEW_ALREADY_ANSWERED +
    # 019-5, point j.
    "- `MODEL_VERIFY` `sonnet` in `.claude/project-config.json`: the offer to empty it, as Question 7 describes it;\n"
    "- an `AGENTS.md` that no session reads (3.8.1);\n"
    "- a line of the project's own in `CLAUDE.md`, `.claude/rules/` or a layer that sends work the old way: every task to the "
    "full path (`/soliton:research`, `/soliton:conduct`), or a small change to `/soliton:fix`. A named task now goes to "
    "`/soliton:light`, and `/soliton:fix` takes bugs only. In a layer only name it.\n\n")
# 019-4, an invention: a project that has finished specs already starts its count at none, after a yes.
COUNT_FROM = r"""**From where the audit gate counts.** It counts every finished feature, those from before the gate too, so a project with a history would be asked for an audit before its first task. Look only while there is no `.claude/soliton/setup-complete`: later a yes would waive an audit that is due. With the binding in place, a new one or one that was there, run `python3 "<ROOT>/scripts/audit-gate.py" --profile .claude/quality-profile.json status --json`. Nothing to ask: it fails or says that the gate is unset, `specsSinceAudit` is 0, or the binding has a `countFrom`. Otherwise ask, with the question tool and all of it in the question: "[specsSinceAudit] finished features are on [ref] already[, since the audit of (date)]. The project is asked for an audit of the whole code after every [every] of them, so [before the first task | after (how many are missing) more]. Count only what is finished from now on?"
- **Only from now on** (recommended): the old ones never call for an audit, the first is due after [every] new features; `/soliton:audit` runs at any time by hand [the binding was there and the number has reached `every`: an audit that is due now is waived with it]
- **All of them**

On the first answer add `"countFrom": "<hash>"` to `auditGate`, and to a binding that was there nothing else; then `validate` again. `<hash>` is the whole hash that `git rev-parse <ref>` prints, with the `ref` of the status: the tip of the integration branch, not a commit that only the branch of this setup has, which a squash would lose. The last audit's triage is not done (`triage` is `false`): say with the question that this holds the gate shut all the same.
""".replace("<ROOT>", ROOT)
# 019-5, the points a to c, j and k (plans/019-roles-and-tickets.md): j and k are inventions, a to c correct the text.
FORGE_IS_THERE = [
    Departure("019-5 b, c", "2. There is no `.claude/template-version`. Otherwise: \"This project",
              "3. There is no `.claude/template-version`. Otherwise run `git grep -lE --untracked 'scripts.{1,4}forge|hooks/forge|"
              "commands/frg' -- . ':!scripts/forge' ':!.claude/hooks/forge' ':!.claude/commands/frg' ':!.claude/commands/_*' "
              "':!specs'`, in an inner repository too, leave out of the hits what Forge itself installed, and look which scripts that "
              "`.claude/quality-profile.json` runs are in `<ROOT>/scripts/` too. Then say: \"This project".replace("<ROOT>", ROOT)),
    Departure("019-5 c", "To move it by hand, remove what Forge installed, `.claude/template-version` included,",
              "Before you delete anything, settle what refers to Forge's folders, because a check, a test or a CI step of your own may "
              "need a script there: [each file found, or: I found none]. Then, to move the project by hand, remove what Forge "
              "installed, `scripts/forge/` and `.claude/template-version` included,"),
    Departure("019-5 b", "(in it, remove every command that runs a script of Forge)",
              "(in it, rewrite each ratchet's command whose script Soliton has too, as `python3 "
              "\"$CLAUDE_PLUGIN_ROOT/scripts/<name>\" …`: [their names]; remove every other command that runs a script of Forge: "
              "[their names, or none])"),
]
SOLITON_ON_ANOTHER_BRANCH = r"""2. No other branch has Soliton already. Look in this folder (in a workspace around another repository only the workspace's own branches count):
   ```bash
   [ -e .claude/soliton ] || git check-ignore -q .claude/soliton/setup-complete 2>/dev/null || git for-each-ref --sort=-committerdate --format='%(refname):./.claude/soliton %(refname:lstrip=2)' refs/heads refs/remotes 2>/dev/null | git cat-file --batch-check='%(objecttype) %(rest)' 2>/dev/null | sed -n -e '/\/HEAD$/d' -e 's/^tree //p'
   ```
   Nothing printed: say nothing. Otherwise `[branch]` is the default branch when it is among them, else the first: "Soliton is set up in this project already, on the branch `[branch]`, but not on `[the current one]`, where you are. A setup here would make a second one beside it. Merge `[branch]` into `[the current one]`, or check it out, and go on with the setup that is there. Nothing was changed. Or do you want a new setup here all the same?" End the turn with it. Go on only when the user wants the new one. Fetch, check out and merge nothing yourself.
"""
FIXED_NAMES_AND_PORTS = (
    "**Local services with a fixed name or port** (compose files, scripts, committed settings, `.env.example`; never `.env`): a "
    "database, a cache or a server on the developer's machine whose port, container, volume or database name stands there as a "
    "constant. Another copy of the project on this machine, a clone or a worktree, then uses the same one, and a reset there wipes "
    "this copy's data. Say so in the summary of STEP 2, with the file of each, and change nothing.\n")
VERIFY_ON_SONNET = (
    "`MODEL_VERIFY` `sonnet` is asked about by itself before this question: Forge writes it as its own default, and it also "
    "keeps the code reviewer on Sonnet, which Soliton runs on Opus, since what it rates too low stays in the code. Offer to empty "
    "the key (recommended): the other two agents of the tier stay on Sonnet, which is Soliton's own for them. A no keeps it.")
PIECES = [
    Kept(1, 4,
         Departure("SW1", "for AIDevTeamForge.", "for Soliton."),
         Departure("SW1", "and generate all configuration files.", "and write the project's own part."),
         Departure("P8", "generated text this file names", "generated text this skill names")),
    New("SW2", "\nSW2, after", text=f"{SKILL_LINE}\n\n", departures=[
        Departure("ST11", "(in it, set `auditGate` to `{}` and remove every command", "(in it, remove every command"),
        # The rules file of 1.82.0 and later reaches every session as `CLAUDE.md` does.
        Departure("SW2", "and its general rules in `CLAUDE.md`, and keep", "and its general rules in `CLAUDE.md` or "
                  "`.claude/rules/forge.md`, and keep"),
        Departure("MT6", " (no `SOLITON_CONTEXT_WINDOW` there: 200k)", ""),
        Departure("U3", "that STEP 3 writes and that is missing;\n",
                  "that STEP 3 writes and that is missing, but never `promptCacheTtl` or `PROMPT_CACHE_1H`: the next point "
                  "decides on them;\n"),
        # By the review of 018-3: the key of the review is no missing key while the older one holds its answer.
        Departure("U9", "the next point decides on them;\n",
                  "the next point decides on them. Nor `REVIEW_BEFORE_PUSH` beside a `REVIEW_PR_AFTER_OPEN`: its point in the "
                  "second list decides on it;\n"),
        Departure("V14", "decides on it;\n- a question of STEP 2", "decides on it. Nor `autoCompactWindow`: the point on the context there "
                  "decides on it;\n- a question of STEP 2"),
        Departure("019-4", "context there decides on it;\n", "context there decides on it. Nor `countFrom` of the audit gate once "
                  "`.claude/soliton/setup-complete` is there (3.9);\n"),
        # V16: Forge's installer and `update.sh` call the script; a plugin has neither.
        Departure("V16", "\n## A Further Run\n", f"\nThen, on every run, `bash \"{ROOT}/scripts/claude-version.sh\"`. It prints a line when "
                  "Claude Code is older than Soliton supports: show it to the user and go on. No line: say nothing.\n\n## A Further Run\n"),
        *FORGE_IS_THERE,
        Departure("019-5 k", "3. There is no `.claude/template-version`.",
                  f"{SOLITON_ON_ANOTHER_BRANCH}3. There is no `.claude/template-version`."),
        Departure("019-5 k", "3. The session was started in the project's folder.",
                  "4. The session was started in the project's folder."),
        # Inventions, approved by the maintainer.
        Departure("U9, V14", "A layer is never compared with its preset", f"{WHAT_IS_OLDER}A layer is never compared with its preset"),
        Departure("U3", "- a question of STEP 2 that no earlier run asked;\n",
                  "- a question of STEP 2 that no earlier run asked. The one on the prompt cache (Question 7) is asked when "
                  "its commands find no cache name and `.claude/project-config.json` has no key `PROMPT_CACHE_1H`; otherwise "
                  "it is answered;\n")]),
    Kept(5, 57, Departure("SW3", "When generating agents, use", "When writing layers, use")),
    Kept(58, 200,
         Departure("019-5 a", "- `Cargo.toml` → Rust project\n", f"- `Cargo.toml` → Rust project\n\n{FIXED_NAMES_AND_PORTS}"),
         Departure("ST1", "(scan a few source files):", "(count over all source files):"),
         Departure("ST1", "→ Either/Result pattern (purify-ts, fp-ts, neverthrow)",
                   "→ Either/Result pattern. Follow the import: purify-ts, fp-ts or neverthrow only when it leads there; when "
                   "it leads to a file of the project, name that file and only the methods it defines"),
         Departure("ST1", "- Either/Result monads (purify-ts, fp-ts, neverthrow)",
                   "- Either/Result monads (purify-ts, fp-ts, neverthrow, or the project's own class)"),
         Departure("ST2", "- `Cargo.toml` → Rust project\n", "- `Cargo.toml` → Rust project\n\n" + checked("ST2")),
         # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
         Departure("SH", 'detected in a clear summary, then ask the user to confirm and fill gaps.\n',
                   'detected in a clear summary and ask the user to confirm and fill gaps. The summary is the last text '
                   'of its turn, with the question of the first category at its end, in words. No tool call follows it: '
                   'of a text before one the user may get only a short summary. This holds for everything in this skill '
                   "that the user's answer accepts, the overview of 3.0 among it.\n"),
         Departure("SH", 'AskUserQuestion for each category. Batch related questions. ',
                   'AskUserQuestion for each further category, with what you detected for it in the question itself. '
                   'Batch related questions. ')),
    Gone(201, 214, "the question on the tiers comes back in SW7 with MT1, for the agents that Soliton has and with the effort"),
    New("SW7", "\nSW7, for", departures=[
        Departure("MT1", WINDOW_OF_009, later("\nMT1, with")),
        Departure("019-5 j", "offer first to keep those that are right. ", f"offer first to keep those that are right. {VERIFY_ON_SONNET} "),
        Departure("MT11", "| architect, security reviewer |", "| architect, security reviewer, API designer |"),
        Departure("MT11", "| engineer, runtime debugger, performance analyst |",
                  "| engineer, runtime debugger, performance analyst, design auditor |"),
        Departure("019-1", "| **Verify** | Sonnet, `medium` |",
                  "| **Verify** | Sonnet, `medium`; the code reviewer Opus, `medium`, since what it rates too low "
                  "stays in the code |"),
        Departure("ST3", "| `backend` |\n", "| `backend` |\n| Code with neither user interface nor server: a library, or packages of "
                  "a monorepo for domain, use cases, state, utilities | `core` |\n"),
        Departure("ST3", " A library, or a core without a backend framework, has no preset: say so here.", "")]),
    Kept(215, 215,
         Departure("U3", "(recorded in `settings.json`, step 3.3):",
                   "(recorded in `settings.json`, step 3.3; a No in `project-config.json`, step 3.8):")),
    Kept(216, 222,
         Departure("U3", "- \"Keep the main session's prompt cache",
                   "- Unless `.claude/project-config.json` has the key `PROMPT_CACHE_1H`, an earlier No: \"Keep the main "
                   "session's prompt cache"),
         Departure("U3", "do not ask, change nothing.", "do not ask, change nothing, record nothing.")),
    Kept(223, 256,
         Departure("H1", "Add the chrome-devtools MCP server to `.mcp.json`:", "Step 3.10 (in `write.md`) adds this server to "
                   "`.mcp.json`:"),
         Departure("H1", '  "command": "./scripts/chrome-devtools-mcp.sh",\n  "args": []\n',
                   '  "command": "npx",\n  "args": ["-y", "chrome-devtools-mcp@1.17.0", "--browserUrl", '
                   '"http://127.0.0.1:${CHROME_DEBUG_PORT:-9222}"]\n'),
         Departure("H1", "it would be useless for these projects.\n",
                   "it would be useless for these projects. When you add it, say: the server finds a Chrome that was started "
                   "with `--remote-debugging-port=9222` and a `--user-data-dir` of its own; another port goes into the "
                   "environment variable `CHROME_DEBUG_PORT`.\n")),
    Kept(257, 270,
         Departure("U9", ", and take out an older `REVIEW_PR_AFTER_OPEN`.",
                   "; asked now, this answer holds, and an older `REVIEW_PR_AFTER_OPEN` is taken out with it (the overview "
                   "says so). A further run that finds the older key does not ask: \"A Further Run\".")),
    Kept(271, 291),
    Cut("Read `${CLAUDE_PLUGIN_ROOT}/skills/setup/write.md` whole now, before you write anything, and on a further run "
        "before you say that there is nothing to offer, and follow it: STEP 3 writes the project's part, STEP 4 the mark of a "
        "finished setup and the summary.\n"),
    Kept(292, 293, Departure("SW11", "Generate Configuration Files", "Write the Project's Part")),
    Gone(294, 295, "what is written, and what happens to a file that is there, says S30"),
    New("S30", "\nS30:", departures=[
        Departure("ST4", FIRST_POINTS_OF_009, checked("ST4")),
        # Two corrections of its wording by the review of 013-2.
        Departure("ST4", "what of the preset you left out (3.2)", "what of the preset you left out or changed (3.2)"),
        Departure("ST4", "that no layer covers:", "that no layer and no agent of the project's own covers:"),
        Departure("H10", "and for one that is there name it;\n",
                  "and for one that is there name it;\n- each `AGENTS.md` of the project, and what loads it from now on (3.8.1): "
                  "one at the top, above it or at the top of the inner repository by a line in `CLAUDE.md`, one in a folder by a "
                  "new file of one line, `CLAUDE.md` beside it, or for the inner repository a rule in `.claude/rules/`;\n"
                  "- each agent of the project's own named `architect`, "
                  "`performance-analyst`, `api-designer` or `design-auditor`: it keeps its work, and Soliton's agent of that "
                  "name is not written into `CLAUDE.md` (3.1); when `CLAUDE.md` names Soliton's already, say that the tasks "
                  "go to that one until the user removes the line;\n"),
        # Forge's sentence on a link, from the paragraph that says what happens to a file that is there.
        Departure("SW26", "This holds for a further run as well. ", "This holds for a further run as well. `CLAUDE.md` and "
                  "`AGENTS.md` are one file through a link: ask too, then leave the team's text in `AGENTS.md` as a plain file and "
                  "write `CLAUDE.md` as another. "),
        Departure("019-4", "are not touched, not even to add something.",
                  "are not touched, not even to add something, but for the one key that 3.9 asks about."),
        Departure("019-4", "and ask now what those steps ask;", "and ask now what those steps ask, but for the count of the audit gate, "
                  "which 3.9 asks when the binding stands;"),
        Departure("1.85.0 C1", "gets: the permissions, that", "gets: the permissions, with what is not read (`.env` files) and what "
                  "asks first (a force push); the size at which Claude Code compacts a session by itself; that"),
        Departure("U4", "start without a question: [their names].\n",
                  "start without a question: [their names]; and the answer on the prompt cache, when it was asked: on Yes "
                  "`\"promptCacheTtl\": \"1h\"` in `.claude/settings.json`, on No, also a No that is only the default taken, "
                  "`\"PROMPT_CACHE_1H\": \"off\"` in `.claude/project-config.json`.\n")]),
    Kept(296, 335,
         Departure("SW12", ".claude/templates/CLAUDE.template.md", f"{ROOT}/templates/CLAUDE.project.md"),
         Departure("SW12", "Forge's rules are in `.claude/rules/forge.md` (installed, not generated; missing: stop, `update.sh` "
                           "restores it); copy none of them here.",
                   "Soliton's general rules come from a hook of the plugin; copy none of them here."),
         Departure("SW13", "- `{{AGENT_LIST}}` — list of agents generated for this project\n",
                   "- `{{AGENT_LIST}}` — who works on this project's code, one line each: every layer of Question 7 "
                   "(`` `soliton:engineer` (`Layer: frontend`) — pages, components and their styles ``), and every agent "
                   "of the project's own in `.claude/agents/` with what it is for. The other agents of Soliton are not "
                   "listed: Claude Code names them to every session by itself. Except `soliton:architect` in a library, a "
                   "core without a backend framework, and a project with both frontend and backend, and "
                   "`soliton:performance-analyst` in a frontend or API project: tasks reach them only when they are named "
                   "here. When only one agent may touch certain folders, add the file-layer table below the list: a table `| Files in... | Agent |` with one row "
                   "`| <dir> (isolated) | <agent> only |` for each. With no layer and no agent of the project's own: one line, "
                   "`` `soliton:engineer` — all code ``, and below it the architect's and the performance "
                   "analyst's where they are named\n"),
         Departure("H8, H9, H10", "and a project with both frontend and backend, and `soliton:performance-analyst` in a frontend "
                                  "or API project: tasks reach",
                   "and a project with both frontend and backend, `soliton:performance-analyst` in a frontend or API "
                   "project, `soliton:api-designer` in an API project (REST or GraphQL), and `soliton:design-auditor` in a "
                   "frontend project with a styling framework, each only when `.claude/agents/` has no agent of that name: "
                   "tasks reach"),
         Departure("H8, H9", "the architect's and the performance analyst's where they are named",
                   "those of these four agents where they are named"),
         Departure("ST3", "pages, components and their styles ``)", "pages, components and their styles ``; for `core` its "
                                                                    "folders)"),
         Departure("ST5", "the project's own script (`typecheck`, `type-check`), else by stack:",
                   "what the CI runs for types, else the project's own scripts (`typecheck`, `type-check`, or one for each part, "
                   "such as `typecheck:<part>`), else by stack:"),
         Departure("ST5", "`gate.sh` shortens the output. Wrapper mode: the same prefix",
                   "`gate.sh` shortens the output. It has to check every package: several scripts become one command (the package "
                   "manager's own form for all, or ` && `), and when packages have to be built first, the build stands before it. "
                   "Wrapper mode: the same prefix"),
         Departure("SW14", "- `{{WRAPPER_MODE_SECTION}}` — for wrapper projects, include the Wrapper Mode section (see "
                           "below). For standalone projects, replace with empty string.\n", "")),
    Gone(336, 351, "the template has no such placeholders; `_source-repo.md` and the general rules hold the wrapper's rules"),
    Kept(352, 353,
         Departure("SW15", "(in `project-config.json` and wherever they are substituted: `CLAUDE.md`, the agents' Project "
                           "Paths)", "(`CLAUDE.md`, the layers' Project Paths)")),
    New("S31", "\nS31, after"),
    Gone(354, 357, "no baseline: an update of the plugin merges nothing"),
    Gone(358, 397, "agents become layers; the conditions stand in SW7"),
    New("S32", "\nS32, up to", end="", departures=[Departure("ST6", PRESERVE_OF_009, checked("ST6"))]),
    Kept(398, 399, Departure("SW17", "never replace template content", "never replace preset content"),
         Departure("ST7", "patterns you discovered during detection", "patterns you discovered and counted during detection"),
         Departure("ST7", "never replace preset content", "never replace preset content but for the two exceptions above")),
    New("S32b", "\nS32, up to", n=2),
    Gone(400, 405, "models (P14), baselines"),
    Kept(406, 407),
    Gone(408, 409, "SW18: the template's path and the merge say S33"),
    New("S33", "\nS33 and S33b", departures=[
        Departure("1.85.0 C1", "and each missing rule goes to the end of `permissions.allow`. Ask",
                  "and each missing rule goes to the end of its list in `permissions`. Of `deny` and `ask` the rules on `.env` are "
                  "added only when none of the project's own names `.env` there, and those on a force push only when none names "
                  "`git push`: the user has decided. A rule in `.claude/settings.local.json` counts too; read that file, do "
                  "not write it. Beside `\"enableAllProjectMcpServers\": true` the key `enabledMcpjsonServers` has no effect: do "
                  "not add it, offer the exchange that \"A Further Run\" describes, on a first run too. Ask")]),
    Kept(410, 419,
         Departure("P4", "FORGE_", "SOLITON_"),
         # Forge's `update.sh` looks into both files too, and offers the key beside a value of the project's own (V14).
         Departure("S33, V14", "On a re-run a value already there stays; beside a `SOLITON_CONTEXT_*` value the key is not added.",
                   "A value already there stays; beside one in `.claude/settings.local.json` the key is not added, and beside a "
                   "`SOLITON_CONTEXT_*` value in either file not unasked: a further run offers it (\"A Further Run\")."),
         Departure("U3", "their calls rarely pause for five minutes.\n",
                   "their calls rarely pause for five minutes. On **No** write no cache key here; 3.8 records the answer.\n")),
    New("S33b", "\nS33 and S33b", n=2),
    Gone(420, 421, "the plugin registers its hooks itself"),
    Kept(422, 460,
         Departure("SW19", ".claude/templates/memory.template.md", f"{ROOT}/templates/MEMORY.project.md"),
         Departure("SW20", ".claude/templates/constitution.template.md", f"{ROOT}/templates/constitution.project.md")),
    Kept(461, 462),
    Gone(463, 511, "each key but seven repeated a value for the update that merged baselines"),
    New("S38", "\nS38:", departures=[
        Departure("U9", "The other keys of an existing file stay.",
                  "The other keys of an existing file stay, but for a `REVIEW_PR_AFTER_OPEN` when Question 9 was asked."),
        Departure("MT2", '  "PROJECT_MODE": "existing",\n',
                  '  "PROJECT_MODE": "existing",\n  "MODEL_THINK": "", "MODEL_DO": "", "MODEL_VERIFY": "",\n'
                  '  "EFFORT_THINK": "", "EFFORT_DO": "", "EFFORT_VERIFY": "",\n'),
        Departure("MT2", "a key of Question 10 that is skipped", "a key of Question 7 or 10 that is skipped"),
        Departure("H1", '  "ISSUE_TRACKER": "none",\n',
                  '  "AC_VERIFICATION": "auto",\n  "AC_VERIFICATION_URL": "http://localhost:5173",\n'
                  '  "AC_VERIFICATION_API_BASE": "",\n  "ISSUE_TRACKER": "none",\n'),
        Departure("H1", "(STEP 0.5). ", "(STEP 0.5). `AC_VERIFICATION` is always `auto`, `browser-only`, `api-only` or "
                                        "`off` (Question 8 skipped: the value it suggests for this project, else `off`). "),
        Departure("H1", "a key of Question 7 or 10 that", "a key of Question 7 or 10, or an address of Question 8, that"),
        Departure("H2", '  "ISSUE_TRACKER": "none",\n', forges_delivery_keys() + '  "ISSUE_TRACKER": "none",\n'),
        Departure("H3", '  "ISSUE_TRACKER": "none",\n', forges_pr_keys() + '  "ISSUE_TRACKER": "none",\n'),
        Departure("H3", "is `\"\"`. The other keys", "is `\"\"`. `PR_CHECK_COMMAND` is never proposed: it runs the PR author's "
                        "code (`_review-pr-config.md`). Placeholders `<N>` and `<KEY>` stay literal: commands replace them at "
                        "run time. The other keys"),
        Departure("H4", '  "JIRA_SITE": ""\n', '  "JIRA_SITE": "",\n  "RELATED_WORKSPACES": ""\n')]),
    Kept(512, 516),
    Gone(517, 518, "the same: the keys"),
    Kept(519, 520),
    Gone(521, 522, "the same: the keys, and those of H3"),
    Kept(523, 524),
    New("U3", text=NO_TO_THE_CACHE, end=""),
    Gone(525, 526, "the same: the values of the keys"),
    # Forge 1.89.0 has the step here too: in a wrapper the script knows the inner repository by the config.
    Kept(527, 530,
         # Before `.claude/soliton/` exists the script would take the top of the git repository for the project.
         Departure("SW26", "agents-md.py\"`", "agents-md.py\" --root .`"),
         Departure("SW26", "(not into the baseline; into a kept `CLAUDE.md` after a yes)", "(into a kept `CLAUDE.md` after a yes)"),
         Departure("SW26", "against `CLAUDE.md` and `.claude/rules/forge.md`;",
                   f"against `CLAUDE.md` and Soliton's general rules (`{ROOT}/lib/_session-rules.md`, `_session-flow.md` and "
                   "`_session-state.md` beside it);")),
    Kept(531, 534,
         Departure("SW21", 'quality_profile.py" init --integration-ref origin/<DEFAULT_BRANCH>`',
                   f'quality_profile.py" init --integration-ref <ref>{PROFILE}`'),
         Departure("SW21", 'quality_profile.py" validate`', f'quality_profile.py" validate{PROFILE}`'),
         Departure("SW21", "(`origin/develop`).",
                   "(`origin/develop`, or `develop` when the source has no remote). `<ref>` is the integration branch that "
                   "exists: `origin/<DEFAULT_BRANCH>` when `git rev-parse --verify --quiet origin/<DEFAULT_BRANCH>` finds "
                   "it, else the local `<DEFAULT_BRANCH>`. When neither is there, take the branch for both, `<ref>` and "
                   "`DEFAULT_BRANCH`, from the user (\"Which branch is finished work merged into?\"), in a repository without "
                   "a commit from `git symbolic-ref --short HEAD`. In wrapper mode both are branches of the workspace's own "
                   "repository, not of the inner one."),
         Departure("SW23", " When `<scripts>` is not installed, write the same file by hand: a JSON object with every key "
                           "of the validator set to `[]`, `{}` or `\"\"`.".replace("<scripts>", f"{ROOT}/scripts/"), ""),
         Departure("019-4", "gets a `locationsCommand` too (`file:line` per place).\n",
                   "gets a `locationsCommand` too (`file:line` per place).\n\n" + COUNT_FROM)),
    New("S310", "\nS310:", departures=[
        Departure("1.84.1 C1, H1", "\"@upstash/context7-mcp@latest\"] }\n  ```\n",
                  "\"@upstash/context7-mcp@4.9.20\"] }\n  ```\n"
                  "  When `AC_VERIFICATION` is `auto` or `browser-only`, also `chrome-devtools`, as it stands in Question 8.\n")]),
    Kept(535, 536,
         Departure("ST8", "and the greenfield token are intended).\n",
                   "and the greenfield token are intended). Existing project: run the Type Check Command once to its end. When the "
                   "command is wrong or misses a package, correct it and say so in the summary, but ask before you change a line "
                   "that was there before this run; errors in the code go into the summary with their first lines.\n")),
    Gone(537, 586, "the summary is written anew"),
    # SW25, a sentence for skills that a version does not have yet, went with `conduct`: every skill that a step names is there.
    New("S4", "\nS4:", end="", departures=[
        Departure("ST10", "adjust if needed, and commit them [", "adjust if needed, and commit them (the audit counts code "
                                                                  "older than that commit as old) ["),
        Departure("H2", "4. Run /soliton:constitute to generate your project's constitution\n",
                  "4. Run /soliton:constitute to generate your project's constitution (the conductor will not start without it)\n"),
        Departure("H2", '6. Start working: /soliton:specify "your first feature"\n',
                  "6. Start working: Conductor mode: name your first task or ticket in a new session; Manual mode: "
                  '/soliton:specify "your first feature"\n'),
        Departure("1.84.1 A1", "### Next Steps:\n", """### AGENTS.md (when there is one):
- Loaded through: [the lines and files of 3.8.1]
- Contradicts Soliton's rules: [both texts with their files; Claude may follow either until you decide which holds | none]

### Next Steps:
"""),
        Departure("1.77.0 C10, 1.82.0 A2", "Conductor mode: name your first task or ticket in a new session; Manual mode: "
                  '/soliton:specify "your first feature"', "name your first task or ticket in a new session (it runs "
                  "/soliton:light)"),
        Departure("019-4", "6. Start working:", "6. Before the first task all of this has to be on [DEFAULT_BRANCH][wrapper only:  of "
                  "the workspace, not of [SOURCE_ROOT]/], committed: a task's branch starts there [on another branch now: merge "
                  "it first]\n7. Start working:")]),
]

# "What is held back": what brings it -> what the skill then says. Both or neither: whoever ports the target puts the
# question back, in Forge's words, and its lines above from Gone to Kept.
HELD_BACK = {
    "H1": ("skills/verify/SKILL.md", ["### Question 8:", "AC_VERIFICATION", "chrome-devtools"]),
    # PUSH_REMOTE is no sign of it: Question 10 names it as the default of PR_REMOTE, as `_review-pr-config.md` does.
    "H2": ("skills/conduct/SKILL.md", ["### Question 9:", "DELIVERY_MODE", "MERGE_MODE", "PUSH_BRANCH_PREFIXES"]),
    "H3": ("skills/review-pr/SKILL.md", ["Which commands show a pull request?", "PR_VIEW_COMMAND", "`<N>`"]),
    "H4": ("skills/decompose/SKILL.md", ["### Question 11:", "RELATED_WORKSPACES", "/soliton:decompose"]),
    "H5": ("skills/audit/SKILL.md", ["The audit gate is on by default", "(the audit counts code older than that commit as old)"]),
    "H6": ("agents/architect.md", ["`soliton:architect`"]),
    "H7": ("agents/performance-analyst.md", ["`soliton:performance-analyst`"]),
    "H8": ("agents/api-designer.md", ["`soliton:api-designer`"]),
    "H9": ("agents/design-auditor.md", ["`soliton:design-auditor`"]),
}

# The keys that setup writes -> a file of the plugin that reads each.
WRITTEN = {
    "SOURCE_ROOT": "scripts/quality_profile.py",
    "DEFAULT_BRANCH": "skills/research/SKILL.md",
    "PROJECT_MODE": "skills/constitute/SKILL.md",
    "ISSUE_TRACKER": "skills/research/SKILL.md",
    "ISSUE_KEY_PATTERN": "skills/research/SKILL.md",
    "JIRA_MCP_SERVER": "skills/research/SKILL.md",
    "JIRA_SITE": "skills/research/SKILL.md",
    **{f"{what}_{tier}": "hooks/mix-layer.py" for what in ("MODEL", "EFFORT") for tier in ("THINK", "DO", "VERIFY")},
}
# The keys that a script or hook reads and setup does not write.
NOT_WRITTEN = {
    "DOCS_LAYOUT": "an option of the project, with a default",
    "SOURCE_REPO_PUSH": "an option of the project, with a default",
}
# The keys that a held-back question brings into 3.8 with it.
KEYS = {
    "H1": ["AC_VERIFICATION", "AC_VERIFICATION_URL", "AC_VERIFICATION_API_BASE"],
    "H2": ["DELIVERY_MODE", "DELIVERY_GATES", "MERGE_MODE", "REVIEW_BEFORE_PUSH", "ROADMAP_FILE",
           "PUSH_REMOTE", "PUSH_BRANCH_PREFIXES"],
    "H3": ["PR_VIEW_COMMAND", "PR_DIFF_COMMAND", "PR_SEARCH_COMMAND", "PR_HEAD_REF", "PR_REMOTE"],
    "H4": ["RELATED_WORKSPACES"],
}
READS_A_KEY = re.compile(r"(?:\.get\(|text_value\(data, |json\.load\(handle\)\[|LAYOUT_KEY = )\"([A-Z]+(?:_[A-Z]+)+)\"")


def forges(piece):
    """A kept piece as it has to stand in the skill."""
    first, last = piece.lines
    text = "\n".join(read(forge_file(SOURCE)).split("\n")[first - 1:last]) + "\n"
    if first == 1:
        return port(text, SKILL, piece.departures)
    head = "---\n"  # a skill without one is taken for a whole command and asked for its title
    return port(head + text, SKILL, piece.departures)[len(head):]


def whole():
    """The skill as if it were not cut: both files, the second in the form of the first."""
    return read(os.path.join(PLUGIN, SKILL)) + read(os.path.join(PLUGIN, WRITE)).replace("<PLUGIN>", ROOT)


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


class PortTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = whole()

    def test_every_line_of_forges_is_kept_or_gone_with_a_reason(self):
        numbers = [n for piece in PIECES if piece.lines for n in range(piece.lines[0], piece.lines[1] + 1)]
        self.assertEqual(numbers, list(range(1, len(read(forge_file(SOURCE)).splitlines()) + 1)))
        self.assertEqual([piece.lines for piece in PIECES if isinstance(piece, Gone) and not piece.reason], [])

    def test_the_skill_is_the_kept_pieces_and_the_plans_texts(self):
        at = 0
        for piece in PIECES:
            if isinstance(piece, Gone):
                continue
            name = f"Forge's lines {piece.lines}" if isinstance(piece, Kept) else getattr(piece, "id", "the cut")
            if isinstance(piece, Cut):
                self.assertEqual(self.text[at:], piece.text + read(os.path.join(PLUGIN, WRITE)).replace("<PLUGIN>", ROOT),
                                 "SKILL.md ends with the line that says to read on")
                at += len(piece.text)
                continue
            expected = forges(piece) if isinstance(piece, Kept) else str(piece)
            self.assertEqual(self.text[at:at + len(expected)], expected, name)
            at += len(expected)
        self.assertEqual(self.text[at:], "", "the skill ends with the summary")

    def test_each_file_stays_under_the_line_limit(self):
        for path in (SKILL, WRITE):
            self.assertLess(len(read(os.path.join(PLUGIN, path)).splitlines()), 500, path)  # P8

    def test_the_checks_stand_before_the_cut_and_the_writing_after_it(self):
        first, second = (read(os.path.join(PLUGIN, path)) for path in (SKILL, WRITE))
        for text in ("Check first, in this order, and STOP at the first that fails.", "## STEP 2: ", "### Question 10:"):
            self.assertIn(text, first)
        self.assertTrue(second.startswith("## STEP 3: Write the Project's Part\n"))
        self.assertIn("**Write the setup completion marker last of all**", second)
        self.assertNotIn(ROOT, second)  # P5: nobody replaces it in a file that is read


class FilesTest(unittest.TestCase):
    """The skill and the files it names agree."""

    def setUp(self):
        self.text = whole()

    def test_question_7_names_every_preset_and_only_presets(self):
        question = section(self.text, "### Question 7: Layers", "### Question 8:")
        offered = re.findall(r"^\| [^|]+ \| `([a-z-]+)` \|$", question, re.M)
        fixed = re.search(r"^- `([a-z-]+)` \(for the reviewer\) and `([a-z-]+)` \(for the test engineer\)", question, re.M)
        self.assertEqual(sorted([*offered, *fixed.groups()]),
                         sorted(name[:-len(".md")] for name in os.listdir(os.path.join(PLUGIN, "layers"))))

    def explained(self):
        return set(re.findall(r"^- `\{\{([A-Z_]+)\}\}`", section(self.text, "### 3.1: ", "### 3.2: "), re.M))

    def test_step_3_1_names_exactly_the_placeholders_of_the_projects_claude_md(self):
        """From Forge's test_project_templates.py."""
        template = read(os.path.join(PLUGIN, "templates", "CLAUDE.project.md"))
        self.assertEqual(self.explained(), set(PLACEHOLDER.findall(template)))

    def test_every_placeholder_of_a_preset_is_explained(self):
        known = self.explained() | set(PLACEHOLDER.findall(section(self.text, "### 3.2: ", "### 3.3: ")))
        for name in os.listdir(os.path.join(PLUGIN, "layers")):
            with self.subTest(name):
                self.assertLessEqual(set(PLACEHOLDER.findall(read(os.path.join(PLUGIN, "layers", name)))), known)

    def test_question_7_offers_what_the_hook_takes(self):
        choice = section(self.text, "- **My own choice**: ", ". Say with the question:")
        models, efforts, keys = re.search(r"^for each tier a model \((.*?)\), an effort \((.*?)\), .* → (.*)$", choice).groups()
        self.assertEqual({"model": models, "effort": efforts},
                         {field: ", ".join(f"`{word}`" for word in words) for field, words in hook.WORDS.items()})
        readme = read(os.path.join(PLUGIN, "README.md"))
        for words in hook.WORDS.values():
            *first, last = (f"`{word}`" for word in words)
            self.assertIn(f"with {', '.join(first)} or {last}", readme)
        self.assertEqual({key for pair in hook.SETTINGS.values() for key in pair if key}, set(re.findall(r"`(\w+)`", keys)))

    def test_the_tiers_of_question_7_are_those_of_the_hook_and_of_the_agents_files(self):
        rows = re.findall(r"^\| \*\*(\w+)\*\* \| (\w+), `(\w+)`(?:; the ([\w ]+?) (Opus)(, `\w+`, since [^|]+))? \| ([^|]+) \|",
                          self.text, re.M)
        self.assertEqual([(row[0], row[3]) for row in rows], [("Think", ""), ("Do", ""), ("Verify", "code reviewer")])
        readme = read(os.path.join(PLUGIN, "README.md"))
        names = {"test engineer": "qa-engineer", "acceptance-criteria verifier": "ac-verifier", "API designer": "api-designer"}
        for tier, family, effort, other, other_family, reason, agents in rows:
            if other:
                self.assertTrue(reason.startswith(f", `{effort}`, "))
            exception = f"; the {other} {other_family}{reason}" if other else ""
            self.assertIn(f"\n| **{tier}** | {family}, `{effort}`{exception} | {agents} |\n", readme)
            named = [names.get(agent, agent.replace(" ", "-")) for agent in agents.split(", ")]
            both = f"MODEL_{tier.upper()}", f"EFFORT_{tier.upper()}"
            self.assertEqual(sorted(named), sorted(agent for agent, keys in hook.SETTINGS.items() if keys == both))
            for agent in named:
                own = other_family if agent == names.get(other, other.replace(" ", "-")) else family
                if exists(f"agents/{agent}.md"):
                    with self.subTest(agent):
                        file = read(os.path.join(PLUGIN, "agents", f"{agent}.md"))
                        self.assertIn(f"\neffort: {effort}\n", file)
                        self.assertRegex(file, rf"\nmodel: claude-{own.lower()}-")

    def test_the_limits_of_the_context_guard_are_the_same_everywhere(self):
        """Setup, the general rules and the README; that the guard speaks at them: test_context_guard.py."""
        self.assertIn("With the template's `autoCompactWindow` Claude Code compacts near 250k tokens and work is not stopped.", self.text)
        self.assertIn("the context guard then has its own limits, 187k and 212k;", self.text)
        self.assertEqual(json.loads(read(os.path.join(PLUGIN, "templates", "settings.project.json")))["autoCompactWindow"], 285000)
        self.assertNotIn("Which context window", self.text)
        self.assertIn("wind down (187k tokens: finish the current task, start nothing new) and stop at the nearest safe point (212k)",
                      read(os.path.join(PLUGIN, "lib", "_session-state.md")))
        readme = read(os.path.join(PLUGIN, "README.md"))
        self.assertIn("asks for a pause at 187K tokens and for a stop at 212K", readme)
        self.assertIn('"SOLITON_CONTEXT_WINDOW": "200000"', readme)

    def test_a_question_is_there_when_and_only_when_its_skill_or_agent_is(self):
        for id, (target, texts) in HELD_BACK.items():
            for text in texts:
                with self.subTest(id, text=text):
                    self.assertEqual(text in self.text, exists(target), f"{target} brings it back")

    def test_the_marketplace_and_the_plugin_have_their_names(self):
        market = json.loads(read(os.path.join(REPO, ".claude-plugin", "marketplace.json")))["name"]
        plugin = json.loads(read(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["name"]
        settings = json.loads(read(os.path.join(PLUGIN, "templates", "settings.project.json")))
        self.assertEqual(settings["enabledPlugins"], {f"{plugin}@{market}": True})
        self.assertEqual(list(settings["extraKnownMarketplaces"]), [market])
        repo = settings["extraKnownMarketplaces"][market]["source"]["repo"]
        self.assertIn(f"the plugin `{plugin}` from the GitHub repository `{repo}`", self.text)
        self.assertIn(f"`claude plugin install {plugin}@{market} --scope project`", self.text)

    def test_every_key_of_the_project_config_has_a_reader(self):
        block = section(self.text, "### 3.8: Write Project Config", "**Detecting DEFAULT_BRANCH**")
        keys = json.loads(re.search(r"```json\n(.*?)```", block, re.S).group(1))
        brought = [key for id, names in KEYS.items() if exists(HELD_BACK[id][0]) for key in names]
        self.assertEqual(sorted(keys), sorted([*WRITTEN, *brought]))
        self.assertNotIn("PR_CHECK_COMMAND", keys)  # named, never proposed: it runs the author's code
        self.assertEqual(self.text.count("PR_CHECK_COMMAND"), 1)
        if "PR_VIEW_COMMAND" in keys:
            reader = read(os.path.join(PLUGIN, "skills/review-pr/SKILL.md")) + read(os.path.join(PLUGIN, "lib/_review-pr-config.md"))
            self.assertEqual([key for key in KEYS["H3"] if key not in reader], [])
        for key, file in WRITTEN.items():
            if exists(file):
                self.assertIn(key, read(os.path.join(PLUGIN, file)), file)

    def test_every_key_that_a_script_reads_is_written_or_on_the_list(self):
        found = {key for path, text in plugin_files() if path.startswith(("scripts/", "hooks/")) and path.endswith(".py")
                 for key in READS_A_KEY.findall(text) if not key.startswith(("CLAUDE_", "SOLITON_"))}
        self.assertEqual(found & {"SOURCE_ROOT", "DOCS_LAYOUT", "PUSH_REMOTE"}, {"SOURCE_ROOT", "DOCS_LAYOUT", "PUSH_REMOTE"})
        self.assertEqual(found - set(WRITTEN) - {key for names in KEYS.values() for key in names}, set(NOT_WRITTEN))


class PromptCacheTest(unittest.TestCase):
    """The question on the prompt cache. The cases of the shell command are those of Forge's
    test_breakdown_and_conductor_rules.py; the recorded No is U3 of plans/017-forge-1.81.md, section 7."""

    def setUp(self):
        self.text = whole()
        self.question = section(self.text, "### Question 7: Layers", "### Question 8:")
        rows = [row.strip() for row in self.question.split("\n")]
        [self.environment] = [row for row in rows if row.startswith("env |")]
        [self.settings] = [row for row in rows if row.startswith("grep -hosE ")]

    def names(self, **env):
        run = subprocess.run(["bash", "-c", self.environment], env={"PATH": os.environ["PATH"], **env}, capture_output=True,
                             text=True, check=True)
        return sorted(run.stdout.split())

    def test_the_command_prints_names_never_values(self):
        self.assertEqual(self.names(CLAUDE_CODE_USE_BEDROCK="1", ANTHROPIC_API_KEY="sk-secret"),
                         ["ANTHROPIC_API_KEY", "CLAUDE_CODE_USE_BEDROCK"])
        self.assertEqual(self.names(CLAUDE_CODE_PROMPT_CACHE_TTL="5m"), ["CLAUDE_CODE_PROMPT_CACHE_TTL"])

    def test_an_empty_or_unrelated_variable_is_no_provider(self):
        self.assertEqual(self.names(CLAUDE_CODE_USE_VERTEX="", CLAUDE_CODE_USE_POWERSHELL_TOOL="1"), [])

    def test_a_variable_switched_off_is_not_set(self):
        for off in ("0", "false", "False"):
            self.assertEqual(self.names(CLAUDE_CODE_USE_BEDROCK=off, ENABLE_PROMPT_CACHING_1H=off), [], off)

    def test_a_value_that_only_ends_like_a_switch_counts(self):
        for value in ("c2VjcmV0cw==", "abc=0", "key=false"):
            self.assertEqual(self.names(ANTHROPIC_AUTH_TOKEN=value), ["ANTHROPIC_AUTH_TOKEN"], value)

    def test_the_settings_give_their_key_names_and_the_recorded_no_is_none_of_them(self):
        with tempfile.TemporaryDirectory() as root:
            def found(name, text):
                path = os.path.join(root, name)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8") as handle:
                    handle.write(text)
                run = subprocess.run(["bash", "-c", self.settings], cwd=os.path.join(root, "project"), capture_output=True,
                                     text=True, env={"PATH": os.environ["PATH"], "HOME": os.path.join(root, "home")})
                os.remove(path)
                return run.stdout.split()

            os.makedirs(os.path.join(root, "project"))
            self.assertEqual(found("project/.claude/settings.json", '{"promptCacheTtl": "1h"}'), ['"promptCacheTtl"'])
            self.assertEqual(found("project/.claude/settings.local.json", '{"promptCacheTtl": "5m"}'), ['"promptCacheTtl"'])
            self.assertEqual(found("home/.claude/settings.json", '{"apiKeyHelper": "secret.sh"}'), ['"apiKeyHelper"'])
            self.assertEqual(found("project/.claude/project-config.json", '{"PROMPT_CACHE_1H": "off"}'), [])

    def test_a_yes_is_forges_key_alone(self):
        step = section(self.text, "**Prompt cache** (Question 7): ", "\n")
        self.assertIn('on **Yes** add the key `"promptCacheTtl": "1h"`', step)
        self.assertIn("On **No** write no cache key here", step)

    def test_a_no_is_recorded_in_the_projects_config(self):
        paragraph = section(self.text, "**The No to the prompt cache** (Question 7): ", "\n")
        self.assertTrue(paragraph.startswith('`"PROMPT_CACHE_1H": "off"`. The key has this one value '))
        for words in ("only on No", "in a first run too", "also when it is only the default taken", "With it no run asks again",
                      "leave the key out"):
            self.assertIn(words, paragraph)
        example = re.search(r"```json\n(.*?)```", section(self.text, "### 3.8: ", "### 3.9: "), re.S).group(1)
        self.assertNotIn("PROMPT_CACHE_1H", example)  # the example holds the keys that are always written

    def test_the_recorded_no_ends_the_question_in_every_run(self):
        self.assertIn("- Unless `.claude/project-config.json` has the key `PROMPT_CACHE_1H`, an earlier No: \"Keep the main "
                      "session's prompt cache for one hour", self.question)
        further = section(self.text, "## A Further Run\n", "\n## ")
        self.assertIn("is asked when its commands find no cache name and `.claude/project-config.json` has no key "
                      "`PROMPT_CACHE_1H`; otherwise it is answered", further)
        self.assertIn("never `promptCacheTtl` or `PROMPT_CACHE_1H`", further)

    def test_the_overview_shows_both_answers(self):
        overview = section(self.text, "### 3.0: Overview", "### 3.1: ")
        for line in ('`"promptCacheTtl": "1h"` in `.claude/settings.json`',
                     '`"PROMPT_CACHE_1H": "off"` in `.claude/project-config.json`'):
            self.assertIn(line, overview)

    def test_the_readme_says_how_to_change_the_answer(self):
        readme = read(os.path.join(PLUGIN, "README.md"))
        for line in ('`"promptCacheTtl": "1h"`', '`"PROMPT_CACHE_1H": "off"`', "`.claude/settings.local.json`",
                     "**To change the answer** from no to yes, take that line out and run setup again",
                     "From yes to no, take that key out and write the line of the no"):
            self.assertIn(line, readme)


class OlderTest(unittest.TestCase):
    """What a further run names as older than setup now writes (V14 and U9)."""

    def setUp(self):
        self.further = section(whole(), "## A Further Run\n", "\n## ")

    def test_the_key_of_the_review_keeps_the_answer_that_is_there(self):
        self.assertIn(REVIEW_ALREADY_ANSWERED, self.further)
        self.assertIn("A further run of `/soliton:setup` offers to take it out, and `REVIEW_BEFORE_PUSH` keeps your answer",
                      read(os.path.join(PLUGIN, "README.md")))

    def test_the_two_servers_have_the_versions_of_forge(self):
        """1.84.1 C1. Forge starts the browser server through a script of its own, Soliton names it in `.mcp.json`."""
        text = whole()
        forge = json.loads(read(forge_file(".mcp.json")))["mcpServers"]["context7"]["args"][-1]
        [browser] = re.findall(r"^exec npx .* (chrome-devtools-mcp@[\d.]+) ", read(forge_file("scripts/chrome-devtools-mcp.sh")), re.M)
        self.assertRegex(forge, r"^@upstash/context7-mcp@\d+\.\d+\.\d+$")
        self.assertEqual(re.findall(r'"args": \["-y", "([^"]+)"', text), [browser, forge])
        self.assertEqual(text.count("@latest"), 1)  # what a further run looks for

    def test_the_servers_it_names_are_those_that_setup_adds(self):
        settings = json.loads(read(os.path.join(PLUGIN, "templates", "settings.project.json")))
        self.assertNotIn("enableAllProjectMcpServers", settings)
        added = re.findall(r'^ *"([a-z0-9-]+)": \{(?: |\n) *"command": "npx"', whole(), re.M)
        self.assertEqual(sorted(added), sorted(settings["enabledMcpjsonServers"]))
        for name in added:
            self.assertIn(f"`{name}`", self.further)


class FirstChecksTest(unittest.TestCase):
    """019-5, points c and k: the two commands of the first checks, run as they stand in the skill."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = self.project = os.path.join(folder.name, "project")
        self.repository(self.top)

    def repository(self, path, branch="main"):
        os.makedirs(path)
        self.git("init", "-q", "-b", branch, at=path)

    def git(self, *args, at=None):
        subprocess.run(["git", "-C", at or self.top, "-c", "commit.gpgsign=false", "-c", "user.email=test@example.invalid",
                        "-c", "user.name=test", *args], check=True, capture_output=True)

    def write(self, path, text="x\n"):
        path = os.path.join(self.project, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def commit(self, at=None):
        self.git("add", "-A", at=at)
        self.git("commit", "-q", "--allow-empty", "-m", "x", at=at)

    def run_command(self, pattern):
        [command] = re.findall(pattern, read(os.path.join(PLUGIN, SKILL)))
        done = subprocess.run(["bash", "-c", command], cwd=self.project, capture_output=True, text=True)
        self.assertEqual(done.stderr, "")
        return done.stdout.splitlines()

    def branches(self):
        return self.run_command(r"(\[ -e \.claude/soliton \] .*)\n")

    def set_up_on(self, branch):
        """Setup lies on `branch`; afterwards `main` is checked out, without it."""
        self.commit()
        self.git("checkout", "-q", "-b", branch)
        self.write(".claude/soliton/setup-complete")
        self.commit()
        self.git("checkout", "-q", "main")

    def test_a_branch_that_has_soliton_is_named(self):
        self.set_up_on("chore/soliton")
        self.git("branch", "other")
        self.assertEqual(self.branches(), ["chore/soliton"])
        self.git("checkout", "-q", "chore/soliton")
        self.assertEqual(self.branches(), [], "the branch that is checked out has it")

    def test_a_branch_that_is_only_on_the_remote(self):
        self.set_up_on("chore/soliton")
        self.project = os.path.join(os.path.dirname(self.top), "clone")
        self.git("clone", "-q", self.top, self.project)
        self.assertEqual(self.branches(), ["origin/chore/soliton"])
        self.project = self.top
        self.git("checkout", "-q", "chore/soliton")
        self.project = os.path.join(os.path.dirname(self.top), "clone-of-it")
        self.git("clone", "-q", self.top, self.project)
        self.git("checkout", "-q", "-b", "main", "origin/main", at=self.project)
        self.git("branch", "-q", "-D", "chore/soliton", at=self.project)
        self.assertEqual(self.branches(), ["origin/chore/soliton"], "origin/HEAD is no branch")

    def test_nothing_is_said_without_such_a_branch(self):
        self.assertEqual(self.branches(), [], "no commit")
        self.write("README.md")
        self.commit()
        self.git("branch", "other")
        self.assertEqual(self.branches(), [])
        self.write(".gitignore", ".claude/soliton/\n")
        self.write(".claude/soliton/setup-complete")
        self.commit()
        self.assertEqual(self.branches(), [], "git ignores the folder, and it is here")
        os.remove(os.path.join(self.project, ".claude/soliton/setup-complete"))
        os.rmdir(os.path.join(self.project, ".claude/soliton"))
        self.assertEqual(self.branches(), [], "git ignores the folder: no branch has it")

    def test_nothing_is_said_where_git_ignores_the_folder_although_a_branch_has_it(self):
        self.set_up_on("chore/soliton")
        self.write(".gitignore", ".claude/soliton/\n")
        self.assertEqual(self.branches(), [])

    def test_the_look_comes_before_the_stop_for_a_project_of_forge(self):
        """On the branch of a project that moved away from Forge elsewhere, both hold."""
        text = read(os.path.join(PLUGIN, SKILL))
        self.assertLess(text.index("2. No other branch has Soliton already."), text.index("3. There is no `.claude/template-version`."))

    def test_outside_a_repository(self):
        self.project = os.path.join(os.path.dirname(self.top), "plain")
        os.makedirs(self.project)
        self.assertEqual(self.branches(), [])

    def test_a_workspace_is_asked_and_not_its_inner_repository(self):
        inner = os.path.join(self.top, "app")
        self.write(".gitignore", "app/\n")
        self.repository(inner)
        self.project = inner
        self.write(".claude/soliton/setup-complete")
        self.commit(at=inner)
        self.project = self.top
        self.commit()
        self.assertEqual(self.branches(), [])
        self.set_up_on("chore/soliton")
        self.assertEqual(self.branches(), ["chore/soliton"])

    def test_a_project_below_the_top_of_its_repository(self):
        self.project = os.path.join(self.top, "part")
        self.write("README.md")
        self.set_up_on("chore/soliton")
        self.assertEqual(self.branches(), ["chore/soliton"])
        self.project = self.top
        self.assertEqual(self.branches(), [], "it is the part that has it")

    def test_what_refers_to_forges_folders_is_found_and_forges_own_folders_are_not(self):
        for path in ("scripts/forge/gate.sh", ".claude/hooks/forge/a.py", ".claude/commands/frg/a.md", ".claude/commands/_a.md",
                     "specs/001-a/spec.md", ".claude/agents/own.md", "tests/check.sh", ".github/ci.yml"):
            self.write(path, "sh scripts/forge/gate.sh\n")
        self.write("tests/a.py", 'os.path.join("scripts", "forge", "gate.sh")\n')
        self.write("src/a.js")
        self.commit()
        self.write("tests/b.py", "from scripts.forge import gate\n")
        found = self.run_command(r"run `(git grep [^`]+)`")
        self.assertEqual(found, [".claude/agents/own.md", ".github/ci.yml", "tests/a.py", "tests/b.py", "tests/check.sh"])


class AgentsMdTest(unittest.TestCase):
    """SW26: the script runs when it can know the inner repository of a wrapper."""

    def test_the_line_for_the_inner_repository_is_named_only_with_the_project_config(self):
        text = whole()
        self.assertLess(text.index("\n### 3.8: "), text.index("\n### 3.8.1: "))
        self.assertIn("agents-md.py", section(text, "### 3.8.1: ", "### 3.9: "))
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "inner"))
            os.mkdir(os.path.join(root, ".claude"))
            for folder in (root, os.path.join(root, "inner")):
                subprocess.run(["git", "init", "-q", folder], check=True)
            for name, text in ((".gitignore", "inner/\n"), ("inner/AGENTS.md", "a rule\n"), ("CLAUDE.md", "# x\n")):
                with open(os.path.join(root, name), "w", encoding="utf-8") as handle:
                    handle.write(text)

            def printed():
                return subprocess.run(["python3", os.path.join(PLUGIN, "scripts", "agents-md.py")], cwd=root, capture_output=True,
                                      text=True, check=True).stdout

            self.assertNotIn("@inner", printed())
            with open(os.path.join(root, ".claude", "project-config.json"), "w", encoding="utf-8") as handle:
                handle.write('{"SOURCE_ROOT": "inner"}')
            self.assertEqual(printed(), "inner/AGENTS.md -> CLAUDE.md: @inner/AGENTS.md\n")

    def test_a_project_below_the_top_of_its_repository_is_read_before_the_mark_is_there(self):
        """On a first run there is no `.claude/soliton/` yet, and without `--root` the top of the repository is taken."""
        [command] = re.findall(r'`python3 "[^"`]*/scripts/agents-md\.py"([^`]*)`', whole())
        with tempfile.TemporaryDirectory() as top:
            subprocess.run(["git", "init", "-q", top], check=True)
            app = os.path.join(top, "app")
            os.mkdir(app)
            os.mkdir(os.path.join(app, ".claude"))
            for name, text in (("CLAUDE.md", "# x\n"), ("AGENTS.md", "# x\n"), (".claude/project-config.json", '{"SOURCE_ROOT": "."}\n')):
                with open(os.path.join(app, name), "w", encoding="utf-8") as handle:
                    handle.write(text)
            printed = subprocess.run(["python3", os.path.join(PLUGIN, "scripts", "agents-md.py"), *command.split()], cwd=app,
                                     capture_output=True, text=True, check=True).stdout
        self.assertEqual(printed, "AGENTS.md -> CLAUDE.md: @AGENTS.md\n")


class NameTest(unittest.TestCase):
    def test_forges_name_of_the_skill_is_nowhere_in_the_plugin(self):
        """The maintainer calls it setup (plans/003-first-skills.md, P4)."""
        self.assertEqual([path for path, text in plugin_files() if "setup-wizard" in text], [])
        self.assertFalse(exists("skills/setup-wizard"))

    def test_the_rules_of_the_port_give_the_new_name(self):
        for forge, soliton in (("`/frg:setup-wizard`", "`/soliton:setup`"), ("the skill frg:setup-wizard", "the skill soliton:setup"),
                               ("frg/setup-wizard.md", "/soliton:setup"),
                               (".claude/commands/frg/setup-wizard.md", "<PLUGIN>/skills/setup/SKILL.md")):
            with self.subTest(forge):
                self.assertEqual(port(forge, "lib/_a.md"), soliton)

    def test_every_stop_for_a_project_without_soliton_names_setup(self):
        """MS1."""
        stop = "This project is not set up for Soliton: there is no `.claude/soliton/`."
        stops = [(path, text.split(stop, 1)[1]) for path, text in plugin_files() if stop in text]
        self.assertGreaterEqual(len(stops), 3)
        for path, after in stops:
            with self.subTest(path):
                self.assertTrue(after.startswith(" Run `/soliton:setup` first, then "), after[:80])


if __name__ == "__main__":
    unittest.main()
