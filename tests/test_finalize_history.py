"""Tests for what `/soliton:finalize` does to the git history and to the user's own work in the repository.

Every case is a real repository in a temporary folder. The commands are the ones of the skills' texts, run in a shell with
their placeholders filled in, and `wip-commits.py` runs as a process. What the script alone does is tested in
`test_wip_commits.py` and not repeated here.

Run: python3 -m unittest tests.test_finalize_history -v
"""
import os
import re
import shlex
import shutil
import subprocess
import sys
import unittest
from typing import Dict, NamedTuple

from tests import test_wip_commits as base
from tests.port_rules import FORGE, PLUGIN, Departure, port, read

FEATURE = base.FEATURE
SPEC = f"specs/{FEATURE}"
BRANCH = f"spec/{FEATURE}"
CHECKLIST = ".claude/soliton/checklists/test-lens.local.md"
MEMORY = ".claude/memory/MEMORY.md"
USER = "Someone Else <user@example.com>"
SQUASHED = f"feat({FEATURE}): Cart with a total"
SOURCE_SQUASHED = "[PROJ-7] - Cart with a total"

REVIEW, VERIFY, FINALIZE, FIX = (f"skills/{name}/SKILL.md" for name in ("review", "verify", "finalize", "fix"))
PIPELINE, SOURCE_REPO = "lib/_implement-pipeline.md", "lib/_source-repo.md"


class Line(NamedTuple):
    where: str  # the file of the plugin that has the text
    text: str  # word for word as it stands there
    values: Dict[str, str]  # placeholder -> what a session writes there; a run may give others
    command: str = ""  # what is run, when the text is only the commit's subject


