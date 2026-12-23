#!/usr/bin/env python3
"""The project that a script of the plugin works on. The scripts stand in the plugin, so their own place does not say it.

`find_project()` gives, for the folder a command runs in:
  1. from that folder up to the top of its git repository, the first folder with `.claude/soliton/`;
  2. otherwise a folder above that top whose `.claude/project-config.json` names that repository as `SOURCE_ROOT`: the
     command runs inside the source repository of a wrapper project;
  3. otherwise the top of the git repository; outside a git repository, the folder itself.

This is the tree the command runs in: in a worktree, the worktree. `SCRIPTS` is the folder of this file, for a command
that a script prints.

Usage (for a script that is not Python): python3 "<PLUGIN>/scripts/project_root.py"   # prints the project's folder
"""
from __future__ import annotations

import json
import os
import sys

SCRIPTS = os.path.dirname(os.path.abspath(__file__))


def _names_as_source(folder: str, repository: str) -> bool:
    """Whether the project configuration of `folder` has a `SOURCE_ROOT` that is `repository`."""
    try:
        with open(os.path.join(folder, ".claude", "project-config.json"), encoding="utf-8") as handle:
            value = json.load(handle)["SOURCE_ROOT"]
        return os.path.samefile(os.path.join(folder, value), repository)
    except (OSError, ValueError, KeyError, TypeError):  # no such file, or it names no folder that is there
        return False


def find_project(start: str | None = None) -> str:
    """The absolute path of the project for a command that runs in `start` (default: the current folder)."""
    folders = [os.path.realpath(start or os.getcwd())]
    while os.path.dirname(folders[-1]) != folders[-1]:
        folders.append(os.path.dirname(folders[-1]))
    # In a worktree and in a submodule `.git` is a file.
    top = next((i for i, folder in enumerate(folders) if os.path.exists(os.path.join(folder, ".git"))), None)
    if top is None:
        return folders[0]
    marked = (folder for folder in folders[:top + 1] if os.path.isdir(os.path.join(folder, ".claude", "soliton")))
    wrappers = (folder for folder in folders[top + 1:] if _names_as_source(folder, folders[top]))
    return next(marked, None) or next(wrappers, None) or folders[top]


if __name__ == "__main__":
    sys.stdout.buffer.write(os.fsencode(find_project()) + b"\n")
