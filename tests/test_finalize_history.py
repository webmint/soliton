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
from tests.port_rules import PLUGIN, forge_file, port, read

FEATURE = base.FEATURE
KEY = re.match(r"\d+|[A-Z]+-\d+", FEATURE).group()
SPEC = f"specs/{FEATURE}"
BRANCH = f"spec/{FEATURE}"
CHECKLIST = ".claude/soliton/checklists/test-lens.local.md"
MEMORY = ".claude/memory/MEMORY.md"
USER = "Someone Else <user@example.com>"
SQUASHED = f"feat({FEATURE}): Cart with a total"
SOURCE_SQUASHED = "[PROJ-7] - Cart with a total"

REVIEW, VERIFY, FINALIZE, FIX = (f"skills/{name}/SKILL.md" for name in ("review", "verify", "finalize", "fix"))
PIPELINE, SOURCE_REPO, VERIFY_ISSUES = "lib/_implement-pipeline.md", "lib/_source-repo.md", "lib/_verify-issues.md"
CODE_REVIEW = "lib/_code-review.md"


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
    # What the squash of a fix asks for: its review and a check that passed.
    "fix review": Line(CODE_REVIEW, 'python3 "<PLUGIN>/scripts/task-review.py" record --verdict <verdict>', {"<verdict>": "APPROVE"}),
    "fix check": Line(PIPELINE, '"<PLUGIN>/scripts/gate.sh" <GATE>-<check> -- <command>',
                      {"<GATE>": "fix", "<check>": "test", "<command>": "true"}),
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
                                 "[specs/[feature]/history.md] .claude/memory/MEMORY.md && "
                                 'git diff --cached --quiet || git commit -m "[WIP] Verification: [feature-name]"',
                         {"[specs/[feature]/history.md]": "",
                          "specs/[feature]": SPEC, "[feature-name]": FEATURE}),
    "issues": Line(VERIFY_ISSUES, "`[WIP] Verification: [feature-name] — issues`",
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
    "docs": Line(FINALIZE, "git add [the documents that the tech-writer names, by path] [constitution.md, when you changed it here] [corrected sources] && "
                           'git commit -m "[WIP] Feature docs: [feature-name]"',
                 {"[the documents that the tech-writer names, by path]": "docs/cart.md", "[corrected sources]": "src/total.ts",
                  "[constitution.md, when you changed it here]": "", "[feature-name]": FEATURE}),
    "source docs": Line(FINALIZE, 'git -C "$SOURCE_ROOT" add [corrected source files] && '
                                  'git -C "$SOURCE_ROOT" commit -q -m "<the same message>"',
                        {"[corrected source files]": "src/total.ts", "<the same message>": f"[WIP] Feature docs: {FEATURE}"}),
    "source work": Line(SOURCE_REPO, 'python3 "<PLUGIN>/scripts/wip-commits.py" stage && (git -C "$SOURCE_ROOT" diff --cached '
                                     '--quiet || git -C "$SOURCE_ROOT" commit -q -m "<message>")',
                        {}),
    "notes": Line(FINALIZE, "git add CLAUDE.md .claude/project-config.json [edited agent and layer files] && "
                            'git commit -m "[WIP] Pre-scaffolding notes: [feature-name]"',
                  {"[edited agent and layer files]": "", "[feature-name]": FEATURE}),
    # What rewrites the history, and what the user is told about the state before.
    "status": Line(FINALIZE, 'python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wip-commits.py" status --feature specs/<directory>',
                   {"<directory>": FEATURE}),
    "squash": Line(FINALIZE, 'python3 "${CLAUDE_PLUGIN_ROOT}/scripts/wip-commits.py" squash workspace --feature '
                             'specs/<directory> -m "feat([feature-name]): [spec title — what it does, from the spec overview]"',
                   {"<directory>": FEATURE, "[feature-name]": FEATURE,
                    "[spec title — what it does, from the spec overview]": "Cart with a total"}),
    "commits before": Line(FINALIZE, "git log --format='%h %s' <hash of base:>..<that hash>", {}),
    "old state": Line(FINALIZE, "git branch before-<KEY|NNN> [old hash]", {"<KEY|NNN>": KEY}),
    "source probe": Line(SOURCE_REPO, 'python3 "<PLUGIN>/scripts/wip-commits.py" squash source <range>',
                         {"<range>": f"--feature {SPEC}"}),
    "source squash": Line(SOURCE_REPO, 'python3 "<PLUGIN>/scripts/wip-commits.py" squash source <range> -m "<confirmed message>"',
                          {"<range>": f"--feature {SPEC}", "<confirmed message>": SOURCE_SQUASHED}),
}

