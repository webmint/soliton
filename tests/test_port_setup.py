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
further run offers with the answer that the project has already (U9).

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
    keys = re.findall(r'^  "(?:DELIVERY_[A-Z]+|MERGE_MODE|REVIEW_PR_AFTER_OPEN|REVIEW_BEFORE_PUSH)": ".*",\n', read(forge_file(SOURCE)), re.M)
    if len(keys) != 5:
        raise AssertionError(f"Forge's example has {len(keys)} delivery keys, not 5")
    return "".join(keys) + ('  "ROADMAP_FILE": "",\n  "PUSH_REMOTE": "origin",\n'
                            '  "PUSH_BRANCH_PREFIXES": "spec/ fix/ refactor/ chore/",\n')


# What MT7 and MT8 of plan 011 replaced, as plan 009 has it; a bridge of plan 018 stands in their place.
WINDOW_OF_009 = block("009-setup.md", "### Section by section", "\nSW7, for").splitlines(True)[-1]
WINDOW_IN_SETTINGS_OF_009 = block("009-setup.md", "### Section by section", "\nThe window in SW18:\n").rstrip("\n")
CONTEXT_LIMIT = ("**Context limit**: not asked. A `SOLITON_CONTEXT_*` value already there sta"
                 "ys. Only a 200k model needs one: `SOLITON_CONTEXT_WINDOW` `200000`.")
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
# U9 of plan 017, section 7: what a further run offers; `conduct` takes a missing key as `on`, as in Forge.
REVIEW_ALREADY_ANSWERED = (
    "When `REVIEW_BEFORE_PUSH` is missing and `REVIEW_PR_AFTER_OPEN` is there, offer it with the value of that key, not with "
    "`on`: the user has said already whether an independent review of each feature is worth its price;")
