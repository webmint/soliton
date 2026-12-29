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
    Departure("P4", "from before 1.39.0", "from before Forge 1.39.0"),
    # Bridges of plans/018-forge-1.85.md, section 4.
    Departure("V10, until 018-4", 'its Request block states it, or after a split its `**This part**:` line does;',
              'its Request block states it, or in the report of an earlier split its `**This part**:` line does;'),
    Departure("V10, until 018-4", '2. **The directory has a `spec.md`**:',
              '2. **Divided** (a `**Scope**: divided` line in its spec or report; `${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → "Feature Size"): stop as that section says.\n3. **The directory has a `spec.md`**:'),
    Departure("V10, until 018-4", '\n3. **It has none**:',
              '\n4. **It has none**:'),
    Departure("V10, until 018-4", '\n4. **No directory, or no finished report**:',
              '\n5. **No directory, or no finished report**:'),
    Departure("V10, until 018-4", 'Its `**This part**:` field, after a split, is the part this spec covers.',
              'A `**This part**:` field (of an earlier split) names the part this spec covers.'),
    Departure("V10, until 018-4", 'once approved, `/soliton:fix` builds it, then `/soliton:review`, `/soliton:verify` and `/soliton:finalize` run as for any spec.',
              'once approved, `/soliton:light specs/<directory>` builds it.'),
    Departure("V10, until 018-4", 'makes it a feature spec, or a split.',
              'makes it a feature spec.'),
    Departure("V10, until 018-4", '(its `### 3.N` groups), in order.',
              '(its `### 3.N` groups). "Divide": as that section says; kept whole after that, go on with PHASE 4.5.'),
    Departure("V10, until 018-4", '(a change spec: `/soliton:fix`).',
              '(a change spec: `/soliton:light`).'),
    Departure("V10, until 018-4", '- after a Size Check split, each other request of the split as `/soliton:research "<request>"`.\n',
              ''),
    Departure("V10, until 018-4", '(a change spec: `/soliton:fix specs/<KEY|NNN>-*`).',
              '(a change spec: `/soliton:light specs/<directory>`).'),
]

REVIEWER, ON_OPUS = "agents/independent-reviewer.md", "agents/independent-reviewer-opus.md"
BODY = """
You are an independent reviewer: you did not make what you are asked to review, and you were not told how it was made. Your \
prompt holds the whole task: what to read, what to check it against, how to report and where. Follow it word for word. \
Change no file except the ones it tells you to write.

""" + AGENT_LINE + "\n"
OPUS_SENTENCE = " This one runs on Opus, for a session that itself runs Sonnet."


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

    def test_the_two_reviewers_differ_only_in_name_model_and_one_sentence(self):
        sonnet, opus = (read(os.path.join(PLUGIN, path)) for path in (REVIEWER, ON_OPUS))
        expected = sonnet
        for old, new in (("name: independent-reviewer\n", "name: independent-reviewer-opus\n"),
                         (f"model: {MODELS['verify']}\n", f"model: {MODELS['think']}\n"),
                         ('for that."\n', f'for that.{OPUS_SENTENCE}"\n')):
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

    def test_the_gate_names_both_reviewers(self):
        gate = read(os.path.join(PLUGIN, "lib", "_independent-gate.md"))
        for path in (REVIEWER, ON_OPUS):
            self.assertIn(f"`soliton:{os.path.basename(path)[:-len('.md')]}`", gate)


if __name__ == "__main__":
    unittest.main()
