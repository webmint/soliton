#!/usr/bin/env python3
"""Conductor start note (SessionStart hook, Soliton-owned).

In a project whose `.claude/project-config.json` sets DELIVERY_MODE "autonomous" (the setup
wizard's "Conductor" answer), the main session is the conductor by default: when the user asks
for work to be built, changed or fixed, it follows `<PLUGIN>/skills/conduct/SKILL.md` without the
user typing the command. This hook says so by printing a short note, which Claude Code adds to
the session's context at startup, resume, clear and compact. SessionStart also runs in a
subagent that has compacted itself, with an `agent_id` in the input; there the hook prints
nothing, so phase runners never see the note.

Activation: the config is a JSON object whose DELIVERY_MODE is the string "autonomous" (any
case), and the environment does not set SOLITON_CONDUCTOR=0 (a launcher that wants a plain
session, such as the review session /soliton:conduct starts after it opens a pull request). The
project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or
when that is unset from the current directory; one without `.claude/soliton/` has no config.
Anything else, or any error: print nothing. Input that cannot be read counts as the main
session's, so the note is still printed.

Always exits 0: a session is never blocked by this hook.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from soliton_config import is_autonomous, project_config  # noqa: E402  (sibling module; path set above)
import project_root  # noqa: E402  (soliton_config sets its path)

NOTE = """Soliton conductor mode is on in this project (DELIVERY_MODE autonomous).
- When the user asks for work to be built, changed or fixed (a ticket key, an issue link, or a described task), this session is the conductor: read <PLUGIN>/skills/conduct/SKILL.md and follow it, with the user's words as its argument. When it stops at its preconditions, tell the user its message and stop.
- Commands the user types (/soliton:decompose, /soliton:audit, /soliton:review-pr, /soliton:fix, any other) run as usual. Questions: answer as usual when no conductor run is active; during a run, answer briefly without reading sources, or suggest a separate session.
- When it is unclear whether the user wants work started, ask once.
- When this session's own instructions give it another role (for example one that only hands work to other sessions), that role wins and this note does not apply."""
NOTE = NOTE.replace("<PLUGIN>", os.path.dirname(project_root.SCRIPTS))


def note(env, cwd):
    """The note to print, or an empty string."""
    if env.get("SOLITON_CONDUCTOR", "").strip() == "0":
        return ""
    return NOTE if is_autonomous(project_config(env, cwd)) else ""


def in_subagent(stream):
    """Whether the input names a subagent; input that cannot be read names none."""
    try:
        data = json.load(stream)
    except (OSError, ValueError):
        return False
    return isinstance(data, dict) and bool(data.get("agent_id"))


def main():
    try:
        text = "" if in_subagent(sys.stdin) else note(os.environ, os.getcwd())
    except Exception:  # noqa: BLE001 - a start hook must never fail a session
        text = ""
    if text:
        sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
