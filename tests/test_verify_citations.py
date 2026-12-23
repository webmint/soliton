#!/usr/bin/env python3
"""Tests for <PLUGIN>/scripts/verify_citations.py (stdlib unittest).

Each test builds a throwaway project dir with invented source files and a gate report or spec. All data is invented.

Run: python3 -m unittest discover -s tests -t . -p 'test_verify_citations.py' -v
"""
from __future__ import annotations

import io
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(REPO, "plugin", "scripts")
sys.path.insert(0, SCRIPTS)
import spec_refs  # noqa: E402
import verify_citations as vc  # noqa: E402

WIDGET = "\n".join([
    "class Widget:",              # 1
    "    def spin(self, rate):",  # 2
    "        return rate * 2",    # 3
    "",                           # 4
    "    def stop(self):",        # 5
    "        self.rate = 0",      # 6
    '        say("hi there")',    # 7
    "        return None",        # 8
]) + "\n"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.root = os.path.join(self.tmp, "proj")
        self.write("src/widget.py", WIDGET)
        spec_refs._WALK_CACHE.clear()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write(self, rel, text):
        path = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def run_main(self, mode, path):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = vc.main([mode, path, "--root", self.root])
        return code, out.getvalue(), err.getvalue()

    def report(self, body, name="spec-gate"):
        return self.write("specs/f1/gates/%s.md" % name, body)

    def lines(self, text):
        return text.rstrip("\n").split("\n")


