"""The skill specify is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/006-research-specify.md, section 5 (S1 and one place of P4), listed here; and the two agents that review at a gate
(section 6), which are new and differ only in their model.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, MODELS, PLUGIN, SKILL_LINE, Departure, check, read
from tests.test_port_implement import RULES_LINE

SKILL = "skills/specify/SKILL.md"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:specify` with the "
              "same arguments again.\"")
AFTER_ARGUMENTS = ("- `$ARGUMENTS` — The feature directory `/soliton:research` saved, the path of its report, or the request it was "
                   "given. If empty, the directory of the current `spec/<directory>` branch.\n")
SPECIFY = [
    Departure("S1", AFTER_ARGUMENTS, f"{AFTER_ARGUMENTS}\n{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n"),
    Departure("019-4", "creating it from the current branch when it is missing.",
              "creating it from the current branch when it is missing; first, unless it is checked out already, the look of "
              "`/soliton:research` Phase 5 item 2, "
              "whether that commit holds Soliton."),
    Departure("P4", "from before 1.39.0", "from before Forge 1.39.0"),
    Departure("V13", "or in a report from before 1.82.0 its `**This part**:` line does;",
              "or in the report of an earlier split its `**This part**:` line does;"),
    Departure("V13", "A change spec (`**Type**: change`, from before 1.82.0) that is not built:",
              "A change spec (`**Type**: change`) that is not built:"),
    Departure("V13", "A `**This part**:` field (before 1.82.0) names", "A `**This part**:` field (of an earlier split) names"),
    # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
    Departure("SH", 'runner: its "Conductor Mode"). With the gate result, tell the user in words:\n',
              'runner: its "Conductor Mode"). The message that opens the approval and ends with the first item '
              'also holds, in words:\n'),
    # 019-11: in a project in a subfolder Git names paths from the root of the repository.
    Departure("019-11", 'git show <branch>:specs/',
              'git show <branch>:./specs/'),
]

REVIEWER, ON_OPUS = "agents/independent-reviewer.md", "agents/independent-reviewer-opus.md"
BODY = """
You are an independent reviewer: you did not make what you are asked to review, and you were not told how it was made. Your \
prompt holds the whole task: what to read, what to check it against, how to report and where. Follow it word for word. \
Change no file except the ones it tells you to write.

""" + AGENT_LINE + "\n"
# From 018-5 on `review-pr` launches the one on Opus too, for its bug pass and its verification.
ON_SONNET_SAYS = ("Compares a finished change that someone else made with the user's request, and sees neither the spec nor the plan. "
                  "Soliton's `verify` launches it with")
ON_OPUS_SAYS = ("Judges a finished change that someone else made from outside, and sees neither the spec nor the plan: compares it with "
                "the user's request, looks for bugs in it, or tries to refute what a review has found. Soliton's `verify` and `review-pr` launch it with")
OPUS_SENTENCE = " This one runs on Opus: `review-pr` always takes it, `verify` when its own session runs Sonnet."


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/specify.md", SKILL, SPECIFY)

    def test_the_head_is_the_one_of_research(self):
        def head(name):
            text = read(os.path.join(PLUGIN, "skills", name, "SKILL.md"))
            start = text.index("When the project has no folder `.claude/soliton/`")
            return text[start:text.index("\n## ", start)].replace(f"/soliton:{name}", "/soliton:<name>")
        self.assertEqual(head("specify"), head("research"))

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        def line(skill):
            found = [line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                     if line.startswith("The general rules of Soliton hold")]
            self.assertEqual(len(found), 1, skill)
            return found[0]
        self.assertEqual(line(SKILL), line("skills/implement/SKILL.md"))


class ReviewersTest(unittest.TestCase):
    maxDiff = None

    def test_the_two_reviewers_differ_only_in_name_model_and_description(self):
        sonnet, opus = (read(os.path.join(PLUGIN, path)) for path in (REVIEWER, ON_OPUS))
        expected = sonnet
        for old, new in (("name: independent-reviewer\n", "name: independent-reviewer-opus\n"),
                         (f"model: {MODELS['verify']}\n", f"model: {MODELS['think']}\n"),
                         (ON_SONNET_SAYS, ON_OPUS_SAYS), ('for that."\n', f'for that.{OPUS_SENTENCE}"\n')):
            self.assertEqual(expected.count(old), 1, old)
            expected = expected.replace(old, new)
        self.assertEqual(opus, expected)

    def test_a_reviewer_gets_every_tool_and_the_effort_of_the_session(self):
        """As Forge's general-purpose: no `tools` and no `effort` in the frontmatter."""
        for path in (REVIEWER, ON_OPUS):
            frontmatter = read(os.path.join(PLUGIN, path)).split("---\n")[1]
            self.assertEqual(re.findall(r"^([\w-]+):", frontmatter, re.M), ["name", "description", "model"], path)

    def test_the_body_is_the_plans(self):
        """It has no source in Forge, so it stands here."""
        self.assertEqual(read(os.path.join(PLUGIN, REVIEWER)).split("---\n", 2)[2], BODY)

    def test_who_launches_which_reviewer(self):
        """V8 of plans/018-forge-1.85.md: the spec-gate and the breakdown-gate have Forge's reviewer, the intent check the
        one that judges by the request alone."""
        gate, intent = (read(os.path.join(PLUGIN, "lib", name)) for name in ("_independent-gate.md", "_intent-check.md"))
        for text, named, other in ((gate, "spec-reviewer", "independent-reviewer"), (intent, "independent-reviewer", "spec-reviewer")):
            for ending in ("", "-opus"):
                self.assertIn(f"`soliton:{named}{ending}`", text)
                self.assertNotIn(f"`soliton:{other}{ending}`", text)
                self.assertTrue(os.path.isfile(os.path.join(PLUGIN, "agents", f"{named}{ending}.md")))


if __name__ == "__main__":
    unittest.main()
