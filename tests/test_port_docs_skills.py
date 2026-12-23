"""The skills onboard and refresh-docs are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the
departures of plans/009-setup.md, section 6 (ON1 to ON4, RD1 to RD5), listed here; the agent tech-writer-opus is the writer
of plans/005-fix.md on another model.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import MODELS, PLUGIN, SKILL_LINE, Departure, check, read
from tests.test_port_implement import RULES_LINE

ONBOARD, REFRESH = "skills/onboard/SKILL.md", "skills/refresh-docs/SKILL.md"
WRITER, WRITER_OPUS = "agents/tech-writer.md", "agents/tech-writer-opus.md"
BUDGET = 20000  # P8: Forge's budget for a command, in bytes


def head(id, name):
    """The stop, the line of P5 and the line on the general rules, before the prerequisites."""
    stop = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
            f"Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:{name}` again.\"")
    return Departure(id, "## Prerequisites\n", f"{stop}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n## Prerequisites\n")


ONBOARD_DEPARTURES = [
    head("ON1", "onboard"),
    Departure("ON2", "`CLAUDE.md`, agents, settings, memory must exist", "`CLAUDE.md`, settings, memory must exist"),
    Departure("ON3", "then launch the **tech-writer** agents (not installed: `general-purpose` agents with the same prompt), "
                     "each with the Agent tool's `model` set to `MODEL_THINK` of `.claude/project-config.json` (missing: "
                     "`opus`): the documents",
              "then launch the **`soliton:tech-writer-opus`** agents, the tech-writer on Opus: the documents"),
    Departure("ON4", '(`CLAUDE.md` → "Prompts for Agents")', '(`_session-rules.md` → "Prompts for Agents")'),
]
REFRESH_DEPARTURES = [
    head("RD1", "refresh-docs"),
    Departure("RD2", "Launch the **tech-writer** agent, with only facts in the prompt (`CLAUDE.md` → \"Prompts for Agents\"). "
                     "Not installed: a `general-purpose` agent with the same prompt.",
              "Launch the **`soliton:tech-writer`** agent, with only facts in the prompt (`_session-rules.md` → \"Prompts for "
              "Agents\")."),
    Departure("RD3", "launch a separate tech-writer agent", "launch a separate `soliton:tech-writer` agent"),
    Departure("RD4", "Follow the **Commit Convention** section in CLAUDE.md (format and attribution rules).",
              'Follow `_session-rules.md` → "Commit Convention" and `CLAUDE.md` → "Attribution".'),
    Departure("RD5", "formed as `_source-repo.md` →", "formed as `${CLAUDE_PLUGIN_ROOT}/lib/_source-repo.md` →"),
]


class SkillsTest(unittest.TestCase):
    maxDiff = None

    def test_onboard_is_forges_command(self):
        check(".claude/commands/frg/onboard.md", ONBOARD, ONBOARD_DEPARTURES)

    def test_refresh_docs_is_forges_command(self):
        check(".claude/commands/frg/refresh-docs.md", REFRESH, REFRESH_DEPARTURES)

    def test_the_skills_stay_within_forges_budget(self):
        for skill in (ONBOARD, REFRESH):
            with self.subTest(skill):
                self.assertLess(len(read(os.path.join(PLUGIN, skill)).encode()), BUDGET)

    def test_each_skill_launches_its_own_writer(self):
        for skill, agent in ((ONBOARD, "tech-writer-opus"), (REFRESH, "tech-writer")):
            with self.subTest(skill):
                self.assertEqual(set(re.findall(r"soliton:(tech-writer[a-z-]*)", read(os.path.join(PLUGIN, skill)))), {agent})


class WriterTest(unittest.TestCase):
    """An invention (plans/009-setup.md, section 2), forced by P14: the Agent tool takes only an alias as a model."""

    def parts(self, path):
        _empty, front, body = read(os.path.join(PLUGIN, path)).split("---\n", 2)
        return dict(line.split(": ", 1) for line in front.splitlines()), body

    def test_the_writer_on_opus_is_the_writer(self):
        (writer, body), (opus, opus_body) = self.parts(WRITER), self.parts(WRITER_OPUS)
        self.assertEqual(opus_body, body)
        self.assertEqual(opus["name"], "tech-writer-opus")
        self.assertEqual((writer["model"], opus["model"]), (MODELS["verify"], MODELS["think"]))
        self.assertIn("/soliton:onboard", opus["description"])
        changed = {"name", "description", "model"}
        self.assertEqual({k: v for k, v in opus.items() if k not in changed},
                         {k: v for k, v in writer.items() if k not in changed})


if __name__ == "__main__":
    unittest.main()
