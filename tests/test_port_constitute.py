"""The skill constitute is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/009-setup.md, section 6 (CO1 to CO5), and of plans/013-checked-claims.md, section 4 (CT1 to CT7), listed here. CT4 went
with the tag `[enforced]`, which Forge 1.85.0 has no more; CT2, CT3 and CT6 are fitted to its text (plans/018-forge-1.85.md, section 8).

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, REPO, SKILL_LINE, Departure, check, read

SKILL = "skills/constitute/SKILL.md"
TEMPLATE = "templates/constitution.project.md"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:constitute` again.\"")


def checked(after, n=1):
    """The n-th block after the words `after` in plans/013-checked-claims.md, section 4."""
    text = read(os.path.join(REPO, "plans", "013-checked-claims.md")).split("\n## 4. The texts\n", 1)[1].split(after, 1)[1]
    return re.findall(r"^~~~~markdown\n(.*?)^~~~~\n", text, re.M | re.S)[n - 1]


def corrected(text, old, new):
    """A block of the plan with a correction made after the first run of 013-2 (docs/measurements/013-checked-claims.md, c5)."""
    if text.count(old) != 1:
        raise AssertionError(f"not once in the plan's block: {old!r}")
    return text.replace(old, new)


# 019-5, point e: a generated file is often not recognised, although a script of the repository makes it.
GENERATED_FILES = [
    Departure("019-5 e", "- **Files edited by hand** although a script would write them: name each script that writes into tracked "
              "files\n",
              "- **Generated files**, also without a header that says so: for each kind, which command makes it. Search the scripts "
              "and the CI for what writes into tracked files before you ask; name each such script whose files are edited by hand "
              "all the same\n"),
    Departure("019-5 e", "An answer becomes a `[convention]` rule (6.6), also where the business rules stand;",
              "An answer becomes a `[convention]` rule (6.6), also where the business rules stand, and a command that makes files, "
              "found in a script or the CI, an `[extracted]` one;"),
]
CONSTITUTE = [
    Departure("CO1", "## Prerequisites\n", f"{NOT_SET_UP}\n\n{SKILL_LINE}\n\n## Prerequisites\n"),
    Departure("CO2", "- `.claude/agents/` must contain at least one agent that is not marked `# Forge-owned`\n", ""),
    Departure("CO3", "`.claude/templates/constitution.template.md`", "`${CLAUDE_PLUGIN_ROOT}/" + TEMPLATE + "`", 2),
    Departure("CO4", "with each `{{…}}` filled from `.claude/project-config.json` (`{{DATE}}`: today)",
              "with each `{{…}}` filled from `CLAUDE.md` (`{{TESTING}}`: from the layer `testing`, else from the code; "
              "`{{DATE}}`: today)"),
    Departure("CO5", "`lintConfigs`, `gateFiles`; with",
              "`lintConfigs`, `gateFiles`, for Soliton's checklists in the form that the example in "
              "`check-enforcement-map.py` shows; with"),
    Departure("V1", 'to the "Key Rules" of `.claude/rules/forge.md`:', 'to the "Key Rules" of `_session-rules.md`:'),
    Departure("CT1", "until a further one shows no new pattern, and extract:",
              "until a further one shows no new pattern, and extract what to look for; how far it holds, you count (E-PHASE 2):"),
    # Business rules of an area no longer stand in the constitution, so there is no 5.2 for the answer.
    Departure("CT2", "one that the code or another rule contradicts is a question to the user\n",
              "one that the code or another rule contradicts is a question to the user\n\n" + corrected(
                  checked("\nCT2:\n"), "(6.6; business rules: 5.2).",
                  "(6.6), also where the business rules stand; a business rule itself goes where "
                  "`${CLAUDE_PLUGIN_ROOT}/lib/storage-rules.md` → \"Where a Rule Goes\" says.")),
    # The places are a list of today, which the file does not hold: the approval names them.
    Departure("CT3", "an example comes from it too. Tag rules with their source:",
              "an example comes from it too.\n\n" + corrected(
                  checked("\nCT3:\n"), "write the rule without an exception for them, name them beside it, and ask with the "
                  "approval whether they are old code or intended",
                  "write the rule without an exception for them, and ask with the approval, which names them, whether they are old "
                  "code or intended; what is intended becomes a part of the rule by what admits it, not by its name") +
              "\nTag rules with their source:"),
    Departure("CT5", "the **Pattern** and **Framework** lines of 3.2 and 3.4 stay as their opening.",
              "the values that setup filled in (section 1, and the **Pattern** and **Framework** lines, the opening of 3.2 and "
              "3.4) stay, unless the code contradicts them: then correct them, on a re-run after asking."),
    # By the review of 018-3: Forge's setup replaces a stub that is not filled in, Soliton's touches no constitution. Without
    # this the stub of an earlier setup would keep its old form for good.
    Departure("CO4", "Only when it is missing: from", "Only when it is missing, or still an older stub (a `to populate_` line, "
              "and no `**Format**: 2`): from"),
    Departure("CO4", "`{{DATE}}`: today).", "`{{DATE}}`: today); from an older stub take the values and what the user added: in a "
              "`[project-specific]` section, each line that is neither a `to populate_` line, a comment nor a value, its words "
              "unchanged, in the form below. Its `[universal]` sections and \"Rule Tags\" are an earlier template's text and stay "
              "behind. A line there that speaks of this project, and a business rule of one area, are shown with the approval: ask "
              "where each goes."),
    Departure("CT6", "**HARD GATE**: Present", corrected(
        checked("\nCT6, the paragraph"), "line, old → new.",
        "line, old → new, both whole, word for word; only what is contradicted changes, the rest stays.") +
        "\n**HARD GATE**: Present"),
    Departure("CT6", "- **Section 4.2.1**: the project's own NEVER DO list\n",
              "- **Section 4.2.1**: the project's own NEVER DO list\n" + corrected(
                  checked("\nCT6, the paragraph", 2),
                  "each line of `CLAUDE.md`, the memory and the layers that says something else, old → new;",
                  "each listed line and its file, old → new, both whole;") +
              "- **[When places break a rule]**: each place: old code or intended?\n"  # CT3's question, by the review of 013-2
              "- **[From an older stub]**: each line that has no place yet: where does it go?\n"),  # CO4's question
    Departure("CT6", "Should I make any changes?\"",
              "Should I make any changes? [When lines are listed: And may I change those lines?]\""),
    Departure("CT7", "references the constitution\n",
              "references the constitution, and change the listed lines of the other files that the user said yes to, as listed, "
              "and nothing else there\n"),  # "as listed": with the correction of CT6
    Departure("CT7", "`.claude/quality-profile.json` and the memory entry;",
              "`.claude/quality-profile.json`, the memory entry and the other files you changed;"),
    Departure("019-4", "in a greenfield one the first task, named in a new session\n",
              "in a greenfield one the first task, named in a new session. Last: before the first task all of this, with what "
              "setup wrote, has to be committed on `DEFAULT_BRANCH` (wrapper mode: of the workspace), merged there when it is on "
              "another branch now: a task's branch starts there\n"),
    *GENERATED_FILES,
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/constitute.md", SKILL, CONSTITUTE)

    def test_every_value_of_the_template_is_where_the_skill_looks_for_it(self):
        """CO4: a field of the project's CLAUDE.md, but for the two that the skill explains itself."""
        def names(path):
            return set(re.findall(r"\{\{([A-Z_]+)\}\}", read(os.path.join(PLUGIN, path))))
        explained = {"DATE", "TESTING"}
        self.assertLessEqual({f"{{{{{name}}}}}" for name in explained}, set(re.findall(r"\{\{[A-Z_]+\}\}", self.text)))
        self.assertEqual(names(TEMPLATE) - names("templates/CLAUDE.project.md"), explained)

    def test_the_example_that_the_skill_points_to_names_soliton_s_checklists(self):
        """CO5."""
        example = read(os.path.join(PLUGIN, "scripts", "check-enforcement-map.py")).split("Example binding", 1)[1]
        self.assertIn('"gateFiles": ["$CLAUDE_PLUGIN_ROOT/checklists/*.md"]', example.split('"""', 1)[0])


if __name__ == "__main__":
    unittest.main()