class ReportTests(Base):
    def run_report(self, body):
        code, out, _err = self.run_main("report", self.report(body))
        return code, self.lines(out)

    def test_every_usual_way_to_write_an_empty_section(self):
        for text in ("None", "None found.", "_None._", "No critical findings.", "No findings", "N/A", "\u2014", "(none)"):
            self.assertTrue(vc._NONE_LINE.fullmatch(text.strip("_*()")), text)
        for text in ("None of the callers check the result: crash", "The spec names no file", "No"):
            self.assertFalse(vc._NONE_LINE.fullmatch(text), text)

    def test_clean_report(self):
        code, out = self.run_report(
            "## Warning\n\n### W-1 title\n- `src/widget.py:3` — `return rate * 2`\n\n## Dispositions\n- W-1: fixed\n")
        self.assertEqual((code, out), (0, ["citations: 1 checked, 0 failed"]))

    def test_each_fail_reason(self):
        code, out = self.run_report(
            "## Critical\n### C-1 a\n- `nope/x.py:3` — `not a quote at all`\n"
            "### C-2 b\n- `src/widget.py:99` — `not a quote at all`\n"
            "### C-3 c\n- `src/widget.py:3` — `not there at all`\n"
            "### C-4 d\n- `src/widget.py:3` — `...`\n"
            "### C-5 e\n- `src/widget.py:3` is cited without a quote\n")
        self.assertEqual(code, 1)
        self.assertEqual(out, [
            "C-1 file_missing nope/x.py:3",
            "C-2 line_oob src/widget.py:99",
            "C-3 quote_mismatch src/widget.py:3",
            "C-4 quote_empty src/widget.py:3",
            "C-5 no_quoted_citation -",
            "citations: 5 checked, 5 failed",
        ])

    def test_finding_without_any_citation(self):
        code, out = self.run_report("## Warning\n### W-1 a\nno evidence here\n")
        self.assertEqual((code, out[0]), (1, "W-1 no_quoted_citation -"))

    def test_floor_under_suggestion(self):
        code, out = self.run_report(
            "## Suggestion\n### S-1 [security-floor] leak\n- `src/widget.py:3` — `return rate * 2`\n")
        self.assertEqual((code, out[0]), (1, "S-1 floor_in_suggestion -"))

    def test_floor_under_warning_is_fine(self):
        code, _ = self.run_report("## Warning\n### W-1 [security-floor] x\n- `src/widget.py:3` — `return rate * 2`\n")
        self.assertEqual(code, 0)

    def test_floor_disposition_needs_verified_citation(self):
        body = ("## Warning\n### W-1 [security-floor] x\n- `src/widget.py:3` — `return rate * 2`\n\n## Dispositions\n"
                "- W-1: rejected — it is fine\n")
        code, out = self.run_report(body)
        self.assertEqual((code, out[0]), (1, "W-1 floor_disposition_unverified -"))
        code, out = self.run_report(body.replace("it is fine", "see `src/widget.py:6` — `self.rate = 0`"))
        self.assertEqual(code, 0)
        code, out = self.run_report(body.replace("it is fine", "see `src/widget.py:6` — `nothing like it`"))
        self.assertEqual(code, 1)
        self.assertEqual(out[0], "W-1 quote_mismatch src/widget.py:6")
        self.assertIn("W-1 floor_disposition_unverified -", out)

    def test_floor_disposition_continuation_line_and_other_words(self):
        body = ("## Warning\n### W-1 [security-floor] x\n- `src/widget.py:3` — `return rate * 2`\n\n## Dispositions\n"
                "- W-1: deferred — later\n  evidence: `src/widget.py:8` — `return None`\n")
        self.assertEqual(self.run_report(body)[0], 0)
        self.assertEqual(self.run_report(body.replace("deferred", "fixed").replace("  evidence", "  note"))[0], 0)

    def test_recheck_citations_attributed_to_id(self):
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n\n## Re-check\n### W-1: still open\n"
            "- `src/widget.py:3` — `nothing like it`\n")
        self.assertEqual((code, out[0]), (1, "W-1 quote_mismatch src/widget.py:3"))

    def test_one_good_one_bad_citation(self):
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n- `src/widget.py:6` — `no such text`\n")
        self.assertEqual(out, ["W-1 quote_mismatch src/widget.py:6", "citations: 2 checked, 1 failed"])

    def test_unquoted_citation_in_finding_is_range_checked(self):
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n- also `src/widget.py:99`, `gone/x.py:1`\n")
        self.assertEqual(out[:2], ["W-1 line_oob src/widget.py:99", "W-1 file_missing gone/x.py:1"])

    def test_quote_unclosed(self):
        code, out = self.run_report("## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate\n")
        self.assertIn("W-1 quote_unclosed src/widget.py:3", out)
        self.assertIn("W-1 no_quoted_citation -", out)

    def test_finding_not_heading_and_no_findings(self):
        code, out = self.run_report("## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n- **W-2** bullet\n")
        self.assertEqual(out[0], "W-2 finding_not_heading -")
        code, out = self.run_report("## Critical\n#### C-1 deep\n- `src/widget.py:3` — `return rate * 2`\n")
        self.assertIn("C-1 finding_not_heading -", out)
        code, out = self.run_report("### Critical\n#### C-1 deep\n")
        self.assertEqual(out, ["C-1 finding_not_heading -", "report no_findings_parsed -", "citations: 0 checked, 2 failed"])
        code, out = self.run_report("# Gate\n**Result**: C0 W0 S0.\n")
        self.assertEqual((code, out), (0, ["citations: 0 checked, 0 failed"]))
        code, out = self.run_report("# Gate\nnothing\n")
        self.assertEqual((code, out[0]), (1, "report no_findings_parsed -"))

    def test_duplicate_id_ors_floor_flag(self):
        code, out = self.run_report(
            "## Warning\n### W-1 [security-floor] a\n- `src/widget.py:3` — `return rate * 2`\n"
            "## Suggestion\n### W-1 plain\n- `src/widget.py:3` — `return rate * 2`\n"
            "## Dispositions\n- W-1: rejected — nope\n")
        self.assertEqual(out[:2], ["W-1 duplicate_id -", "W-1 floor_disposition_unverified -"])

    def test_floor_tag_case_insensitive(self):
        code, out = self.run_report(
            "## Suggestion\n### S-1 [Security-Floor] a\n- `src/widget.py:3` — `return rate * 2`\n")
        self.assertEqual(out[0], "S-1 floor_in_suggestion -")

    FLOOR = "## Warning\n### W-1 [security-floor] x\n- `src/widget.py:3` — `return rate * 2`\n\n## Dispositions\n"

    def test_last_disposition_decides(self):
        cite = "see `src/widget.py:6` — `self.rate = 0`"
        code, out = self.run_report(self.FLOOR + "- W-1: rejected — no\n- W-1: rejected — " + cite + "\n")
        self.assertEqual(code, 0)
        code, out = self.run_report(self.FLOOR + "- W-1: rejected — " + cite + "\n- W-1: rejected — no\n")
        self.assertEqual(out[0], "W-1 floor_disposition_unverified -")

    def test_floor_disposition_citation_must_be_in_cited_file(self):
        self.write("src/other.py", "something quotable here\n")
        code, out = self.run_report(self.FLOOR + "- W-1: rejected — `src/other.py:1` — `something quotable`\n")
        self.assertEqual(out[0], "W-1 floor_disposition_unverified -")

    def test_floor_disposition_grouped_backticked_and_words(self):
        cite = " — `src/widget.py:6` — `self.rate = 0`"
        body = ("## Warning\n### W-1 [security-floor] x\n- `src/widget.py:3` — `return rate * 2`\n"
                "### W-2 [security-floor] y\n- `src/widget.py:3` — `return rate * 2`\n\n## Dispositions\n")
        self.assertEqual(self.run_report(body + "- W-1, W-2: rejected" + cite + "\n")[0], 0)
        self.assertEqual(self.run_report(body + "- `W-1`, `W-2`: deferred" + cite + "\n")[0], 0)
        code, out = self.run_report(body + "- W-1, W-2: rejected but also accepted\n")
        self.assertEqual(out[:2], ["W-1 floor_disposition_unverified -", "W-2 floor_disposition_unverified -"])
        self.assertEqual(self.run_report(body + "- W-1, W-2: accepted — rejected later\n")[0], 0)  # word before the dash

    def test_floor_disposition_unparsed(self):
        code, out = self.run_report(self.FLOOR + "W-1 was rejected, see notes\n")
        self.assertEqual(out[0], "W-1 floor_disposition_unparsed -")
        code, out = self.run_report(self.FLOOR + "- W-1: see notes\n")
        self.assertEqual(out[0], "W-1 floor_disposition_unparsed -")

    def test_disposition_word_is_the_first_token(self):
        for text in ("not fixed — recorded for later", "will be fixed in /plan; recorded — later", "fixed? no: rejected — fine"):
            code, out = self.run_report(self.FLOOR + "- W-1: " + text + "\n")
            self.assertEqual(out[0], "W-1 floor_disposition_unparsed -", text)
        for text in ("**rejected** — fine", "`recorded` later"):
            code, out = self.run_report(self.FLOOR + "- W-1: " + text + "\n")
            self.assertEqual(out[0], "W-1 floor_disposition_unverified -", text)
        self.assertEqual(self.run_report(self.FLOOR + "- W-1: fixed — done\n")[0], 0)

    def test_text_before_first_heading_in_severity_section(self):
        good = "### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n"
        for pre in ("1. W-1 numbered", "+ W-1 plus", "| W-1 | table |", "- an id-less bullet", "free prose"):
            code, out = self.run_report("## Warning\n" + pre + "\n" + good)
            self.assertEqual(out[0], "report finding_not_heading -", pre)
        for pre in ("", "None", "None.", "\n"):
            code, out = self.run_report("## Warning\n" + pre + "\n" + good)
            self.assertEqual(code, 0, repr(pre))
        # once per section even with several lines
        code, out = self.run_report("## Warning\nfoo\nbar\n" + good)
        self.assertEqual(out.count("report finding_not_heading -"), 1)

    def test_id_heading_in_a_non_finding_section(self):
        good = "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n"
        code, out = self.run_report(good + "## Checked and passing\n### W-9 nothing\n")
        self.assertEqual(out[0], "W-9 finding_not_heading -")
        code, out = self.run_report("# t\n**Result**: C0 W0 S0\n## Notes\n### C-1 oops\n")
        self.assertEqual(out[0], "C-1 finding_not_heading -")  # C0 W0 S0 does not excuse it
        code, out = self.run_report(good + "## Re-check\n### W-1: still open\n")
        self.assertEqual(code, 0)

    def test_finding_line_in_a_non_finding_section(self):
        code, out = self.run_report("## Critical\nNone.\n## Other notes\n- **W-1** [security-floor] a leak\n")
        self.assertEqual(out[0], "W-1 finding_not_heading -")
        # dispositions and re-check keep their own id lines
        code, out = self.run_report("## Critical\nNone.\n## Dispositions\n- C-1: fixed\n")
        self.assertEqual(code, 0)

    def test_finding_line_forms_after_a_heading(self):
        good = "## Suggestion\n### S-1 a\n- `src/widget.py:3` — `return rate * 2`\n"
        for line in ("1. **S-2 [security-floor]** numbered", "2) **S-2** numbered", "+ S-2 plus", "**S-2** bold alone"):
            code, out = self.run_report(good + line + "\n")
            self.assertEqual(out[0], "S-2 finding_not_heading -", line)
        code, out = self.run_report(good + "1. S-2 numbered prose\n")
        self.assertEqual(code, 0)

    def test_none_variants_in_preamble(self):
        good = "### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n"
        for pre in ("_None._", "*None*", "(none)", "**None**"):
            self.assertEqual(self.run_report("## Warning\n" + pre + "\n" + good)[0], 0, pre)

    def test_prose_starting_with_an_id_is_not_flagged(self):
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\nW-2 is related to this.\n")
        self.assertEqual(code, 0)

    def test_unclosed_fence(self):
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n```\ncode\n")
        self.assertEqual(out[0], "report unclosed_fence -")

    def test_fenced_lines_are_skipped(self):
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n```\n- W-2 in a fence\n### W-3 in a fence\n```\n")
        self.assertEqual(code, 0)
        code, out = self.run_report("## Warning\n```\nin a fence before the first heading\n```\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n")
        self.assertEqual(out[0], "report finding_not_heading -")  # a fence is still non-blank text there

    def test_indented_heading_and_crlf(self):
        text = "## Warning\r\n  ### W-1 a\r\n- `src/widget.py:3` — `return rate * 2`\r\n"
        res = vc.check_report(text, self.root)
        self.assertEqual((res.failures, res.checked), ([], 1))

    def test_unclosed_in_recheck_and_dispositions(self):
        body = ("## Warning\n### W-1 a\n- `src/widget.py:3` — `return rate * 2`\n\n")
        code, out = self.run_report(body + "## Re-check\n### W-1: open\n- `src/widget.py:3` — `oops\n")
        self.assertEqual(out[0], "W-1 quote_unclosed src/widget.py:3")
        code, out = self.run_report(body + "## Dispositions\n- W-1: fixed — `src/widget.py:3` — `oops\n")
        self.assertEqual(out[0], "W-1 quote_unclosed src/widget.py:3")

    def test_output_file(self):
        path = self.report("## Warning\n### W-1 a\n- `src/widget.py:3` — `nothing like it`\n")
        code, out, _ = self.run_main("report", path)
        written = os.path.join(os.path.dirname(path), "spec-gate.citations.txt")
        with open(written, encoding="utf-8") as handle:
            self.assertEqual(handle.read(), out)
        self.assertEqual(code, 1)

    def test_ambiguous_failure_and_note(self):
        self.write("other/widget.py", "different\n" * 8)
        code, out = self.run_report(
            "## Warning\n### W-1 a\n- `widget.py:3` — `return rate * 2`\n### W-2 b\n- `widget.py:3` — `zzz zzz zzz`\n")
        self.assertEqual(code, 1)
        self.assertEqual(out[0], "W-2 quote_mismatch widget.py:3 (ambiguous: 2 candidates, none passes)")
        self.assertIn("note W-1 widget.py:3 ambiguous: 2 candidates, one passes", out)

    CITE = "- `src/widget.py:3` — `return rate * 2`\n"

    def test_new_id_form_clean_report(self):
        code, out = self.run_report(
            "## Critical\n### CRIT-1 a\n" + self.CITE + "## Warning\n### WARN-1 b\n" + self.CITE
            + "## Note\n### NOTE-1 c\n" + self.CITE + "## Re-check\n### CRIT-1: closed\n"
            + "## Dispositions\n- CRIT-1: fixed — done\n- WARN-1, NOTE-1: recorded\n")
        self.assertEqual((code, out), (0, ["citations: 3 checked, 0 failed"]))

    def test_new_id_form_failures(self):
        code, out = self.run_report("## Note\n### NOTE-1 [security-floor] leak\n" + self.CITE)
        self.assertEqual((code, out[0]), (1, "NOTE-1 floor_in_suggestion -"))
        code, out = self.run_report("## Note\n### NOTE-1 a\nno evidence here\n")
        self.assertEqual(out[0], "NOTE-1 no_quoted_citation -")
        code, out = self.run_report("## Warning\n### WARN-1 a\n" + self.CITE + "- **WARN-2** bullet\n")
        self.assertEqual(out[0], "WARN-2 finding_not_heading -")
        code, out = self.run_report("## Critical\n#### CRIT-1 deep\n" + self.CITE)
        self.assertIn("CRIT-1 finding_not_heading -", out)
        code, out = self.run_report("## Warning\n### WARN-1 a\n" + self.CITE + "## Checked and passing\n### NOTE-9 x\n")
        self.assertEqual(out[0], "NOTE-9 finding_not_heading -")

    def test_note_section_title_matches_exactly(self):
        for title in ("Note", "note", "NOTE"):
            code, out = self.run_report("## " + title + "\n### NOTE-1 a\n" + self.CITE)
            self.assertEqual(code, 0, title)
        for title in ("Notes", "Notes and observations", "Note on scope"):
            code, out = self.run_report("# t\n**Result**: C0 W0 N0\n## " + title + "\n### NOTE-1 a\n" + self.CITE)
            self.assertEqual(out[0], "NOTE-1 finding_not_heading -", title)
        code, out = self.run_report("## Warnings\n### WARN-1 a\n" + self.CITE)  # the other severities keep the prefix match
        self.assertEqual(code, 0)

    def test_clean_count_line_both_forms(self):
        for count in ("C0 W0 N0", "C0 W0 S0"):
            code, out = self.run_report("# Gate\n**Result**: " + count + ".\n")
            self.assertEqual((code, out), (0, ["citations: 0 checked, 0 failed"]), count)
        code, out = self.run_report("# Gate\n**Result**: C0 W1 N0.\n")
        self.assertEqual(out[0], "report no_findings_parsed -")

    def test_old_form_report_keeps_a_free_text_note_section(self):
        # a 1.39-era report: `## Note` is a plain section there, as before the new forms
        for body in ("# Gate\n**Result**: C0 W0 S0.\n## Note\nThe spec reads well.\n",
                     "# Gate\n## Warning\n### W-1 a\n" + self.CITE + "## Note\nThe spec reads well.\n",
                     "## Suggestion\n### S-1 a\n" + self.CITE + "## Note\nThe spec reads well.\n"):
            self.assertEqual(self.run_report(body)[0], 0, body)
        # a new-form report: `## Note` is a severity section, so prose before its first finding is flagged
        code, out = self.run_report("# Gate\n**Result**: C0 W0 N0.\n## Note\nThe spec reads well.\n")
        self.assertEqual((code, out[0]), (1, "report finding_not_heading -"))

    def test_old_and_new_ids_in_one_report(self):
        # a report keeps the form it was started with; the parser does not enforce that, it accepts both
        code, out = self.run_report("## Warning\n### W-1 a\n" + self.CITE + "### WARN-2 b\n" + self.CITE
                                    + "## Suggestion\n### S-1 c\n" + self.CITE)
        self.assertEqual((code, out), (0, ["citations: 3 checked, 0 failed"]))


