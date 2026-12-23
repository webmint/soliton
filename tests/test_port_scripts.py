"""The scripts of the plugin, and their tests, are Forge's after the rules of the port (plans/003-first-skills.md,
sections 5 and 7): the departures of each file stand here.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import FORGE, PLUGIN, Departure, check, port, read

QUALITY_PROFILE = [
    Departure("P4", "names it and Forge ignores it", "names it and Soliton ignores it"),
    Departure("P4", "misspelled Forge key", "misspelled Soliton key"),
    Departure("P4", "project's own and Forge ignores it", "project's own and Soliton ignores it"),
    Departure("P4", "The keys Forge reads", "The keys Soliton reads"),
    Departure("P4", "(Forge commands, agents,", "(Soliton skills, agents,"),
    Departure("P4", "a key Forge does not read", "a key Soliton does not read"),
    Departure("P4", "The Forge default audit gate", "The Soliton default audit gate"),
    Departure("P4", "not read by Forge:", "not read by Soliton:"),
    # A command of the project's binding names a script through the variable that ratchet.py sets.
    Departure("P6", "run in the wrapper root, so\n    `<PLUGIN>/scripts/...` resolves; a command that runs a product tool "
              "changes into the source root itself\n",
              "run in the wrapper root, with\n    `CLAUDE_PLUGIN_ROOT` set, so `$CLAUDE_PLUGIN_ROOT/scripts/...` resolves; "
              "a command that runs a\n    product tool changes into the source root itself\n"),
    # The project comes from the finder; the consumers are files of the plugin.
    Departure("P6", "import git_read  # noqa: E402  (sibling module; path set above)\n",
              "import git_read  # noqa: E402  (sibling module; path set above)\nimport project_root  # noqa: E402\n"),
    Departure("P6", "# This file sits in <project>/scripts/forge/, so the project root is three levels up.\n"
              "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\n",
              "# The project this command runs in, and the plugin's folder, which holds the harness files.\n"
              "REPO = project_root.find_project()\n"
              "HARNESS = os.path.dirname(project_root.SCRIPTS)\n"),
    Departure("P6", "# The harness scripts directory (relative to the repository root):",
              "# The harness scripts directory (relative to the plugin's folder):"),
    Departure("P6", "os.path.relpath(os.path.dirname(os.path.abspath(__file__)), REPO)",
              "os.path.relpath(project_root.SCRIPTS, HARNESS)"),
    Departure("P6", "the same paths on every project)", "paths in the plugin's folder)"),
    Departure("P6", '        "<PLUGIN>/', '        "', 76),
    Departure("P6", "def check_consumers(profile: dict, repo: str = REPO,",
              "def check_consumers(profile: dict, repo: str = HARNESS,"),
    Departure("P6", "check_consumers(profile, repo=repo)", "check_consumers(profile)"),
    # What is printed has the real path, what goes into the binding the bare name.
    Departure("P5", 'MISSING = f"no .claude/{BINDING_NAME}; run python3 "<PLUGIN>/scripts/quality_profile.py" init"',
              "MISSING = f'no .claude/{BINDING_NAME}; run python3 \"{project_root.SCRIPTS}/quality_profile.py\" init'"),
    Departure("P5", '"python3 "<PLUGIN>/scripts/quality_profile.py" validate"', '"quality_profile.py validate"'),
]

GATE = [
    Departure("P4", "FORGE_", "SOLITON_", 17),
    Departure("P4", "forge-gate-slots", "soliton-gate-slots", 4),
    Departure("P6", "<project> (the directory that holds <PLUGIN>/scripts/)", "<project> (the one project_root.py finds)"),
    Departure("P6", "# <project> is the directory that holds <PLUGIN>/scripts/, so logs",
              "# <project> is the one project_root.py finds, so logs"),
    Departure("P6", 'project_root="$(cd "$(dirname "$0")/../.." && pwd)"',
              'project_root="$(python3 "$(dirname "$0")/project_root.py")" || exit 2'),
    Departure("P5", 'echo "usage: "<PLUGIN>/scripts/gate.sh" <name>', 'echo "usage: \\"$(cd "$(dirname "$0")" && pwd)/gate.sh\\" <name>'),
]

# In Forge a test stands in tests/scripts/forge/, four levels below the top, and the scripts in scripts/forge/.
PLACE = [
    Departure("P2", "REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))",
              "REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))"),
    Departure("P2", 'SCRIPTS = os.path.join(REPO, "scripts", "forge")', 'SCRIPTS = os.path.join(REPO, "plugin", "scripts")'),
]
RUN = Departure("P2", "discover -s tests/scripts/forge -v", "discover -s tests -t . -v")

TEST_QUALITY_PROFILE = PLACE + [
    RUN,
    Departure("P4", "test_a_key_forge_does_not_know", "test_a_key_soliton_does_not_know"),
    Departure("P4", "not read by Forge: sourceRepo", "not read by Soliton: sourceRepo"),
    Departure("P4", "test_a_misspelled_forge_key", "test_a_misspelled_soliton_key"),
    Departure("P4", "a harness that Forge does not ship", "a harness that Soliton does not ship"),
    Departure("P5", '"python3 "<PLUGIN>/scripts/quality_profile.py" validate"', '"validate with: quality_profile.py validate"'),
    Departure("P6", "One test runs the check on this repository.", "One test runs the check on the plugin."),
    Departure("P6", "import quality_profile  # noqa: E402\n",
              "import project_root  # noqa: E402\nimport quality_profile  # noqa: E402\n\n"
              "from tests.port_rules import NOT_PORTED, THIS_PLAN  # noqa: E402\n"),
    Departure("P6", 'BINDING = "`.claude/quality-profile.json`"\n',
              'BINDING = "`.claude/quality-profile.json`"\nPLUGIN = os.path.join(REPO, "plugin")\n'),
    Departure("P6", '"""The module sits in <project>/scripts/forge/; the binding is <project>/.claude/quality-profile.json."""',
              '"""The module sits in the plugin; the binding is <project>/.claude/quality-profile.json."""'),
    Departure("P6", "    def test_the_project_root_is_three_levels_above_the_module(self) -> None:\n"
              "        self.assertEqual(os.path.realpath(quality_profile.REPO), os.path.realpath(REPO))\n",
              "    def test_the_project_is_the_one_the_finder_gives_and_the_harness_is_the_plugin(self) -> None:\n"
              "        self.assertEqual(quality_profile.REPO, project_root.find_project())\n"
              "        self.assertEqual(os.path.realpath(quality_profile.HARNESS), os.path.realpath(PLUGIN))\n"),
    Departure("P6", 'HARNESS_SCRIPTS, "scripts/forge")', 'HARNESS_SCRIPTS, "scripts")'),
    Departure("P6", "def test_this_repository_holds(", "def test_the_plugin_holds("),
    Departure("P6", 'for f in files if f.startswith(".claude/")}', 'for f in files if f.endswith(".md")}'),
    Departure("P6", "with open(os.path.join(REPO, rel)", "with open(os.path.join(PLUGIN, rel)"),
    Departure("P6", 'rel = "<PLUGIN>/lib/_plan-checks.md"\n', 'rel = "lib/_plan-checks.md"\n'),
    # What is on the list of P11 may be missing.
    Departure("P11", "\n\nclass RepoCase(", "\n\n"
              "def waits(target: str) -> bool:\n"
              '    """Whether a file of the plugin is not there yet and the list of what is to be ported says so."""\n'
              "    return (target in NOT_PORTED or target in THIS_PLAN) and not os.path.isfile(os.path.join(PLUGIN, target))\n"
              "\n\nclass RepoCase("),
    Departure("P11", "        # Missing consumer files are skipped (generated agents); the commands and the template are always shipped.\n",
              "        # Missing consumer files are skipped; a skill or step file is shipped, or on the list of what is to be ported.\n"),
    Departure("P11", "if not os.path.isfile(os.path.join(REPO, f)))",
              "if not os.path.isfile(os.path.join(PLUGIN, f)) and not waits(f))"),
    Departure("P11", "    def test_the_existing_types_rule_reads",
              '    @unittest.skipIf(waits("lib/_plan-checks.md"), "not ported yet")\n    def test_the_existing_types_rule_reads'),
    Departure("P11", '("check-decision-records.py",),\n    )\n',
              '("check-decision-records.py",),\n    )\n'
              '    CALLS = tuple(call for call in CALLS if not waits(f"scripts/{call[0]}"))\n'),
]

TEST_GATE = [
    Departure("P2", "bash tests/scripts/test_gate.sh", "bash tests/test_gate.sh"),
    Departure("P2", 'REPO="$(cd "$(dirname "$0")/../.." && pwd)"', 'REPO="$(cd "$(dirname "$0")/.." && pwd)"'),
    Departure("P4", "FORGE_", "SOLITON_", 39),
    Departure("P4", "forge-gate-slots", "soliton-gate-slots", 2),
    # The finder gives the real path; on macOS the temporary folder stands behind a link. Without the exit a failed
    # mktemp would leave the caller's folder in WORK, and the trap removes WORK.
    Departure("P6", 'WORK="$(mktemp -d)"\n', 'WORK="$(mktemp -d)" && WORK="$(cd "$WORK" && pwd -P)" || exit 1\n'),
    # The gate stands outside the project it works on.
    Departure("P6", 'mkdir -p scripts/forge && cp "$REPO/scripts/forge/gate.sh" <PLUGIN>/scripts/\n'
              'GATE="$WORK/scripts/forge/gate.sh"', 'GATE="$REPO/plugin/scripts/gate.sh"'),
]

# The cases of test_source_root.py that wait for a script (P11) -> the scripts they run.
SOURCE_ROOT_WAITS = {
    "test_a_ref_the_source_repository_lacks_is_an_error_that_names_the_key":
        ["comment_lint.py", "comment-claims.py", "new-exports.py", "ratchet.py", "hub-files.py"],
    "test_the_default_base_is_the_ref_of_the_source_repository": ["new-exports.py", "hub-files.py", "comment_lint.py"],
    "test_new_exports_diffs_the_source_repository": ["new-exports.py"],
    "test_new_exports_fails_loudly_on_a_revision_of_neither_repository": ["new-exports.py"],
    "test_copies_reads_added_lines_in_the_source_repository": ["ratchet.py"],
    "test_matches_counts_the_source_repository_and_fails_on_a_missing_path": ["count-tools.py"],
    "test_ratchet_rebase_takes_the_integration_state_and_only_that": ["ratchet.py"],
    "test_forbidden_forms_are_searched_in_both_repositories": ["check-canonical-sources.py"],
    "test_hub_files_reads_the_source_history": ["hub-files.py"],
}


def without(source, ported, case):
    """The departure that leaves a test method of the Forge file `source` out of the file `ported`."""
    text = port(read(os.path.join(FORGE, source)), ported)
    method = re.search(rf"\n    def {case}\(.*?\n(?=\n+(?:    def |class |if __name__))", text, re.S)
    return Departure("P11", method.group(), "")


class ScriptsTest(unittest.TestCase):
    maxDiff = None

    def test_git_read(self):
        check("scripts/forge/git_read.py", "scripts/git_read.py")

    def test_quality_profile(self):
        check("scripts/forge/quality_profile.py", "scripts/quality_profile.py", QUALITY_PROFILE)

    def test_gate(self):
        check("scripts/forge/gate.sh", "scripts/gate.sh", GATE)

    def test_a_script_that_forge_ships_executable_is_executable(self):
        for name in os.listdir(os.path.join(PLUGIN, "scripts")):
            forge = os.path.join(FORGE, "scripts", "forge", name)
            if os.path.isfile(forge):
                with self.subTest(name):
                    self.assertEqual(os.access(os.path.join(PLUGIN, "scripts", name), os.X_OK), os.access(forge, os.X_OK))


class TestsTest(unittest.TestCase):
    """The tests of the scripts are ported too (P1)."""

    def test_git_read(self):
        check("tests/scripts/forge/test_git_read.py", "../tests/test_git_read.py", PLACE)

    def test_quality_profile(self):
        check("tests/scripts/forge/test_quality_profile.py", "../tests/test_quality_profile.py", TEST_QUALITY_PROFILE)

    def test_gate(self):
        check("tests/scripts/test_gate.sh", "../tests/test_gate.sh", TEST_GATE)

    def test_source_root(self):
        source, ported = "tests/scripts/forge/test_source_root.py", "../tests/test_source_root.py"
        waiting = [without(source, ported, case) for case in SOURCE_ROOT_WAITS]
        # Every case of this class waits. It comes back with the first of them.
        waiting.append(Departure("P11", "\n\nclass WrapperScriptTests(WrapperCase):\n", "\n"))
        check(source, ported, PLACE + [RUN] + waiting)

    def test_no_case_waits_for_scripts_that_are_there(self):
        there = [case for case, scripts in SOURCE_ROOT_WAITS.items()
                 if all(os.path.isfile(os.path.join(PLUGIN, "scripts", name)) for name in scripts)]
        self.assertEqual(there, [], "its scripts are ported by now: take the case over from Forge and remove the entry")


if __name__ == "__main__":
    unittest.main()
