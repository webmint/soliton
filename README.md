# Soliton

Soliton is a spec-driven development harness for Claude Code, shipped as a plugin. The plugin holds the general rules: the cycle from research to a finished pull request, the gates and the shared agent rules. Each project holds only its own part. A project's agent is composed of the plugin's base for the role and the project's local stack layer, so an update replaces the base and never merges into the project's files.

Status: early development, version 0.2.0; [`plugin/README.md`](plugin/README.md) says what works. Start with [`docs/BRIEF.md`](docs/BRIEF.md).

- `plugin/` is the plugin, and `.claude-plugin/marketplace.json` the marketplace that lists it.
- `reference/` holds read-only snapshots of Forge: `forge-1.85.0/` is the source the plugin is ported from, `forge-1.81.2/` that of the files which `plans/018-forge-1.85.md` has not moved yet, `forge-1.73.1/` the control of the measurements.
- `plans/` holds the numbered plans; `docs/orca.md` covers development in Orca IDE.
- `bash scripts/dev/check.sh` runs the checks.

Try it in one session: `claude --plugin-dir /absolute/path/to/soliton/plugin`.
