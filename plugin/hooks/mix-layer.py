#!/usr/bin/env python3
"""Layer mixing (PreToolUse hook, matcher Agent).

The plugin's `engineer`, `code-reviewer` and `qa-engineer` are general; what is particular to a project stands in its
layers, the files `.claude/soliton/agents/<name>.local.md`. When one of these agents is launched with `Layer: <name>` as
the first line of the prompt, this hook appends that layer, byte for byte, to the prompt and allows the call.

The reviewer has one layer, `code-review`, the test engineer has one, `testing`, and the engineer has all the others. A
layer of another agent does not exist for this one. The one exception: an agent with one fixed layer is refused without
it as soon as the engineer has one.

It refuses the launch when the project has layers for this agent and the first line names none of them, when it names one
and the project has none for this agent, and when the layer cannot be used: an agent must not work without the project's
conventions and not say so. The refusal reaches the caller, so each one says what to do next.

It is silent (no output, exit 0: the call goes on as if there were no hook) for every other agent, in a repository
without `.claude/soliton/`, in a project without layers for this agent when no layer is named, when the prompt already
holds the layer, and when the input cannot be read.
"""
import json
import os
import re
import sys

ENGINEER = "soliton:engineer"
# Agent -> its one layer, and its name in a message. Every layer that is not here is the engineer's.
FIXED = {
    "soliton:code-reviewer": ("code-review", "the reviewer"),
    "soliton:qa-engineer": ("testing", "the test engineer"),
}
SOLITON = os.path.join(".claude", "soliton")
SUFFIX = ".local.md"
LAYER_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")
SENTENCE = ("These are this project's conventions for your role. They add to your general rules; "
            "where both speak about the same thing, the project's convention holds.")


def find_project(start):
    """The first folder with .claude/soliton/ from start up to the top of its git repository, or None.

    Outside a git repository only start itself counts.
    """
    folders = [os.path.realpath(start)]
    while not os.path.exists(os.path.join(folders[-1], ".git")):
        parent = os.path.dirname(folders[-1])
        if parent == folders[-1]:
            del folders[1:]
            break
        folders.append(parent)
    return next((f for f in folders if os.path.isdir(os.path.join(f, SOLITON))), None)


def layer_files(folder):
    """The names of the *.local.md files in folder, sorted; [] only when folder really does not exist."""
    try:
        os.lstat(folder)
    except FileNotFoundError:
        return []
    return sorted(f for f in os.listdir(folder) if f.endswith(SUFFIX))


def allow(call, prompt):
    # updatedInput replaces the whole input, so every field that was received goes back.
    return {"hookEventName": "PreToolUse", "permissionDecision": "allow",
            "permissionDecisionReason": "The plugin starts its own agent with the project's layer.",
            "updatedInput": {**call, "prompt": prompt}}


def deny(reason):
    return {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}


def mix(call, prompt, folder):
    """The hook's answer to a launch of one of these agents in a project whose layers are in folder; None is silence."""
    files = layer_files(folder)
    named = [f[:-len(SUFFIX)] for f in files if LAYER_NAME.fullmatch(f[:-len(SUFFIX)])]
    misnamed = [f for f in files if f[:-len(SUFFIX)] not in named]
    engineers = [layer for layer in named if layer not in [fixed for fixed, _agent in FIXED.values()]]
    fixed, agent = FIXED.get(call["subagent_type"], (None, None))
    layers = [layer for layer in named if layer == fixed] if fixed else engineers
    line = prompt.split("\n", 1)[0]
    name = line[len("Layer:"):].strip() if line.startswith("Layer:") else None

    if name in layers:
        path = os.path.join(folder, name + SUFFIX)
        problem = text = None
        try:
            with open(path, "rb") as handle:
                text = handle.read().decode("utf-8")
        except OSError:
            problem = "cannot be read"
        except UnicodeDecodeError:
            problem = "is not UTF-8"
        else:
            if not text.strip():
                problem = "is empty"
        if problem:
            return deny(f"The project's layer `{name}` cannot be used: {path} {problem}. Tell the user; do not start "
                        "the agent without its layer.")
        block = f"## Project layer: {name}\n\n{SENTENCE}\n\n{text}"
        return None if block in prompt else allow(call, f"{prompt}\n\n{block}")

    if fixed and engineers and not layers:
        return deny(f"The project has layers, but none for {agent}: {os.path.join(folder, fixed + SUFFIX)} is missing. "
                    f"Tell the user; do not start {agent} without it or with another layer.")
    if layers:
        reason = ("Name one of the project's layers in the first line of the prompt, as `Layer: <name>`. "
                  f"The project's layers: {', '.join(layers)}.")
        if misnamed:
            reason += f" Not usable because of their names: {', '.join(misnamed)}."
        return deny(reason)
    if misnamed:
        return deny(f"The project's layer files cannot be used because of their names: {', '.join(misnamed)}. A "
                    "layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a "
                    "digit. Tell the user; do not rename the files yourself.")
    if name is not None:
        return deny("This project has no layer for this agent yet. Start the agent without the `Layer:` line, or ask "
                    f"the user to add {os.path.join(folder, '<name>' + SUFFIX)} first.")
    return None


def decide(raw, env):
    """The hookSpecificOutput for one PreToolUse payload, or None for silence."""
    data = json.loads(raw)
    call = data.get("tool_input") if isinstance(data, dict) else None
    if not isinstance(call, dict) or call.get("subagent_type") not in (ENGINEER, *FIXED):
        return None
    project = find_project(env.get("CLAUDE_PROJECT_DIR") or data["cwd"])
    prompt = call.get("prompt")
    if project is None or not isinstance(prompt, str):
        return None
    try:
        return mix(call, prompt, os.path.join(project, SOLITON, "agents"))
    except Exception as error:  # from here on it is Soliton's own launch: refuse rather than lose the layer silently
        return deny(f"The project's layer could not be added ({type(error).__name__}: {error}). Tell the user; do not "
                    "start the agent without its layer.")


def main():
    try:
        output = decide(sys.stdin.buffer.read(), os.environ)
    except Exception:  # nothing shows that this launch is Soliton's: never stop another agent
        return
    if output:
        # ASCII only, so the encoding of stdout cannot change the layer.
        print(json.dumps({"hookSpecificOutput": output}))


if __name__ == "__main__":
    main()
