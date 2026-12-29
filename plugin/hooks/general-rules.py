#!/usr/bin/env python3
"""General rules (SessionStart and SubagentStart hook): general-rules.py <1|2|3>.

Gives one of the three parts of Soliton's general rules (`lib/_session-rules.md`, `lib/_session-flow.md`,
`lib/_session-state.md`) to the session or subagent that starts, after a paragraph that says what the text is. There are
three parts, each with a command of its own, because one string of a hook holds at most 10,000 characters. Together they
cost about 7,800 tokens for each session and subagent.

SessionStart also runs inside a subagent that has compacted itself, with the subagent's id and type in the input. So the
rules come back there as they do in the session.

It is silent (no output, exit 0) for input it cannot read and for any other event; in a repository without
`.claude/soliton/`; for the agents named below; and when a resumed session or subagent still holds the part. An error
after that stops nothing: a session is told that it works without the part, a subagent is not.

The agents without the rules differ between the two events. Explore, Plan and soliton:explorer get no CLAUDE.md, so they
get no rules at their start and none after they have compacted themselves. A fork gets none at its start, because it
inherits the whole conversation, the rules included. Its own compaction takes that conversation away, so then it gets
them like every other agent. No session has tried a fork that compacts itself.

Limit: the input names only the session's transcript, so a subagent's is looked for in the folder `subagents/` beside
it. Where it is not found, a subagent that compacted itself and is then resumed holds the rules twice. This look has
been tried on kept transcripts, not in a running session.
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
PLUGIN = os.path.dirname(HERE)
PARTS = {"1": "_session-rules.md", "2": "_session-flow.md", "3": "_session-state.md"}
WITHOUT_CLAUDE_MD = ("Explore", "Plan", "soliton:explorer")
INTRO = ("This project uses Soliton: it has the folder `.claude/soliton/`. Below is part {part} of 3 of the general "
         "rules that come with the Soliton plugin, its file `{name}`. The project's own part is `CLAUDE.md` and "
         "`constitution.md`. The general rules add to it; where both speak about the same thing, the project's text "
         "holds. `<PLUGIN>`, here and in the plugin's files, is `{plugin}`, and so is `${{CLAUDE_PLUGIN_ROOT}}` in a "
         "skill that you read as a file: write the path itself in commands and prompts. In a file of the project, a commit "
         "message or a report, write only the name of a plugin file, never this path.")


def find_project(start):
    """The search of the mixing hook, so that the rules and the layers come from the same project."""
    sys.dont_write_bytecode = True  # nothing is written into the plugin's folder
    spec = importlib.util.spec_from_file_location("mix_layer", os.path.join(HERE, "mix-layer.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.find_project(start)


def in_subagent(data):
    return data["hook_event_name"] == "SubagentStart" or bool(data.get("agent_id"))


def gets_none(data):
    """Whether this is one of the agents without the rules; which those are depends on the event."""
    kind = data.get("agent_type")
    if data["hook_event_name"] == "SubagentStart":
        return kind in WITHOUT_CLAUDE_MD or kind == "fork"
    # A main session can run as one of these agents too, and it gets the rules.
    return in_subagent(data) and kind in WITHOUT_CLAUDE_MD


def still_holds(data, text):
    """Whether the transcript of the session or subagent holds text as a hook's context, after its last compaction."""
    found = False
    try:
        path = data["transcript_path"]  # the session's, also in a subagent
        if in_subagent(data):
            path = os.path.join(os.path.splitext(path)[0], "subagents", f"agent-{data['agent_id']}.jsonl")
        with open(path, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict):
                    continue
                if row.get("subtype") == "compact_boundary":
                    found = False
                held = row.get("attachment")
                if isinstance(held, dict) and held.get("type") == "hook_additional_context":
                    found = found or text in (held.get("content") or [])
    except Exception:  # better twice than not at all
        return False
    return found


def answer(data, part):
    """The hook's output for a session or subagent of a Soliton project; None is silence."""
    with open(os.path.join(PLUGIN, "lib", PARTS[part]), encoding="utf-8", newline="") as handle:
        rules = handle.read()
    text = f"{INTRO.format(part=part, name=PARTS[part], plugin=PLUGIN)}\n\n{rules}"
    event = data["hook_event_name"]
    resumed = event == "SubagentStart" or data.get("source") in ("resume", "fork")
    if resumed and still_holds(data, text):
        return None
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}


def main():
    part = sys.argv[1]
    try:
        data = json.loads(sys.stdin.buffer.read())
        if data["hook_event_name"] not in ("SessionStart", "SubagentStart"):
            return
        if find_project(os.environ.get("CLAUDE_PROJECT_DIR") or data["cwd"]) is None or gets_none(data):
            return
    except Exception:  # nothing shows that this session is Soliton's
        return
    try:
        output = answer(data, part)
    except Exception as error:
        if in_subagent(data):
            return
        output = {"systemMessage": f"Soliton: part {part} of the general rules could not be loaded "
                                   f"({type(error).__name__}: {error}). This session works without it."}
    if output:
        # ASCII only, so the encoding of stdout cannot change the text.
        print(json.dumps(output))


if __name__ == "__main__":
    main()
