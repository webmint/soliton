"""The skill review-pr is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/010-review-pr-conduct.md, section 5, listed here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, Departure, check, read
from tests.test_port_implement import RULES_LINE
from tests.test_port_review import head, layer

SKILL, REVIEW, FINAL = "skills/review-pr/SKILL.md", "skills/review/SKILL.md", "lib/_final-review.md"
ROOT = "${CLAUDE_PLUGIN_ROOT}"
CHECKLISTS = f"{ROOT}/checklists"


def own_part(gate):
    """RP4: who reads a checklist, by plan 004, section 6."""
    return (f"`{CHECKLISTS}/{gate}.md`, together with the project's part of it, `.claude/soliton/checklists/{gate}.local.md`, "
            "when that file exists; unless the project's part says `**Gate**: off`")


REVIEW_PR = [
    Departure("H", "## Configuration\n", f"{head('review-pr')}## Configuration\n"),
    Departure("P4", "refs/forge/", "refs/soliton/", 7),
    Departure("P4", "without Forge's own records", "without Soliton's own records"),
    Departure("P2", "the `scripts/forge` scripts run", "Soliton's scripts run"),
    Departure("RP1", "Run `/soliton:constitute` before using `/soliton:review-pr`.\"\n",
              "Run `/soliton:constitute` before using `/soliton:review-pr`.\"\n"
              "2a. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two as "
              "well; otherwise STOP: \"This project has layers, but none for [the review | the tests | the review and the "
              "tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add what is "
              "missing, then run `/soliton:review-pr` with the same arguments again.\"\n"),
    Departure("RP2", f"the local `CLAUDE.md`, `constitution.md`, `.claude/` and `{ROOT}/scripts/`, never the PR's own",
              "the local `CLAUDE.md`, `constitution.md` and `.claude/`, never the PR's own"),
    Departure("RP3", """bash -c 'cd "<project>" && <command>'""",
              f"""bash -c 'export CLAUDE_PLUGIN_ROOT="{ROOT}"; cd "<project>" && <command>'"""),
    Departure("AG", "Launch the **code-reviewer** agent (when it does not exist, do the pass yourself: _Covered by the main "
                    "session; no code-reviewer agent configured._). Give it:",
              f"Launch the **`soliton:code-reviewer`** agent{layer('code-review')}. Give it:"),
    Departure("RP4", f"`{CHECKLISTS}/task-review.md`, when it exists and its `**Gate**:` line does not say `off`",
              own_part("task-review")),
    Departure("AG", "Launch the **security-reviewer** agent", "Launch the **`soliton:security-reviewer`** agent"),
    Departure("AG", " No such agent: _Skipped — no security-reviewer agent configured._", ""),
    Departure("AG", "Launch the **performance-analyst** agent", "Launch the **`soliton:performance-analyst`** agent"),
    Departure("AG", " No such agent: launch the **code-reviewer** with the same inputs and \"Answer only the scale questions\"; "
                    "its `### Performance` findings fill the section (_Covered by the code reviewer; no performance-analyst "
                    "agent configured._). Neither: _Skipped — no performance-analyst or code-reviewer agent configured._", ""),
    Departure("AG", "Launch the **qa-engineer** agent with the PR's test files",
              f"Launch the **`soliton:qa-engineer`** agent{layer('testing')}, with the PR's test files"),
    Departure("RP4", f"`{CHECKLISTS}/test-lens.md` (when it exists and its `**Gate**:` line does not say `off`)",
              own_part("test-lens")),
    Departure("AG", " No such agent: _Skipped — no qa-engineer agent configured._", ""),
    # 019-11: in a project in a subfolder Git names paths from the root of the repository.
    Departure("019-11", '(per path when too large for one output)',
              "(per path, as `':/<path>'`, when too large for one output)"),
    Departure("019-11", '`git diff <merge-base> <head> -- <paths>`',
              "`git diff <merge-base> <head> -- ':/<path>' …`"),
    Departure("019-11", 'read it in `<tree>` (without one: `git show <head>:<path>`)',
              'read it in `<project>` (without one: `git show <head>:./<path>`)'),
]
# V8, P14: the plugin's agent that names its model takes the place of `general-purpose` with an alias for one.
VERDICT = [
    Departure("V8", "Launch one `general-purpose` agent with `model: opus` and this prompt only",
              "Launch one `soliton:independent-reviewer-opus` agent with this prompt only"),
    Departure("V8", "one fresh `general-purpose` agent with `model: opus`. It gets", "one fresh `soliton:independent-reviewer-opus` agent. It gets"),
]


def phase(text, title):
    """A phase of a skill, without its heading."""
    found = re.findall(rf"^## {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if len(found) != 1:
        raise AssertionError(f"{title}: {len(found)} times")
    return found[0]


# The shell blocks of `_review-after-pr.md`, run as written.
TEST_REVIEW_AFTER_PR = [
    Departure("P2", "Run: python3 tests/templates/test_review_after_pr.py\n", "Run: python3 -m unittest tests.test_review_after_pr\n"),
    Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n"
              'COMMANDS = os.path.join(REPO, ".claude", "commands")\n',
              'PLUGIN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugin")\n'
              'COMMANDS = os.path.join(PLUGIN, "lib")\n'),
    Departure("P5", '.replace("scripts/forge", os.path.join(REPO, "scripts", "forge"))', '.replace("<PLUGIN>", PLUGIN)'),
    # What makes the tree a project of the plugin.
    Departure("P6", "<PLUGIN>/skills/review-pr/SKILL.md", ".claude/project-config.json", 2),
    Departure("P5", """for name, value in (("<dir>", folder),""", """for name, value in (("<PLUGIN>", PLUGIN), ("<dir>", folder),"""),
    # The plugin's own `pr-tree.py` makes the tree, never one of the project.
    Departure("P6", """\
    def test_a_tree_that_would_show_the_records_is_told_by_its_script(self):
        \"""`pr-tree.py` before 1.88.0 knew no project in a folder of its repository.\"""
        sign = re.search(r"grep -q '([^']+)' \\"<project>/scripts/forge/pr-tree\\.py\\"", TEXT).group(1)
        with open(os.path.join(REPO, "scripts", "forge", "pr-tree.py"), encoding="utf-8") as handle:
            self.assertIn(sign, handle.read())

""", ""),
    Departure("P4", "FORGE_CONDUCTOR=0", "SOLITON_CONDUCTOR=0"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.text = read(os.path.join(PLUGIN, SKILL))

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/review-pr.md", SKILL, REVIEW_PR)

    def test_the_bug_pass_and_the_verdict_are_forges(self):
        check(".claude/commands/_review-pr-verdict.md", "lib/_review-pr-verdict.md", VERDICT)

    def test_the_blocks_of_the_independent_review_are_run_as_forge_runs_them(self):
        check("tests/templates/test_review_after_pr.py", "../tests/test_review_after_pr.py", TEST_REVIEW_AFTER_PR)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        self.assertEqual([line for line in self.text.splitlines() if line.startswith("The general rules of Soliton hold")],
                         [RULES_LINE])

    def test_the_stop_for_a_missing_layer_is_the_one_of_review(self):
        def stop(text, name):
            found = re.findall(r"^\d+a?\. (When `\.claude/soliton/agents/` holds .*? with the same arguments again\.\")$",
                               text, re.M)
            self.assertEqual(len(found), 1, name)
            return found[0].replace(f"/soliton:{name}`", "/soliton:<name>`")
        self.assertEqual(stop(self.text, "review-pr"), stop(read(os.path.join(PLUGIN, REVIEW)), "review"))

    def test_every_agent_that_is_launched_is_one_of_the_plugin(self):
        launched = re.findall(r"^Launch the \*\*`soliton:([a-z-]+)`\*\* agent", self.text, re.M)
        self.assertEqual(launched, ["code-reviewer", "security-reviewer", "performance-analyst", "qa-engineer"])
        self.assertEqual(re.findall(r"[Ll]aunch the \*\*(?!`soliton:)", self.text), [])
        for agent in launched:
            self.assertTrue(os.path.isfile(os.path.join(PLUGIN, "agents", f"{agent}.md")), agent)

    def test_what_it_takes_from_the_final_review_is_there(self):
        """PHASES 2.5 and 4 read `_final-review.md`; the one command in what they take is the one that they replace."""
        final = read(os.path.join(PLUGIN, FINAL))
        truth = phase(final, "PHASE 4.7: ")
        self.assertEqual([truth.count("<PLUGIN>"), truth.count('python3 "<PLUGIN>/scripts/comment-claims.py" --base ')], [1, 1])
        self.assertEqual(len(re.findall(r'^5\. The scale questions: ".*"$', phase(final, "PHASE 3: "), re.M)), 1)
        # What PHASE 2.5 says to replace, and the line it says is there.
        old = re.search(r'In its instruction, replace "([^"]+)" with ', self.text).group(1)
        self.assertEqual(truth.count(old), 1)
        self.assertIn('"Report only: change no file."', truth)
        self.assertIn(f'python3 "{ROOT}/scripts/comment-claims.py" --base ', phase(self.text, "PHASE 2.5: "))


if __name__ == "__main__":
    unittest.main()