class SnapshotTests(Base):
    """Finding citations of the gate's own spec verify against the spec as reviewed (gates/spec.reviewed-*.md)."""
    REVIEWED = "# Spec\n\n## 3. Desired Behavior\n\nThe widget stops at the limit.\n"
    FIXED = "# Spec\n\n## 1. Added\n\nNew text.\n\n## 3. Desired Behavior\n\nThe widget halts at the cap.\n"

    def setUp(self):
        super().setUp()
        self.write("specs/f1/spec.md", self.FIXED)

    def run_report(self, body):
        code, out, _err = self.run_main("report", self.report(body))
        return code, self.lines(out)

    def test_moved_spec_line_verifies_against_the_snapshot(self):
        self.write("specs/f1/gates/spec.reviewed-0123456789ab.md", self.REVIEWED)
        code, out = self.run_report("## Warning\n### W-1 a\n- `specs/f1/spec.md:5` — `The widget stops at the limit.`\n")
        self.assertEqual(code, 0)
        self.assertEqual(out, [
            "note W-1 specs/f1/spec.md:5 verified against the reviewed spec spec.reviewed-0123456789ab.md",
            "citations: 1 checked, 0 failed"])

    def test_current_spec_is_tried_first(self):
        self.write("specs/f1/gates/spec.reviewed-0123456789ab.md", self.REVIEWED)
        code, out = self.run_report("## Warning\n### W-1 a\n- `specs/f1/spec.md:9` — `The widget halts at the cap.`\n")
        self.assertEqual((code, out), (0, ["citations: 1 checked, 0 failed"]))

    def test_a_quote_in_no_version_still_fails(self):
        self.write("specs/f1/gates/spec.reviewed-0123456789ab.md", self.REVIEWED)
        code, out = self.run_report("## Warning\n### W-1 a\n- `specs/f1/spec.md:5` — `The widget never stops.`\n")
        self.assertEqual((code, out), (1, ["W-1 quote_mismatch specs/f1/spec.md:5", "citations: 1 checked, 1 failed"]))

    def test_no_snapshot_no_fallback(self):
        code, out = self.run_report("## Warning\n### W-1 a\n- `specs/f1/spec.md:5` — `The widget stops at the limit.`\n")
        self.assertEqual(code, 1)

    def test_a_code_citation_never_uses_a_snapshot(self):
        self.write("specs/f1/gates/spec.reviewed-0123456789ab.md", WIDGET)
        code, out = self.run_report("## Warning\n### W-1 a\n- `src/widget.py:3` — `not in the code at all`\n")
        self.assertEqual(out[0], "W-1 quote_mismatch src/widget.py:3")

    def test_an_ambiguous_suffix_never_uses_a_snapshot(self):
        self.write("specs/f2/spec.md", self.FIXED)
        self.write("specs/f1/gates/spec.reviewed-0123456789ab.md", self.REVIEWED)
        code, out = self.run_report("## Warning\n### W-1 a\n- `spec.md:5` — `The widget stops at the limit.`\n")
        self.assertEqual(code, 1)

    def test_a_symlinked_snapshot_is_skipped(self):
        outside = os.path.join(self.tmp, "outside.md")
        with open(outside, "w", encoding="utf-8") as handle:
            handle.write(self.REVIEWED)
        os.makedirs(os.path.join(self.root, "specs/f1/gates"), exist_ok=True)
        os.symlink(outside, os.path.join(self.root, "specs/f1/gates/spec.reviewed-0123456789ab.md"))
        code, out = self.run_report("## Warning\n### W-1 a\n- `specs/f1/spec.md:5` — `The widget stops at the limit.`\n")
        self.assertEqual(code, 1)

    def test_snapshot_end_to_end_with_spec_lint_record(self):
        import importlib.util
        spec_file = os.path.join(SCRIPTS, "spec_lint.py")
        loader = importlib.util.spec_from_file_location("spec_lint_e2e", spec_file)
        sl = importlib.util.module_from_spec(loader)
        loader.loader.exec_module(sl)
        self.write("specs/f1/spec.md", self.REVIEWED)
        self.report("# Gate\n\n## Warning\n### W-1 a\n- `specs/f1/spec.md:5` — `The widget stops at the limit.`\n")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(sl.main(["hash", "specs/f1", "--record", "--root", self.root]), 0)
        self.write("specs/f1/spec.md", self.FIXED)
        code, out, _err = self.run_main("report", os.path.join(self.root, "specs/f1/gates/spec-gate.md"))
        self.assertEqual(code, 0)
        self.assertTrue(self.lines(out)[0].startswith("note W-1 specs/f1/spec.md:5 verified against the reviewed spec"))


