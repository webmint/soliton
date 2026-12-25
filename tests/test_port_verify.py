"""The skill verify and the agent ac-verifier are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with
the departures of plans/008-review-verify-finalize.md, sections 5 and 7, and the clause that
plans/012-checks-through-gate.md asks for (GA8), and the changes of plans/017-forge-1.81.md, section 7 (H, VF2, VF3, VF5 at their
new places; P9; VF6), listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import GATE, MODELS, PLUGIN, Departure, check, forge_file, port, read
from tests.test_port_finalize import P4, step_6
from tests.test_port_implement import RULES_LINE
from tests.test_port_review import head, layer

SKILL, REVIEW = "skills/verify/SKILL.md", "skills/review/SKILL.md"
VERIFIER = "agents/ac-verifier.md"
VERIFIERS_TEMPLATE = ".claude/templates/agents/ac-verifier.template.md"
STEPS = (1, 2, 3, 5)
# What `review` does by hand decides nothing in `verify`: Forge 1.81.1 leaves such a step to the report's findings.
BY_HAND = " `not checked`: read the added comments by hand and say so."


def steps_of_4_6():
    """The steps of `review` 4.6 that `verify` runs again, as the skill `review` has them, without the work by hand."""
    text = port(read(forge_file(".claude/commands/frg/review.md")), REVIEW,
                [Departure("P4", "Forge's records are not there", P4)])
    phase = text.split("\n## PHASE 4.6: ", 1)[1].split("\n## ", 1)[0]
    steps = dict(re.findall(r"^(\d)\. (\*\*.*)$", phase, re.M))
    if sorted(steps) != list("12345") or not steps["5"].endswith(BY_HAND):
        raise AssertionError("Phase 4.6 of review has another form")
    steps["5"] = steps["5"].removesuffix(BY_HAND)
    return [f"step {n}, {steps[str(n)]}" for n in STEPS]


VERIFY = [
    Departure("H", "## PHASE 0: Long Checks First\n", f"{head('verify')}## PHASE 0: Long Checks First\n"),
    Departure("REF", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"'),
    Departure("REF", '`CLAUDE.md` → "Talking to the User"', '`_session-rules.md` → "Talking to the User"'),
    Departure("VF1", "The changed files: `/soliton:review` Phase 1 step 6 (its `<base>` and exclusions; in the Source Root in "
                     "wrapper mode)",
              f"The changed files, as `/soliton:review` finds them: {step_6()}"),
    Departure("VF2", "re-run the four commands of 4.6 (steps 1, 2, 3, 5) with its `<base>`, also with `same`",
              "re-run the four commands of 4.6 (steps 1, 2, 3, 5), which stand below, with the `<base>` of Phase 1 step 6, also with "
              "`same`"),
    # Read as a file: this session has not loaded the skill `review`.
    Departure("P9, VF6", "give it to the **code-reviewer** as an open claim (`/soliton:review` → \"Open claims\";",
              f"give it to the **`soliton:code-reviewer`**{layer('code-review')}, as an open claim "
              "(`${CLAUDE_PLUGIN_ROOT}/skills/review/SKILL.md` → \"Open claims\";"),
    Departure("VF2", "Follow-ups are not issues.\n",
              "Follow-ups are not issues.\n" + "".join(f"     - {step}\n" for step in steps_of_4_6())),
    Departure("VF5", "Start it and run `/soliton:verify` again",
              "Start Chrome with `--remote-debugging-port=9222` and a `--user-data-dir` of its own (another port: "
              "`CHROME_DEBUG_PORT`, set before Claude Code starts) and run `/soliton:verify` again"),
    Departure("VF3", "No `.claude/agents/ac-verifier.md`: code-reading mode (3.3-fallback). Otherwise launch the "
                     "**ac-verifier** agent with:",
              "Launch the **`soliton:ac-verifier`** agent with:"),
    Departure("VF4", "If AC verification is off, the agent doesn't exist, or MCP probe failed",
              "If AC verification is off, or MCP probe failed"),
]

AC_VERIFIER = [
    Departure("AV1", "model: {{MODEL_VERIFY}}\n", f"model: {MODELS['verify']}\n"),
    Departure("AV2", "engineer for {{FRAMEWORK}} applications built with {{LANGUAGE}}.",
              "engineer for applications built with the project's framework and language (`CLAUDE.md` → \"Project Overview\")."),
    Departure("GA8", '(e.g. `--grep "AC-3 \\[spec-007\\]"`, `-t`, `-k`).\n',
              '(e.g. `--grep "AC-3 \\[spec-007\\]"`, `-t`, `-k`); a check you run (type check, lint, tests) goes through '
              f"{GATE}\n"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/verify.md", SKILL, VERIFY)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        for skill in (SKILL, "skills/implement/SKILL.md"):
            self.assertEqual([line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                              if line.startswith("The general rules of Soliton hold")], [RULES_LINE], skill)

    def test_the_changed_files_and_the_steps_are_those_of_review(self):
        """The copies: Forge's text after the replacements, and the skill `review` as it is."""
        review = read(os.path.join(PLUGIN, REVIEW))
        self.assertIn(f"\n6. The changed files, as `/soliton:review` finds them: {step_6()}\n", self.text)
        self.assertIn(f"\n6. {step_6()}\n", review)
        for step in steps_of_4_6():
            with self.subTest(step[:30]):
                number, text = re.match(r"step (\d), (.*)$", step).groups()
                self.assertEqual(self.text.count(f"\n     - {step}\n"), 1)
                self.assertIn(f"\n{number}. {text}{BY_HAND if number == '5' else ''}\n", review)

    def test_what_it_reads_in_review_is_there_and_needs_no_path_of_the_plugin(self):
        """`${CLAUDE_PLUGIN_ROOT}` is replaced when a skill is loaded, not when its file is read (P5)."""
        found = re.findall(r"^\*\*Open claims\*\*.*$", read(os.path.join(PLUGIN, REVIEW)), re.M)
        self.assertEqual(len(found), 1)
        self.assertNotIn("CLAUDE_PLUGIN_ROOT", found[0])

    def test_it_launches_the_agents_of_the_plugin(self):
        self.assertEqual(re.findall(r"\*\*`soliton:([a-z-]+)`\*\*", self.text), ["code-reviewer", "ac-verifier"])
        # Where the report names the agent, it launches nothing (plan 008, section 5, "What AG leaves alone").
        self.assertEqual(len(re.findall(r"(?<!soliton:)ac-verifier", self.text)), 4)
        self.assertNotIn("**ac-verifier**", self.text)


class VerifierTest(unittest.TestCase):
    maxDiff = None

    def test_the_verifier_is_forges(self):
        check(VERIFIERS_TEMPLATE, VERIFIER, AC_VERIFIER)

    def test_no_placeholder_is_left_and_tools_and_effort_are_forges(self):
        text = read(os.path.join(PLUGIN, VERIFIER))
        self.assertNotIn("{{", text)
        for field in ("tools", "effort"):
            line = re.compile(rf"^{field}: .*$", re.M)
            self.assertEqual(line.findall(text)[0], line.findall(read(forge_file(VERIFIERS_TEMPLATE)))[0])


if __name__ == "__main__":
    unittest.main()
