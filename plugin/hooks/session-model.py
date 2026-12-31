#!/usr/bin/env python3
"""Session model note (PreToolUse hook on Bash, Soliton-owned).

Claude Code tells the model and the effort of a session only to its hooks. Before a command that runs
`<PLUGIN>/scripts/session-tier.py` this hook writes what it was told into `.claude/.gate-logs/session-model-<session>.json`
(ignored by git, one small file for each session, overwritten each time), where that script reads it:

    {"session": "<id>", "model": "claude-opus-5-6", "effort": "high", "subagent": false, "time": 1767182400}

A field that Claude Code did not send is "". It decides nothing, prints nothing and refuses nothing. With each note it removes
the notes of other sessions, and their answers that session-tier.py keeps there, once they are older than a day.

The project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, else from the current directory.
The script looks for it from the folder that it runs in, so the project of the call's `cwd` gets the note too when it is another
one: the session entered a git worktree. A project without `.claude/soliton/` gets none. An error ends it with the traceback:
run-hook.sh lets the command run all the same and says so.
"""
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import project_root  # noqa: E402

SCRIPT = "scripts/session-tier.py"  # as every command of Soliton's ends its path
NOTES = os.path.join(".claude", ".gate-logs")
DAY = 86400


def text(value):
    return value if isinstance(value, str) else ""


def seen(payload):
    effort = payload.get("effort")
    return {"session": text(payload.get("session_id")), "model": text(payload.get("model")),
            "effort": text(effort.get("level")) if isinstance(effort, dict) else "",
            "subagent": bool(payload.get("agent_id")), "time": int(time.time())}


def projects(cwd):
    """The projects of Soliton's that the session and the call's `cwd` lie in: mostly one, none in another repository."""
    starts = [os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd(), cwd]
    found = dict.fromkeys(project_root.find_project(start) for start in starts if start)
    return [project for project in found if os.path.isdir(os.path.join(project, ".claude", "soliton"))]


def write(project, name, note):
    folder = os.path.join(project, NOTES)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "session-model-%s.json" % name)
    part = "%s.%d" % (path, os.getpid())
    with open(part, "w", encoding="utf-8") as handle:
        json.dump(note, handle)
    os.replace(part, path)  # nobody reads half a file
    try:
        os.utime(os.path.join(folder, "session-as-is-%s.json" % name))  # the answer is in use
    except OSError:
        pass  # none was given
    for other in os.listdir(folder):
        if not other.startswith(("session-model-", "session-as-is-")) or other == "session-as-is-%s.json" % name:
            continue
        try:
            if os.path.getmtime(os.path.join(folder, other)) < note["time"] - DAY:
                os.remove(os.path.join(folder, other))
        except OSError:
            pass  # another session was faster


def main():
    payload = json.loads(sys.stdin.read())
    if SCRIPT not in text((payload.get("tool_input") or {}).get("command")):
        return 0
    note = seen(payload)
    name = re.sub(r"[^A-Za-z0-9_-]", "_", note["session"])[:100]  # session-tier.py builds the same name
    if not name:
        return 0
    for project in projects(text(payload.get("cwd"))):
        write(project, name, note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
