#!/usr/bin/env python3
"""Tests for <PLUGIN>/scripts/check-enforcement-map.py and the layers and catalogTests sections of
<PLUGIN>/scripts/quality_profile.py (stdlib unittest; Python 3.9+).

A throwaway repository root holds a rules document, a lint config, a test file and a gate file, so every tag kind can
resolve or fail on purpose. All rule ids and names are invented.

Run: python3 -m unittest discover -s tests -t . -v
"""
from __future__ import annotations

import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(REPO, "plugin", "scripts")
sys.path.insert(0, SCRIPTS)
import quality_profile  # noqa: E402

_spec = importlib.util.spec_from_file_location("check_enforcement_map",
                                               os.path.join(SCRIPTS, "check-enforcement-map.py"))
checker = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checker)

HEADING = "## Enforcement"
DOC = """# Rules

**R-1. First rule.**
**R-2. Second rule.**

## Enforcement

| Rule | Enforcement | Notes |
|------|-------------|-------|
| R-1 | `lint:acme/no-foo`, `test:tests/foo.test.txt` | covered |
| R-2 | `review-only` | judgement |

## Later
"""


class MapCase(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)
        for rel, text in {
            ".claude/placeholder": "",
            "rules.md": DOC,
            "lint.config": "rules: { 'acme/no-foo': 'error' }\n",
            "tests/foo.test.txt": "ok\n",
            "gates/gate.md": "- **G-1** Reuse is checked.\n",
        }.items():
            self.write(rel, text)
        self.profile = os.path.join(self.repo, ".claude", "quality-profile.json")
        self.write_profile()

    def write(self, rel: str, text: str) -> None:
        path = os.path.join(self.repo, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def write_raw_profile(self, profile: dict) -> None:
        self.write(".claude/quality-profile.json", json.dumps(profile))

    def write_profile(self, **overrides: object) -> None:
        profile = {
            "ratchets": [{"name": "dup", "countCommand": "echo 1"}],
            "baselineFile": ".quality/baseline.json",
            "enforcementMap": {
                "doc": "rules.md",
                "heading": HEADING,
                "rulePattern": r"^\*\*(R-\d+)\.",
                "lintConfigs": ["lint.config"],
                "gateFiles": ["gates/*.md"],
            },
        }
        profile.update(overrides)
        self.write(".claude/quality-profile.json", json.dumps(profile))

    def run_check(self) -> tuple[int, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = checker.run(self.profile)
        return code, out.getvalue() + err.getvalue()

    def set_doc(self, rows: str) -> None:
        self.write("rules.md", DOC.split("| R-1")[0] + rows + "\n\n## Later\n")


class EnforcementMapTests(MapCase):
    def test_a_named_skill_counts_with_the_step_files_it_reads(self) -> None:
        """Soliton moves steps from a skill into a step file; the project's map names the skill."""
        self.addCleanup(setattr, quality_profile, "HARNESS", quality_profile.HARNESS)
        quality_profile.HARNESS = os.path.join(self.repo, "a [plugin]")
        self.write("a [plugin]/skills/look/SKILL.md", "Read _part.md")
        self.write("a [plugin]/lib/_part.md", "PHASE 4: Moved Check")
        self.set_doc("| R-1 | `gate:PHASE 4: Moved Check` | |\n| R-2 | review-only | |")
        section = {"doc": "rules.md", "heading": HEADING, "rulePattern": r"^\*\*(R-\d+)\.", "lintConfigs": ["lint.config"]}
        for gate_files, found in ((["$CLAUDE_PLUGIN_ROOT/skills/look/SKILL.md"], False), (["gates/*.md"], True)):
            self.write_profile(enforcementMap={**section, "gateFiles": gate_files})
            self.assertEqual("gate text `PHASE 4: Moved Check`" in self.run_check()[1], found, gate_files)

    def test_an_invalid_section_exits_2_without_a_traceback(self) -> None:
        # rulePattern without a capture group used to raise IndexError, a missing lintConfigs KeyError.
        section = {"doc": "rules.md", "heading": HEADING, "rulePattern": r"^\*\*R-\d+"}
        self.write_profile(enforcementMap=section)
        code, out = self.run_check()
        self.assertEqual(code, 2)
        for problem in ("enforcementMap.lintConfigs: missing", "enforcementMap.gateFiles: missing",
                        "enforcementMap.rulePattern: needs a capture group (the rule id)"):
            self.assertIn(problem, out)
        self.assertNotIn("Traceback", out)

    def test_a_resolving_map_passes(self) -> None:
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertIn("2 rules, 1 machine-checked, 1 review-only", out)

    def test_a_lint_rule_that_is_not_configured_fails(self) -> None:
        self.set_doc("| R-1 | `lint:acme/no-bar` | x |\n| R-2 | `review-only` | y |")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("lint rule `acme/no-bar` is not configured", out)

    def test_a_lint_id_is_not_matched_inside_a_longer_id(self) -> None:
        self.write("lint.config", "rules: { 'acme/no-foo-extra': 'error' }\n")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("acme/no-foo", out)

    def test_a_missing_test_file_fails(self) -> None:
        self.set_doc("| R-1 | `test:tests/gone.test.txt` | x |\n| R-2 | `review-only` | y |")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("test file `tests/gone.test.txt` does not exist", out)

    def test_gate_and_ratchet_tags_resolve_or_fail(self) -> None:
        self.set_doc("| R-1 | `gate:G-1`, `ratchet:dup` | x |\n| R-2 | `gate:G-9` | y |")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("R-2: gate text `G-9`", out)
        self.assertNotIn("R-1:", out)
        self.set_doc("| R-1 | `ratchet:nope` | x |\n| R-2 | `review-only` | y |")
        self.assertIn("ratchet `nope` is not defined", self.run_check()[1])

    def test_a_row_without_a_tag_and_a_mixed_review_only_row_fail(self) -> None:
        self.set_doc("| R-1 | none | x |\n| R-2 | `review-only`, `gate:G-1` | y |")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("R-1: no enforcement tag", out)
        self.assertIn("R-2: review-only cannot be combined", out)

    def test_a_declared_rule_without_a_row_fails(self) -> None:
        self.set_doc("| R-1 | `gate:G-1` | x |")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("R-2: declared in the rules document but missing", out)

    def test_an_unknown_tag_kind_fails(self) -> None:
        self.set_doc("| R-1 | `magic:x` | x |\n| R-2 | `review-only` | y |")
        self.assertIn("unknown tag `magic:x`", self.run_check()[1])

    def test_a_missing_heading_is_unusable(self) -> None:
        self.write("rules.md", "# Rules\n")
        self.assertEqual(self.run_check()[0], 2)

    def test_a_separate_rules_doc_declares_the_rule_ids(self) -> None:
        section = {"doc": "rules.md", "heading": HEADING, "rulePattern": r"^\*\*(R-\d+)\.",
                   "lintConfigs": ["lint.config"], "gateFiles": ["gates/*.md"], "rulesDoc": "constitution.md"}
        self.write("constitution.md", "# Constitution\n\n**R-1.** one\n\n**R-9.** nine\n")
        self.write_profile(enforcementMap=section)
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("R-9: declared in the rules document but missing from the enforcement map", out)
        self.write("constitution.md", "# Constitution\n\n**R-1.** one\n")
        self.assertEqual(self.run_check()[0], 0, self.run_check()[1])
        self.write("constitution.md", "# Constitution\n")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("matches no line of constitution.md", out)
        os.remove(os.path.join(self.repo, "constitution.md"))
        self.assertEqual(self.run_check()[0], 2)

    def test_a_rule_that_is_switched_off_is_not_configured(self) -> None:
        for text, off in (('"no-x": "off"', True), ("no-x: 0,", True), ('"no-x": ["off", {}]', True),
                          ('"no-x": "error"', False), ('"no-x": "off"\n"no-x": "error"', False), ("extends: no-x", False)):
            self.assertEqual(checker.switched_off("no-x", text), off, text)
        self.write("gates/a.md", "**Gate**: off — set to `off` to skip\n\nSG-1\n")
        self.write("gates/b.md", "**Gate**: on — set to `off` to skip\n\nSG-2\n")
        text = checker.read_all(self.repo, ["gates/a.md", "gates/b.md"])
        self.assertEqual(("SG-1" in text, "SG-2" in text), (False, True))

    def test_what_stands_in_a_code_fence_is_an_example(self) -> None:
        example = "```markdown\n## Enforcement\n\n| Rule | Enforcement |\n|---|---|\n| R-7 | `gate:G-7` |\n\n**R-8. An example.**\n```\n"
        self.write("rules.md", DOC.replace("## Enforcement\n", example + "\n## Enforcement\n~~~\n# an example\n| R-9 | none |\n~~~\n", 1))
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertIn("2 rules, 1 machine-checked", out)

    def test_a_longer_fence_holds_a_shorter_one(self) -> None:
        self.write("rules.md", DOC + "\n````\n```\n**R-8. Still an example.**\n```\n````\n\n**R-3. A real one.**\n")
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("R-3: declared", out)
        self.assertNotIn("R-8", out)

    def test_an_unset_key_prints_one_line_and_passes(self) -> None:
        for profile in ({"enforcementMap": {}, "ratchets": []}, {}):
            self.write_raw_profile(profile)
            code, out = self.run_check()
            self.assertEqual(code, 0, out)
            self.assertEqual(out.splitlines(), ["enforcement-map: enforcementMap is unset in the binding; no map to check"])

    def test_unset_ratchets_leave_a_ratchet_tag_unresolved(self) -> None:
        self.write_profile(ratchets=[], baselineFile="")
        self.set_doc("| R-1 | `ratchet:dup` | x |\n| R-2 | `review-only` | y |")
        code, out = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("ratchet `dup` is not defined in the profile", out)

    def test_a_wrong_type_is_unusable_and_a_missing_profile_is_unset(self) -> None:
        self.write_raw_profile({"enforcementMap": "rules.md"})
        self.assertEqual(self.run_check()[0], 2)
        os.remove(self.profile)
        self.assertEqual(self.run_check(), (0, "enforcement-map: no .claude/quality-profile.json; run python3 \"" + SCRIPTS + "/quality_profile.py\" init\n"))


class ProfileSectionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)
        os.makedirs(os.path.join(self.repo, "src", "mod", "ui"))

    def problems(self, profile: dict) -> list[str]:
        return quality_profile.validate(profile, repo=self.repo)

    def test_a_valid_layers_section_passes(self) -> None:
        layers = {
            "scope": "src/mod/",
            "layers": [
                {"name": "top", "dirs": ["ui"], "mayImport": ["low"]},
                {"name": "low", "dirs": ["io"], "mayImport": []},
            ],
            "sharedDirs": ["types"],
        }
        self.assertEqual(self.problems({"layers": layers}), [])

    def test_layers_reject_unknown_targets_shared_dirs_in_a_layer_and_self_reference(self) -> None:
        layers = {
            "scope": "src/mod/",
            "layers": [
                {"name": "top", "dirs": ["ui"], "mayImport": ["ghost", "top"]},
                {"name": "low", "dirs": ["ui"], "mayImport": []},
            ],
            "sharedDirs": ["ui"],
        }
        found = self.problems({"layers": layers})
        self.assertIn("layers.layers[0].mayImport: unknown layer: ghost", found)
        self.assertIn("layers.layers[0].mayImport: a layer lists itself", found)
        self.assertIn("layers.layers: a directory belongs to two layers", found)
        self.assertIn("layers.sharedDirs: a shared directory is also a layer directory", found)

    def test_catalog_tests_must_exist(self) -> None:
        self.assertEqual(len(self.problems({"catalogTests": ["nope.sql"]})), 1)


# The two parts of a checklist (009-3)
GENERAL = """# Checklist: task-review

**Gate**: on. A project switches this gate off with `**Gate**: off` in its own part.

## Items

- **TR-01** Errors are handled. — seed
- **TR-02** Names are clear, on top of TR-01. — seed
"""
OTHER = """# Checklist: test-lens

**Gate**: on

- **TL-01** Tests fail first; TR-01 is about the code. — seed
"""


class ChecklistPartsTests(MapCase):
    """An entry of `gateFiles` that begins with `$CLAUDE_PLUGIN_ROOT/` (plan 009, EM1), in a plugin that a test makes."""

    def setUp(self) -> None:
        super().setUp()
        self.plugin = os.path.join(os.path.realpath(self.repo), "a [plugin]")
        self.write("a [plugin]/checklists/task-review.md", GENERAL)
        self.write("a [plugin]/checklists/test-lens.md", OTHER)
        before, quality_profile.HARNESS = quality_profile.HARNESS, self.plugin
        self.addCleanup(setattr, quality_profile, "HARNESS", before)
        self.gate_files("$CLAUDE_PLUGIN_ROOT/checklists/*.md")

    def gate_files(self, *entries: str) -> None:
        self.write_profile(enforcementMap={"doc": "rules.md", "heading": HEADING, "rulePattern": r"^\*\*(R-\d+)\.",
                                           "lintConfigs": ["lint.config"], "gateFiles": list(entries)})

    def project_part(self, *lines: str, gate: str = "on", name: str = "task-review") -> None:
        """The form of the plugin with these lines under its heading "Items"."""
        with open(os.path.join(REPO, "plugin", "templates", "checklist.local.md"), encoding="utf-8") as handle:
            form = handle.read()
        self.assertIn("\n**Gate**: on\n", form)
        self.write(f".claude/soliton/checklists/{name}.local.md",
                   form.replace("\n**Gate**: on\n", f"\n**Gate**: {gate}\n") + "\n" + "\n".join(lines) + "\n")

    def counts(self, text: str) -> bool:
        """Whether a rule may name `text` as its gate."""
        self.set_doc(f"| R-1 | `gate:{text}` | x |\n| R-2 | `review-only` | y |")
        code, out = self.run_check()
        self.assertEqual(out.splitlines(),
                         ["enforcement-map: ok (2 rules, 1 machine-checked, 1 review-only)"] if code == 0 else
                         [f"enforcement-map: R-1: gate text `{text}` is not in any gate file that is on"])
        return code == 0

    def test_a_general_item_counts_with_and_without_a_part_of_the_project(self) -> None:
        self.assertTrue(self.counts("TR-01"))
        self.assertTrue(self.counts("Errors are handled."))
        self.assertFalse(self.counts("TR-03"))
        self.project_part("- **TR-01** — escape 001/E1")
        self.assertTrue(self.counts("TR-01"))
        self.assertTrue(self.counts("Errors are handled."))

    def test_an_item_of_the_project_counts_and_the_text_around_the_items_does_not(self) -> None:
        self.project_part("- **TR-502** Money is in cents. — escape 001/E1")
        self.assertTrue(self.counts("TR-502"))
        self.assertTrue(self.counts("Money is in cents."))
        self.assertFalse(self.counts("TR-501"))  # the example in the form
        self.assertFalse(self.counts("TR-NN"))

    def test_a_note_on_a_general_item_that_is_gone_counts_as_nothing(self) -> None:
        self.project_part("- **TR-09** — escape 001/E1", "- **TR-500** — escape 001/E2")
        self.assertFalse(self.counts("TR-09"))
        self.assertFalse(self.counts("TR-500"))

    def test_an_item_that_is_off_does_not_count_where_another_text_names_it_either(self) -> None:
        self.project_part("- **TR-01** off: errors are results here", "- **TR-501** Instead of TR-01: results. — audit")
        self.assertFalse(self.counts("TR-01"))
        self.assertFalse(self.counts("Errors are handled."))
        for text in ("TR-02", "TR-501", "TL-01"):
            self.assertTrue(self.counts(text), text)

    def test_an_item_of_the_project_that_is_off_does_not_count(self) -> None:
        self.project_part("- **TR-501** Money is in cents. — audit", "- **TR-501** off: no money here")
        self.assertFalse(self.counts("TR-501"))
        self.assertFalse(self.counts("Money is in cents."))

    def test_the_ids_of_every_shipped_checklist_can_be_off_and_of_the_project(self) -> None:
        quality_profile.HARNESS = os.path.join(REPO, "plugin")
        for name, letters in (("spec-gate", ("SG-",)), ("plan-gate", ("PG-A", "PG-S", "PG-Q")),
                              ("breakdown-gate", ("BG-",)), ("task-review", ("TR-",)), ("test-lens", ("TL-",))):
            self.project_part(*(line for x in letters for line in (f"- **{x}01** off: not here",
                                                                   f"- **{x}501** Our own check. — audit")), name=name)
            for x in letters:
                with self.subTest(x):
                    self.assertFalse(self.counts(f"{x}01"))
                    self.assertTrue(self.counts(f"{x}02"))
                    self.assertTrue(self.counts(f"{x}501"))

    def test_a_line_in_the_part_of_another_checklist_does_not_take_an_item_out(self) -> None:
        self.project_part("- **TR-01** off: wrong file", name="test-lens")
        self.assertTrue(self.counts("TR-01"))

    def test_a_gate_that_is_off_counts_as_empty_in_both_parts(self) -> None:
        self.project_part("- **TR-501** Money is in cents. — audit", gate="off")
        for text in ("TR-01", "TR-02", "TR-501", "Errors are handled.", "Money is in cents."):
            self.assertFalse(self.counts(text), text)
        self.assertTrue(self.counts("TL-01"))

    def test_a_file_of_the_project_is_read_as_before(self) -> None:
        self.gate_files("gates/*.md")
        self.assertTrue(self.counts("G-1"))
        self.assertFalse(self.counts("TR-01"))
        self.gate_files("gates/*.md", "$CLAUDE_PLUGIN_ROOT/checklists/*.md")
        self.project_part("- **TR-01** off: not here")
        self.write("gates/own.md", "TR-01 as our own text\n")
        self.assertTrue(self.counts("TR-01"))

    def test_a_file_of_the_plugin_that_is_no_checklist_has_no_part_of_the_project(self) -> None:
        self.write("a [plugin]/lib/task-review.md", "- **TR-01** in a step file\n")
        self.gate_files("$CLAUDE_PLUGIN_ROOT/lib/*.md")
        self.project_part("- **TR-501** Money is in cents. — audit", gate="off")
        self.assertTrue(self.counts("TR-01"))
        self.assertFalse(self.counts("TR-501"))

    def test_the_plugin_is_the_one_the_script_stands_in_wherever_that_is(self) -> None:
        shutil.copytree(SCRIPTS, os.path.join(self.plugin, "scripts"), ignore=shutil.ignore_patterns("__pycache__"))
        os.makedirs(os.path.join(self.repo, ".claude", "soliton"))
        for text, code in (("TR-02", 0), ("TR-03", 1)):  # the shipped checklist has a TR-03
            self.set_doc(f"| R-1 | `gate:{text}` | x |\n| R-2 | `review-only` | y |")
            done = subprocess.run([sys.executable, os.path.join(self.plugin, "scripts", "check-enforcement-map.py")],
                                  cwd=self.repo, env={**os.environ, "CLAUDE_PLUGIN_ROOT": os.path.join(REPO, "plugin")},
                                  capture_output=True, text=True)
            self.assertEqual(done.returncode, code, done.stdout + done.stderr)

    def test_the_example_in_the_description_finds_the_shipped_checklists(self) -> None:
        self.assertIn('"gateFiles": ["$CLAUDE_PLUGIN_ROOT/checklists/*.md"]', checker.__doc__)
        quality_profile.HARNESS = os.path.join(REPO, "plugin")
        for text in ("SG-01", "PG-A01", "PG-S01", "PG-Q01", "BG-01", "TR-01", "TL-01"):
            self.assertTrue(self.counts(text), text)


if __name__ == "__main__":
    unittest.main()