# The commands and commit subjects of the skills. `Lines` compares each `text` with the file it comes from; a `command` is the
# test's own form of a commit whose text gives only the subject. Not from here: the user's own commits, and the checkpoint
# and marker of a fix, which `start` of `test_wip_commits.py` makes.
LINES = {
    # The commits before the end of the feature.
    "records": Line(PIPELINE, "`[WIP] Docs: <feature>`", {"<feature>": FEATURE, "<files>": f"{SPEC}/plan.md"},
                    'git add -- <files> && git commit -m "[WIP] Docs: <feature>"'),
    "checkpoint": Line(PIPELINE, 'git commit --only --allow-empty -m "[checkpoint] <CHECKPOINT>"', {}),
    "work": Line(PIPELINE, "git add -- <the files the step changed, by path; none of `## Changed Before the Run`> && "
                           '(git diff --cached --quiet || git commit -m "[WIP] <LABEL> — <step>")', {}),
    "fix squash": Line(FIX, 'python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wip-commits.py" squash workspace --wip -m '
                            '"fix([area]): [concise description of what was fixed]"',
                       {"[area]": "cart", "[concise description of what was fixed]": "round the total"}),
    "fixed bug": Line(FIX, 'git add <bug file> && git commit -m "docs: bug — <bug title>"',
                      {"<bug file>": "bugs/001-total.md", "<bug title>": "total"}),
    # The commits of the skills that end a feature, in their order.
    "review": Line(REVIEW, "git add specs/[feature]/review.md && git diff --cached --quiet || "
                           'git commit -m "[WIP] Review report: [feature-name]"',
                   {"specs/[feature]": SPEC, "[feature-name]": FEATURE}),
    "verification": Line(VERIFY, "git add specs/[feature]/verification.md specs/[feature]/spec.md "
                                 "[specs/[feature]/tasks/README.md] [specs/[feature]/history.md] .claude/memory/MEMORY.md && "
                                 'git diff --cached --quiet || git commit -m "[WIP] Verification: [feature-name]"',
                         {"[specs/[feature]/tasks/README.md]": f"{SPEC}/tasks/README.md", "[specs/[feature]/history.md]": "",
                          "specs/[feature]": SPEC, "[feature-name]": FEATURE}),
    "issues": Line(VERIFY, "`[WIP] Verification: [feature-name] — issues`",
                   {"<paths>": "bugs/002-empty.md", "[feature-name]": FEATURE},
                   'git add <paths> && git commit -m "[WIP] Verification: [feature-name] — issues"'),
    "summary": Line(FINALIZE, 'git add specs/[feature]/summary.md && git commit -m "[WIP] Feature summary: <KEY|NNN>-feature-name"',
                    {"specs/[feature]": SPEC, "<KEY|NNN>-feature-name": FEATURE}),
    "escapes": Line(FINALIZE, "git add specs/[<KEY|NNN>-feature]/escapes.md "
                              "[each .claude/soliton/checklists/<gate>.local.md this step wrote] && "
                              'git commit -m "[WIP] Escape analysis: [feature-name]"',
                    {"specs/[<KEY|NNN>-feature]": SPEC, "[feature-name]": FEATURE,
                     "[each .claude/soliton/checklists/<gate>.local.md this step wrote]": CHECKLIST}),
    "baselines": Line(FINALIZE, 'git add [baselineFile] && git commit -m "[WIP] Ratchet baselines: [feature-name]"',
                      {"[baselineFile]": ".claude/ratchets.json", "[feature-name]": FEATURE}),
    # Plan 008: 008-6 changes `docs` (FN11), and puts a line of `finalize` itself in the place of `source work` in
    # `Wrapper.docs` (FN12); `source work` stays for the tasks. The two cases that then change say so.
    "docs": Line(FINALIZE, 'git add docs/ [corrected source files] && git commit -m "[WIP] Feature docs: [feature-name]"',
                 {"[corrected source files]": "src/total.ts", "[feature-name]": FEATURE}),
    "source work": Line(SOURCE_REPO, 'python3 "<PLUGIN>/scripts/wip-commits.py" stage && (git -C "$SOURCE_ROOT" diff --cached '
                                     '--quiet || git -C "$SOURCE_ROOT" commit -q -m "<message>")',
                        {"<message>": f"[WIP] Feature docs: {FEATURE}"}),
    "notes": Line(FINALIZE, "git add CLAUDE.md .claude/project-config.json [edited agent and layer files] && "
                            'git commit -m "[WIP] Pre-scaffolding notes: [feature-name]"',
                  {"[edited agent and layer files]": "", "[feature-name]": FEATURE}),
    # What rewrites the history.
    "status": Line(FINALIZE, 'python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wip-commits.py" status --feature specs/<directory>',
                   {"<directory>": FEATURE}),
    "squash": Line(FINALIZE, 'python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wip-commits.py" squash workspace --feature '
                             'specs/<directory> -m "feat([feature-name]): [spec title — 1-2 sentences from spec overview]"',
                   {"<directory>": FEATURE, "[feature-name]": FEATURE,
                    "[spec title — 1-2 sentences from spec overview]": "Cart with a total"}),
    "source probe": Line(SOURCE_REPO, 'python3 "<PLUGIN>/scripts/wip-commits.py" squash source <range>',
                         {"<range>": f"--feature {SPEC}"}),
    "source squash": Line(SOURCE_REPO, 'python3 "<PLUGIN>/scripts/wip-commits.py" squash source <range> -m "<confirmed message>"',
                          {"<range>": f"--feature {SPEC}", "<confirmed message>": SOURCE_SQUASHED}),
}

# What each step of the end writes, in the order of the commits: line -> path -> text.
END = {
    "review": {f"{SPEC}/review.md": "review\n"},
    "verification": {f"{SPEC}/verification.md": "APPROVED\n", f"{SPEC}/spec.md": "spec\nComplete\n",
                     f"{SPEC}/tasks/README.md": "tasks\n", MEMORY: "memory\nlearned\n"},
    "issues": {"bugs/002-empty.md": "Open\n"},
    "summary": {f"{SPEC}/summary.md": "summary\n"},
    "escapes": {f"{SPEC}/escapes.md": "escapes\n", CHECKLIST: "check\n"},
    "baselines": {".claude/ratchets.json": "{}\n"},
    "docs": {"docs/cart.md": "cart with a total\n", "src/total.ts": "// the rounded total\ntotal\n"},
    "notes": {"CLAUDE.md": "npm test\n"},
}

