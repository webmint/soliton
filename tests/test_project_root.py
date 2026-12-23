"""`plugin/scripts/project_root.py` finds the project from the folder a command runs in, never from its own place
(plans/003-first-skills.md, P6 and section 8).

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugin", "scripts")
sys.path.insert(0, SCRIPTS)
import project_root  # noqa: E402


class ProjectCase(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = os.path.realpath(folder.name)
        self.repo = self.repository("repo")

    def path(self, *parts):
        return os.path.join(self.top, *parts)

    def folder(self, *parts):
        os.makedirs(self.path(*parts), exist_ok=True)
        return self.path(*parts)

    def repository(self, *parts):
        subprocess.run(["git", "init", "-q", self.folder(*parts)], check=True)
        return self.path(*parts)

    def configure(self, folder, text):
        self.folder(folder, ".claude")
        with open(self.path(folder, ".claude", "project-config.json"), "w", encoding="utf-8") as handle:
            handle.write(text)

    def assert_found(self, start, project):
        self.assertEqual(project_root.find_project(start), project)


class InARepositoryTest(ProjectCase):
    def test_a_marked_project_is_found_from_its_folder_and_a_subfolder(self):
        self.folder("repo", ".claude", "soliton")
        self.assert_found(self.repo, self.repo)
        self.assert_found(self.folder("repo", "src", "a"), self.repo)

    def test_the_nearest_mark_wins(self):
        self.folder("repo", ".claude", "soliton")
        inner = self.folder("repo", "packages", "a")
        self.folder("repo", "packages", "a", ".claude", "soliton")
        self.assert_found(self.folder("repo", "packages", "a", "src"), inner)
        self.assert_found(self.folder("repo", "packages"), self.repo)

    def test_a_repository_without_a_mark_is_found_by_its_top(self):
        self.assert_found(self.repo, self.repo)
        self.assert_found(self.folder("repo", "src", "a"), self.repo)

    def test_a_mark_above_the_repository_does_not_count(self):
        self.folder(".claude", "soliton")
        self.assert_found(self.folder("repo", "src"), self.repo)

    def test_a_folder_reached_through_a_link_leads_to_the_real_project(self):
        os.symlink(self.folder("repo", "src"), self.path("link"))
        self.assert_found(self.path("link"), self.repo)

    def test_a_file_with_the_name_of_the_mark_is_no_mark(self):
        self.folder("repo", "src", ".claude")
        open(self.path("repo", "src", ".claude", "soliton"), "w").close()
        self.assert_found(self.path("repo", "src"), self.repo)

    def test_a_worktree_is_a_project_of_its_own(self):
        self.folder("repo", ".claude", "soliton")
        open(self.path("repo", ".claude", "soliton", "kept"), "w").close()
        for args in (("add", "-A"), ("-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false",
                      "commit", "-qm", "base"),
                     ("worktree", "add", "-q", self.path("tree")), ("worktree", "add", "-q", self.path("repo", "inside"))):
            subprocess.run(["git", "-C", self.repo, *args], check=True, capture_output=True)
        for tree in (self.path("tree"), self.path("repo", "inside")):
            self.assert_found(self.folder(tree, "src"), tree)
            shutil.rmtree(os.path.join(tree, ".claude"))
            self.assert_found(self.folder(tree, "src"), tree)


class WrapperTest(ProjectCase):
    """`wrapper/` holds the configuration, `wrapper/code/app/` is the source repository."""

    def setUp(self):
        super().setUp()
        self.wrapper = self.repository("wrapper")
        self.app = self.repository("wrapper", "code", "app")
        self.src = self.folder("wrapper", "code", "app", "src")
        self.configure("wrapper", json.dumps({"SOURCE_ROOT": "code/app"}))

    def test_the_source_repository_leads_to_its_wrapper(self):
        self.assert_found(self.app, self.wrapper)
        self.assert_found(self.src, self.wrapper)
        self.folder("wrapper", ".claude", "soliton")
        self.assert_found(self.app, self.wrapper)
        self.assert_found(self.src, self.wrapper)

    def test_a_source_repository_with_a_mark_is_the_project(self):
        self.folder("wrapper", ".claude", "soliton")
        self.folder("wrapper", "code", "app", ".claude", "soliton")
        self.assert_found(self.src, self.app)

    def test_the_configuration_of_the_source_repository_itself_does_not_count(self):
        self.configure("wrapper/code/app", '{"SOURCE_ROOT": "."}')
        self.assert_found(self.src, self.wrapper)

    def test_another_repository_in_the_wrapper_stands_alone(self):
        self.folder("wrapper", ".claude", "soliton")
        other = self.repository("wrapper", "code", "other")
        self.assert_found(other, other)

    def test_a_wrapper_that_is_no_repository(self):
        shutil.rmtree(self.path("wrapper", ".git"))
        self.assert_found(self.src, self.wrapper)

    def test_a_folder_between_them_with_another_configuration_is_passed_over(self):
        for text in ('{"SOURCE_ROOT": "."}', "{}", "[]", "{not json", '{"SOURCE_ROOT": 3}', '{"SOURCE_ROOT": null}'):
            with self.subTest(text):
                self.configure("wrapper/code", text)
                self.assert_found(self.src, self.wrapper)

    def test_the_source_root_may_be_written_in_any_form(self):
        os.symlink(self.app, self.path("wrapper", "link"))
        for value in ("./code/app", "code/app/", "code/../code/app", "link"):
            with self.subTest(value):
                self.configure("wrapper", json.dumps({"SOURCE_ROOT": value}))
                self.assert_found(self.src, self.wrapper)


class OutsideGitTest(ProjectCase):
    def test_the_folder_itself_is_the_project(self):
        self.folder("plain", ".claude", "soliton")
        self.assert_found(self.path("plain"), self.path("plain"))
        self.assert_found(self.folder("plain", "src"), self.path("plain", "src"))


class CommandTest(ProjectCase):
    """The file run as a command, from a copy of the plugin's scripts that stands in a marked repository of its own."""

    def setUp(self):
        super().setUp()
        self.folder("plugin", ".claude", "soliton")
        self.repository("plugin")
        self.copy = self.path("plugin", "scripts")
        shutil.copytree(SCRIPTS, self.copy, ignore=shutil.ignore_patterns("__pycache__"))

    def run_in(self, folder, code=None):
        script = ["-c", code] if code else [os.path.join(self.copy, "project_root.py")]
        done = subprocess.run([sys.executable, *script], cwd=folder, capture_output=True, check=True,
                              env={**os.environ, "PYTHONPATH": self.copy})
        return os.fsdecode(done.stdout)

    def test_it_prints_the_project_of_the_current_folder_and_never_its_own(self):
        self.folder("repo", ".claude", "soliton")
        plain = self.folder("plain")
        self.assertEqual(self.run_in(self.folder("repo", "src")), self.repo + "\n")
        self.assertEqual(self.run_in(plain), plain + "\n")

    def test_a_name_that_is_not_ascii(self):
        folder = self.folder("caf\u00e9 with a space")
        self.assertEqual(self.run_in(folder), folder + "\n")

    def test_the_loader_takes_both_from_it(self):
        code = "import quality_profile as q, project_root as p; print(q.REPO, q.HARNESS, p.SCRIPTS, sep='\\n')"
        self.assertEqual(self.run_in(self.repo, code).splitlines(), [self.repo, self.path("plugin"), self.copy])

    def test_the_verb_consumers_checks_the_plugin_and_not_the_project(self):
        def consumers():
            done = subprocess.run([sys.executable, os.path.join(self.copy, "quality_profile.py"), "consumers"],
                                  cwd=self.repo, capture_output=True, text=True)
            return done.returncode, done.stdout
        reader = 'PATH = ".claude/quality-profile.json"\n'
        self.folder("repo", "scripts")
        for folder in ("repo", "plugin"):
            with open(self.path(folder, "scripts", "direct.py"), "w", encoding="utf-8") as handle:
                handle.write(reader)
            code, out = consumers()
            self.assertEqual((code, "scripts/direct.py:1" in out), (0, False) if folder == "repo" else (1, True), out)


if __name__ == "__main__":
    unittest.main()
