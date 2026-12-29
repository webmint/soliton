#!/usr/bin/env python3
"""Layer mixing, and the project's choice of model and effort (PreToolUse hook, matcher Agent).

The plugin's `engineer`, `code-reviewer` and `qa-engineer` are general; what is particular to a project stands in its
layers, the files `.claude/soliton/agents/<name>.local.md`. When one of these agents is launched with `Layer: <name>` as
the first line of the prompt, this hook appends that layer, byte for byte, to the prompt and allows the call.

The reviewer has one layer, `code-review`, the test engineer has one, `testing`, and the engineer has all the others. A
layer of another agent does not exist for this one. The one exception: an agent with one fixed layer is refused without
it as soon as the engineer has one.

It refuses the launch when the project has layers for this agent and the first line names none of them, when it names one
and the project has none for this agent, and when the layer cannot be used: an agent must not work without the project's
conventions and not say so. The refusal reaches the caller, so each one says what to do next.

Then the choice: `.claude/project-config.json` may name a model and an effort for each tier of Soliton's agents
(`SETTINGS`). The hook puts them into the launch, unless the call names its own. A key that is missing or empty means the
agent's own frontmatter. A value that a launch does not take is not passed on: the agent starts with its own, and the
hook tells the user and the caller. The choice never refuses a launch, and a refusal over the layer has no part of it.

It is silent (no output, exit 0: the call goes on as if there were no hook) for every other agent, in a repository
without `.claude/soliton/`, when the input cannot be read, and when there is nothing to add and nothing to say: no
choice, and no layer, because the project has none for this agent and none is named, or the prompt already holds it.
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
# Agent -> the keys of the project's choice: its model's and its effort's, None where it always keeps its own. Every agent
# of the plugin stands here, by its name without `soliton:`, also one that is still to come.
SETTINGS = {
    "architect": ("MODEL_THINK", "EFFORT_THINK"),
    "security-reviewer": ("MODEL_THINK", "EFFORT_THINK"),
    "api-designer": ("MODEL_THINK", "EFFORT_THINK"),
    "engineer": ("MODEL_DO", "EFFORT_DO"),
    "runtime-debugger": ("MODEL_DO", "EFFORT_DO"),
    "performance-analyst": ("MODEL_DO", "EFFORT_DO"),
    "design-auditor": ("MODEL_DO", "EFFORT_DO"),
    "code-reviewer": ("MODEL_VERIFY", "EFFORT_VERIFY"),
    "qa-engineer": ("MODEL_VERIFY", "EFFORT_VERIFY"),
    "ac-verifier": ("MODEL_VERIFY", "EFFORT_VERIFY"),
    "architect-lens": ("MODEL_DO", "EFFORT_THINK"),
    "tech-writer-opus": ("MODEL_THINK", None),
    "phase-runner-opus": ("MODEL_THINK", None),
    "phase-runner": ("MODEL_DO", None),
    "tech-writer": (None, None),
    "independent-reviewer": (None, None),
    "independent-reviewer-opus": (None, None),
    "spec-reviewer": (None, None),
    "spec-reviewer-opus": (None, None),
    "scout": (None, None),
    "explorer": (None, None),
    "phase-runner-haiku": (None, None),
}
# Field of the launch -> what it takes. A full model id would make the launch fail.
WORDS = {
    "model": ("opus", "sonnet", "haiku", "fable"),
    "effort": ("low", "medium", "high", "xhigh", "max"),
}
CONFIG = os.path.join(".claude", "project-config.json")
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


def allow(call, reason, **fields):
    # updatedInput replaces the whole input, so every field that was received goes back.
    return {"hookEventName": "PreToolUse", "permissionDecision": "allow", "permissionDecisionReason": reason,
            "updatedInput": {**call, **fields}}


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
        if block in prompt:
            return None
        return allow(call, "The plugin starts its own agent with the project's layer.", prompt=f"{prompt}\n\n{block}")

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


def choose(call, agent, project, env):
    """The project's choice for this launch: (the fields to set, what to say about a value that does not count)."""
    keys = {field: key for field, key in zip(("model", "effort"), SETTINGS[agent]) if key and field not in call}
    if env.get("CLAUDE_CODE_SUBAGENT_MODEL_FORCE", "").strip().lower() not in ("", "0", "false", "no", "off"):
        keys.pop("model", None)  # the user wants one model for all agents
    path = os.path.join(project, CONFIG)
    if not keys or not os.path.lexists(path):
        return {}, []
    try:
        with open(path, encoding="utf-8") as handle:
            config = json.load(handle)
        values = {field: config.get(key) for field, key in keys.items()}
    except Exception:  # whatever it is, the launch goes on
        return {}, [f"Soliton: {path} cannot be read, so the project's choice of model and effort does not count. "
                    f"`{call['subagent_type']}` starts with its own. Tell the user; do not change the file yourself."]
    fields, problems = {}, []
    for field, value in values.items():
        word = value.strip().lower() if isinstance(value, str) else value
        if word is None or word == "":
            continue
        if word in WORDS[field]:
            fields[field] = word
            continue
        shown = value if isinstance(value, str) else json.dumps(value)
        problems.append(f"Soliton: `{keys[field]}` in {path} is `{shown}`. It takes only "
                        f"{', '.join(f'`{word}`' for word in WORDS[field])}. `{call['subagent_type']}` starts with its "
                        f"own {field}. Tell the user; do not change the file yourself.")
    return fields, problems


def decide(raw, env):
    """The hook's whole answer to one PreToolUse payload, or None for silence."""
    data = json.loads(raw)
    call = data.get("tool_input") if isinstance(data, dict) else None
    kind = call.get("subagent_type") if isinstance(call, dict) else None
    agent = kind[len("soliton:"):] if isinstance(kind, str) and kind.startswith("soliton:") else None
    if agent not in SETTINGS:
        return None
    project = find_project(env.get("CLAUDE_PROJECT_DIR") or data["cwd"])
    prompt = call.get("prompt")
    if project is None or not isinstance(prompt, str):
        return None
    output = None
    if kind in (ENGINEER, *FIXED):
        try:
            output = mix(call, prompt, os.path.join(project, SOLITON, "agents"))
        except Exception as error:  # it is Soliton's own launch: refuse rather than lose the layer silently
            output = deny(f"The project's layer could not be added ({type(error).__name__}: {error}). Tell the user; do "
                          "not start the agent without its layer.")
        if output and output["permissionDecision"] == "deny":
            return {"hookSpecificOutput": output}
    fields, problems = choose(call, agent, project, env)
    if output:
        output["updatedInput"].update(fields)
    elif fields:
        output = allow(call, "The plugin starts its own agent with the project's model or effort.", **fields)
    if not problems:
        return {"hookSpecificOutput": output} if output else None
    # Without a decision Claude Code treats the launch as it would without this hook.
    text = "\n".join(problems)
    return {"systemMessage": text,
            "hookSpecificOutput": {**(output or {"hookEventName": "PreToolUse"}), "additionalContext": text}}


def main():
    try:
        output = decide(sys.stdin.buffer.read(), os.environ)
    except Exception:  # nothing shows that this launch is Soliton's: never stop another agent
        return
    if output:
        # ASCII only, so the encoding of stdout cannot change the layer.
        print(json.dumps(output))


if __name__ == "__main__":
    main()