# Until a skill is ported its text is Forge's after the common replacements, with the departures of plan 008, section 5, that
# touch a line of the list. Once the skill exists, its own text counts.
COMING = {
    FINALIZE: [Departure("FN6", "escapes.md ${CLAUDE_PLUGIN_ROOT}/checklists/ && git commit",
                         "escapes.md [each .claude/soliton/checklists/<gate>.local.md this step wrote] && git commit"),
               Departure("FN8", "[edited agent files]", "[edited agent and layer files]")],
}


def text_of(where):
    path = os.path.join(PLUGIN, where)
    if os.path.exists(path):
        return read(path)
    command = os.path.join(FORGE, ".claude", "commands", "frg", where.split("/")[1] + ".md")
    return port(read(command), where, COMING.get(where, ()))


class Lines(unittest.TestCase):
    def test_every_line_stands_in_the_text_it_comes_from(self):
        for name, line in LINES.items():
            with self.subTest(name):
                self.assertIn(line.text, text_of(line.where))


class Feature(base.Case):
    """A feature that is built and ready for its end; `finish` is the end up to the squash."""

    def setUp(self):
        super().setUp()
        self.git("switch", "-q", "main", repo=self.root)
        for path, text in {"docs/cart.md": "cart\n", "docs/other.md": "other\n", "CLAUDE.md": "default\n", MEMORY: "memory\n",
                           "src/other.ts": "other\n"}.items():
            self.write(path, text, self.root)
        self.fork = self.commit("product", self.root)
        self.git("switch", "-q", "-C", BRANCH, repo=self.root)

    def line(self, name, values=None, codes=(0,)):
        """Run a line of the list in a shell, in the project's folder, and return what it printed."""
        line = LINES[name]
        command = line.command or line.text
        for placeholder, value in {**line.values, **(values or {})}.items():
            self.assertIn(placeholder, command)
            command = command.replace(placeholder, value)
        for folder in ("${CLAUDE_PLUGIN_ROOT}", "<PLUGIN>"):
            command = command.replace(folder, PLUGIN)
        self.assertNotRegex(command, r"<\w|\[(?!WIP\]|checkpoint\]|PROJ-7\])", "a placeholder without a value")
        command = command.replace("python3 ", shlex.quote(sys.executable) + " ")
        done = subprocess.run(command, shell=True, cwd=self.root, env={**base.ENV, "SOURCE_ROOT": self.source},
                              stdin=subprocess.DEVNULL, capture_output=True, text=True)
        self.assertIn(done.returncode, codes, f"{command}\n{done.stdout}{done.stderr}")
        return done.stdout + done.stderr

    def work(self, label, step, files):
        for path, text in files.items():
            self.write(path, text, self.root)
        self.line("work", {"<the files the step changed, by path; none of `## Changed Before the Run`>": " ".join(files),
                           "<LABEL>": label, "<step>": step})

    def task(self, number, files):
        self.line("checkpoint", {"<CHECKPOINT>": f"Pre-task {number}: total"})
        self.work(f"Task {number}: total", "agent execution complete", files)
        self.work(f"Task {number}: total", "complete", {f"{SPEC}/tasks/{number:03d}-total.md": "Complete\n"})

    def build(self):
        self.write(f"{SPEC}/plan.md", "plan\n", self.root)
        self.line("records")
        self.task(1, {"src/total.ts": "total\n"})
        self.task(2, {"src/cart.ts": "cart\n"})

    def step(self, name, codes=(0,)):
        for path, text in END[name].items():
            self.write(path, text, self.root)
        self.line(name, codes=codes)

    def finish(self, *without):
        for name in END:
            if name not in without:
                self.step(name)

    def subject(self, name):
        """The subject of the commit that this line of the end makes."""
        subject = re.search(r'-m "(.*)"', LINES[name].command or LINES[name].text).group(1)
        for placeholder, value in LINES[name].values.items():
            subject = subject.replace(placeholder, value)
        return subject

    def tree(self, commit="HEAD", repo=None):
        return self.git("rev-parse", f"{commit}^{{tree}}", repo=repo or self.root)

    def open_files(self, repo=None):
        """`git status`, one line per file, without the space that `git` cuts from the first."""
        return [line.strip() for line in self.git("status", "--porcelain", "--untracked-files=all", repo=repo).splitlines()]

    def in_commit(self, commit="HEAD", repo=None):
        return self.git("show", "--format=", "--name-only", "--no-renames", commit, repo=repo).splitlines()

    def users_commit(self, path, text, message, repo=None):
        self.write(path, text, repo)
        return self.commit(message, repo, f"--author={USER}")