# What each step of the end writes, in the order of the commits: line -> path -> text.
END = {
    "review": {f"{SPEC}/review.md": "review\n"},
    "verification": {f"{SPEC}/verification.md": "APPROVED\n", f"{SPEC}/spec.md": "spec\nComplete\n",
                     MEMORY: "memory\nlearned\n"},
    "issues": {"bugs/002-empty.md": "Open\n"},
    "summary": {f"{SPEC}/summary.md": "summary\n"},
    "escapes": {f"{SPEC}/escapes.md": "escapes\n", CHECKLIST: "check\n"},
    "baselines": {".claude/ratchets.json": "{}\n"},
    "docs": {"docs/cart.md": "cart with a total\n", "src/total.ts": "// the rounded total\ntotal\n"},
    "notes": {"CLAUDE.md": "npm test\n"},
}


def text_of(where):
    """The file of the plugin; until a skill is ported, Forge's command after the common replacements."""
    path = os.path.join(PLUGIN, where)
    if os.path.exists(path):
        return read(path)
    command = forge_file(f".claude/commands/frg/{where.split('/')[1]}.md")
    return port(read(command), where)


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
        for path, text in {".gitignore": self.read(".gitignore") + ".claude/.gate-logs/\n", "docs/cart.md": "cart\n", "docs/other.md": "other\n", "CLAUDE.md": "default\n", MEMORY: "memory\n",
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
        self.line("fix review")
        self.line("fix check")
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

    def test_the_summary_that_is_corrected_after_the_documents_goes_into_the_one_commit(self):
        """FN14: the summary's own line once more, after the commit of the documents and only when something changed."""
        self.build()
        self.finish("notes")
        self.assertEqual(self.subjects(None, "-1"), [self.subject("docs")])
        self.line("summary", codes=(1,))  # the same text again: no commit
        self.assertEqual(self.subjects(None, "-1"), [self.subject("docs")])
        self.write(f"{SPEC}/summary.md", "summary, with the documents\n", self.root)
        self.line("summary")
        self.assertEqual((self.subjects(None, "-1"), self.in_commit()), ([self.subject("summary")], [f"{SPEC}/summary.md"]))
        tree = self.tree()
        self.line("squash")
        self.assert_finished(tree)
        self.assertEqual(self.git("show", f"HEAD:{SPEC}/summary.md"), "summary, with the documents")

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
        self.line("docs", {"[corrected sources]": ""})
        self.write("src/total.ts", "// the total\nx\n")
        self.line("source docs")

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
        self.assertIn("source: done", status)
        for repo in (self.root, self.src):  # where the script writes a squash down (plan 017, P4)
            self.assertTrue(os.path.isfile(os.path.join(repo, ".git", "soliton", "squashed")))
            self.assertFalse(os.path.exists(os.path.join(repo, ".git", "forge")))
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
        # The last line since Forge 1.92.0: the report of this fixture does not say which code the verify saw.
        *shown, compared = status.splitlines()[2:]
        self.assertRegex(compared, r"^not compared: .* does not say which code it saw")
        self.assertRegex("\n".join(shown), r"\A(  [0-9a-f]{10} .*\n?|  \+\d+ more)+\Z")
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


class TheStateBefore(Wrapper):
    """FN10: what Phase 3 keeps of `status` before the squash names the state that the user can go back to."""

    def kept(self, repository):
        """(the number of the state line, the base, the first commit below it) of `status`."""
        lines = self.line("status").splitlines()
        at = next(n for n, line in enumerate(lines) if line.startswith(f"{repository}: "))
        return (re.search(r"(\d+) commit", lines[at]).group(1), lines[at + 1].split("base: ")[1], lines[at + 2].split()[0])

    def commits(self, base, old, repo):
        # The skill runs it in the source repository with `git -C`.
        command = LINES["commits before"].text.replace("<hash of base:>", base).replace("<that hash>", old)
        return self.git(*shlex.split(command)[1:], repo=repo).splitlines()

    def test_the_number_the_hash_and_the_commits_are_those_before_the_squash(self):
        for number in (1, 2, 3):  # with the end, more commits than `status` lists
            self.source_task(number, f"src/{number}.ts")
        # Forms of `/soliton:fix`: without a mark, as the user's.
        fixes = {self.root: "fix(cart): round the total", self.src: "[PROJ-7] - round the total"}
        for repo, subject in fixes.items():
            self.write("fixed.txt", "x\n", repo)
            self.commit(subject, repo)
            self.users_commit("mine.txt", "mine\n", "by the user", repo)
        self.finish()
        tips = {"workspace": (self.root, self.head(self.root)), "source": (self.src, self.head(self.src))}
        for interrupted in (False, True):
            for name, (repo, tip) in tips.items():
                with self.subTest(name, interrupted=interrupted):
                    number, base, old = self.kept(name)
                    self.assertTrue(tip.startswith(old))
                    self.assertEqual(self.git("rev-list", "--count", f"{base}..{tip}", repo=repo), number)
                    commits = self.commits(base, old, repo)
                    self.assertEqual(len(commits), int(number))
                    self.assertEqual([line.split(" ", 1)[1] for line in commits if not re.search(r" \[(WIP|checkpoint)\]", line)],
                                     ["by the user", fixes[repo]])
            if not interrupted:  # the workspace's squash dies between its reset and its commit
                self.git("update-ref", f"refs/soliton/squash/{BRANCH}", tips["workspace"][1], repo=self.root)
                self.git("reset", "-q", "--soft", self.fork, repo=self.root)
        _number, _base, old = self.kept("workspace")
        self.line("squash")
        self.line("old state", {"[old hash]": old})
        self.assertEqual(self.git("rev-parse", f"before-{KEY}", repo=self.root), tips["workspace"][1])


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

    # Plan 008, section 6, point 3, closed by FN11: Forge takes all of `docs/`.
    def test_open_files_under_docs_that_the_writer_did_not_change_stay(self):
        self.build()
        self.write("docs/other.md", "half an edit\n")
        self.write("docs/draft.md", "mine\n")
        self.write("src/other.ts", "half an edit\n")
        mine = self.open_files()
        self.finish()
        self.assertEqual(self.in_commit("HEAD^"), ["docs/cart.md", "src/total.ts"])
        self.line("squash")
        self.assertEqual(self.open_files(), mine)
        self.assertEqual(self.git("show", "HEAD:docs/other.md"), "other")
        self.assertFalse({"docs/other.md", "docs/draft.md", "src/other.ts"} & set(self.in_commit()))

    # What stays of point 3: the closing message names such a file.
    def test_an_open_document_that_the_writer_changed_too_is_taken_with_the_users_edit(self):
        self.build()
        self.write("docs/cart.md", "cart\nhalf an edit\n")
        self.finish("docs")
        self.write("docs/cart.md", "cart with a total\nhalf an edit\n")
        self.line("docs", {"[corrected sources]": ""})
        self.line("squash")
        self.assertEqual(self.git("show", "HEAD:docs/cart.md"), "cart with a total\nhalf an edit")
        self.assertEqual(self.open_files(), [])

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

    # Section 6, point 4, closed by FN12: Forge takes all open files of the client then.
    def test_open_files_of_the_client_stay_when_a_doc_comment_was_corrected(self):
        self.source_task(1, "src/total.ts")
        self.write("README.md", "half an edit\n")
        self.write("draft.txt", "mine\n")
        mine = self.open_files()
        self.finish()
        self.assertEqual((self.in_commit(), self.open_files()), (["src/total.ts"], mine))
        self.line("squash")
        self.squash_source()
        self.assertEqual(self.git("show", "HEAD:README.md"), "client")
        self.assertEqual(self.git("show", "HEAD:src/total.ts"), "// the total\nx")
        self.assertEqual((self.in_commit(), self.open_files()), (["src/total.ts"], mine))


if __name__ == "__main__":
    unittest.main()
