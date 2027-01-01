"""The skill finalize is Forge's, ported by the rules of plans/003-first-skills.md, section 5, with the departures of
plans/008-review-verify-finalize.md, section 5, and those of its question 1 (section 11), listed here. FN14 came
with 008-5. What question 1 says of the user's own commits holds for a feature's first squash (plans/017-forge-1.81.md,
section 7): at a later one `wip-commits.py` stops at them, and the user is asked.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import unittest

from tests.port_rules import PLUGIN, SKILL_LINE, Departure, check, forge_file, port, read
from tests.test_port_implement import RULES_LINE

SKILL = "skills/finalize/SKILL.md"
REVIEW = ".claude/commands/frg/review.md"
P4 = "Soliton's records are not there"
NOT_SET_UP = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
              "Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then run `/soliton:finalize` with the "
              "same arguments again.\"")
CONVENTION = '`_session-state.md` → "Commit Convention" and `CLAUDE.md` → "Attribution"'


def step_6():
    """Phase 1, step 6 of `review`: how the changed files are found, as the skill `review` has it."""
    text = port(read(forge_file(REVIEW)), "skills/review/SKILL.md",
                [Departure("P4", "Forge's records are not there", P4),
                 Departure("019-11", "git diff --name-only <base>", "git diff --name-only --relative <base>")])
    found = re.findall(r"^6\. (`<base>` is .*)$", text, re.M)
    if len(found) != 1:
        raise AssertionError(f"{len(found)} steps 6 with a `<base>` in {REVIEW}")
    return found[0]


FINALIZE = [
    Departure("H", "## Source Repo (Wrapper Mode)\n",
              f"{NOT_SET_UP}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n## Source Repo (Wrapper Mode)\n"),
    Departure("P4", "without Forge ids", "without Soliton ids"),
    Departure("FN1", "The changed files: `/soliton:review` Phase 1 step 6 with those values (its `<base>`, from the binding's "
                     "`integrationRef` and `DEFAULT_BRANCH`, and its exclusions; in the Source Root in wrapper mode); they "
                     "include",
              "The changed files, as `/soliton:review` finds them (with this `<base>`, not the squash base of step 3): "
              f"{step_6()}. They include"),
    Departure("FN2", "only when that gate's checklist `**Gate**:` line is on and",
              "only when the project's part of that gate's checklist, `.claude/soliton/checklists/<gate>.local.md`, does not "
              "say `**Gate**: off` (no such file means on) and"),
    Departure("FN3", "(follow the **Commit Convention** section in CLAUDE.md)", f"(follow {CONVENTION})"),
    Departure("FN3", "The message follows the **Commit Convention** section in CLAUDE.md (format and attribution rules).",
              f"The message follows {CONVENTION}."),
    Departure("FN4", " Skip this phase when `${CLAUDE_PLUGIN_ROOT}/checklists/` does not exist.", ""),
    Departure("FN5", "that gate's checklist (`${CLAUDE_PLUGIN_ROOT}/checklists/<gate>.md`; the test-lens record goes to "
                     "`test-lens.md`):",
              "the project's part of that gate's checklist (`.claude/soliton/checklists/<gate>.local.md`; the test-lens "
              "record goes to `test-lens.local.md`). When the file is missing, make it from "
              "`${CLAUDE_PLUGIN_ROOT}/templates/checklist.local.md`, with the headings that the template asks for. The "
              "check is:"),
    Departure("FN5", "with the next free id below 900,", "with the next free id from 501 on,"),
    Departure("FN5", "deduplicated: when an existing item already covers the failure mode, add the origin to that item "
                     "instead.",
              "deduplicated, against the general checklist (`${CLAUDE_PLUGIN_ROOT}/checklists/<gate>.md`) too: when an "
              "existing item already covers the failure mode, add the origin to that item instead; for a general item that "
              "is the line `- **<ID>** — <origin>` in the project's part."),
    Departure("FN6", "escapes.md ${CLAUDE_PLUGIN_ROOT}/checklists/ && git commit",
              "escapes.md [each .claude/soliton/checklists/<gate>.local.md this step wrote] && git commit"),
    Departure("FN11", "Launch the **tech-writer** agent",
              "Note the files that are open before the writer starts: `git status --porcelain --untracked-files=all` (wrapper "
              "mode: in the source repository too).\n\nLaunch the **tech-writer** agent"),
    Departure("FN7", "Launch the **tech-writer** agent", "Launch the **`soliton:tech-writer`** agent"),
    Departure("FN7", "Not installed: `general-purpose`, `sonnet`, same prompt.\n\n", ""),
    Departure("FN11", "Answer for each agreed rule ('The Report').\"",
              "Answer for each agreed rule ('The Report'). End with the path of every document you wrote or stamped and of every "
              "source file you corrected.\""),
    Departure("FN13", "(a failure: revert that file and say so)",
              "(a failure: revert that file and say so; one that was open before the writer started is left as it is, not "
              "committed and named to the user)"),
    Departure("FN12", '`_source-repo.md` → "WIP Commit" with the same message.',
              'in the source repository, by path too (relative to it): `git -C "$SOURCE_ROOT" add [corrected source files] && '
              'git -C "$SOURCE_ROOT" commit -q -m "<the same message>"`; a hook refuses the commit: show what it printed, '
              "unstage these files, name them and stop; `--no-verify` only on the user's word."),
    Departure("FN11", 'git add docs/ constitution.md [corrected sources] && git commit -m "[WIP] Feature docs: [feature-name]"\n```\n',
              "git add [the documents that the tech-writer names, by path] [constitution.md, when you changed it here] [corrected sources] && git commit -m \"[WIP] "
              "Feature docs: [feature-name]\"\n```\nNo such list (the agent failed): the files under `docs/` that are open "
              "now and were not in the note. A noted file that the feature's documents need and that the writer left "
              "unchanged is named to the user, not added.\nA noted file that the writer changed too is committed whole, with "
              "the user's edits (not a source file whose check failed, see above): do not ask, Phase 4 names it."
              " A source file that is open now, was not in the note and that "
              "the writer did not name: name it to the user, do not add it.\n"),
    Departure("FN14", "the writer did not name: name it to the user, do not add it.\n",
              "the writer did not name: name it to the user, do not add it.\n\n"
              "When this phase committed anything, take the numbers of \"Files changed\" in `summary.md` again, as in 1.4, step "
              "1, and correct that section: it was written before these commits. Commit it as in 1.4, step 3.\n"),
    Departure("FN8", "`CLAUDE.md`, `.claude/project-config.json` and `.claude/agents/*.md`",
              "`CLAUDE.md`, `.claude/project-config.json`, `.claude/agents/*.md` and `.claude/soliton/agents/*.local.md`"),
    Departure("FN8", "with the same value, so the next `update.sh` substitutes it into the agents and `CLAUDE.md` too",
              "with the same value"),
    Departure("FN8", "[edited agent files]", "[edited agent and layer files]"),
    Departure("FN9", ", or \"escape analysis skipped — no checklists\"", ""),

    # VD: row 019-10 of plans/019-roles-and-tickets.md, an invention: no squash after a verify that did not pass.
    Departure("VD", 'in a `**Format**: 2` spec\n',
              'in a `**Format**: 2` spec\n   - **Verdict**: when the feature has a `verification.md`, read its '
              'Overall Verdict. Only APPROVED goes on: a later verify that does not pass leaves the `Complete` of '
              'an earlier one in the spec. Otherwise stop before anything is written, committed or squashed '
              '(autonomous mode: return `blocked` with `blockers: STOP 6 (last verify: <the verdict>, <the '
              'reason>)`):\n     - NEEDS WORK: "⛔ The last verify ended with NEEDS WORK: [its Critical issues, in '
              'words]. Repair them with `/soliton:fix`, then run `/soliton:verify specs/<directory>` again."\n     '
              '- REJECTED: "⛔ The last verify ended with REJECTED: [the reason, in words]. The rework is a new '
              'task: `/soliton:light` with a request that names this feature and its `verification.md`."\n     - No '
              'verdict, or none of these three (`waiting for <n> answers`, a template not filled in): "⛔ '
              '`verification.md` holds no verdict: [what stands there]. Run `/soliton:verify specs/<directory>` '
              'again."\n\n     Nobody\'s word replaces the verdict, and only `/soliton:verify` writes it. A feature '
              'without that file goes on to the guard.\n'),

    # Question 1, answer (b), and the maintainer's word of 2026-12-23 on the user's own commits, for the first squash.
    Departure("user's commits", "   - The workspace says `squash` or `pushed`: go on.",
              "   - The workspace says `squash` or `pushed`: go on. At the feature's first squash, do not ask about commits that "
              "the user made by hand: with `squash` they go into the one commit too (Phase 3). On a branch that was squashed "
              "before, the script stops at them (exit 1, above): ask what its lines ask, with the choices they name and no "
              "other. Note the files that are open now, `git status --porcelain "
              "--untracked-files=all` (wrapper mode: in the source repository too), for Phase 4."),
    # Forge 1.85.0 has dropped the sentence that opened the phase; what follows needs it.
    Departure("user's commits, FN10", "## PHASE 3: Feature Squash\n\n",
              "## PHASE 3: Feature Squash\n\nThe squash makes all `[WIP]` and `[checkpoint]` commits from this feature into one. Every other commit since the squash base goes into it too: those "
              "of `/soliton:fix`, and, at the feature's first squash, always those that the user made by hand. Do not ask about "
              "them then and keep none apart. At a later squash the user's answer in Phase 1 holds: their commits go in, or they "
              "stay and are left alone. Only the script rewrites a branch; never do it by hand, before or after the squash (no rebase, cherry-pick, reset, "
              "amend or moved ref; a closing runner folds in its run report as `_autonomous-mode.md` → \"Commits\" says). Phase 4 tells the user what went in and how to get the old state back.\n\n"
              "First run `status` of Phase 1 step 3 once more, with the same options, if any, and keep, "
              "for each repository, the number of commits from its state line and the hash of the first commit listed below the "
              "line `base:` (the newest one; never the hash of `base:` itself): the state before the squash. Keep also which "
              "of these commits the user made by hand: those in `git log --format='%h %s' <hash of base:>..<that hash>` "
              "(source: `git -C \"$SOURCE_ROOT\"`) that no Soliton skill made. A skill's begin with `[WIP]` or `[checkpoint]`, "
              "or revert one. `/soliton:fix`, `/soliton:refresh-docs` and an earlier squash also leave commits without a mark: `fix(…)`, `feat(…)`, "
              "`docs: …`, in the source repository `[TICKET-ID] - …` or a description alone. One of such a form that no bug "
              "file and nothing else in the project accounts for is named too, as \"yours, or of an earlier fix\". When "
              "`status` exits 1 or 2 here, do as with the squash below.\n\n"),
    Departure("FN10", "**Commit**: [short hash] [commit message]\n",
              "**Commit**: [short hash] [commit message] ([N] commits made into one; the state before: [old hash])\n"
              "**Your own commits**: [how many of these you made yourself, with their subjects: they are part of the one commit "
              "now; or omit the line]\n"
              "**The old state**: `git branch before-<KEY|NNN> [old hash]` brings it back, as long as git keeps it\n"
              "**Your open edits that went into the commit**: [files, or omit the line]\n"),
    Departure("FN10", "Feature is ready for PR.\n```\n",
              "Feature is ready for PR.\n```\n\n"
              "The number, the hash and the user's own commits are those kept in Phase 3. An earlier run made the squash (Phase "
              "1 said `done`): \"(squashed by an earlier run; the state before is in `git reflog`)\" in the brackets, without "
              "the next two lines. `pushed`: no brackets and not these two lines either. Wrapper mode: one entry for each "
              "repository, each in its own form, \"wrapper: …; source: …\", as in Phase 3.5; the source's command is `git -C "
              "\"[Source Root]\" branch …`. Open edits that went in: every file of the notes of Phases 1 and 2 that a commit "
              "of this run took.\n"),
]


class SkillTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/finalize.md", SKILL, FINALIZE)

    def test_the_line_on_the_general_rules_is_the_one_of_implement(self):
        def line(skill):
            found = [line for line in read(os.path.join(PLUGIN, skill)).splitlines()
                     if line.startswith("The general rules of Soliton hold")]
            self.assertEqual(len(found), 1, skill)
            return found[0]
        self.assertEqual(line(SKILL), line("skills/implement/SKILL.md"))

    def test_the_changed_files_are_found_as_review_finds_them(self):
        """The copy of `review`, Phase 1, step 6: Forge's until the skill `review` is there, then the skill's own."""
        review = os.path.join(PLUGIN, "skills", "review", "SKILL.md")
        text = read(os.path.join(PLUGIN, SKILL))
        self.assertEqual(text.count(step_6()), 1)
        if os.path.exists(review):
            self.assertIn(f"\n6. {step_6()}\n", read(review))

    def test_the_chain_of_refs_is_the_one_of_the_other_texts(self):
        chain = ("the first that resolves (`git rev-parse --verify -q`): the binding's `integrationRef` (wrapper mode, in the "
                 "Source Root: its `sourceIntegrationRef` first), `origin/[DEFAULT_BRANCH]`, `[DEFAULT_BRANCH]`")
        for where in (SKILL, "lib/_intent-check.md", "lib/_plan-checks.md", "lib/_research-report.md", "skills/specify/SKILL.md"):
            with self.subTest(where):
                self.assertIn(chain, read(os.path.join(PLUGIN, where)))

    def test_the_commits_without_a_mark_have_the_forms_of_the_texts_that_make_them(self):
        text = read(os.path.join(PLUGIN, SKILL))
        for form, where, there in (("`fix(…)`", "skills/fix/SKILL.md", '"fix([area]): '),
                                   ("`feat(…)`", "skills/fix/SKILL.md", "feat("),
                                   ("`docs: …`", "skills/fix/SKILL.md", '"docs: bug — '),
                                   ("`docs: …`", "lib/_implement-pipeline.md", "docs: memory — "),
                                   ("`docs: …`", "skills/refresh-docs/SKILL.md", '"docs: '),
                                   ("`[TICKET-ID] - …`", "lib/_source-repo.md", "[AAA-123] - Description")):
            with self.subTest(form, where=where):
                self.assertIn(form, text)
                self.assertIn(there, read(os.path.join(PLUGIN, where)))

    def test_the_verdicts_are_those_that_verify_writes(self):
        text = read(os.path.join(PLUGIN, SKILL))
        found = re.search(r"^### Overall Verdict\n\[(.+)\]$", read(os.path.join(PLUGIN, "skills", "verify", "SKILL.md")), re.M).group(1)
        passed, *others = found.split(" / ")
        self.assertIn(f"Only {passed} goes on", text)
        for verdict in others:
            self.assertIn(f"     - {verdict}: \"⛔ The last verify ended with {verdict}: ", text)
        waiting = "waiting for <n> answers"
        self.assertIn(f"Overall Verdict: {waiting}", read(os.path.join(PLUGIN, "lib", "_intent-check.md")))
        self.assertIn(f"`{waiting}`", text)

    def test_the_verdict_is_read_before_anything_is_written(self):
        text = read(os.path.join(PLUGIN, SKILL))
        self.assertLess(text.index("   - **Verdict**: "), text.index("wip-commits.py"))
        self.assertLess(text.index("   - **Verdict**: "), text.index("## PHASE 1.4"))

    def test_no_name_of_an_agent_without_the_prefix_and_no_path_of_forge(self):
        text = read(os.path.join(PLUGIN, SKILL))
        self.assertNotIn("**tech-writer**", text)
        self.assertNotIn("general-purpose` agent", text)
        self.assertNotIn("update.sh", text)


if __name__ == "__main__":
    unittest.main()
