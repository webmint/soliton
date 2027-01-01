"""A project that lies in a subfolder of its repository (plans/019-roles-and-tickets.md, row 019-11): Git names paths from the
root of the repository, the project's files are named from the project. `light-step.py` is run there, and so are the commands of
the skills and step files, as they stand in the text. `audit-gate.py` has its own file, `tests/test_audit_subfolder.py`.

Run: python3 -m unittest tests.test_subfolder_paths
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from tests.port_rules import PLUGIN, read
from tests.test_light_step import PAGE

FOLDER = "apps/shop"


class Subfolder(unittest.TestCase):
    """A repository with the project in `apps/shop/` and other work, of the same names, at its root."""

    folder = FOLDER

    def setUp(self):
        self.top = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.top)
        self.project = os.path.join(self.top, self.folder)
        os.makedirs(self.project, exist_ok=True)
        subprocess.run(["git", "init", "-q", "-b", "main", self.top], check=True)  # not in the project's folder
        for rel in ("src/orders.ts", "docs/guide.md", "specs/001-a/summary.md", "specs/001-a/research-report.md"):
            self.write(rel, f"{rel}\n")
            if self.folder:
                self.write(os.path.join(self.top, rel), "other\n")
        self.base = self.commit()

    def git(self, *args):
        return subprocess.run(["git", "-C", self.project, *args], check=True, capture_output=True, text=True).stdout

    def write(self, rel, text):
        path = os.path.join(self.project, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def commit(self):
        self.git("add", "-A", ":/")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")
        return self.git("rev-parse", "HEAD").strip()

    def change(self):
        """A changed file of the code, one of the documents and a spec, and one outside the project."""
        for rel in ("src/orders.ts", "docs/guide.md", "specs/001-a/summary.md"):
            self.write(rel, f"{rel}\ntwo\nthree\n")
        if self.folder:
            self.write(os.path.join(self.top, "src/orders.ts"), "other\nmore\n")


class LightStepTest(Subfolder):
    def check(self, page=PAGE):
        self.write(".claude/x", "x")
        self.write("specs/001-a/light-plan.md", page.format(base=self.base, mine="none", departures="none"))
        return subprocess.run([sys.executable, os.path.join(PLUGIN, "scripts", "light-step.py"), "check", "specs/001-a", "--project",
                               self.project], capture_output=True, text=True)

    def test_added_lines_of_tracked_and_new_files_are_counted(self):
        self.write("src/orders.ts", "src/orders.ts\ntwo\nthree\n")
        self.write("src/new/a.ts", "one\n")
        done = self.check()
        self.assertIn("changed: 2 files (2 product files), 3 added lines", done.stdout, done.stderr)
        self.commit()
        self.assertIn("changed: 2 files (2 product files), 3 added lines", self.check().stdout)

    def test_a_planned_document_is_counted(self):
        self.write("docs/guide.md", "docs/guide.md\ntwo\n")
        done = self.check(PAGE.replace("- src/orders.ts (changed)", "- docs/guide.md (changed)"))
        self.assertIn("changed: 1 files (0 product files), 1 added lines", done.stdout, done.stderr)

    def test_a_planned_file_beside_the_project_is_treated_as_before(self):
        """It is inside the plan and counts as a changed file; its lines are not counted, as before."""
        beside = os.path.relpath(os.path.join(self.top, "lib/shared.ts"), self.project)
        self.write(os.path.join(self.top, "lib/shared.ts"), "one\n")
        self.base = self.commit()
        self.write(os.path.join(self.top, "lib/shared.ts"), "one\ntwo\n")
        self.write("src/orders.ts", "src/orders.ts\ntwo\n")
        done = self.check(PAGE.replace("- src/orders.ts (changed)", f"- src/orders.ts, {beside} (changed)"))
        self.assertNotIn("outside", done.stdout)
        self.assertIn(f"changed: 2 files (2 product files), {1 if self.folder else 2} added lines", done.stdout, done.stderr)

    def test_the_source_root_is_a_folder_of_the_project(self):
        self.write(".claude/project-config.json", '{"SOURCE_ROOT": "code"}')
        self.write("code/src/orders.ts", "one\n")
        self.base = self.commit()
        self.write("code/src/orders.ts", "one\ntwo\n")
        self.assertIn("1 added lines", self.check().stdout)


class LightStepAtTheRootTest(LightStepTest):
    """The same numbers for a project that is the whole repository."""

    folder = ""


class CommandsTest(Subfolder):
    """The commands of the texts, run in the project's folder with their places filled in."""

    def command(self, name, pattern, **places):
        """The one command of the file that the pattern finds (every one of them must be the same text)."""
        found = set(re.findall(pattern, read(os.path.join(PLUGIN, name))))
        self.assertEqual(len(found), 1, f"{name}: {found}")
        line = found.pop()
        for place, value in places.items():
            line = line.replace(f"<{place}>", value)
        return line

    def run_it(self, line):
        done = subprocess.run(["bash", "-c", line], cwd=self.project, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, f"{line}\n{done.stderr}")
        return done.stdout

    def test_specify_reads_a_report_on_its_branch(self):
        line = self.command("skills/specify/SKILL.md", r"`(git show <branch>:[^`]+)`", branch="main", directory="001-a")
        self.assertEqual(self.run_it(line), "specs/001-a/research-report.md\n")

    def test_the_description_of_an_open_pull_request_is_read(self):
        line = self.command("lib/_autonomous-mode.md", r"`(git show <PUSH_REMOTE>/<branch>:[^`]+)`")
        line = line.replace("<PUSH_REMOTE>/<branch>", "main").replace("<the body path>", "specs/001-a/summary.md")
        self.assertEqual(self.run_it(line), "specs/001-a/summary.md\n")

    def test_the_changed_files_of_review_verify_and_finalize(self):
        self.change()
        for skill in ("review", "verify", "finalize"):
            with self.subTest(skill):
                line = self.command(f"skills/{skill}/SKILL.md", r"The changed files: `(git diff [^`]+)`", base=self.base)
                self.assertEqual(self.run_it(line), "docs/guide.md\nsrc/orders.ts\n")

    def test_what_lies_beside_the_project_is_named_where_the_change_is_described(self):
        """`/soliton:review-pr` lists the whole change. The four others look at the project's folder alone (`-- .`), with and
        without `--relative`: nothing that they named before is left out."""
        self.write(os.path.join(self.top, "lib/shared.ts"), "one\n")
        self.base = self.commit()
        self.change()
        self.write(os.path.join(self.top, "lib/shared.ts"), "one\ntwo\n")
        for skill in ("review", "verify", "finalize"):
            line = self.command(f"skills/{skill}/SKILL.md", r"The changed files: `(git diff [^`]+)`", base=self.base)
            before = self.run_it(line.replace(" --relative", "")).split()
            self.assertEqual([os.path.join(self.folder, name) for name in self.run_it(line).split()], before)
        head = self.commit()
        line = self.command("skills/review-pr/SKILL.md", r"when that is a subfolder \(`([^`]+)` names all", head=head)
        self.assertIn("lib/shared.ts", self.run_it(line.replace("<merge-base>", self.base)).split())
        line = self.command("skills/review-pr/SKILL.md", r"a scoped diff with `([^`]+)`", path="lib/shared.ts", head=head)
        self.assertIn("+two\n", self.run_it(line.replace("<merge-base>", self.base).replace("<paths>", "lib/shared.ts").replace(" …", "")))

    def test_the_diff_of_the_intent_check(self):
        self.change()
        line = self.command("lib/_intent-check.md", r"(?m)^ *(git diff .+?) > ", base=self.base).replace(' "${X[@]}"', "")
        self.assertIn("+++ b/src/orders.ts\n", self.run_it(line))

    def test_the_file_sets_of_audit_keep_a_scope_beside_the_project(self):
        """The text says from where the command names the files; `--relative` would drop `lib/`."""
        name, inside = "skills/audit/SKILL.md", os.path.join(self.folder, "src/orders.ts")
        self.write(os.path.join(self.top, "lib/shared.ts"), "one\n")
        self.base = self.commit()
        self.change()
        self.write(os.path.join(self.top, "lib/shared.ts"), "one\ntwo\n")
        listed = self.run_it(self.command(name, r"collect the changed files with `([^`]+)`")).split()
        self.assertLessEqual({inside, "lib/shared.ts"}, set(listed))
        self.commit()
        line = self.command(name, r"`(git diff --name-only <base>\.\.[^`]+)`, which names them from the top", base=self.base)
        line = line.replace("<integration ref>", "main").replace("<search scopes>", f"src {os.path.relpath(self.top, self.project)}/lib")
        self.assertEqual(sorted(self.run_it(line).split()), sorted([inside, "lib/shared.ts"]))

    def test_refresh_docs_can_hash_every_file_it_lists(self):
        self.change()
        self.write("src/new.ts", "new\n")
        name = "skills/refresh-docs/SKILL.md"
        listed = [path for pattern in (r"each with its hash: `([^`]+)`", r"each with its hash: `[^`]+` and `([^`]+)`")
                  for path in self.run_it(self.command(name, pattern)).split()]
        self.assertEqual(sorted(listed), ["docs/guide.md", "specs/001-a/summary.md", "src/new.ts", "src/orders.ts"])
        for path in listed:
            self.assertRegex(self.run_it(self.command(name, r"then `(git hash-object [^`]+)`", path=path)), r"^[0-9a-f]{40}\n$")
        # Phase 4 compares that list with `git status`, without the project's own folder.
        prefix = self.run_it(self.command(name, r"take off what `([^`]+)` prints")).strip()
        status = [line[3:] for line in self.run_it(self.command(name, r"tech-writer changed\*\*: from `([^`]+)`")).splitlines()]
        self.assertEqual(sorted(path[len(prefix):] for path in status if path.startswith(prefix)), sorted(listed))

    def test_review_pr_reads_the_files_that_its_list_names(self):
        """Its list names the files from the root of the repository, as the host's diff and the checkout do."""
        self.change()
        head, name = self.commit(), "skills/review-pr/SKILL.md"
        listed = self.run_it(f"git diff --name-only {self.base} {head} -- src").split()
        line = self.command(name, r"a scoped diff with `([^`]+)`").replace("<merge-base>", self.base).replace("<head>", head)
        self.assertIn("+two\n", self.run_it(line.replace("<paths>", listed[0]).replace("<path>", listed[0]).replace(" …", "")))
        line = self.command(name, r"a part of a file with `(git show [^|`]+?) \|", head=head, path=listed[0])
        self.assertIn("two\n", self.run_it(line))

    def test_the_claims_of_a_pull_request_are_checked_in_its_files(self):
        """`comment-claims.py` names the files from the project."""
        self.change()
        head = self.commit()
        line = self.command("skills/review-pr/SKILL.md", r"\(without one: `(git show [^`]+)`\)", head=head, path="src/orders.ts")
        self.assertEqual(self.run_it(line), "src/orders.ts\ntwo\nthree\n")
        self.assertIn("read it in `<project>` (without one:", read(os.path.join(PLUGIN, "skills/review-pr/SKILL.md")))


class CommandsAtTheRootTest(CommandsTest):
    """The same output for a project that is the whole repository."""

    folder = ""


if __name__ == "__main__":
    unittest.main()
