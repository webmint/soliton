"""The project config as Soliton's hooks read it (imported by the hooks next to it, not a hook itself)."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import project_root  # noqa: E402

CONFIG_FILE = os.path.join(".claude", "project-config.json")


def load_config(project_dir):
    """The parsed config of project_dir when it is a JSON object, else None."""
    try:
        with open(os.path.join(project_dir, CONFIG_FILE), encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def project_folder(env, cwd):
    """The project of $CLAUDE_PROJECT_DIR, or without it the one of cwd; None when it has no `.claude/soliton/`."""
    folder = project_root.find_project(env.get("CLAUDE_PROJECT_DIR") or cwd)
    return folder if os.path.isdir(os.path.join(folder, ".claude", "soliton")) else None


def project_config(env, cwd):
    """The config of that project; {} when there is none."""
    project = project_folder(env, cwd)
    return (load_config(project) if project else None) or {}


def is_autonomous(data):
    """Whether the config sets DELIVERY_MODE to autonomous."""
    mode = data.get("DELIVERY_MODE")
    return isinstance(mode, str) and mode.strip().lower() == "autonomous"
