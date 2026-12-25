"""The autonomous point ids in `_autonomous-mode.md` match the ids the skills and step files name.

Ported from Forge 1.73.1's tests/templates/test_autonomous_points.py (plans/010-review-pr-conduct.md, section 4).
Each point's behaviour lives in the `**Autonomous mode**` line at the step that asks (`specify`, `plan` and `pr`
excepted, see NO_BEHAVIOUR_LINE); `plugin/lib/_autonomous-mode.md` → "Interactive Points" is only an index of the ids.
Nothing else keeps the two in step, so this test fails when an index id has no step that names it, or when a step names
an id the index does not have. While skills are still to come (P11, `NOT_PORTED`), an id may lack its step only when
Forge's text of such a skill names it.

Run: python3 -m unittest discover -s tests -t .
"""
import glob
import os
import re
import unittest

from tests.port_rules import NOT_PORTED, PLUGIN, forge_file, read

AUTONOMOUS = os.path.join(PLUGIN, "lib", "_autonomous-mode.md")

# `pr` has no step: its behaviour is "Pull Requests" in the same file and the closing prompt.
NO_STEP = {"pr"}
# Plan 017, section 4: the point is in the index, its step comes with row 017-4, which takes this away.
STEP_IN_A_LATER_ROW = {"defect"}
# Points whose behaviour is not an `**Autonomous mode**` line: `specify` and `plan` are
# `_approval.md` → "Conductor Mode"; `pr` is "Pull Requests".
NO_BEHAVIOUR_LINE = {"pr", "specify", "plan"}

POINT_MENTION = re.compile(r"point `([a-z-]+)`")
BEHAVIOUR_LINE = re.compile(r"\*\*Autonomous mode\*\* \(`_autonomous-mode\.md`, point `([a-z-]+)`\)")
INDEX_ROW = re.compile(r"^\| `([a-z-]+)` \|", re.M)


def index_ids():
    text = read(AUTONOMOUS)
    start = text.index("## Interactive Points")
    end = text.index("\n## ", start + 1)
    return INDEX_ROW.findall(text[start:end])


def step_mentions(pattern=POINT_MENTION):
    """Every match of `pattern` outside `_autonomous-mode.md`, as {id: [file, …]}."""
    files = [path for folder in ("skills", "lib")
             for path in glob.glob(os.path.join(PLUGIN, folder, "**", "*.md"), recursive=True)]
    found = {}
    for path in files:
        if path == AUTONOMOUS:
            continue
        for point in pattern.findall(read(path)):
            found.setdefault(point, []).append(os.path.relpath(path, PLUGIN))
    return found


def still_to_come(pattern=POINT_MENTION):
    """The ids that `pattern` finds in Forge's text of the skills that are not ported yet."""
    skills = [match.group(1) for match in (re.fullmatch(r"skills/([a-z-]+)/SKILL\.md", target) for target in NOT_PORTED)
              if match]
    return {point for skill in skills
            for point in pattern.findall(read(forge_file(f".claude/commands/frg/{skill}.md")))}


class AutonomousPointsTest(unittest.TestCase):
    def test_index_has_points(self):
        ids = index_ids()
        self.assertGreater(len(ids), 0, "no point rows found under \"Interactive Points\"")
        self.assertEqual(len(ids), len(set(ids)), f"duplicate point ids in the index: {ids}")

    def test_every_index_id_is_named_at_a_step(self):
        mentions, to_come = step_mentions(), still_to_come()
        missing = [point for point in index_ids()
                   if point not in NO_STEP | STEP_IN_A_LATER_ROW and point not in mentions and point not in to_come]
        self.assertEqual(missing, [], f"index ids that no step names as point `<id>`: {missing}")

    def test_every_index_id_has_its_behaviour_line(self):
        lines, to_come = step_mentions(BEHAVIOUR_LINE), still_to_come(BEHAVIOUR_LINE)
        missing = [point for point in index_ids()
                   if point not in NO_BEHAVIOUR_LINE | STEP_IN_A_LATER_ROW and point not in lines and point not in to_come]
        self.assertEqual(missing, [], f"index ids with no `**Autonomous mode** (…, point `<id>`)` line: {missing}")

    def test_no_point_that_waits_for_a_later_row_has_its_step(self):
        self.assertEqual(sorted(STEP_IN_A_LATER_ROW & set(step_mentions())), [], "its step is there by now: remove the entry")

    def test_every_step_mention_is_in_the_index(self):
        ids = set(index_ids())
        unknown = {point: files for point, files in step_mentions().items() if point not in ids}
        self.assertEqual(unknown, {}, f"steps name point ids the index does not have: {unknown}")
        self.assertEqual(still_to_come() - ids, set(), "points of skills still to come that the index does not have")


if __name__ == "__main__":
    unittest.main()
