"""The skill verify and the agent ac-verifier are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with
the departures of plans/008-review-verify-finalize.md, sections 5 and 7, and the clause that
plans/012-checks-through-gate.md asks for (GA8), and the changes of plans/017-forge-1.81.md, section 7 (H, VF3, VF5 at their
new places; P9), listed here. VF2 is gone with 018-2: what `verify` takes from `review` stands in the step file
`_final-review.md` now, which every skill can read; VF6 names its path.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import GATE, MODELS, PLUGIN, Departure, check, forge_file, read
from tests.test_port_finalize import step_6
from tests.test_port_implement import RULES_LINE
from tests.test_port_review import head, layer

SKILL, REVIEW, FINAL = "skills/verify/SKILL.md", "skills/review/SKILL.md", "lib/_final-review.md"
VERIFIER = "agents/ac-verifier.md"
VERIFIERS_TEMPLATE = ".claude/templates/agents/ac-verifier.template.md"

VERIFY = [
    Departure("H", "## PHASE 0: Long Checks First\n", f"{head('verify')}## PHASE 0: Long Checks First\n"),
    Departure("VF1", "The changed files: `/soliton:review` Phase 1 step 6 (its `<base>` and exclusions; in the Source Root in "
                     "wrapper mode)",
              f"The changed files, as `/soliton:review` finds them: {step_6()}"),
    Departure("P9", "give it to the **code-reviewer** as an open claim (",
              f"give it to the **`soliton:code-reviewer`**{layer('code-review')}, as an open claim ("),
    Departure("VF5", "Start it and run `/soliton:verify` again",
              "Start Chrome with `--remote-debugging-port=9222` and a `--user-data-dir` of its own (another port: "
              "`CHROME_DEBUG_PORT`, set before Claude Code starts) and run `/soliton:verify` again"),
    # VF6 of plan 008 in the new place: a skill names a step file that it has not read yet by its path.
    Departure("VF6", 'as an open claim (`_final-review.md` → "Open claims";',
              'as an open claim (`${CLAUDE_PLUGIN_ROOT}/lib/_final-review.md` → "Open claims";'),
    Departure("VF6", "(`_final-review.md` 4.5–4.7): re-run",
              "(`${CLAUDE_PLUGIN_ROOT}/lib/_final-review.md` 4.5–4.7, read now): re-run"),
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

    def test_the_changed_files_are_those_of_review(self):
        """The copy: Forge's text after the replacements, and the skill `review` as it is."""
        self.assertIn(f"\n6. The changed files, as `/soliton:review` finds them: {step_6()}\n", self.text)
        self.assertIn(f"\n6. {step_6()}\n", read(os.path.join(PLUGIN, REVIEW)))

    def test_what_it_takes_from_the_final_review_is_there(self):
        final = read(os.path.join(PLUGIN, FINAL))
        self.assertIn("(`${CLAUDE_PLUGIN_ROOT}/lib/_final-review.md` 4.5–4.7, read now): re-run the four commands of 4.6 (steps 1, 2, 3, 5)", self.text)
        self.assertEqual(len(re.findall(r"^\*\*Open claims\*\*", final, re.M)), 1)
        steps = re.findall(r"^(\d)\. \*\*(\w+)", final.split("\n## PHASE 4.6: ", 1)[1].split("\n## ", 1)[0], re.M)
        self.assertEqual(steps, [("1", "Ratchets"), ("2", "Copies"), ("3", "Hubs"), ("4", "Placement"), ("5", "Comments")])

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