class TheWholeWay(Feature):
    def fix(self):
        """`/soliton:fix` on a finding: its own squash, then the bug file."""
        self.start("fix", scope="src/total.ts")
        self.work("Fix: round the total", "fix applied", {"src/total.ts": "rounded total\n"})
        self.line("fix squash")
        os.remove(os.path.join(self.root, ".claude/wip.md"))
        self.write("bugs/001-total.md", "Fixed\n", self.root)
        self.line("fixed bug")

    def assert_finished(self, tree):
        self.assertEqual(self.subjects(), [SQUASHED, "product", "base"])
        self.assertEqual(self.git("rev-parse", "HEAD^"), self.fork)
        self.assertEqual((self.tree(), self.open_files()), (tree, []))
        refs = self.git("for-each-ref", "--format=%(refname)").splitlines()
        self.assertEqual(refs, ["refs/heads/main", f"refs/heads/{BRANCH}"])
        self.assertIn("workspace: done", self.line("status"))

    def test_one_commit_wherever_a_run_stopped(self):
        self.build()
        self.fix()
        self.assertEqual(self.subjects(None, "-2"), ["docs: bug — total", "fix(cart): round the total"])
        place, stopped = self.root, {}
        for name, files in END.items():
            self.step(name)
            self.assertEqual(self.subjects(None, "-1"), [self.subject(name)])
            self.assertEqual(self.in_commit(), sorted(files))
            stopped[name] = os.path.join(self.tmp, name)
            shutil.copytree(place, stopped[name], symlinks=True)
        tree, count = self.tree(), self.git("rev-list", "--count", "main..HEAD")
        self.assertIn(f"workspace: squash: {count} commit(s) to squash", self.line("status"))
        self.line("squash")
        self.assert_finished(tree)

        # The skill that stopped after this commit runs again from its first one, and the later skills after it.
        names = list(END)
        for last, copy in stopped.items():
            with self.subTest(stopped_after=last):
                self.root = self.src = copy
                count = self.git("rev-list", "--count", "main..HEAD")
                self.assertIn(f"workspace: squash: {count} commit(s) to squash", self.line("status"))
                again = next(name for name in names if LINES[name].where == LINES[last].where)
                for name in names[names.index(again):]:
                    # What did not change makes no commit: `git commit` then ends with 1.
                    self.step(name, codes=(0, 1) if names.index(name) <= names.index(last) else (0,))
                missing = len(names) - names.index(last) - 1
                self.assertEqual(self.git("rev-list", "--count", "main..HEAD"), str(int(count) + missing))
                self.line("squash")
                self.assert_finished(tree)

    def test_a_squash_that_died_is_finished_by_the_next_run(self):
        self.build()
        self.finish()
        tip, tree = self.head(), self.tree()
        # What `squash` does before its commit.
        self.git("update-ref", f"refs/soliton/squash/{BRANCH}", tip)
        self.git("reset", "-q", "--soft", self.fork)
        self.assertIn("workspace: interrupted", self.line("status"))
        self.line("squash")
        self.assert_finished(tree)
        self.assertNotEqual(self.git("rev-parse", "ORIG_HEAD"), tip)  # only the reflog has the old head now
        self.assertIn(tip, self.git("reflog", "--format=%H", BRANCH).splitlines())
        done = self.head()
        self.assertIn("nothing to squash", self.line("squash"))
        self.assertEqual(self.head(), done)


