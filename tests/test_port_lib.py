"""The step files and the storage rules are Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the
departures of its section 6 (L1, L3 to L5, L7; L2 is gone with the sentence it changed) and the places of P4, PL2 of plans/007-plan-breakdown.md, PL3 of
plans/008-review-verify-finalize.md, and those of plans/004-general-part.md, sections 4 ("References") and 6 ("Who reads
the checklists", which replaces L6), and U1 of plans/017-forge-1.81.md, section 7, listed here.
The checklists: test_checklists.py.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, read

_spec = importlib.util.spec_from_file_location("mix_layer", os.path.join(PLUGIN, "hooks", "mix-layer.py"))
hook = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(hook)

STEP_FILES = {
    "_implement-pipeline": [
        Departure("L1", "with only facts in its prompt, never",
                  "with only facts in its prompt (for an agent with a layer, the layer line first), never"),
        Departure("004, References", "the **Commit Convention** in CLAUDE.md",
                  '`_session-state.md` → "Commit Convention" and `CLAUDE.md` → "Attribution"'),
    ],
    "_code-review": [
        Departure("L3", "Launch the **code-reviewer** agent on all",
                  "Launch the **`soliton:code-reviewer`** agent, with `Layer: code-review` as the first line of its "
                  "prompt when the project has that layer, on all"),
        Departure("L4", "`.claude/agents/*.md`, ", "`.claude/agents/*.md`, `.claude/soliton/agents/*.local.md`, "),
        Departure("L4a, PL1 to PL4", "one level above the agent's own (",
                  "one level above the agent's own (`soliton:engineer`, `soliton:qa-engineer`, "
                  "`soliton:runtime-debugger`, `soliton:performance-analyst`, `soliton:design-auditor`: `medium`; "
                  "`soliton:architect`, `soliton:security-reviewer`, `soliton:api-designer`: `high`) ("),
        Departure("MT3", "one level above the agent's own (",
                  "one level above the agent's own: for an agent of Soliton the level that `.claude/project-config.json` "
                  "has for it (`EFFORT_THINK`: the architect, the security reviewer and the API designer; `EFFORT_VERIFY`: the test "
                  "engineer; `EFFORT_DO`: the others), and when that is missing, empty or no level, the one in its file ("),
        Departure("MT4", "(`medium` → `high` → `xhigh`; never `max`).",
                  "(`low` → `medium` → `high` → `xhigh`; never `max`; for an agent that is at `xhigh` or `max` already, "
                  "pass no `effort`)."),
        Departure("P9", "the code-reviewer once more, over", "the `soliton:code-reviewer` once more, with its layer line, over"),
        Departure("004, checklists",
                  "The checklists `<PLUGIN>/checklists/task-review.md` and `<PLUGIN>/checklists/test-lens.md`, each when "
                  "it exists and its `**Gate**:` line does not say `off`, and, when `test-lens.md` is on, "
                  "`<PLUGIN>/lib/_test-rules.md`.",
                  "The checklists `<PLUGIN>/checklists/task-review.md` and `<PLUGIN>/checklists/test-lens.md`, each "
                  "together with the project's part of it (`.claude/soliton/checklists/task-review.local.md`, "
                  "`.claude/soliton/checklists/test-lens.local.md`) when that file exists. When a project's part says "
                  "`**Gate**: off`, leave out both parts of that checklist. When test-lens is on, also "
                  "`<PLUGIN>/lib/_test-rules.md`."),
    ],
    "_review-report": [],
    "_second-pass": [Departure("P9", "The **qa-engineer** judges", "The **`soliton:qa-engineer`** judges")],
    "_serious-defect": [],
    "_verify-issues": [],
    "_source-repo": [
        Departure("P4", "Forge ids", "Soliton ids"),
        Departure("P4", "no Forge number", "no Soliton number"),
        # A light task has no marker. That the variable is its **Base** says the head of its rules file (Forge 1.88.0).
        Departure("V6", "`task-review.py` already run git in the source root.\n",
                  "`task-review.py` already run git in the source root. A light task has no marker `.claude/wip.md`: there "
                  "the files of \"Clean Start\" go under **Not mine**, and no marker is written.\n"),
    ],
    "_recovery": [
        Departure("P4", "in 1.64.0)", "in Forge 1.64.0)"),
        Departure("P4", "in 1.62.0)", "in Forge 1.62.0)"),
        Departure("P4", "before 1.71.2)", "before Forge 1.71.2)"),
        Departure("V13", "A marker with a `Spec:` path is a change spec from before 1.82.0: its `[WIP]` commits stay;",
                  "A marker with a `Spec:` path is that of a change spec, which `/soliton:fix` builds no more: its `[WIP]` "
                  "commits stay;"),
    ],
    "_multi-task-continuation": [],
    "_context-maintenance": [],
    "_writing": [],
    "_plan-checks": [
        Departure("U1", "None (a spec from before 1.77.0):", "None (a spec that began without a report):"),
        Departure("P4", "older than 1.56.0:", "older than Forge 1.56.0:"),
    ],
}

# "Research reports saved before Forge 1.39.0" and "by an older Forge" speak of Forge itself and stay (P4).
STORAGE_RULES = [
    Departure("P4", "made before 1.47.0", "made before Forge 1.47.0"),
    Departure("P4", "from before 1.70.8", "from before Forge 1.70.8", 2),
    Departure("P4", "Forge's machine ids", "Soliton's machine ids"),
    Departure("P4", "every Forge text", "every Soliton text"),
    Departure("P4", "shipped with Forge", "shipped with Soliton"),
    Departure("004, checklists",
              "- **Location**: `<PLUGIN>/checklists/{spec-gate,plan-gate,breakdown-gate,task-review,test-lens}.md`. "
              "Installed once, then project-owned: `update.sh` restores a missing one, and brings an item or header line "
              "up to date only when its text is still the template's; an item the project wrote or changed is never "
              "touched.",
              "- **Location**: the general part is "
              "`<PLUGIN>/checklists/{spec-gate,plan-gate,breakdown-gate,task-review,test-lens}.md`. It belongs to the "
              "plugin and is replaced by an update. The project's part is `.claude/soliton/checklists/<the same "
              "name>.local.md`. It belongs to the project, and no update touches it. When it is missing, the project has "
              "no items of its own and the gate is on; `<PLUGIN>/templates/checklist.local.md` is the empty form."),
    Departure("004, checklists", "the header line `**Gate**: on | off`. `off` skips",
              "the header line `**Gate**: on | off` of the project's part. `off` skips"),
    Departure("004, checklists", "<origin>…]`. Ids are never reused.",
              "<origin>…]`. Ids are never reused. General items have ids up to 500, the project's from 501. In the "
              "project's part, `- **<ID>** off: <reason>` with the id of a general item takes that item out, and "
              "`- **<ID>** — <origin>` records that a defect has shown it to be needed again."),
    # The project's items stand in a file of its own, from 501: no number of the two can collide.
    Departure("C11", " New items take the next free id below 900: `update.sh` puts a Forge item whose number the project has "
                     "given to its own item into the 900s, and `<PLUGIN>/checklists/.delivered` records which one it is.", ""),
    Departure("004, checklists", "covers adds its origin to that item.",
              "covers adds its origin to that item, for a general item as a line in the project's part."),
    Departure("004, checklists", "appends learned items to <PLUGIN>/checklists/;",
              "appends learned items to .claude/soliton/checklists/;"),
    Departure("L7", "**Agent**: [assigned agent name]",
              "**Agent**: [assigned agent name, with its layer: soliton:engineer (Layer: frontend)]"),
    Departure("V13", "- `**Scope**: part 1 of <m>`: from before 1.82.0, also when",
              "- `**Scope**: part 1 of <m>`: an earlier split, also when"),
    Departure("V13", "a change spec (`**Type**: change`, from before 1.82.0) that `/soliton:fix` has built and",
              "a change spec (`**Type**: change`) that an earlier `/soliton:fix` has built and"),
    # The general rules are the plugin's and a hook brings them; nothing of them is in the project.
    Departure("V2", "runs again, or `update.sh` merges a change of its template (Forge's rules are not in it: they are in "
                    "`.claude/rules/forge.md`);",
              "runs again (Soliton's rules are not in `CLAUDE.md`: a hook of the plugin brings them);"),
    Departure("V2", "how Forge works (`.claude/rules/forge.md`)", "how Soliton works (the general rules)"),
    Departure("V2", "- `forge.md` belongs to Forge: `update.sh` replaces it, nobody edits it.\n", ""),
    Departure("V2", "`update.sh` never touches that file. It adds to Forge's rules.",
              "no update touches that file. It adds to Soliton's rules."),
    Departure("L7a", 'as `<PLUGIN>/lib/_writing.md` → "Tasks" says', 'as `_writing.md` → "Tasks" says'),
    # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
    Departure("SH", 'ask with `AskUserQuestion`: "divide it with `/soliton:decompose`", ',
              'ask with `AskUserQuestion`, the signals and their numbers in the question itself: "divide it with '
              '`/soliton:decompose`", '),
]

# The commands of the shared steps in the source repository, run as written.
STEPS_TEST = ("tests/templates/test_source_repo_steps.py", "../tests/test_source_repo_steps.py")
TEST_SOURCE_REPO_STEPS = [
    Departure("P2", "Run: python3 tests/templates/test_source_repo_steps.py", "Run: python3 -m unittest tests.test_source_repo_steps"),
    Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n",
              'PLUGIN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugin")\n'),
    Departure("P2", """\
