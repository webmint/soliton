# Session Rules: What Holds for the Whole Run

## Prompts for Agents

When a Soliton skill gives an agent's prompt, fill it as written: its fixed text, each `Instruction: "…"` and each section it says to paste, unchanged and whole (never a path or pointer in its place). Fill each part it asks you to fill (a bracketed part, a listed input, a label, brief or note it names) with exactly that. Beyond that, add only these facts, each with its source: file lists, script outputs, decisions quoted with their source (the spec, the diagnosis, `history.md`), the user's words quoted, and on a re-review the previous findings quoted. A line on how to work that the command's own steps need is allowed (do not commit: the command commits; the report format its next step reads); never one on what to check or skip, or how severe something is. Add no other instruction, and no judgement, severity or verdict of your own, and never turn a fact into what the agent should skip or how severe something is: no "note it as Info", no "do not flag …", no "the tests come later". If you disagree with a finding, say so after the agent reports (a runner: in its run report), not in the prompt.

## Check output stays out of context

Run type checks, lint, builds and tests through `"<PLUGIN>/scripts/gate.sh" <name> -- <command>` (a check that runs in another directory, such as the Source Root of a wrapper project, adds `-C <dir>`: relative to the project root, never to the current directory). Pass the bare command: `cd <dir> && <command>` becomes `-C <dir> -- <command>` (the shell would run what follows `&&` outside the gate), a compound one `-- bash -c '<commands>'`, and a trailing `| head` is dropped (it hides the exit code). It prints `<name>=<exit>` plus a few summary or error lines and writes the full output to `.claude/.gate-logs/<name>.log`; read a log only with a targeted grep, to diagnose a failure

## Resume an agent cut off by an error

When an agent you launched ends on an API error (timeout, server error) before it reports, first resume it with `SendMessage`: "resume where you stopped; check `git status` and what you already wrote first". Launch a fresh agent only when the resume fails. Before trusting either, check the tree for what actually landed. A repair or a re-review is not a resume: it is a new agent, unless the command says to go back to the same one.
