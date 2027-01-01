"""The skills review and security and the agent performance-analyst are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/008-review-verify-finalize.md, sections 5 and 7, and the
clause that plans/012-checks-through-gate.md asks for (GA7), and the changes of plans/017-forge-1.81.md, section 7 (RV1 is a
step 6a; P9), listed here. With plans/018-forge-1.85.md the phases of `review` stand in the step file _final-review.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import GATE, MODELS, PLUGIN, SKILL_LINE, Departure, check, forge_file, read
from tests.test_port_implement import RULES_LINE

REVIEW, SECURITY, FINAL = "skills/review/SKILL.md", "skills/security/SKILL.md", "lib/_final-review.md"
ANALYST = "agents/performance-analyst.md"
ANALYSTS_TEMPLATE = ".claude/templates/agents/performance-analyst.template.md"
SCALE = "Answer only the scale questions"


def head(name):
    """The three paragraphs that plan 006, section 5, gives every skill."""
    return ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
            f"Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:{name}` with the "
            f"same arguments again.\"\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n")


def layer(name):
    return f", with `Layer: {name}` as the first line of its prompt when the project has that layer"


REVIEW_DEPARTURES = [
    Departure("H", "## PHASE 1: Load Context\n", f"{head('review')}## PHASE 1: Load Context\n"),
    Departure("P4", "Forge's records are not there", "Soliton's records are not there"),
    Departure("RV1", "and a folder with such a name is the client's code)\n",
              "and a folder with such a name is the client's code)\n"
              "6a. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two as "
              "well; otherwise STOP: \"This project has layers, but none for [the review | the tests | the review and the "
              "tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add what is "
              "missing, then run `/soliton:review` with the same arguments again.\"\n"),
    Departure("V13", "(`**Type**: change`, built by `/soliton:fix` before 1.82.0)",
              "(`**Type**: change`, built by an earlier `/soliton:fix`)"),
    # 019-11: in a project in a subfolder Git names paths from the root of the repository.
    Departure("019-11", "git diff --name-only <base> -- . ':(exclude)specs'",
              "git diff --name-only --relative <base> -- . ':(exclude)specs'"),
]

# RV2 to RV7 and P9: with 018-2 the phases stand in a step file, which the light path runs too.
FINAL_REVIEW = [
    Departure("P9", "(the **qa-engineer** gets Phase 4's input 6", "(the **`soliton:qa-engineer`** gets Phase 4's input 6"),
    # No agent of the plugin can be missing.
    Departure("AG", " Where a phase says \"do it yourself\" for a missing agent, the light path launches `general-purpose` with "
                    "the same prompt: its session wrote the code.", ""),
    Departure("P9", "(the **code-reviewer** of 4.7, launched for them",
              f"(the **`soliton:code-reviewer`** of 4.7{layer('code-review')}, launched for them"),
    Departure("RV2", "If `.claude/agents/security-reviewer.md` exists, launch the **security-reviewer** agent",
              "Launch the **`soliton:security-reviewer`** agent"),
    Departure("RV2", "\n\nIf the agent doesn't exist, skip this phase and note in the report: _Skipped — no "
                     "security-reviewer agent configured._", ""),
    Departure("RV3", "If `.claude/agents/performance-analyst.md` exists, launch the **performance-analyst** agent",
              "Launch the **`soliton:performance-analyst`** agent"),
    Departure("RV3", "\n\nIf the agent doesn't exist, launch the **code-reviewer** agent instead, with the same five items "
                     f"and \"{SCALE}\"; its `### Performance` findings fill the report's \"Performance Review\", which "
                     "notes: _Covered by the code reviewer; no performance-analyst agent configured._ If neither agent "
                     "exists, skip this phase and note in the report: _Skipped — no performance-analyst or code-reviewer "
                     "agent configured._", ""),
    Departure("RV4", "If `.claude/agents/qa-engineer.md` exists, launch the **qa-engineer** agent.",
              f"Launch the **`soliton:qa-engineer`** agent{layer('testing')}."),
    Departure("RV4", "\n\nIf the agent doesn't exist, skip this phase and note in the report: _Skipped — no qa-engineer agent "
                     "configured._", ""),
    Departure("RV5", "the checklist `<PLUGIN>/checklists/test-lens.md`, when it exists and its `**Gate**:` line "
                     "does not say `off`: the agent reports every failed item by its id (otherwise note in the report: "
                     "_Skipped — test-lens checklist off or missing._)",
              "the checklist `<PLUGIN>/checklists/test-lens.md`, together with the project's part of it, "
              "`.claude/soliton/checklists/test-lens.local.md`, when that file exists; unless the project's part says "
              "`**Gate**: off`: the agent reports every failed item by its id (otherwise note in the report: _Skipped — "
              "test-lens checklist off._)"),
    Departure("RV6", "Launch the **code-reviewer** agent (or, when it does not exist, do it yourself and note in the report: "
                     "_Covered by the main session; no code-reviewer agent configured._) with:",
              f"Launch the **`soliton:code-reviewer`** agent{layer('code-review')}, with:"),
    Departure("RV7", "and, unless its `**Gate**:` line says `off`, the project's own items (origin neither `seed` nor `field`) "
                     "of `<PLUGIN>/checklists/task-review.md`, both pasted whole:",
              "and the project's own items of the task-review checklist (those with an id from 501 in "
              "`.claude/soliton/checklists/task-review.local.md`, unless its `**Gate**:` line says `off`), both pasted whole:"),
    # The folder without the slash that P2 looks for.
    Departure("P2", "Of `scripts/forge` run only what this prompt gives you", "Of Soliton's scripts run only what this prompt gives you"),
    Departure("RV6", "Launch the **code-reviewer** agent separately from PHASE 4.5 (or, when it does not exist, do it "
                     "yourself and note in the report: _Covered by the main session; no code-reviewer agent configured._), "
                     "with only the list",
              f"Launch the **`soliton:code-reviewer`** agent separately from PHASE 4.5{layer('code-review')}, with only the "
              "list"),
    Departure("RV6", "Launch the **code-reviewer** agent as `<PLUGIN>/lib/_code-review.md`",
              f"Launch the **`soliton:code-reviewer`** agent{layer('code-review')}, as `<PLUGIN>/lib/_code-review.md`"),
    Departure("RV7", "5 (of `task-review.md` the `seed` and `field` items; Phase 4 has the tests,",
              "5 (of `task-review.md` the plugin's part, without the items that the project's part takes out; Phase 4 has the "
              "tests,"),
]

SECURITY_DEPARTURES = [
    Departure("H", "## PHASE 1: Load Context\n", f"{head('security')}## PHASE 1: Load Context\n"),
    Departure("V1", 'the "Key Rules" of `.claude/rules/forge.md` on secrets', 'the "Key Rules" of `_session-rules.md` on secrets'),
    Departure("P4", "Forge's records are not there", "Soliton's records are not there"),
    Departure("SC1", "4. `.claude/agents/security-reviewer.md` must exist; otherwise stop: \"No security-reviewer agent "
                     "installed: run `/soliton:setup`.\"\n", ""),
    Departure("SC2", "**security-reviewer**", "**`soliton:security-reviewer`**"),
    Departure("SC2", " security-reviewer ", " `soliton:security-reviewer` ", 5),
]

ANALYST_DEPARTURES = [
    Departure("PA1", "model: {{MODEL_DO}}\n", f"model: {MODELS['do']}\n"),
    Departure("PA2", "specializing in {{FRAMEWORK}} application optimization.",
              "specializing in application optimization for the project's framework (`CLAUDE.md` → \"Project Overview\")."),
    Departure("PA3", "{{PROJECT_PATHS}}",
              "The project's source folders are in `CLAUDE.md` → \"Project Structure\", below the Source Root it names."),
    Departure("GA7", "the metrics tables only when you measured\n",
              "the metrics tables only when you measured. A check you run (type check, lint, tests) goes through "
              f"{GATE}\n"),
]


class SkillsTest(unittest.TestCase):
    maxDiff = None

    def test_review_is_forges_command(self):
        check(".claude/commands/frg/review.md", REVIEW, REVIEW_DEPARTURES)

    def test_the_final_review_is_forges(self):
        check(".claude/commands/_final-review.md", FINAL, FINAL_REVIEW)

    def test_security_is_forges_command(self):
        check(".claude/commands/frg/security.md", SECURITY, SECURITY_DEPARTURES)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        for skill in (REVIEW, SECURITY, "skills/implement/SKILL.md"):
            self.assertEqual([line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                              if line.startswith("The general rules of Soliton hold")], [RULES_LINE], skill)

    def test_the_head_is_the_one_of_specify(self):
        def paragraphs(name):
            text = read(os.path.join(PLUGIN, "skills", name, "SKILL.md"))
            start = text.index("When the project has no folder `.claude/soliton/`")
            return text[start:text.index("\n## ", start)].replace(f"/soliton:{name}", "/soliton:<name>")
        for name in ("review", "security"):
            self.assertEqual(paragraphs(name), paragraphs("specify"), name)

    def test_the_stop_for_a_missing_layer_is_the_one_of_fix(self):
        def stop(skill, name):
            found = re.findall(r"^\d+a?\. (When `\.claude/soliton/agents/` holds .*? with the same arguments again\.\")",
                               read(os.path.join(PLUGIN, skill)), re.M)
            self.assertEqual(len(found), 1, skill)
            return found[0].replace(f"/soliton:{name}", "/soliton:<name>")
        self.assertEqual(stop(REVIEW, "review"), stop("skills/fix/SKILL.md", "fix"))

    def test_every_agent_that_is_launched_is_one_of_the_plugin(self):
        for skill, agents in ((REVIEW, []), (SECURITY, ["security-reviewer"]),
                              (FINAL, [*["code-reviewer"] * 4, "performance-analyst", "qa-engineer", "qa-engineer", "security-reviewer"])):
            text = read(os.path.join(PLUGIN, skill))
            self.assertEqual(sorted(re.findall(r"\*\*`soliton:([a-z-]+)`\*\*", text)), agents, skill)
            self.assertEqual(re.findall(r"(?<!soliton:)\b(?:security-reviewer|performance-analyst|qa-engineer|code-reviewer)\b",
                                        text), [], skill)
            for agent in agents:
                self.assertTrue(os.path.isfile(os.path.join(PLUGIN, "agents", f"{agent}.md")), agent)


class AnalystTest(unittest.TestCase):
    maxDiff = None

    def test_the_analyst_is_forges(self):
        check(ANALYSTS_TEMPLATE, ANALYST, ANALYST_DEPARTURES)

    def test_no_placeholder_is_left_and_tools_and_effort_are_forges(self):
        text = read(os.path.join(PLUGIN, ANALYST))
        self.assertNotIn("{{", text)
        for field in ("tools", "effort"):
            line = re.compile(rf"^{field}: .*$", re.M)
            self.assertEqual(line.findall(text)[0], line.findall(read(forge_file(ANALYSTS_TEMPLATE)))[0])


if __name__ == "__main__":
    unittest.main()