PIECES = [
    Kept(1, 4,
         Departure("SW1", "for AIDevTeamForge.", "for Soliton."),
         Departure("SW1", "and generate all configuration files.", "and write the project's own part."),
         Departure("P8", "generated text this file names", "generated text this skill names")),
    New("SW2", "\nSW2, after", text=f"{SKILL_LINE}\n\n", departures=[
        Departure("ST11", "(in it, set `auditGate` to `{}` and remove every command", "(in it, remove every command"),
        Departure("MT6; V10, until 018-3", " (no `SOLITON_CONTEXT_WINDOW` there: 200k)", ""),
        Departure("U3", "that STEP 3 writes and that is missing;\n",
                  "that STEP 3 writes and that is missing, but never `promptCacheTtl` or `PROMPT_CACHE_1H`: the next point "
                  "decides on them;\n"),
        # An invention, approved by the maintainer.
        Departure("U9", "the next point decides on them;\n", f"the next point decides on them. {REVIEW_ALREADY_ANSWERED}\n"),
        Departure("U3", "- a question of STEP 2 that no earlier run asked;\n",
                  "- a question of STEP 2 that no earlier run asked. The one on the prompt cache (Question 7) is asked when "
                  "its commands find no cache name and `.claude/project-config.json` has no key `PROMPT_CACHE_1H`; otherwise "
                  "it is answered;\n")]),
    Kept(5, 57, Departure("SW3", "When generating agents, use", "When writing layers, use")),
    Kept(58, 200,
         Departure("ST1", "(scan a few source files):", "(count over all source files):"),
         Departure("ST1", "→ Either/Result pattern (purify-ts, fp-ts, neverthrow)",
                   "→ Either/Result pattern. Follow the import: purify-ts, fp-ts or neverthrow only when it leads there; when "
                   "it leads to a file of the project, name that file and only the methods it defines"),
         Departure("ST1", "- Either/Result monads (purify-ts, fp-ts, neverthrow)",
                   "- Either/Result monads (purify-ts, fp-ts, neverthrow, or the project's own class)"),
         Departure("ST2", "- `Cargo.toml` → Rust project\n", "- `Cargo.toml` → Rust project\n\n" + checked("ST2"))),
    Gone(201, 214, "the question on the tiers comes back in SW7 with MT1, for the agents that Soliton has and with the effort"),
    New("SW7", "\nSW7, for", departures=[
        Departure("MT1; V10, until 018-3", WINDOW_OF_009, later("\nMT1, with")),
        Departure("MT11", "| architect, security reviewer |", "| architect, security reviewer, API designer |"),
        Departure("MT11", "| engineer, runtime debugger, performance analyst |",
                  "| engineer, runtime debugger, performance analyst, design auditor |"),
        Departure("ST3", "| `backend` |\n", "| `backend` |\n| Code with neither user interface nor server: a library, or packages of "
                  "a monorepo for domain, use cases, state, utilities | `core` |\n"),
        Departure("ST3", " A library, or a core without a backend framework, has no preset: say so here.", "")]),
    # A bridge of plans/018-forge-1.85.md, section 4, until 018-3: Forge's 1.85.0 asks for no window any more.
    Kept(215, 215,
         Departure("V10, until 018-3", "Then ask both in one call (", "Then ask ("),
         Departure("U3", "(recorded in `settings.json`, step 3.3):",
                   "(recorded in `settings.json`, step 3.3; a No in `project-config.json`, step 3.8):")),
    Gone(216, 216, "V10: the context window is not asked"),
    Kept(217, 223,
         Departure("U3", "- \"Keep the main session's prompt cache",
                   "- Unless `.claude/project-config.json` has the key `PROMPT_CACHE_1H`, an earlier No: \"Keep the main "
                   "session's prompt cache"),
         Departure("U3", "do not ask, change nothing.", "do not ask, change nothing, record nothing.")),
    Kept(224, 257,
         Departure("H1", "Add the chrome-devtools MCP server to `.mcp.json`:", "Step 3.10 (in `write.md`) adds this server to "
                   "`.mcp.json`:"),
         Departure("H1", '  "command": "./scripts/chrome-devtools-mcp.sh",\n  "args": []\n',
                   '  "command": "npx",\n  "args": ["-y", "chrome-devtools-mcp@latest", "--browserUrl", '
                   '"http://127.0.0.1:${CHROME_DEBUG_PORT:-9222}"]\n'),
         Departure("H1", "it would be useless for these projects.\n",
                   "it would be useless for these projects. When you add it, say: the server finds a Chrome that was started "
                   "with `--remote-debugging-port=9222` and a `--user-data-dir` of its own; another port goes into the "
                   "environment variable `CHROME_DEBUG_PORT`.\n")),
    Kept(258, 271,
         Departure("V10, until 018-3", "name a task or a ticket and the session runs the whole spec cycle (`/soliton:conduct`, one "
                                       "subagent per phase), research first.",
                   "the full path (on request, and for a roadmap) runs by itself (`/soliton:conduct`, one subagent per phase)."),
         Departure("V10, until 018-3", "you run each command by hand; every command stops at",
                   "you run each command of the full path by hand; each stops at")),
    Kept(272, 292),
    Cut("Read `${CLAUDE_PLUGIN_ROOT}/skills/setup/write.md` whole now, before you write anything, and on a further run "
        "before you say that there is nothing to offer, and follow it: STEP 3 writes the project's part, STEP 4 the mark of a "
        "finished setup and the summary.\n"),
    Kept(293, 294, Departure("SW11", "Generate Configuration Files", "Write the Project's Part")),
    Gone(295, 296, "what is written, and what happens to a file that is there, says S30"),
    New("S30", "\nS30:", departures=[
        Departure("ST4", FIRST_POINTS_OF_009, checked("ST4")),
        # Two corrections of its wording by the review of 013-2.
        Departure("ST4", "what of the preset you left out (3.2)", "what of the preset you left out or changed (3.2)"),
        Departure("ST4", "that no layer covers:", "that no layer and no agent of the project's own covers:"),
        Departure("H10", "and for one that is there name it;\n",
                  "and for one that is there name it;\n- each agent of the project's own named `architect`, "
                  "`performance-analyst`, `api-designer` or `design-auditor`: it keeps its work, and Soliton's agent of that "
                  "name is not written into `CLAUDE.md` (3.1); when `CLAUDE.md` names Soliton's already, say that the tasks "
                  "go to that one until the user removes the line;\n"),
        Departure("U4", "start without a question: [their names].\n",
                  "start without a question: [their names]; and the answer on the prompt cache, when it was asked: on Yes "
                  "`\"promptCacheTtl\": \"1h\"` in `.claude/settings.json`, on No, also a No that is only the default taken, "
                  "`\"PROMPT_CACHE_1H\": \"off\"` in `.claude/project-config.json`.\n")]),
    Kept(297, 336,
         Departure("SW12", ".claude/templates/CLAUDE.template.md", f"{ROOT}/templates/CLAUDE.project.md"),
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
    Gone(337, 352, "the template has no such placeholders; `_source-repo.md` and the general rules hold the wrapper's rules"),
    Kept(353, 356,
         Departure("SW15", "(in `project-config.json` and wherever they are substituted: `CLAUDE.md`, the agents' Project "
                           "Paths)", "(`CLAUDE.md`, the layers' Project Paths)")),
    New("S31", "\nS31, after"),
    Gone(357, 365, "no baseline: an update of the plugin merges nothing"),
    Gone(366, 405, "agents become layers; the conditions stand in SW7"),
    New("S32", "\nS32, up to", end="", departures=[Departure("ST6", PRESERVE_OF_009, checked("ST6"))]),
    Kept(406, 407, Departure("SW17", "never replace template content", "never replace preset content"),
         Departure("ST7", "patterns you discovered during detection", "patterns you discovered and counted during detection"),
         Departure("ST7", "never replace preset content", "never replace preset content but for the two exceptions above")),
    New("S32b", "\nS32, up to", n=2),
    Gone(408, 418, "models (P14), baselines"),
    Kept(419, 420),
    Gone(421, 424, "SW18: the template's path and the merge say S33; no per-edit check is anywhere to be missed"),
    New("S33", "\nS33 and S33b"),
    Kept(425, 434,
         Departure("SW18", "if the answer is **1M**, add `\"env\": { \"FORGE_CONTEXT_WINDOW\": \"1000000\" }` to "
                           "`settings.json` (merge into an existing `env` object).",
                   "write `\"env\": { \"SOLITON_CONTEXT_WINDOW\": \"400000\" }` for **1M** (Claude Code compacts such a "
                   "session by itself near 400K tokens) and `\"1000000\"` for **1M with `/autocompact 1M`** (merge into an "
                   "existing `env` object)."),
         # Forge's words, without `autoCompactWindow`, which the template gets with 018-3.
         Departure("MT8; V10, until 018-3", WINDOW_IN_SETTINGS_OF_009, CONTEXT_LIMIT),
         Departure("U3", "their calls rarely pause for five minutes.\n",
                   "their calls rarely pause for five minutes. On **No** write no cache key here; 3.8 records the answer.\n")),
    New("S33b", "\nS33 and S33b", n=2),
    Gone(435, 436, "the plugin registers its hooks itself"),
    Kept(437, 481,
         Departure("SW19", ".claude/templates/memory.template.md", f"{ROOT}/templates/MEMORY.project.md"),
         Departure("SW20", ".claude/templates/constitution.template.md", f"{ROOT}/templates/constitution.project.md")),
    Kept(482, 483),
    Gone(484, 533, "each key but seven repeated a value for the update that merged baselines"),
    New("S38", "\nS38:", departures=[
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
    Kept(534, 540),
    Gone(541, 542, "the same: the keys"),
    Kept(543, 544),
    Gone(545, 546, "the same: the keys, and those of H3"),
    Kept(547, 548),
    New("U3", text=NO_TO_THE_CACHE, end=""),
    Gone(549, 550, "the same: the values of the keys"),
    Kept(551, 554,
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
                           "of the validator set to `[]`, `{}` or `\"\"`.".replace("<scripts>", f"{ROOT}/scripts/"), "")),
    New("S310", "\nS310:", departures=[
        Departure("H1", "\"@upstash/context7-mcp@latest\"] }\n  ```\n",
                  "\"@upstash/context7-mcp@latest\"] }\n  ```\n"
                  "  When `AC_VERIFICATION` is `auto` or `browser-only`, also `chrome-devtools`, as it stands in Question 8.\n")]),
    Kept(555, 556,
         Departure("ST8", "and the greenfield token are intended).\n",
                   "and the greenfield token are intended). Existing project: run the Type Check Command once to its end. When the "
                   "command is wrong or misses a package, correct it and say so in the summary, but ask before you change a line "
                   "that was there before this run; errors in the code go into the summary with their first lines.\n")),
    Gone(557, 602, "the summary is written anew"),
    # SW25, a sentence for skills that a version does not have yet, went with `conduct`: every skill that a step names is there.
    New("S4", "\nS4:", end="", departures=[
        Departure("ST10", "adjust if needed, and commit them [", "adjust if needed, and commit them (the audit counts code "
                                                                  "older than that commit as old) ["),
        Departure("H2", "4. Run /soliton:constitute to generate your project's constitution\n",
                  "4. Run /soliton:constitute to generate your project's constitution (the conductor will not start without it)\n"),
        Departure("H2", '6. Start working: /soliton:specify "your first feature"\n',
                  "6. Start working: Conductor mode: name your first task or ticket in a new session; Manual mode: "
                  '/soliton:specify "your first feature"\n'),
        Departure("1.77.0 C10; V10, until 018-3", "Conductor mode: name your first task or ticket in a new session; Manual mode: "
                  '/soliton:specify "your first feature"', "name your first task or ticket in a new session (it runs "
                  "/soliton:light)")]),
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
    "H2": ["DELIVERY_MODE", "DELIVERY_GATES", "MERGE_MODE", "REVIEW_PR_AFTER_OPEN", "REVIEW_BEFORE_PUSH", "ROADMAP_FILE",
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
        rows = re.findall(r"^\| \*\*(\w+)\*\* \| (\w+), `(\w+)` \| ([^|]+) \|", self.text, re.M)
        self.assertEqual([row[0] for row in rows], ["Think", "Do", "Verify"])
        readme = read(os.path.join(PLUGIN, "README.md"))
        names = {"test engineer": "qa-engineer", "acceptance-criteria verifier": "ac-verifier", "API designer": "api-designer"}
        for tier, family, effort, agents in rows:
            self.assertIn(f"\n| **{tier}** | {family}, `{effort}` | {agents} |\n", readme)
            named = [names.get(agent, agent.replace(" ", "-")) for agent in agents.split(", ")]
            both = f"MODEL_{tier.upper()}", f"EFFORT_{tier.upper()}"
            self.assertEqual(sorted(named), sorted(agent for agent, keys in hook.SETTINGS.items() if keys == both))
            for agent in named:
                if exists(f"agents/{agent}.md"):
                    with self.subTest(agent):
                        file = read(os.path.join(PLUGIN, "agents", f"{agent}.md"))
                        self.assertIn(f"\neffort: {effort}\n", file)
                        self.assertRegex(file, rf"\nmodel: claude-{family.lower()}-")

    def test_the_limits_of_the_context_guard_are_the_same_everywhere(self):
        """Setup, the general rules and the README; that the guard speaks at them: test_context_guard.py."""
        self.assertIn(CONTEXT_LIMIT, self.text)
        self.assertNotIn("SOLITON_CONTEXT_WARN", self.text)
        self.assertNotIn("Which context window", self.text)
        self.assertIn("At 187k tokens it asks you to wind down", read(os.path.join(PLUGIN, "lib", "_session-state.md")))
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


class ReviewBeforePushTest(unittest.TestCase):
    """U9 of plans/017-forge-1.81.md, section 7."""

    def test_a_further_run_offers_the_missing_key_with_the_answer_that_is_there(self):
        self.assertIn(REVIEW_ALREADY_ANSWERED, section(whole(), "## A Further Run\n", "\n## "))
        self.assertIn("a further run of `/soliton:setup` offers the missing key with the value that `REVIEW_PR_AFTER_OPEN` has",
                      read(os.path.join(PLUGIN, "README.md")))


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