class SpecTests(Base):
    def spec(self, body):
        return self.write("specs/f1/spec.md", body)

    def test_spec_mode_and_request_skipped(self):
        path = self.spec(
            "# Spec\n## Request (verbatim)\n`ghost.py:1` `x`\n## Context\n"
            "unquoted `src/widget.py:3` fine, `src/widget.py:1-8` fine, `src/widget.py:3` — `return rate * 2` fine\n"
            "bad `ghost.py:1` and `src/widget.py:20` and `src/widget.py:3` — `nothing like it`\n")
        code, out, _ = self.run_main("spec", path)
        self.assertEqual(code, 1)
        self.assertEqual(self.lines(out), [
            "L6 file_missing ghost.py:1",
            "L6 line_oob src/widget.py:20",
            "L6 quote_mismatch src/widget.py:3",
            "citations: 6 checked, 3 failed",
        ])
        written = os.path.join(self.root, "specs/f1/gates/spec.citations.txt")
        with open(written, encoding="utf-8") as handle:
            self.assertEqual(handle.read(), out)

    def test_spec_clean_creates_gates_dir(self):
        path = self.spec("## Context\n`src/widget.py:2-3`\n")
        code, out, _ = self.run_main("spec", path)
        self.assertEqual((code, out), (0, "citations: 1 checked, 0 failed\n"))
        self.assertTrue(os.path.isdir(os.path.join(self.root, "specs/f1/gates")))


class UsageTests(Base):
    def test_missing_file_is_2(self):
        code, _out, err = self.run_main("report", os.path.join(self.root, "nope.md"))
        self.assertEqual(code, 2)
        self.assertIn("cannot read", err)

    def test_bad_mode_and_root(self):
        with redirect_stderr(io.StringIO()):
            self.assertEqual(vc.main(["bogus", "x"]), 2)
            self.assertEqual(vc.main([]), 2)
        path = self.spec_path = self.write("s.md", "x\n")
        with redirect_stderr(io.StringIO()):
            self.assertEqual(vc.main(["spec", path, "--root", os.path.join(self.tmp, "none")]), 2)


if __name__ == "__main__":
    unittest.main()