def read(*parts):
    with open(os.path.join(REPO, ".claude", "commands", *parts), encoding="utf-8") as handle:
""", """\
def read(*parts):
    path = ("skills", parts[1][:-len(".md")], "SKILL.md") if parts[0] == "frg" else ("lib", *parts)
    with open(os.path.join(PLUGIN, *path), encoding="utf-8") as handle:
"""),
    Departure("P2", "tested in tests/scripts/forge/test_wip_commits.py", "tested in tests/test_wip_commits.py"),
    Departure("P2", 'os.path.join(REPO, "scripts", "forge", "wip-commits.py")', 'os.path.join(PLUGIN, "scripts", "wip-commits.py")'),
]


class PortLibTest(unittest.TestCase):
    maxDiff = None

    def test_the_commands_of_the_shared_steps_are_run_as_forge_runs_them(self):
        check(*STEPS_TEST, TEST_SOURCE_REPO_STEPS)

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)

    def test_the_storage_rules_are_forges(self):
        check(".claude/storage-rules.md", "lib/storage-rules.md", STORAGE_RULES)

    def test_the_repair_effort_starts_from_the_agents_own(self):
        text = read(os.path.join(PLUGIN, "lib", "_code-review.md"))
        listed = re.search(r"the one in its file \((.*?)\)", text).group(1)
        said = {agent: effort for names, effort in re.findall(r"((?:`soliton:[a-z-]+`(?:, )?)+): `(\w+)`", listed)
                for agent in re.findall(r"soliton:([a-z-]+)", names)}
        self.assertEqual(sorted(said), ["api-designer", "architect", "design-auditor", "engineer", "performance-analyst",
                                        "qa-engineer", "runtime-debugger", "security-reviewer"])
        for agent, effort in said.items():
            with self.subTest(agent):
                own = re.findall(r"^effort: (\w+)$", read(os.path.join(PLUGIN, "agents", f"{agent}.md")), re.M)
                self.assertEqual(own, [effort])

    def test_the_repair_effort_names_the_key_that_the_hook_has_for_each_agent(self):
        text = read(os.path.join(PLUGIN, "lib", "_code-review.md"))
        said = re.search(r"has for it \(`(\w+)`: the architect, the security reviewer and the API designer; `(\w+)`: "
                         r"the test engineer; `(\w+)`: the others\)", text)
        think, verify, others = said.groups()
        special = {"architect": think, "security-reviewer": think, "api-designer": think, "qa-engineer": verify}
        repairers = re.findall(r"soliton:([a-z-]+)", re.search(r"the one in its file \((.*?)\)", text).group(1))
        self.assertIn("engineer", repairers)
        for agent in {*repairers, *special}:
            with self.subTest(agent):
                self.assertEqual(hook.SETTINGS[agent][1], special.get(agent, others))


if __name__ == "__main__":
    unittest.main()
