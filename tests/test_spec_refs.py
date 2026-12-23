#!/usr/bin/env python3
"""Tests for <PLUGIN>/scripts/spec_refs.py (stdlib unittest).

Each test builds a throwaway project dir with invented source files. All data is invented.

Run: python3 -m unittest discover -s tests -t . -p 'test_spec_refs.py' -v
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(REPO, "plugin", "scripts")
sys.path.insert(0, SCRIPTS)
import spec_refs  # noqa: E402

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

    def lines(self, text):
        return text.rstrip("\n").split("\n")


class ParseTests(unittest.TestCase):
    def cites(self, text):
        return list(spec_refs.iter_citations(text))

    def test_code_span_quote_with_separators(self):
        for sep in (" — ", " – ", " - ", ": ", " "):
            c = self.cites("see `a/b.py:3`%s`return rate`" % sep)
            self.assertEqual((c[0].path, c[0].start, c[0].end, c[0].quote), ("a/b.py", 3, None, "return rate"), sep)

    def test_double_and_curly_quotes(self):
        self.assertEqual(self.cites('`a.py:3` — "x y"')[0].quote, "x y")
        self.assertEqual(self.cites("`a.py:3` — “x y”")[0].quote, "x y")

    def test_quote_with_double_quote_in_code_span(self):
        c = self.cites('`a.py:7` — `say("hi there")`')
        self.assertEqual(c[0].quote, 'say("hi there")')

    def test_double_backtick_span(self):
        c = self.cites("`a.py:2-3` — `` x = `y` ``")
        self.assertEqual(c[0].quote, "x = `y`")
        self.assertEqual(c[0].end, 3)

    def test_unclosed_run_is_literal(self):
        self.assertEqual(self.cites("`a.py:3` — ``oops`"), [spec_refs.Citation(1, "a.py", 3, None, None, True)])

    def test_an_en_dash_and_a_list_are_checked_part_by_part(self):
        found = [(c.start, c.end, c.quote) for c in self.cites("`a/b.py:1\u20135` and `a/b.py:7, 9-12` — `return x`")]
        self.assertEqual(found, [(1, 5, None), (7, None, "return x"), (9, 12, None)])

    def test_unquoted_and_non_citations(self):
        c = self.cites("`a.py:3` and `localhost:3000` and `:12` and `plain`")
        self.assertEqual([x.path for x in c], ["a.py"])
        self.assertIsNone(c[0].quote)

    def test_backslash_escaped_backtick_is_literal(self):
        self.assertEqual(self.cites("\\`a.py:3` `return rate * 2`"), [])

    def test_url_is_not_a_citation(self):
        self.assertEqual(self.cites("`http://x.com/a.py:3` `return rate * 2`"), [])

    def test_unquoted_shapes(self):
        c = self.cites("`localhost:3000` and `127.0.0.1:80` and `HH:30` and `Makefile:3` and `a/b:4` and `main.py:5`")
        self.assertEqual([x.path for x in c], ["a/b", "main.py"])
        c = self.cites("`Makefile:3` — `all: build`")
        self.assertEqual((c[0].path, c[0].quote), ("Makefile", "all: build"))

    def test_escaped_pipe_in_quote(self):
        self.assertEqual(self.cites("| `a.py:3` — `x \\| y` |")[0].quote, "x | y")
        self.assertEqual(self.cites("  | `a.py:3` — `x \\| y` |")[0].quote, "x | y")
        # outside a table row the backslash stays: a shell quote
        self.assertEqual(self.cites("`a.py:3` — `grep 'foo\\|bar' file.txt`")[0].quote, "grep 'foo\\|bar' file.txt")

    def test_unclosed_run_after_span_flagged(self):
        c = self.cites("`a.py:3` — `oops")
        self.assertTrue(c[0].unclosed)
        self.assertFalse(self.cites("`a.py:3` and later `x`")[0].unclosed)

    def test_fence_info_string_and_closing_rules(self):
        fu = spec_refs.fence_update
        self.assertEqual(fu(None, "```python"), "```")
        self.assertIsNone(fu(None, "```not `a` fence"))  # a backtick fence's info string has no backtick
        self.assertEqual(fu(None, "~~~ a `b`"), "~~~")
        self.assertEqual(fu("```", "``` trailing"), "```")  # trailing text: not a closer
        self.assertIsNone(fu("```", "```   "))
        self.assertEqual(fu("```", "~~~"), "```")

    def test_fence_closes_only_on_long_enough_run(self):
        text = "````\n## not\n```\n## still not\n````\n## Real\nx\n"
        self.assertEqual([s.title for s in spec_refs.split_sections(text)], ["", "Real"])
        self.assertEqual([s.title for s in spec_refs.split_sections("   ## Indented\nx\n    ## Code\n")], ["Indented"])

    def test_line_numbers(self):
        c = self.cites("x\n\n`a.py:1` `not a quote at all`\n")
        self.assertEqual(c[0].line, 3)

    def test_split_sections(self):
        text = "intro\n## One\na\n```\n## not\n```\n## Two\nb\n"
        secs = spec_refs.split_sections(text)
        self.assertEqual([(s.title, s.line, s.first) for s in secs], [("", 0, 1), ("One", 2, 3), ("Two", 7, 8)])
        self.assertIn("## not", secs[1].body)


class QuoteTests(unittest.TestCase):
    L = WIDGET.split("\n")[:-1]

    def check(self, start, end, quote):
        return spec_refs.check_quote(self.L, start, end, quote)

    def test_range_is_inside_window(self):
        self.assertIsNone(self.check(2, 3, "return rate * 2"))
        self.assertIsNone(self.check(2, 3, "def spin(self, rate): return"))  # whitespace-normalised, spans lines
        self.assertEqual(self.check(2, 3, "self.rate = 0"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_single_line_starts_on_n_and_runs_on(self):
        self.assertIsNone(self.check(2, None, "def spin(self, rate): return rate * 2"))
        # "def spin(self" is on line 2 only: a single `path:3` needs the quote to START on line 3
        self.assertEqual(self.check(3, None, "def spin(self"), spec_refs.REASON_QUOTE_MISMATCH)
        self.assertEqual(self.check(4, None, "def stop(self)"), spec_refs.REASON_QUOTE_MISMATCH)  # blank line N

    def test_single_line_window_is_50_lines(self):
        lines = ["start here"] + ["filler"] * 60 + ["far away"]
        self.assertIsNone(spec_refs.check_quote(lines, 1, None, "start here filler"))
        self.assertEqual(spec_refs.check_quote(lines, 1, None, "start here far away"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_ellipsis_fragments_in_order(self):
        self.assertIsNone(self.check(1, 8, "class Widget: … return None"))
        self.assertIsNone(self.check(1, 8, "class Widget: ... def stop"))
        self.assertEqual(self.check(1, 8, "return None … class Widget:"), spec_refs.REASON_QUOTE_MISMATCH)
        self.assertEqual(self.check(1, 3, "class Widget: … return None"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_repeated_fragment_needs_two_occurrences(self):
        lines = ["one spin only here"]
        self.assertEqual(spec_refs.check_quote(lines, 1, 1, "spin … spin"), spec_refs.REASON_QUOTE_MISMATCH)
        self.assertIsNone(spec_refs.check_quote(["spin and spin"], 1, 1, "spin … spin"))

    def test_window_boundary_lines_50_and_51(self):
        lines = ["start here"] + ["filler"] * 48 + ["alpha-in", "omega-out"]  # lines 50 and 51
        self.assertIsNone(spec_refs.check_quote(lines, 1, None, "start here … alpha-in"))
        self.assertEqual(spec_refs.check_quote(lines, 1, None, "start here … omega-out"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_leading_and_trailing_ellipsis_dropped(self):
        self.assertIsNone(self.check(2, 3, "... return rate * 2"))
        self.assertIsNone(self.check(2, 3, "def spin(self, rate): …"))
        self.assertEqual(self.check(2, 3, "… ..."), spec_refs.REASON_QUOTE_EMPTY)

    def test_ellipsis_without_spaces_literal_then_gap(self):
        lines = ["call spin(...) now", "other(111, 222)"]
        self.assertIsNone(spec_refs.check_quote(lines, 1, None, "call spin(...) now"))  # literal
        self.assertIsNone(spec_refs.check_quote(lines, 2, None, "other(...222)"))  # gap retry
        self.assertEqual(spec_refs.check_quote(lines, 2, None, "other(...999)"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_gap_retry_needs_long_fragments(self):
        self.assertEqual(spec_refs.check_quote(["a e e e"], 1, None, "a...e...e...e"), spec_refs.REASON_QUOTE_TOO_SHORT)
        # tiny gap fragments are dropped, the rest is matched
        self.assertIsNone(spec_refs.check_quote(["def spin(self, n):"], 1, None, "def spin(...):"))
        self.assertEqual(spec_refs.check_quote(["def other(self, n):"], 1, None, "def spin(...):"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_min_quote_chars_boundary(self):
        lines = ["abcdefgh ijk"]
        self.assertEqual(spec_refs.check_quote(lines, 1, None, "abcdefg"), spec_refs.REASON_QUOTE_TOO_SHORT)  # 7
        self.assertIsNone(spec_refs.check_quote(lines, 1, None, "abcdefgh"))  # 8
        self.assertEqual(spec_refs.MIN_QUOTE_CHARS, 8)

    def test_too_short(self):
        for q in ("rate", "def x", "return rate … ab"):
            self.assertEqual(self.check(1, 8, q), spec_refs.REASON_QUOTE_TOO_SHORT, q)
        self.assertIsNone(self.check(1, 8, "return rate"))

    def test_range_too_wide(self):
        self.assertIsNone(spec_refs.check_lines(1000, 1, 301))
        self.assertEqual(spec_refs.check_lines(1000, 1, 302), spec_refs.REASON_RANGE_TOO_WIDE)

    def test_ellipsis_without_spaces_is_literal(self):
        self.assertEqual(self.check(1, 8, "class…Widget"), spec_refs.REASON_QUOTE_MISMATCH)

    def test_empty_quotes(self):
        for q in ("", "   ", "..."):
            self.assertEqual(self.check(1, 8, q), spec_refs.REASON_QUOTE_EMPTY, repr(q))

    def test_check_lines(self):
        self.assertIsNone(spec_refs.check_lines(8, 8, None))
        for s, e in ((0, None), (9, None), (3, 2), (5, 9)):
            self.assertEqual(spec_refs.check_lines(8, s, e), spec_refs.REASON_LINE_OOB)


class ResolveTests(Base):
    def test_direct_and_missing(self):
        self.assertEqual(spec_refs.resolve("src/widget.py", self.root), [os.path.join(self.root, "src/widget.py")])
        self.assertEqual(spec_refs.resolve("src/none.py", self.root), [])

    def test_basename_unique_suffix(self):
        self.assertEqual(spec_refs.resolve("widget.py", self.root), [os.path.join(self.root, "src/widget.py")])

    def test_ambiguous_suffix(self):
        self.write("other/widget.py", "x\n")
        self.assertEqual(len(spec_refs.resolve("widget.py", self.root)), 2)

    def test_suffix_needs_a_path_boundary(self):
        self.write("src/mywidget.py", "x\n")
        self.assertEqual(spec_refs.resolve("widget.py", self.root), [os.path.join(self.root, "src/widget.py")])

    def test_dot_slash_prefix(self):
        self.assertEqual(spec_refs.resolve("./src/widget.py", self.root), [os.path.join(self.root, "src/widget.py")])

    def test_source_root_hit_is_final_despite_twin(self):
        self.write("app/core/engine.py", "x\n")
        self.write("other/core/engine.py", "x\n")
        self.write(".claude/project-config.json", json.dumps({"SOURCE_ROOT": "app"}))
        self.assertEqual(spec_refs.resolve("core/engine.py", self.root), [os.path.join(self.root, "app/core/engine.py")])

    def test_cr_line_endings(self):
        for sep in ("\r", "\r\n"):
            path = self.write("src/cr.py", sep.join(["a = 1", "b = 2", "c = 3"]) + sep)
            self.assertEqual(spec_refs.read_lines(path), ["a = 1", "b = 2", "c = 3"])

    def test_inside_is_a_path_boundary_check(self):
        self.assertTrue(spec_refs._inside("/root/a", "/root"))
        self.assertTrue(spec_refs._inside("/root", "/root"))
        self.assertFalse(spec_refs._inside("/root-other/a", "/root"))

    def test_symlink_out_of_root_dropped(self):
        outside = os.path.join(self.tmp, "outside.py")
        with open(outside, "w") as handle:
            handle.write("x\n")
        os.symlink(outside, os.path.join(self.root, "src", "link.py"))
        self.assertEqual(spec_refs.resolve("src/link.py", self.root), [])
        self.assertEqual(spec_refs.resolve("link.py", self.root), [])

    def test_more_pruned_dirs_and_git_file(self):
        for d in (".venv", "venv", "target", ".tox"):
            self.write("%s/lib_%s.py" % (d, d.strip(".")), "x\n")
            self.assertEqual(spec_refs.resolve("lib_%s.py" % d.strip("."), self.root), [], d)
        spec_refs._WALK_CACHE.clear()
        self.write("wt/.git", "gitdir: elsewhere\n")
        self.write("wt/inwt.py", "x\n")
        self.write("nested/.git/HEAD", "ref\n")
        self.write("nested/innested.py", "x\n")
        self.assertEqual(spec_refs.resolve("inwt.py", self.root), [])
        self.assertEqual(len(spec_refs.resolve("innested.py", self.root)), 1)

    def test_pruned_dirs_not_searched(self):
        self.write("node_modules/pkg/lib.py", "x\n")
        self.write(".git/hooks/lib2.py", "x\n")
        self.assertEqual(spec_refs.resolve("lib.py", self.root), [])
        self.assertEqual(spec_refs.resolve("lib2.py", self.root), [])

    def test_source_root(self):
        self.write("app/core/engine.py", "x\n")
        self.write(".claude/project-config.json", json.dumps({"SOURCE_ROOT": "app"}))
        self.assertEqual(spec_refs.resolve("core/engine.py", self.root), [os.path.join(self.root, "app/core/engine.py")])

    def test_broken_source_root_is_no_source_root(self):
        self.write(".claude/project-config.json", json.dumps({"SOURCE_ROOT": "nowhere"}))
        self.assertEqual(len(spec_refs.resolve("widget.py", self.root)), 1)  # suffix search still works
        self.write(".claude/project-config.json", "not json")
        self.assertEqual(spec_refs.resolve("src/widget.py", self.root), [os.path.join(self.root, "src/widget.py")])

    def test_ambiguous_passes_when_any_candidate_passes(self):
        self.write("other/widget.py", "different\n" * 8)
        cit = spec_refs.Citation(1, "widget.py", 3, None, "return rate * 2")
        reason, cands = spec_refs.verify_citation(cit, self.root)
        self.assertIsNone(reason)
        self.assertEqual(len(cands), 2)


if __name__ == "__main__":
    unittest.main()
