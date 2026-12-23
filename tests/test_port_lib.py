"""The step files, the storage rules and the two checklists are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of its section 6 (L1 to L8) and the places of P4, and those of
plans/004-general-part.md, section 4 ("References") and C5, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, read

STEP_FILES = {
    "_implement-pipeline": [
        Departure("L1", "with only facts in its prompt, never",
                  "with only facts in its prompt (for an agent with a layer, the layer line first), never"),
        Departure("L2", "its fixed text and this block unchanged, the",
                  "its fixed text and this block unchanged except that `<PLUGIN>` becomes the real path, the"),
        Departure("L3", "Launch the **code-reviewer** agent on all",
                  "Launch the **`soliton:code-reviewer`** agent, with `Layer: code-review` as the first line of its "
                  "prompt when the project has that layer, on all"),
        Departure("L4", "`.claude/agents/*.md`, ", "`.claude/agents/*.md`, `.claude/soliton/agents/*.local.md`, "),
        Departure("L4a", "one level above the agent's own (",
                  "one level above the agent's own (`soliton:engineer`: `medium`) ("),
        Departure("L5", '`CLAUDE.md` → "Prompts for Agents"', '`_session-rules.md` → "Prompts for Agents"', 2),
        Departure("004, References", "the **Commit Convention** in CLAUDE.md",
                  '`_session-rules.md` → "Commit Convention"'),
    ],
    "_source-repo": [Departure("P4", "Forge ids", "Soliton ids")],
    "_recovery": [
        Departure("P4", "in 1.64.0)", "in Forge 1.64.0)"),
        Departure("P4", "in 1.62.0)", "in Forge 1.62.0)"),
        Departure("P4", "before 1.71.2)", "before Forge 1.71.2)"),
    ],
    "_multi-task-continuation": [
        Departure("004, References", '`CLAUDE.md` → "After a Compaction"', '`_session-flow.md` → "After a Compaction"'),
    ],
    "_context-maintenance": [],
    "_writing": [
        Departure("004, References", '`CLAUDE.md` → "Talking to the User"',
                  '`_session-rules.md` → "Talking to the User"'),
    ],
    "_plan-checks": [Departure("P4", "older than 1.56.0:", "older than Forge 1.56.0:")],
}

# "Research reports saved before Forge 1.39.0" and "by an older Forge" speak of Forge itself and stay (P4).
STORAGE_RULES = [
    Departure("P4", "made before 1.47.0", "made before Forge 1.47.0"),
    Departure("P4", "from before 1.70.8", "from before Forge 1.70.8", 2),
    Departure("P4", "Forge's machine ids", "Soliton's machine ids"),
    Departure("P4", "every Forge text", "every Soliton text"),
    Departure("P4", "shipped with Forge", "shipped with Soliton"),
    Departure("L6a", "Installed once, then project-owned: `update.sh` restores a missing one, and brings an item or "
                     "header line up to date only when its text is still the template's; an item the project wrote or "
                     "changed is never touched.",
              "They belong to the plugin and are replaced by an update."),
    Departure("L6b", "- **Switch**: the header line `**Gate**: on | off`. `off` skips that gate "
                     "(`<PLUGIN>/lib/_independent-gate.md`) or that review input.\n", ""),
    Departure("L6c", " and appends learned items to <PLUGIN>/checklists/;", ";"),
    Departure("L7", "**Agent**: [assigned agent name]",
              "**Agent**: [assigned agent name, with its layer: soliton:engineer (Layer: frontend)]"),
    Departure("L7a", 'as `<PLUGIN>/lib/_writing.md` → "Tasks" says', 'as `_writing.md` → "Tasks" says'),
]

CHECKLIST = [
    Departure("L8", "**Gate**: on — set to `off` to skip this gate (the file is project-owned; deleting it does not "
                    "work, `update.sh` restores missing checklists).", "**Gate**: on"),
    Departure("P4", "shipped with Forge", "shipped with Soliton"),
]
CHECKLISTS = {
    "task-review": [
        *CHECKLIST,
        Departure("C5", "complies with `CLAUDE.md` and `constitution.md`",
                  'complies with `CLAUDE.md`, the general rules (`_session-rules.md` → "Key Rules") and '
                  "`constitution.md`"),
    ],
    "test-lens": CHECKLIST,
}


class PortLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)

    def test_the_storage_rules_are_forges(self):
        check(".claude/storage-rules.md", "lib/storage-rules.md", STORAGE_RULES)

    def test_the_checklists_are_forges(self):
        for name, departures in CHECKLISTS.items():
            with self.subTest(name):
                check(f".claude/checklists/{name}.md", f"checklists/{name}.md", departures)

    def test_the_repair_effort_starts_from_the_engineers_own(self):
        named = re.findall(r"`soliton:engineer`: `(\w+)`", read(os.path.join(PLUGIN, "lib", "_implement-pipeline.md")))
        own = re.findall(r"^effort: (\w+)$", read(os.path.join(PLUGIN, "agents", "engineer.md")), re.M)
        self.assertEqual(len(own), 1)
        self.assertEqual(named, own)


if __name__ == "__main__":
    unittest.main()
