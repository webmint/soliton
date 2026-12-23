"""The hook that allows reading the plugin's own files, plugin/hooks/allow-plugin-read.py (plans/003-first-skills.md,
section 7; docs/spike/S6.md).

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugin", "hooks", "allow-plugin-read.py")
ALLOW = {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                "permissionDecisionReason": "A file of the Soliton plugin."}}


class AllowPluginReadTest(unittest.TestCase):
    """The hook runs from a copy of the plugin, beside files that are not the plugin's."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = os.path.realpath(folder.name)
        self.hook = self.write("plugin/hooks/allow-plugin-read.py", "")
        shutil.copy(HOOK, self.hook)
        self.own = self.write("plugin/lib/_a.md", "own\n")
        self.outside = self.write("outside/notes.md", "outside\n")
        os.makedirs(os.path.join(self.top, "project"))  # without `.claude/soliton/`: the hook acts there too

    def path(self, name):
        return os.path.join(self.top, *name.split("/"))

    def write(self, name, text):
        path = self.path(name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def link(self, name, target):
        os.symlink(target, self.path(name))
        return self.path(name)

    def answer(self, raw, hook=None, cwd="project"):
        """What the hook prints, parsed; None for silence."""
        env = {key: value for key, value in os.environ.items() if not key.startswith("CLAUDE_")}
        done = subprocess.run([sys.executable, hook or self.hook], input=raw, capture_output=True, cwd=self.path(cwd),
                              env={**env, "CLAUDE_PROJECT_DIR": self.path("project")})
        self.assertEqual((done.returncode, done.stderr), (0, b""))
        return json.loads(done.stdout) if done.stdout else None

    def read(self, path, tool="Read", **more):
        call = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": {"file_path": path},
                "cwd": self.path("project")}
        return self.answer(json.dumps(call).encode(), **more)

    def test_a_file_of_the_plugin_is_allowed(self):
        self.assertEqual(self.read(self.own), ALLOW)

    def test_in_a_project_with_the_mark_too(self):
        os.makedirs(self.path("project/.claude/soliton"))
        self.assertEqual(self.read(self.own), ALLOW)

    def test_a_file_elsewhere_is_not_its_call(self):
        self.assertIsNone(self.read(self.outside))

    def test_two_dots_are_resolved(self):
        self.assertEqual(self.read(self.path("plugin/hooks/../lib/_a.md")), ALLOW)
        self.assertIsNone(self.read(self.path("plugin/lib/../../outside/notes.md")))

    def test_a_link_counts_as_what_it_leads_to(self):
        self.assertIsNone(self.read(self.link("plugin/lib/out.md", self.outside)))
        self.link("plugin/lib/folder", self.path("outside"))
        self.assertIsNone(self.read(self.path("plugin/lib/folder/notes.md")))
        self.assertEqual(self.read(self.link("outside/in.md", self.own)), ALLOW)

    def test_a_neighbour_whose_name_begins_with_the_plugins(self):
        self.assertIsNone(self.read(self.write("plugin-2/lib/_a.md", "not the plugin's\n")))

    def test_the_plugin_started_through_a_linked_folder(self):
        linked = self.link("linked", self.path("plugin"))
        hook = os.path.join(linked, "hooks", "allow-plugin-read.py")
        self.assertEqual(self.read(os.path.join(linked, "lib", "_a.md"), hook=hook), ALLOW)
        self.assertEqual(self.read(self.own, hook=hook), ALLOW)
        self.assertIsNone(self.read(self.outside, hook=hook))

    def test_what_is_no_file_or_no_absolute_path(self):
        self.assertIsNone(self.read(self.path("plugin/lib/missing.md")))
        self.assertIsNone(self.read(self.path("plugin/lib")))
        self.assertIsNone(self.read(self.path("plugin")))
        self.assertIsNone(self.read("lib/_a.md", cwd="plugin"))

    def test_another_tool(self):
        self.assertIsNone(self.read(self.own, tool="Edit"))

    def test_broken_input(self):
        for raw in (b"", b"not json", b"\xff", b"[]", b"null", b'{"tool_name": "Read"}',
                    b'{"tool_name": "Read", "tool_input": null}', b'{"tool_name": "Read", "tool_input": {}}',
                    b'{"tool_name": "Read", "tool_input": {"file_path": 7}}',
                    b'{"tool_name": "Read", "tool_input": {"file_path": "/a\\u0000b"}}'):
            with self.subTest(raw=raw):
                self.assertIsNone(self.answer(raw))


if __name__ == "__main__":
    unittest.main()
