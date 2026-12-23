# soliton (plugin)

A spec-driven development harness for Claude Code. It takes a request from research through specification, plan, task breakdown, implementation, review and verification to a pull request, with independent gates between the steps. It composes each project's agents from Soliton's base for the role and the project's own stack layer, which the project writes or generates at setup.

Status: early. One agent, `soliton:engineer`, and one layer preset, `frontend`, ship; no skills and no setup yet.

## The engineer and the project's layers

`soliton:engineer` holds the general rules. What is particular to a project stands in its layers, the files `.claude/soliton/agents/<name>.local.md`. When the first line of the agent's prompt is `Layer: <name>`, a hook of the plugin appends that layer to the prompt, and an update of the plugin never touches the file.

Until setup exists, make a layer by hand:

1. Copy `layers/frontend.md` of this plugin to `.claude/soliton/agents/frontend.local.md` in the project.
2. Replace the eight placeholders with the project's values, wherever they stand: `{{FRAMEWORK}}`, `{{LANGUAGE}}`, `{{STYLING}}`, `{{STATE_MANAGEMENT}}`, `{{TESTING}}`, `{{BUILD_TOOL}}`, `{{PROJECT_PATHS}}` (the project's source folders) and `{{TYPE_SAFETY_RULES}}` (3–5 rules for the project's language, for example "no `any` without justification"). The hook does not look for placeholders: one that is left reaches the agent as it stands.
3. Change or add whatever is the project's own, and commit the file, so that the team shares it.

A project may have any number of layers. A layer's name has only lower-case letters, digits and hyphens, and starts with a letter or a digit.

Then ask for the engineer agent. In a project with layers every launch names one; a launch without a name is refused, and the refusal lists the project's layers. A project without layers gets the general engineer.

- **Trust.** The hook approves the launch of `soliton:engineer` when it adds a layer. In auto mode nothing then checks the agent's task. Whoever can change a layer steers the agent, as with the project's `CLAUDE.md`.
- **Requirements.** The hook needs `python3` (3.9 or newer), and on Windows also Git Bash. Where it cannot run, the layer is not added: an engineer launched with `Layer: <name>` stops and says so, and one launched without that line works without the project's conventions.

Development: see the repository's `README.md` and `docs/BRIEF.md`.