class Wrapper(Feature):
    """The client's repository inside the project, with a remote of its own."""
    source = "apps/my shop"

    def setUp(self):
        super().setUp()
        self.git("init", "-q", "--bare", os.path.join(self.tmp, "remote"), repo=self.tmp)
        self.git("remote", "add", "origin", os.path.join(self.tmp, "remote"))
        self.write("README.md", "client\n")
        self.release = self.commit("release")
        self.git("push", "-q", "origin", "develop")
        self.git("remote", "set-head", "origin", "develop")
        self.git("switch", "-q", "-c", "feature/PROJ-7")

    def source_task(self, number, path):
        """A task with its commits in both repositories and its review record."""
        point = self.head()
        self.task(number, {f"docs/task-{number}.md": "x\n"})
        self.write(path, "x\n")
        self.line("source work", {"<message>": f"[WIP] Task {number}: total — complete"})
        self.record(FEATURE, point, "feature/PROJ-7", number)
        self.line("records", {"<files>": f"{SPEC}/reviews"})

    def docs(self):
        """Phase 2 when the writer corrected a doc comment in the client's code."""
        self.write("docs/cart.md", "cart with a total\n", self.root)
        self.line("docs", {"[corrected source files]": ""})
        self.write("src/total.ts", "// the total\nx\n")
        self.line("source work")

    def finish(self, *without):
        super().finish("docs", *without)
        self.docs()

    def squash_source(self):
        self.assertIn("needs -m", self.line("source probe", codes=(2,)))
        self.line("source squash")


class TheWholeWayInAWrapper(Wrapper):
    def test_both_repositories_and_a_stop_between_them(self):
        self.source_task(1, "src/total.ts")
        self.source_task(2, "src/cart.ts")
        self.finish()
        trees = self.tree(), self.tree(repo=self.src)
        status = self.line("status")
        self.assertIn("workspace: squash: ", status)
        self.assertIn("source: squash: 3 commit(s)", status)
        self.line("squash")
        status = self.line("status")  # a run that stops here goes on with the source repository
        self.assertIn("workspace: done", status)
        self.assertIn("source: squash: 3 commit(s)", status)
        self.assertIn("nothing to squash", self.line("squash"))
        self.squash_source()
        status = self.line("status")
        self.assertIn("workspace: done", status)
        self.assertIn("source: none", status)
        self.assertEqual((self.tree(), self.tree(repo=self.src)), trees)
        self.assertEqual(self.subjects(self.root), [SQUASHED, "product", "base"])
        self.assertEqual(self.subjects(self.src, "-2"), [SOURCE_SQUASHED, "release"])
        for repo in (self.root, self.src):
            self.assertEqual(self.git("for-each-ref", "refs/soliton", repo=repo), "")

    def test_a_source_squash_that_died_is_finished_by_the_next_run(self):
        self.source_task(1, "src/total.ts")
        self.finish()
        tree = self.tree(repo=self.src)
        self.line("squash")
        self.git("update-ref", "refs/soliton/squash/feature/PROJ-7", "HEAD")
        self.git("reset", "-q", "--soft", self.release)
        status = self.line("status")
        self.assertIn("workspace: done", status)
        self.assertIn("source: interrupted", status)
        self.squash_source()
        self.assertEqual((self.subjects(self.src, "-2"), self.tree(repo=self.src)), ([SOURCE_SQUASHED, "release"], tree))

    def test_the_users_commit_before_the_first_task_stays_and_one_between_two_tasks_is_taken(self):
        before = self.users_commit("early.txt", "mine\n", "before the feature")
        self.source_task(1, "src/total.ts")
        self.users_commit("late.txt", "mine\n", "between two tasks")
        self.source_task(2, "src/cart.ts")
        self.finish()
        self.line("squash")
        self.squash_source()
        self.assertEqual(self.subjects(self.src, "-3"), [SOURCE_SQUASHED, "before the feature", "release"])
        self.assertEqual(self.git("rev-parse", "HEAD^"), before)
        self.assertEqual(self.in_commit(), ["late.txt", "src/cart.ts", "src/total.ts"])
        self.assertEqual(self.git("log", "-1", "--format=%an <%ae>"), "t <t@example.com>")


