#!/usr/bin/env python3
"""Plugin read (PreToolUse hook, matcher Read).

The skills and agents of this plugin read its own step files and checklists. The plugin's folder lies outside the
project, so in the default permission mode Claude Code asks the user for each of those files, and refuses them in a
session that cannot ask. This hook allows a Read of a file whose real path, with links and `..` resolved, lies in the
plugin's folder: the one this hook itself stands in.

It is silent (no output, exit 0: the call goes on as if there were no hook) for every other file, for every other tool
and when the input cannot be read. It never refuses. Unlike the plugin's other hooks it also acts in a repository
without `.claude/soliton/`: the files are read there before the project is set up, and it opens nothing but the plugin's
own text.
"""
import json
import os
import sys


def is_own_file(path):
    """Whether path is an absolute path to a file that really lies in the plugin's folder."""
    plugin = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
    real = os.path.realpath(path)
    return os.path.isabs(path) and real.startswith(plugin + os.sep) and os.path.isfile(real)


def main():
    try:
        call = json.loads(sys.stdin.buffer.read())
        allowed = call["tool_name"] == "Read" and is_own_file(call["tool_input"]["file_path"])
    except Exception:  # a call that this hook does not understand is not its call
        return
    if allowed:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                                 "permissionDecisionReason": "A file of the Soliton plugin."}}))


if __name__ == "__main__":
    main()
