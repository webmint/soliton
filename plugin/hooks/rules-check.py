#!/usr/bin/env python3
"""Rules check (SessionStart hook, Soliton-owned).

After a compaction (`source` is `compact`) files read before are gone from the context: a session with a light task under
way is told to read its page, and the project's rules for it, again. Otherwise it prints nothing.

The project is the one that `<PLUGIN>/scripts/project_root.py` finds from $CLAUDE_PROJECT_DIR, or when that is unset from
the current directory; without `.claude/soliton/` in it the hook is silent. So it is in a subagent that has compacted
itself (an `agent_id` in the input): the light task is the main session's. Always exits 0: a session is never blocked by this hook.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import light_task  # noqa: E402  (sibling modules; path set above)
from soliton_config import project_folder  # noqa: E402
import project_root  # noqa: E402  (soliton_config sets its path)


def after_compaction(project, payload):
    """What a session with a light task under way has to read again, "" when nothing."""
    page = light_task.open_page(project) if payload.get("source") == "compact" and not payload.get("agent_id") else None
    if page is None:
        return ""
    name, _, text = page
    steps = [f"read specs/{name}/light-plan.md to its end"]
    if re.search(r"(?m)^## Files\n(?:(?!## ).*\n)*?\s*- ", text):  # planned: the rules for its files are read from here on
        steps.append(f"run `python3 \"{project_root.SCRIPTS}/light-step.py\" rules specs/{name} <the step under way; none while planning>` and "
                     "read the file it names to its end")
    steps.append("read what the step at its **Next** line names")
    return (f"The compaction dropped every file you had read for the light task in specs/{name}, the project's rules among "
            "them; a summary of them does not replace them. Before anything else, a small repair included: "
            + "; ".join(f"{number}. {step}" for number, step in enumerate(steps, 1)) + ".")


def main():
    try:
        project = project_folder(os.environ, os.getcwd())
        try:
            payload = json.loads(sys.stdin.read() or "{}")
        except ValueError:
            payload = {}
        told = after_compaction(project, payload) if project else ""
        if told:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": told}}))
    except Exception:  # noqa: BLE001 - a start hook must never fail a session
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
