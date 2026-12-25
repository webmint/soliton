"""The scripts that the skills `review-pr` and `conduct` bring, their price table, and their tests are Forge's after the
rules of the port (plans/003-first-skills.md, section 5): the departures of each file stand here
(plans/010-review-pr-conduct.md, section 7).

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import subprocess
import unittest

from tests.port_rules import PLUGIN, Departure, check
from tests.test_plugin_form import ProjectCase
from tests.test_port_scripts import PLACE, RUN, script

PR_TREE = [
    Departure("P4", "refs/forge/", "refs/soliton/", 2),
    Departure("P4", '"forge-pr-', '"soliton-pr-', 2),
    Departure("P4", "Forge's own records", "Soliton's own records"),
    Departure("P4", "that Forge writes about a change", "that Soliton writes about a change"),
    Departure("P4", "Remove Forge's records", "Remove Soliton's records"),
    # The scripts are not in the project; its layers and its part of the checklists are.
    Departure("section 7", "`constitution.md`, `<PLUGIN>/scripts/`, the parts", "`constitution.md`, the parts"),
    Departure("section 7", '".mcp.json", "scripts/forge")', '".mcp.json")'),
    Departure("section 7", 'HARNESS_PARTS = ("agents", "commands",', 'HARNESS_PARTS = ("soliton", "agents", "commands",'),
    Departure("section 7", '''"memory", "storage-rules.md", "project-config.json",
                 quality_profile.BINDING_NAME,''', '''"memory", "storage-rules.md",
                 "project-config.json", quality_profile.BINDING_NAME,'''),
    # Forge's relative path to the script works only from the project's root; the plugin's works from every folder.
    Departure("P6", '"--root", default=os.getcwd()', '"--root", default=quality_profile.REPO'),
]

SPEC_COST = [
    Departure("P4", "so Forge ships no rate", "so Soliton ships no rate"),
    Departure("P4", "Forge never writes this file", "Soliton never writes this file"),
    Departure("P4", "for a Forge\n  command (", "for a Soliton\n  skill ("),
    Departure("P4", "that run a Forge command under", "that run a Soliton skill under"),
    # The folder of a review session, which `_review-after-pr.md` names.
    Departure("P4", "forge-review-pr-", "soliton-review-pr-", 2),
    # The first line of a runner's prompt, in the description and in the pattern.
    Departure("P4", "Forge conductor mode, phase runner", "Soliton conductor mode, phase runner", 2),
    Departure("P4", '`conduct.md` → "Reference Prompts"', '`/soliton:conduct` → "Reference Prompts"'),
    # Text about an old release says whose it is.
    Departure("P4", "before 1.64.0", "before Forge 1.64.0", 2),
    # The two names stay, but no run of Forge has a phase here: its first line is another one.
    Departure("P4", "stays so that runs from before 1.38.0, when /summarize had its own runner, keep their phase.",
              "stays from Forge, where /summarize had its own runner before Forge 1.38.0."),
    Departure("P4", "before Forge 1.64.0, so that older runs keep their phase.", "before Forge 1.64.0."),
    Departure("P6", "import git_read  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402  (sibling module; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("P6", "# This file sits in <project>/scripts/forge/, so the project root is three levels up.\n"
              "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n",
              "# The project this command runs in.\n"
              "REPO = project_root.find_project()\n"),
    # The shipped table is outside the project now; without this the line says "prices None".
    Departure("P5", "if shown.startswith(REPO + os.sep) else args.prices\n",
              "if shown.startswith(REPO + os.sep) else args.prices or shown\n"),
]

PRICES = [
    Departure("section 7", "2026-11-13 (Anthropic first-party API rates; the claude-api skill model descriptions and "
              "migration guide, Claude Code 2.1.322. Opus 4.7 and 4.6 are not priced there: kept from the 2026-11-08 check)",
              "2026-12-23 (Anthropic first-party API rates; every row against the page in source)"),
    Departure("section 7", "fast mode on Opus 5.5 ($8/$40), Opus 5 and Opus 4.8 ($10/$50) is 2x the standard rate; "
              "Fable 5.2 fast-mode rates were not checked.",
              "fast mode is 2x the standard rate on every model the page lists for it: Opus 5.6 and Opus 5.5 ($8/$40), "
              "Opus 5 ($10/$50), Fable 5.2 and Mythos 5.2 ($16/$80)."),
    Departure("P14", '    "claude-opus-5-5": {', '    "claude-opus-5-6": {"input": 4.0, "output": 20.0, '
              '"cache_write_5m": 5.0, "cache_write_1h": 8.0, "cache_read": 0.2},\n    "claude-opus-5-5": {'),
    Departure("P14", '    "claude-sonnet-5-5": {', '    "claude-sonnet-5-6": {"input": 2.0, "output": 10.0, '
              '"cache_write_5m": 2.5, "cache_write_1h": 4.0, "cache_read": 0.1},\n    "claude-sonnet-5-5": {'),
]

TEST_PR_TREE = [
    PLACE[0], RUN, script("pr-tree.py"),
    Departure("P4", "refs/forge/", "refs/soliton/"),
    Departure("P4", '"forge-pr-', '"soliton-pr-', 3),
    # A tool of the project stands in `.claude/soliton/`, the plugin's scripts are not in it.
    Departure("section 7", '"<PLUGIN>/scripts/tool.py"', '".claude/soliton/tool.py"', 7),
    Departure("section 7", 'self.git("rm", "-rq", "scripts", ".claude")\n',
              'self.git("rm", "-rq", ".claude")\n        shutil.rmtree(os.path.join(self.repo, ".claude"))\n'),
    Departure("section 7", 'os.path.join(self.repo, "scripts"))', 'os.path.join(self.repo, ".claude"))'),
    Departure("section 7", 'self.git("add", "scripts")', 'self.git("add", ".claude")'),
]

TEST_SPEC_COST = [
    PLACE[0], RUN, script("spec-cost.py"),
    Departure("P4", "Forge conductor mode", "Soliton conductor mode", 9),
    Departure("P4", "forge-review-pr-", "soliton-review-pr-", 5),
    Departure("P4", "test_shipped_rates_of_the_models_forge_runs", "test_shipped_rates_of_the_models_soliton_runs"),
    Departure("P14", "# Pinned from the claude-api skill (2026-11-13).", "# Pinned from the price page (2026-12-23)."),
    Departure("P14", '        expected = {\n            "claude-sonnet-5-5"',
              '        expected = {\n            "claude-sonnet-5-6": (2.0, 10.0, 2.5, 4.0, 0.1),\n'
              '            "claude-opus-5-6": (4.0, 20.0, 5.0, 8.0, 0.2),\n            "claude-sonnet-5-5"'),
]


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_pr_tree(self):
        check("scripts/forge/pr-tree.py", "scripts/pr-tree.py", PR_TREE)

    def test_spec_cost(self):
        check("scripts/forge/spec-cost.py", "scripts/spec-cost.py", SPEC_COST)

    def test_model_prices(self):
        check("scripts/forge/model-prices.json", "scripts/model-prices.json", PRICES)


class TestsTest(unittest.TestCase):
    maxDiff = None

    def test_pr_tree(self):
        check("tests/scripts/forge/test_pr_tree.py", "../tests/test_pr_tree.py", TEST_PR_TREE)

    def test_spec_cost(self):
        check("tests/scripts/forge/test_spec_cost.py", "../tests/test_spec_cost.py", TEST_SPEC_COST)


class SpecCostFormTest(ProjectCase):
    """The project is the one the command runs in (P6), and what is printed has the real path (P5)."""

    def cost(self, model, *args):
        """Run the script in `src/` on one call of a million input tokens, made by a runner on the branch `develop`."""
        config = os.path.join(os.path.dirname(self.project), "config")
        folder = os.path.join(config, "projects", "".join(c if c.isascii() and c.isalnum() else "-" for c in self.project))
        agents = os.path.join(folder, "s1", "subagents")
        os.makedirs(agents, exist_ok=True)
        prompt = "Soliton conductor mode, phase runner. Phase: plan. Feature: specs/001-a. Branch: spec/001-a."
        with open(os.path.join(agents, "agent-a1.jsonl"), "w", encoding="utf-8") as handle:
            for entry in ({"type": "user", "message": {"content": prompt}},
                          {"type": "assistant", "gitBranch": "develop", "requestId": "r1", "message": {
                              "id": "m1", "model": model, "usage": {"input_tokens": 1_000_000, "output_tokens": 0}}}):
                handle.write(json.dumps({**entry, "timestamp": "2026-01-01T10:00:00Z", "cwd": self.project}) + "\n")
        done = self.run_file("scripts/spec-cost.py", "--since", "2026-01-01T09:00:00Z", "--until", "2026-01-01T18:00:00Z",
                             *args, cwd=os.path.join(self.project, "src"), CLAUDE_CONFIG_DIR=config)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def test_the_transcripts_and_the_default_branch_are_those_of_the_project(self):
        self.mark()
        self.write(".claude/project-config.json", '{"DEFAULT_BRANCH": "develop"}')
        said = self.cost("claude-opus-5-6", "--by-branch", "--by-phase", "--all-trees")
        self.assertIn("by branch (develop = conductor overhead):\n  spec/001-a ", said)
        self.assertIn("\n  /plan ", said)
        self.assertIn("SUMMARY wall=9:00 cost=$4.00\n", said)

    def test_the_shipped_prices_are_named_by_their_real_path(self):
        self.assertIn(f"\nprices {PLUGIN}/scripts/model-prices.json verified 2026-", self.cost("claude-sonnet-5-6"))

    def test_the_prices_of_the_project_are_laid_over_them(self):
        rates = dict.fromkeys(("input", "output", "cache_write_5m", "cache_write_1h", "cache_read"), 9)
        self.write(".claude/model-prices.json", json.dumps(
            {"verified": "2026-01-02", "source": "contract", "models": {"us.anthropic.alpha": rates}}))
        said = self.cost("us.anthropic.alpha")
        self.assertIn("total $9.00", said)
        self.assertIn("; the project's .claude/model-prices.json verified 2026-01-02\n", said)


class PrTreeFormTest(ProjectCase):
    def git(self, folder, *args):
        subprocess.run(["git", "-C", folder, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c",
                        "commit.gpgsign=false", *args], check=True, capture_output=True)

    def commit(self, folder):
        self.git(folder, "add", "-A")
        self.git(folder, "commit", "-q", "-m", "one")

    def add(self, cwd):
        """What `add 7`, run in `cwd`, prints: (tree, root)."""
        self.temp = os.path.join(os.path.dirname(self.project), "tmp")
        os.makedirs(self.temp)
        done = self.run_file("scripts/pr-tree.py", "add", "7", cwd=cwd, TMPDIR=self.temp)
        self.assertEqual(done.returncode, 0, done.stderr)
        tree, root = done.stdout.splitlines()
        return tree.partition("tree: ")[2], root.partition("root: ")[2]

    def read(self, *parts):
        with open(os.path.join(*parts), encoding="utf-8") as handle:
            return handle.read()

    def test_the_layers_and_checklists_are_the_local_ones_though_not_committed(self):
        layer, part = ".claude/soliton/agents/code-review.local.md", ".claude/soliton/checklists/task-review.local.md"
        theirs = ".claude/soliton/checklists/test-lens.local.md"
        self.write("src/a.txt", "one\n")
        self.commit(self.project)
        self.git(self.project, "switch", "-q", "-c", "pr")
        for name in (layer, part, theirs):
            self.write(name, "**Gate**: off\n")
        self.commit(self.project)
        self.git(self.project, "update-ref", "refs/soliton/review-pr/7", "HEAD")
        self.git(self.project, "switch", "-q", "-")
        self.write(layer, "ours\n")
        self.write(part, "ours\n")
        # From a subfolder too it is the project's checkout, and `remove` knows it from the top.
        tree, root = self.add(os.path.join(self.project, "src"))
        for name in (layer, part):
            self.assertEqual(self.read(tree, name), "ours\n", name)
        self.assertFalse(os.path.exists(os.path.join(tree, theirs)))
        self.assertEqual(self.run_file("scripts/pr-tree.py", "remove", root, TMPDIR=self.temp).returncode, 0)
        self.assertEqual(os.listdir(self.temp), [])

    def test_from_the_source_repository_of_a_wrapper(self):
        app = os.path.join(self.project, "app")
        subprocess.run(["git", "init", "-q", app], check=True)
        self.write("app/CLAUDE.md", "theirs\n")
        self.commit(app)
        self.git(app, "update-ref", "refs/soliton/review-pr/7", "HEAD")
        self.mark()
        self.write("CLAUDE.md", "ours\n")
        self.write(".claude/project-config.json", '{"SOURCE_ROOT": "app"}')
        tree, root = self.add(app)
        self.assertEqual(tree, os.path.join(root, "app"))
        self.assertEqual((self.read(tree, "CLAUDE.md"), self.read(root, "CLAUDE.md")), ("theirs\n", "ours\n"))


if __name__ == "__main__":
    unittest.main()
