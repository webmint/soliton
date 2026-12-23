#!/usr/bin/env python3
"""Task review guard (PreToolUse hook, matcher Bash, Soliton-owned).

`/soliton:implement` Phase 4.2 commits a finished task as `[WIP] Task <N>: <title> — complete`. This hook refuses that
commit unless the code reviewer's record covers the code being committed: `python3 "<PLUGIN>/scripts/task-review.py" check`
(the last block of `specs/<feature>/reviews/task-<NNN>.md` holds the current tree hash and a verdict other than
BLOCK). It refuses too when the script cannot check (exit 2, for example an unreadable wip.md or project config) and
passes its reason on. It stops a skipped or stale review, not a hostile agent.

A command is guarded when it runs `git ... commit` and its text holds `[WIP] Task <N>:` followed on the same
line by `— complete` (a dash of its own right before `complete`: not `auto-complete`, nor the earlier `— agent execution
complete` commit). The marker is looked up in the project of the command's working directory (`project_root.py`), then in that of CLAUDE_PROJECT_DIR. A project without `.claude/soliton/` does not count; without one that counts, the hook allows. When none holds `.claude/wip.md`, it refuses (the review cannot be checked: `/soliton:implement` 4.2 commits before it deletes the marker). With SOLITON_REVIEW_GUARD=0 in the hook's environment, or without `<PLUGIN>/scripts/task-review.py`, the hook allows; when `git` cannot run, it allows (as for any internal error).
Exit 0 allows; exit 2 refuses with one line on stderr. Any internal error of this hook allows.
"""
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import project_root  # noqa: E402

COMMIT = re.compile(r"\bgit\b[^\n;&|]*\bcommit\b")
COMPLETE = re.compile(r"\[WIP\]\s+Task\s+\d+:[^\n]*\s[—–-]\s*complete\b")

SCRIPT = os.path.join(project_root.SCRIPTS, "task-review.py")


def decide(raw, env):
    """(exit code, stderr line) for one PreToolUse payload."""
    if env.get("SOLITON_REVIEW_GUARD") == "0":
        return 0, ""
    try:
        data = json.loads(raw)
    except ValueError:
        return 0, ""
    if not isinstance(data, dict) or data.get("tool_name") != "Bash":
        return 0, ""
    tool_input = data.get("tool_input")
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(command, str) or not COMMIT.search(command) or not COMPLETE.search(command):
        return 0, ""
    cwd = data.get("cwd") if isinstance(data.get("cwd"), str) else os.getcwd()
    starts = [cwd] + ([env["CLAUDE_PROJECT_DIR"]] if env.get("CLAUDE_PROJECT_DIR") else [])
    roots = [r for r in map(project_root.find_project, starts) if os.path.isdir(os.path.join(r, ".claude", "soliton"))]
    if not roots or not os.path.isfile(SCRIPT) or not shutil.which("git"):
        return 0, ""
    project = next((r for r in roots if os.path.isfile(os.path.join(r, ".claude", "wip.md"))), None)
    if project is None:
        return 2, "task-review-guard: commit refused, no .claude/wip.md: the task's review cannot be checked"
    wip = os.path.join(project, ".claude", "wip.md")
    try:
        done = subprocess.run([sys.executable, SCRIPT, "check", "--wip", wip], capture_output=True, text=True,
                              cwd=project, timeout=25)
    except subprocess.TimeoutExpired:
        return 2, ("task-review-guard: commit refused, the review check took longer than 25 s; look for a large "
                   "untracked folder that .gitignore should cover (the user can set SOLITON_REVIEW_GUARD=0)")
    if done.returncode != 0:
        # 1: the review does not cover the code; 2 or a crash: it could not be checked, and stderr says why.
        said = (done.stdout.strip() or done.stderr.strip()).splitlines()
        reason = (said or ["the task's code review does not cover this code"])[-1]
        return 2, f"task-review-guard: commit refused, {reason.removeprefix('task-review: ')}"
    return 0, ""


def main():
    try:
        code, line = decide(sys.stdin.read(), os.environ)
    except Exception:  # a bug in the guard must never block the tool call
        return 0
    if code:
        sys.stderr.write(line + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
