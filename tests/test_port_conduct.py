"""The skill conduct is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/010-review-pr-conduct.md, section 5, listed here. The three agents that run a phase have
the text of Forge's `runner` since plans/018-forge-1.85.md (V4), three models, and the clause of
plans/012-checks-through-gate.md.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, GATE, MODELS, PLUGIN, Departure, check, read
from tests.test_port_implement import RULES_LINE
from tests.test_port_review import head

SKILL = "skills/conduct/SKILL.md"
ROOT = "${CLAUDE_PLUGIN_ROOT}"
THINK, DO, LIGHT = "`soliton:phase-runner-opus`", "`soliton:phase-runner`", "`soliton:phase-runner-haiku`"
CONDUCT = [
    Departure("H", "## PHASE 0: Preconditions\n", f"{head('conduct')}## PHASE 0: Preconditions\n"),
    Departure("REF", '`CLAUDE.md` → "Talking to the User"', '`_session-rules.md` → "Talking to the User"'),
    Departure("REF", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"'),
    Departure("P4", "Forge conductor mode, phase runner.", "Soliton conductor mode, phase runner."),
    Departure("P4", "$(git rev-parse --git-common-dir)/forge/nested-wait-guard.log",
              "$(git rev-parse --git-common-dir)/soliton/nested-wait-guard.log"),
    Departure("P4", "<git rev-parse --git-path forge>/wip-<dir>.md", "<git rev-parse --git-path soliton>/wip-<dir>.md"),
    Departure("CD1", "`PUSH_REMOTE` (missing = `origin`), `MODEL_THINK`, `MODEL_DO`, `MODEL_LIGHT` (missing = `haiku`).",
              "`PUSH_REMOTE` (missing = `origin`)."),
    Departure("CD2", "the five gate checklists should exist with `**Gate**: on`",
              "no project's part of a gate checklist (`.claude/soliton/checklists/<gate>.local.md`) should say "
              "`**Gate**: off`"),
    Departure("CD3", '(`_autonomous-mode.md` → "Self-Approval").\n',
              '(`_autonomous-mode.md` → "Self-Approval").\n'
              "2a. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two as "
              "well; otherwise STOP: \"This project has layers, but none for [the review | the tests | the review and the "
              "tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add what is "
              "missing, then run `/soliton:conduct` with the same arguments again.\"\n"),
    Departure("CD4", f"`.claude/settings.json` lists `{ROOT}/hooks/push-guard.py` and `{ROOT}/hooks/nested-wait-guard.py` "
                     "under `PreToolUse`; when either is missing, say so (an older install: run `update.sh`) and continue "
                     "only after the user confirms.",
              "they are hooks of this plugin, as the one that brings the general rules is. When the general rules did not "
              "reach this session by themselves, the plugin's hooks do not run: say so and continue only after the user "
              "confirms."),
    Departure("CD5", "| Phase | Command run by the runner | Model | Effort |\n",
              "| Phase | Command run by the runner | Runner | Effort |\n"),
    Departure("CD5", "`MODEL_DO` when each finding names its root cause or for a change spec, else `MODEL_THINK` |",
              f"{DO} when each finding names its root cause, else {THINK} |"),
    Departure("CD5", "| `MODEL_THINK` |", f"| {THINK} |", 6),
    Departure("CD5", "| `MODEL_DO` |", f"| {DO} |", 6),
    Departure("CD5", "| `MODEL_LIGHT` |", f"| {LIGHT} |"),
    Departure("CD5", "Every runner is a `general-purpose` subagent.", "Every runner is the subagent its row names."),
    Departure("CD5", "(a wave: on `MODEL_DO` too)", f"(a wave: as {DO} too)"),
    # Bridges of plans/018-forge-1.85.md, section 4; the two on a review that ran before the push stand there under "Merge".
    Departure("V10, until 018-4", '(`_approval.md` with the items it asks, `_source-repo.md` and `_review-after-pr.md` excepted)',
              '(`_approval.md` with the items it asks, `_task-forming.md`, `_source-repo.md`, `_review-after-pr.md` and `/soliton:decompose` excepted)'),
    Departure("V10, until 018-4", '(committed on the spec branch, before the closing), findings the user leaves,',
              '(committed on the spec branch, before the closing), what `/soliton:decompose` and `_task-forming.md` write, findings the user leaves,'),
    Departure("V10, until 018-4", 'bug files, or lines in words), a CI failure in words, or `specs/<KEY|NNN>-*` (a change spec) |',
              'bug files, or lines in words) or a CI failure in words |'),
    Departure("V10, until 018-4", "for `research` the default branch: it creates", "for `research` the default branch (after a light "
              "task its own): it creates"),
    Departure("V10, until 018-4", '- A change spec runs specify, fix, review, verify, closing.\n',
              '- A change spec: built: review, verify, closing; else the user runs `/soliton:light specs/<directory>`.\n'),
    Departure("V10, until 018-4", '- **`follow-ups:`**: tell the user',
              '- **`next: /soliton:decompose …`** (`scope`): run it here. Parts not accepted: go on with the phase that would have followed. Accepted, or `blocked (divided: <file>)`: `${CLAUDE_PLUGIN_ROOT}/skills/decompose/SKILL.md` → "Under the Conductor".\n- **`follow-ups:`**: tell the user'),
    Departure("V10, until 018-4", 'the next `ROADMAP_FILE` item, in order, whose dependencies',
              'the next `ROADMAP_FILE` item, in order (a `divided:` one: its parts), whose dependencies'),
    Departure("V10, until 018-4", '- **The independent review** (`_review-after-pr.md`, read then). Wrapper mode or `MERGE_MODE` `local`, `REVIEW_BEFORE_PUSH` not `off`: after the closing runner, before the lines below. Standalone `pr`, `REVIEW_PR_AFTER_OPEN` not `off`: after **pr-open**.\n',
              '- **Independent review**: after the closing runner, before the lines below (`_review-after-pr.md`, read then, also when a key is `off`).\n'),
    Departure("V10, until 018-4", '`DELIVERY_GATES` not `all` and `Clean: yes`: do not ask,',
              '`DELIVERY_GATES` not `all`, `Clean: yes` and each finding of that review fixed or left by the user: do not ask,'),
    Departure("V10, until 018-4", '- A red check waits for a review that still runs and for its findings question;',
              '- A red check waits for a review that runs after the opening and for its question;'),
    Departure("V10, until 018-4", 'hooks/context-guard.py" --report`; above ~250k tokens, act as on the stop message.',
              'hooks/context-guard.py" --report`; from its `phase boundary` on, act as on the stop message.'),
    Departure("P2", ".claude/commands/frg/<specify|plan>.md", f"{ROOT}/skills/<specify|plan>/SKILL.md"),
]

RUNNERS = {"phase-runner-opus": "think", "phase-runner": "do", "phase-runner-haiku": "light"}


def runner(name, tier):
    """V4 of plans/018-forge-1.85.md: Forge's one agent in S's three, with their names, their models and what plan 012
    gave them. No tools and no effort: they have all tools, and the conductor passes the effort."""
    return [
        Departure("P2", "# Forge-owned: update.sh replaces this file\n", ""),
        Departure("V4", "name: runner\n", f"name: {name}\n"),
        Departure("P4", "Runs one whole Forge command or phase from start to end",
                  "Runs one whole Soliton skill or phase from start to end"),
        Departure("P4", "when the user asks for a whole command to run in a subagent. Not for a single edit, search or review.\n",
                  "when the user asks for a whole skill to run in a subagent. Not for a single edit, search or review.\n"
                  f"model: {MODELS[tier]}\n"),
        Departure("P4", "You run the Forge command or phase that", "You run the Soliton skill or phase that"),
        # No agent of the plugin can be missing.
        Departure("AG", "in their place, unless the command has you do it because that agent is missing.", "in their place."),
        Departure("GA8", "with only what you checked.\n",
                  "with only what you checked.\n"
                  f"- **A check you run** (type check, lint, build, tests) goes through {GATE}.\n\n{AGENT_LINE}\n"),
    ]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/conduct.md", SKILL, CONDUCT)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        self.assertEqual([line for line in self.text.splitlines() if line.startswith("The general rules of Soliton hold")],
                         [RULES_LINE])

    def test_the_stop_for_a_missing_layer_is_the_one_of_review(self):
        def stop(name):
            found = re.findall(r"^\d+a?\. (When `\.claude/soliton/agents/` holds .*? with the same arguments again\.\")$",
                               read(os.path.join(PLUGIN, f"skills/{name}/SKILL.md")), re.M)
            self.assertEqual(len(found), 1, name)
            return found[0].replace(f"/soliton:{name}`", "/soliton:<name>`")
        self.assertEqual(stop("conduct"), stop("review"))

    def test_only_the_user_starts_it(self):
        """P3. `_session-state.md` says how a session gets it back after a compaction."""
        self.assertIn("\ndisable-model-invocation: true\n", self.text.split("\n---\n", 1)[0] + "\n")

    def test_every_phase_has_one_of_the_three_runners(self):
        rows = re.findall(r"^\| ([a-z-]+) \| .* \| ([^|]*) \| [a-z /]+ \|$", self.text, re.M)
        self.assertEqual(len(rows), 14)
        for phase, runner in rows:
            named = re.findall(r"`soliton:([a-z-]+)`", runner)
            self.assertEqual((len(named), set(named) - set(RUNNERS)), (2 if phase == "fix" else 1, set()), phase)
        self.assertEqual({name for _phase, runner in rows for name in re.findall(r"`soliton:([a-z-]+)`", runner)},
                         set(RUNNERS))

    def test_the_first_line_of_a_runners_prompt_is_the_one_that_the_mode_looks_for(self):
        self.assertIn("\n```\nSoliton conductor mode, phase runner. Phase: ", self.text)
        self.assertIn("its prompt starts with `Soliton conductor mode,`",
                      read(os.path.join(PLUGIN, "lib", "_autonomous-mode.md")))


class RunnersTest(unittest.TestCase):
    maxDiff = None

    def test_the_three_have_the_text_of_forges_runner_and_the_models_of_their_tiers(self):
        for name, tier in RUNNERS.items():
            with self.subTest(name):
                check(".claude/agents/runner.md", f"agents/{name}.md", runner(name, tier))


if __name__ == "__main__":
    unittest.main()