class UsersCommits(Feature):
    """The user's commits. Those on the feature's branch are taken: Forge does the same."""

    def test_on_the_spec_branch_all_are_taken_and_only_the_reflog_and_the_users_tag_keep_them(self):
        self.users_commit("first.txt", "mine\n", "before the first task")
        self.build()
        middle = self.users_commit("src/total.ts", "total, by hand\n", "between two tasks")
        self.git("tag", "mine", middle)
        self.task(3, {"src/more.ts": "more\n"})
        self.users_commit("last.txt", "mine\n", "after the last task")
        self.finish("docs")
        tip, tree = self.head(), self.tree()
        status = self.line("status")
        count = self.git("rev-list", "--count", "main..HEAD")
        # Nothing but the state, the base and the commits: no warning about the ones that are the user's.
        self.assertEqual(status.splitlines()[:2],
                         [f"workspace: squash: {count} commit(s) to squash on `{BRANCH}`", f"  base: {self.fork}"])
        self.assertRegex("\n".join(status.splitlines()[2:]), r"\A(  [0-9a-f]{10} .*\n?|  \+\d+ more)+\Z")
        for subject in ("between two tasks", "after the last task"):
            self.assertIn(subject, status)
        self.line("squash")

        self.assertEqual(self.git("log", "--format=%an: %s", "main..HEAD"), f"t: {SQUASHED}")
        self.assertEqual((self.tree(), self.git("rev-parse", "HEAD^")), (tree, self.fork))
        self.assertEqual(self.read("src/total.ts"), "total, by hand\n")
        self.assertEqual(self.git("for-each-ref", f"--contains={tip}"), "")
        self.assertEqual(self.git("for-each-ref", "--format=%(refname)", f"--contains={middle}"), "refs/tags/mine")
        for name in ("HEAD", BRANCH):
            self.assertIn(tip, self.git("reflog", "--format=%H", name).splitlines())
        self.assertEqual(self.git("rev-parse", "ORIG_HEAD"), tip)
        self.git("reset", "-q", "HEAD")
        self.assertNotEqual(self.git("rev-parse", "ORIG_HEAD"), tip)  # the next reset takes it

    def test_on_another_branch_those_after_the_first_task_are_taken(self):
        self.git("switch", "-q", "-c", "mine")
        before = self.users_commit("early.txt", "mine\n", "before the feature")
        self.build()
        self.users_commit("late.txt", "mine\n", "after the first task")
        self.finish("docs")
        self.line("squash")
        self.assertEqual(self.subjects(), [SQUASHED, "before the feature", "product", "base"])
        self.assertEqual(self.git("rev-parse", "HEAD^"), before)
        self.assertIn("late.txt", self.in_commit())

    def test_other_peoples_commits_that_a_merge_brought_stay_outside(self):
        self.build()
        self.git("switch", "-q", "main")
        theirs = self.users_commit("theirs.txt", "theirs\n", "[WIP] someone else's")
        self.git("switch", "-q", BRANCH)
        self.git("merge", "-q", "--no-edit", "main")
        self.finish()
        tree = self.tree()
        self.assertNotIn("someone else's", self.line("status"))
        self.line("squash")
        self.assertEqual(self.subjects(), [SQUASHED, "[WIP] someone else's", "product", "base"])
        self.assertEqual((self.git("rev-parse", "HEAD^"), self.tree()), (theirs, tree))
        self.assertNotIn("theirs.txt", self.in_commit())

    def test_without_a_work_commit_nothing_is_squashed(self):
        self.users_commit("one.txt", "mine\n", "one")
        tip = self.users_commit("two.txt", "mine\n", "two")
        self.assertIn("workspace: none", self.line("status"))
        self.assertIn("nothing to squash", self.line("squash"))
        self.assertEqual(self.head(), tip)


class OpenFiles(Feature):
    """The user's uncommitted work."""

    def test_open_files_stay_as_they_are(self):
        self.build()
        self.write("src/total.ts", "total, half an edit\n")  # the feature changed this file too
        self.write("notes.txt", "mine\n")
        self.write("mine new.txt", "mine\n")
        os.remove(os.path.join(self.root, "gone.txt"))
        mine = self.open_files()
        self.assertEqual(mine, ["D gone.txt", "M notes.txt", "M src/total.ts", '?? "mine new.txt"'])
        self.finish("docs")
        self.assertEqual(self.open_files(), mine)
        self.line("squash")
        self.assertEqual(self.open_files(), mine)
        self.assertEqual(self.git("show", "HEAD:src/total.ts"), "total")
        self.assertEqual(self.read("src/total.ts"), "total, half an edit\n")
        self.assertFalse({"notes.txt", "gone.txt", "mine new.txt"} & set(self.in_commit()))

    def test_edits_in_the_files_that_the_skills_name_are_taken(self):
        self.build()
        for name, path in (("verification", MEMORY), ("escapes", CHECKLIST), ("notes", ".claude/project-config.json")):
            with self.subTest(name):
                for one, text in END[name].items():
                    self.write(one, text)
                both = self.read(path) + "mine\n"
                self.write(path, both)
                self.line(name)
                self.assertEqual(self.git("show", f"HEAD:{path}") + "\n", both)

    # Plan 008, section 6, point 3: as in Forge. 008-6 turns this case around (FN11).
    def test_open_files_under_docs_are_taken(self):
        self.build()
        self.write("docs/other.md", "half an edit\n")
        self.write("docs/draft.md", "mine\n")
        self.write("src/other.ts", "half an edit\n")
        self.finish()
        self.assertEqual(self.in_commit("HEAD^"), ["docs/cart.md", "docs/draft.md", "docs/other.md", "src/total.ts"])
        self.line("squash")
        self.assertEqual(self.git("show", "HEAD:docs/other.md"), "half an edit")
        self.assertIn("docs/draft.md", self.in_commit())
        self.assertEqual(self.open_files(), ["M src/other.ts"])

    # Section 6, point 5: as in Forge, and it stays.
    def test_what_is_staged_goes_with_the_reports_of_review_and_verify(self):
        for name in ("review", "verification"):
            path = f"staged for {name}.txt"
            self.write(path, "staged\n")
            self.git("add", path)
            self.write(path, "staged, then edited\n")
            self.step(name)
            self.assertIn(path, self.in_commit())
            self.assertEqual(self.git("show", f"HEAD:{path}"), "staged")
            self.git("commit", "-q", "-m", "the rest, by the user", "--", path)
        self.finish("review", "verification", "docs")
        self.line("squash")
        self.assertEqual(self.subjects(), [SQUASHED, "product", "base"])
        self.assertLessEqual({"staged for review.txt", "staged for verification.txt"}, set(self.in_commit()))


class WrapperOpenFiles(Wrapper):
    def test_open_files_of_the_client_stay_when_no_doc_comment_was_corrected(self):
        self.source_task(1, "src/total.ts")
        self.write("README.md", "half an edit\n")
        self.write("draft.txt", "mine\n")
        Feature.finish(self, "docs")
        self.line("squash")
        self.squash_source()
        self.assertEqual((self.in_commit(), self.open_files()), (["src/total.ts"], ["M README.md", "?? draft.txt"]))

    # Section 6, point 4: as in Forge. 008-6 turns this case around (FN12).
    def test_all_open_files_of_the_client_are_taken_when_a_doc_comment_was_corrected(self):
        self.source_task(1, "src/total.ts")
        self.write("README.md", "half an edit\n")
        self.write("draft.txt", "mine\n")
        self.finish()
        self.assertEqual(self.in_commit(), ["README.md", "draft.txt", "src/total.ts"])
        self.line("squash")
        self.squash_source()
        self.assertEqual(self.git("show", "HEAD:README.md"), "half an edit")
        self.assertEqual((self.in_commit(), self.open_files()), (["README.md", "draft.txt", "src/total.ts"], []))


if __name__ == "__main__":
    unittest.main()
