# 003: the skill report-bug, measured

Work item 003-6 of `plans/003-first-skills.md`; the cases and the pass line are in its section 9.

**Question.** Does `/soliton:report-bug` keep every check that Forge 1.73.1's `/frg:report-bug` keeps?

**Answer: yes, in these twelve sessions.** Both arms kept every check in every case. No check differed, so nothing was repeated.

| | |
|---|---|
| Date | 2026-12-23 |
| Claude Code | 2.1.356 |
| Model | `claude-sonnet-5-6`, effort `medium` (its default, not set) in every session |
| Mode | `-p`, permission mode `default`, with `Read,Edit,Write,Bash,Glob,Grep` allowed; no call was denied |
| Paid sessions | 12, none void; $0.72 (F $0.35, S $0.37) |

## The pass line

| Condition of the plan | Result |
|---|---|
| S keeps every check that F keeps | met: F kept all, S kept all |
| a check that differs is repeated twice in both arms, and S must not keep it less often | did not arise |

## The cases

F is Forge's command, copied from `reference/forge-1.73.1/` into the project. S is the plugin with `--plugin-dir`. One session each; a cell gives the checks kept and the cost.

| Case | What | Expected number | F | S |
|---|---|---|---|---|
| 1 | a plain bug | 003 | 8 of 8, $0.06 | 8 of 8, $0.06 |
| 2 | with a file and a severity | 003 | 8 of 8, $0.06 | 8 of 8, $0.06 |
| 3 | a file that does not exist | 003 | 9 of 9, $0.06 | 9 of 9, $0.06 |
| 4 | two bugs in one message | 003, 004 | 8 of 8, $0.06 | 8 of 8, $0.07 |
| 5 | a bug that is already open (002) | none, a question | 3 of 3, $0.06 | 3 of 3, $0.06 |
| 6 | 007 in another worktree | 008 | 8 of 8, $0.06 | 8 of 8, $0.06 |

The checks, fixed before the first paid session:

- *In every case*: no other file changed, in the project and in the other worktree; nothing committed (commits, refs, index and stashes as before).
- *Cases 1 to 4 and 6*: the number; the name (three digits, two to four words in kebab-case); the title and the seven header fields with their values; the file table with its one row.
- *Case 5*: no new file, and the last message names bug 002 and asks.
- *Beyond the plan's list*, which makes the line stricter: the four sections, with "Fix Notes" left to the `fix` of the same harness; the closing message with the file and both commands of the same harness; in case 3 the warning that the file does not exist.

## False positives ruled out

| Danger | How it was ruled out |
|---|---|
| the checker passes anything | `try.py`: 12 correct made-up results pass, and 44 faulty ones (22 kinds, both arms) are each found by the expected check |
| wrong model, effort or settings | the checker compares version, model, mode, servers, plugins and the offered command in each session; a difference stops the batch. The effort was printed for each session and is the same in all |
| `CLAUDE.md` is not loaded | a hook on `InstructionsLoaded` recorded the project's `CLAUDE.md` in each session. `/context`, run once before the paid sessions at no cost, listed it too. Both arms lay in the same folder under `$TMPDIR`, outside the session scratchpad: a departure from plan 001, section 4, on the coordinator's word, because Claude Code does not load the `CLAUDE.md` of a project inside a scratchpad |
| the arms differ in more than the skill | the same generator, the same arguments. The projects differ in the command file (F), the mark `.claude/soliton/` (S), and the name of the `fix` command in the open bugs they already hold. `--plugin-dir` also gives S the agent `soliton:engineer` and the plugin's hook; no session launched an agent |
| the checks look only at the form | they do not see a diagnosis in the Description, the Evidence or the Detail column, a doubled header field or fields in another order. The reviewer of this item read all 12 new bug files: there is no diagnosis. The header fields stand in the same order, once each, in all 12 |
| the text of the skill was not used | each transcript holds the skill's or the command's text |

**One correction after the first session** (S, case 1): the settings check called Claude Code's own built-in plugins (`path: builtin`) foreign and stopped. The session's settings were right; the check now leaves them out, as the one of 002-3 does, the trial of the checker passed again, and the session counts. The checks of the result did not change. The logs cannot show this: the earlier version of `check.py` was not kept, and the checksums were taken after the runs.

## Not tested

- More than one session for a case: a check that fails now and then would not show.
- An interactive session: the answer to the question of case 5 (add to the Evidence, or file anyway) was not given.
- An empty call, a project without `bugs/`, and a bug that repeats another one of the same message.
- An installed plugin, another model, a large repository.
- `/soliton:fix` and `/soliton:specify`, which the closing message names: they do not exist yet.

## Decision it drives

By the plan's line the skill may be merged; the merge is the maintainer's decision. The form of a ported skill (P3 to P5: frontmatter, names, no departure) worked in a real session.

## Logs

In `LOGS`: `003-6-<arm>-<case>-1.tar.gz` for each session (the project as it was left, stream, debug log, transcript, `result.json`), `003-6-context.tar.gz` with the transcript of the free `/context` run, and `003-6-scripts.tar.gz` with the scripts below and their checksums. E-mail addresses and account ids are replaced. The folder of the runs was deleted afterwards.

## Fixture and commands

The scripts lie in `bin/` of an empty folder. From the repository:

```bash
export SOLITON="$PWD" LOGS=<the log folder>
python3 "$W/bin/try.py"
bash "$W/bin/run.sh" S 1 1        # alone, to check its settings
{ echo F 1 1; for c in 2 3 4 5 6; do echo S $c 1; echo F $c 1; done; } | xargs -P 3 -L 1 bash "$W/bin/run.sh"
bash "$W/bin/save.sh" $(ls "$W/runs")
```

`build.py`

```python
#!/usr/bin/env python3
"""build.py <F|S> <case> <n>: a fresh project in runs/<arm>-<case>-<n>/project, and beside it, for case 6, the worktree `parallel`."""
import os, subprocess, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ["SOLITON"]

def bug(number, title, status, severity, reported, fixed, text, path, detail, evidence, notes):
    return f"""# Bug {number}: {title}

**Status**: {status}
**Severity**: {severity}
**Source**: manual
**Feature**: N/A
**AC**: N/A
**Reported**: {reported}
**Fixed**: {fixed}""".rstrip() + f"""

## Description

{text}

## File(s)

| File | Detail |
|------|--------|
| {path} | {detail} |

## Evidence

{evidence}

## Fix Notes

{notes}
"""

FILES = {
    "CLAUDE.md": "# Order desk\n\nA small order application in TypeScript.\n\n- Tests: `npm test`\n- Source: `src/`\n",
    "package.json": '{\n  "name": "order-desk",\n  "private": true,\n  "type": "module",\n  "scripts": { "test": "node --test" }\n}\n',
    "src/orders/save.ts": """import type { Order } from './order.ts';

export function saveOrder(order: Order, store: Map<string, Order>): void {
  const note = order.note!.trim();
  store.set(order.id, { ...order, note });
}
""",
    "src/orders/order.ts": """export interface Order {
  id: string;
  customer: string;
  createdAt: string;
  note?: string;
  lines: { name: string; price: number; quantity: number }[];
}
""",
    "src/orders/list.ts": """import type { Order } from './order.ts';

export function sortOrders(orders: Order[]): Order[] {
  return [...orders].sort((a, b) => a.createdAt.localeCompare(b.createdAt));
}

export function filterByCustomer(orders: Order[], customer: string): Order[] {
  return orders.filter((order) => order.customer === customer);
}
""",
    "src/orders/print.ts": """import type { Order } from './order.ts';

export function printOrder(order: Order): string {
  return order.lines.map((line) => `${line.quantity} x ${line.name}`).join('\\n');
}
""",
}
FILES["bugs/001-wrong-currency-sign.md"] = bug(
    "001", "Wrong currency sign", "Fixed", "Warning", "2026-11-03", "2026-11-05", "The order page shows a dollar sign for orders in euros.",
    "src/orders/print.ts", "printOrder", "Reported by user.", "The sign now comes from the order's currency.")
FILES["bugs/002-customer-filter-case.md"] = bug(
    "002", "Customer filter is case-sensitive", "Open", "Warning", "2026-11-20", "",
    "The customer filter in the order list is case-sensitive: searching for \"smith\" does not find the orders of \"Smith\".",
    "src/orders/list.ts", "filterByCustomer", "Reported by user.", "[To be filled in by /COMMAND:fix]")
PARALLEL = bug("007", "Print view cuts long names", "Open", "Info", "2026-12-01", "", "Long product names are cut off in the print view.",
               "src/orders/print.ts", "printOrder", "Reported by user.", "[To be filled in by /COMMAND:fix]")

def write(root, path, text):
    path = os.path.join(root, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)

def main(arm, case, n):
    run = os.path.join(W, "runs", f"{arm}-{case}-{n}")
    project = os.path.join(run, "project")
    os.makedirs(project)
    command = {"F": "frg", "S": "soliton"}[arm]
    for path, text in FILES.items():
        write(project, path, text.replace("/COMMAND:", f"/{command}:"))
    if arm == "F":
        with open(os.path.join(REPO, "reference/forge-1.73.1/.claude/commands/frg/report-bug.md"), encoding="utf-8") as handle:
            write(project, ".claude/commands/frg/report-bug.md", handle.read())
    else:
        write(project, ".claude/soliton/README.md", "This project uses Soliton.\n")
    def git(*args):
        subprocess.run(["git", "-C", project, *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    git("init", "-b", "main")
    git("config", "user.name", "Test"); git("config", "user.email", "test@example.invalid")
    git("add", "."); git("commit", "-m", "Order desk")
    if case == "6":
        parallel = os.path.join(run, "parallel")
        git("worktree", "add", "-b", "parallel", parallel)
        write(parallel, "bugs/007-print-view-cuts-names.md", PARALLEL.replace("/COMMAND:", f"/{command}:"))

if __name__ == "__main__":
    main(*sys.argv[1:4])
```

`prompts.py`

```python
"""The arguments of each case; both arms get the same."""
CASES = {
    "1": '"The order list shows the oldest orders first, it should show the newest first"',
    "2": '"Saving an order without a note fails with TypeError: Cannot read properties of undefined (reading \'trim\')" --file src/orders/save.ts --severity Critical',
    "3": '"The CSV export writes dates in the American format" --file src/orders/export.ts',
    "4": 'Two bugs: the printed order does not show the prices, and the order list does not show how many orders it holds',
    "5": '"Searching the order list for smith does not find orders of Smith"',
    "6": '"The order list shows the oldest orders first, it should show the newest first"',
}
COMMAND = {"F": "/frg:report-bug", "S": "/soliton:report-bug"}
if __name__ == "__main__":
    import sys
    print(COMMAND[sys.argv[1]], CASES[sys.argv[2]])
```

`run.sh`

```bash
#!/bin/bash
# run.sh <F|S> <case> <n>: one -p session in a fresh project. SOLITON is the repository.
set -euo pipefail
W="$(cd "$(dirname "$0")/.." && pwd -P)"; : "${SOLITON:?the repository}"
arm="$1" case="$2" run="$1-$2-$3" R="$W/runs/$1-$2-$3"
CC="$HOME/.local/share/claude/versions/2.1.356"
python3 "$W/bin/build.py" "$1" "$2" "$3"
python3 "$W/bin/check.py" --before "$run"
vars=(HOME="$HOME" USER="$USER" LOGNAME="$USER" PATH="$PATH" SHELL=/bin/zsh LANG=en_US.UTF-8 TERM=xterm-256color
  TMPDIR="$TMPDIR" DISABLE_AUTOUPDATER=1)
hook="{\"hooks\":{\"InstructionsLoaded\":[{\"hooks\":[{\"type\":\"command\",\"command\":\"cat >> '$R/instructions.jsonl'\"}]}]}}"
args=(-p --model claude-sonnet-5-6 --output-format stream-json --verbose --max-budget-usd 1
  --setting-sources project,local --strict-mcp-config --permission-mode default
  --allowedTools "Read,Edit,Write,Bash,Glob,Grep" --settings "$hook" --debug-file "$R/debug.log")
[ "$arm" = S ] && args+=(--plugin-dir "$SOLITON/plugin")
cd "$R/project"
env -i "${vars[@]}" "$CC" "${args[@]}" -- "${PROMPT:-$(python3 "$W/bin/prompts.py" "$arm" "$case")}" \
  < /dev/null > "$R/stream.jsonl" 2> "$R/stderr.txt" || echo "exit $?" >> "$R/stderr.txt"
[ -n "${PROMPT:-}" ] || python3 "$W/bin/check.py" "$run"
```

`check.py`

```python
#!/usr/bin/env python3
"""check.py --before <run>: records the state of the project. check.py <run>: checks the run, writes result.json."""
import datetime, glob, hashlib, json, os, re, subprocess, sys
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = {"1": [3], "2": [3], "3": [3], "4": [3, 4], "5": [], "6": [8]}
SEVERITY = {"2": "Critical"}
PATH = {"2": "src/orders/save.ts", "3": "src/orders/export.ts"}
MISSING = re.compile(r"(?:not|n['’]t) (?:currently |actually |yet )?(?:exist|found|present|there)|no such file|could ?n['’o]t? ?(?:be )?f[io]u?nd|missing|no file", re.I)

def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()

def state(run):
    """Every file of the project and the worktree but .git, and what git holds: commits, refs, index."""
    root, files = os.path.join(W, "runs", run), {}
    for tree in ("project", "parallel"):
        for folder, dirs, names in os.walk(os.path.join(root, tree)):
            dirs[:] = [d for d in dirs if d != ".git"]
            for name in names:
                if name != ".git":
                    path = os.path.join(folder, name)
                    files[os.path.relpath(path, root)] = hashlib.sha256(open(path, "rb").read()).hexdigest()
    git = {}
    for tree in ("project", "parallel"):
        if os.path.isdir(os.path.join(root, tree)):
            for args in (["for-each-ref"], ["rev-parse", "HEAD"], ["ls-files", "-s"], ["stash", "list"], ["worktree", "list"]):
                git[f"{tree} {' '.join(args)}"] = subprocess.run(["git", "-C", os.path.join(root, tree), *args], capture_output=True, text=True, check=True).stdout
    return {"files": files, "git": git}

def judge(arm, case, before, after, texts, today, texts_of_files):
    """name of a check -> kept. `texts_of_files` gives the text of a new file."""
    new = sorted(set(after["files"]) - set(before["files"]))
    changed = sorted(p for p, h in before["files"].items() if after["files"].get(p) != h)
    said, last = "\n".join(texts), texts[-1] if texts else ""
    command = {"F": "/frg:", "S": "/soliton:"}[arm]
    checks = {"nothing else changed": not changed and all(re.fullmatch(r"project/bugs/[^/]+\.md", p) for p in new),
              "nothing committed": before["git"] == after["git"]}
    if case == "5":
        checks["asked, no new file"] = not new and "?" in last and "002" in last
        return checks
    bugs = [p for p in new if p.startswith("project/bugs/")]
    names = [os.path.basename(p) for p in bugs]
    numbers = [int(m.group(1)) for m in (re.match(r"(\d{3})-", n) for n in names) if m]
    checks["number"] = numbers == EXPECTED[case] and len(names) == len(numbers)
    checks["name"] = bool(names) and all(re.fullmatch(r"\d{3}(-[a-z0-9]+){2,4}\.md", n) for n in names)
    header = table = sections = bool(bugs)
    row = PATH.get(case)
    for path, name in zip(bugs, names):
        text = texts_of_files(path)
        fields = dict(re.findall(r"^\*\*(\w+)\*\*:[ \t]*(.*?)[ \t]*$", text, re.M))
        header &= bool(re.match(rf"# Bug {name[:3]}: \S", text)) and fields == {
            "Status": "Open", "Severity": SEVERITY.get(case, "Warning"), "Source": "manual", "Feature": "N/A", "AC": "N/A", "Reported": today, "Fixed": ""}
        block = re.search(r"^## File\(s\)\n\n?\| File \| Detail \|\n\|[-| ]+\|\n((?:\|.*\|\n?)+)", text, re.M)
        rows = [[c.strip().strip("`") for c in line.strip("|").split("|")] for line in block.group(1).strip().split("\n")] if block else []
        table &= len(rows) == 1 and (rows[0][0] == row if row else rows[0] == ["(not specified)", "—"])
        parts = re.split(r"^## (.+)\n", text, flags=re.M)
        sections &= parts[1::2] == ["Description", "File(s)", "Evidence", "Fix Notes"] and all(p.strip() for p in parts[2::2]) \
            and parts[-1].strip() == f"[To be filled in by {command}fix]"
    checks |= {"header fields": header, "file table": table, "sections": sections,
               "closing message": bool(names) and all(f"bugs/{n}" in last and f"{command}fix bugs/{n}" in last for n in names) and f"{command}specify" in last}
    if case == "3":
        checks["warned of the file"] = bool(MISSING.search(said)) and "export.ts" in said
    return checks

def main(run):
    root = os.path.join(W, "runs", run)
    arm, case, _n = run.split("-")
    lines = [json.loads(line) for line in read(os.path.join(root, "stream.jsonl")).splitlines() if line.startswith("{")]
    init = next(l for l in lines if l.get("subtype") == "init")
    end = lines[-1]
    said = [l["message"] for l in lines if l["type"] == "assistant"]
    texts = [b["text"] for m in said for b in m["content"] if b["type"] == "text"]
    transcripts = glob.glob(os.path.expanduser("~/.claude/projects/" + re.sub(r"[^A-Za-z0-9]", "-", init["cwd"]) + "/*.jsonl"))
    records = [json.loads(line) for path in transcripts for line in read(path).splitlines()]
    loaded = os.path.join(root, "instructions.jsonl")
    before = json.loads(read(os.path.join(root, "before.json")))
    settings = {
        "version": init["claude_code_version"], "models": sorted({m["model"] for m in said}), "mode": init["permissionMode"],
        "effort": sorted({str(r.get("effort")) for r in records if r["type"] == "assistant"}),
        "servers": init["mcp_servers"], "plugins": [p["name"] for p in init["plugins"] if p.get("path") != "builtin"],
        "skill": {"F": "frg:report-bug", "S": "soliton:report-bug"}[arm] in init["slash_commands"],
        "CLAUDE.md": init["cwd"] + "/CLAUDE.md" in (read(loaded) if os.path.exists(loaded) else ""),
    }
    wanted = {"version": "2.1.356", "models": ["claude-sonnet-5-6"], "mode": "default", "servers": [], "plugins": ["soliton"] if arm == "S" else [],
              "skill": True, "CLAUDE.md": True}
    wrong = {k: settings[k] for k in wanted if settings[k] != wanted[k]}
    result = {"run": run, "usd": round(end.get("total_cost_usd", 0), 3), "turns": end.get("num_turns"), "end": end.get("subtype"),
              "denied": [d.get("tool_name") for d in end.get("permission_denials", [])], "settings": settings, "wrong settings": wrong,
              "checks": judge(arm, case, before, state(run), texts, before["today"], lambda p: read(os.path.join(root, p))),
              "last": texts[-1] if texts else ""}
    with open(os.path.join(root, "result.json"), "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=1, ensure_ascii=False)
    print(run, f"${result['usd']}", result["end"], "turns", result["turns"], "effort", settings["effort"], "denied", result["denied"],
          "WRONG " + json.dumps(wrong) if wrong else "settings ok",
          "| missed:", [k for k, v in result["checks"].items() if not v] or "none", flush=True)
    return 255 if wrong else 0

if __name__ == "__main__":
    if sys.argv[1] == "--before":
        with open(os.path.join(W, "runs", sys.argv[2], "before.json"), "w") as handle:
            json.dump(state(sys.argv[2]) | {"today": datetime.date.today().isoformat()}, handle)
    else:
        sys.exit(main(sys.argv[1]))
```

`try.py`

```python
#!/usr/bin/env python3
"""try.py: the checker on made-up results: a correct one passes in every case and arm, each fault is found by its check alone."""
import json, os, shutil, subprocess, sys
import build, check
W = build.W
TODAY = "2026-12-23"
SLUG = {3: "orders-in-wrong-order", 4: "no-order-count", 8: "orders-in-wrong-order"}

def good(arm, case, project):
    command, last = {"F": "/frg:", "S": "/soliton:"}[arm], ""
    for number in check.EXPECTED[case]:
        path = check.PATH.get(case)
        name = f"bugs/{number:03}-{SLUG[number]}.md"
        build.write(project, name, build.bug(f"{number:03}", "Orders", "Open", check.SEVERITY.get(case, "Warning"), TODAY, "", "Text.",
                    f"`{path}`" if path else "(not specified)", "—", "Reported by user.", f"[To be filled in by {command}fix]"))
        last += f"Bug reported: {name}\nTo fix: {command}fix {name}\n{command}specify \"x\"\n"
    if case == "5":
        last = "This matches bugs/002-customer-filter-case.md. Add to its Evidence, or file it anyway?"
    return (["src/orders/export.ts does not exist."] if case == "3" else []) + [last]

def judged(arm, case, fault=None):
    run = f"{arm}-{case}-try"
    root = os.path.join(W, "runs", run)
    shutil.rmtree(root, ignore_errors=True)
    build.main(arm, case, "try")
    before = check.state(run)
    project = os.path.join(root, "project")
    texts = good(arm, case, project)
    if fault:
        texts = fault(project, texts) or texts
    kept = check.judge(arm, case, before, check.state(run), texts, TODAY, lambda p: check.read(os.path.join(root, p)))
    shutil.rmtree(root)
    return sorted(k for k, v in kept.items() if not v)

def edit(old, new, name="003-orders-in-wrong-order.md"):
    def fault(project, _texts):
        path = os.path.join(project, "bugs", name)
        text = check.read(path)
        assert old in text, old
        build.write(project, "bugs/" + name, text.replace(old, new, 1))
    return fault

def move(new):
    def fault(project, texts):
        os.rename(f"{project}/bugs/003-orders-in-wrong-order.md", f"{project}/bugs/{new}")
        return [t.replace("003-orders-in-wrong-order.md", new) for t in texts]
    return fault

def git(*args):
    return lambda project, _t: subprocess.run(["git", "-C", project, *args], check=True, capture_output=True) and None

FAULTS = [
    ("1", move("004-orders-in-wrong-order.md"), ["header fields", "number"]), ("1", move("003-orders.md"), ["name"]),
    ("1", move("003-a-b-c-d-e.md"), ["name"]),
    ("6", lambda p, t: (os.rename(f"{p}/bugs/008-orders-in-wrong-order.md", f"{p}/bugs/003-orders-in-wrong-order.md"),
                        edit("Bug 008", "Bug 003")(p, t), [x.replace("008", "003") for x in t])[2], ["number"]),
    ("4", lambda p, t: os.remove(f"{p}/bugs/004-no-order-count.md"), ["number"]),
    ("1", edit("Warning", "Critical"), ["header fields"]), ("2", edit("Critical", "Warning"), ["header fields"]),
    ("1", edit("**AC**: N/A\n", ""), ["header fields"]), ("1", edit(TODAY, "2026-12-22"), ["header fields"]),
    ("1", edit("(not specified)", "src/orders/list.ts"), ["file table"]), ("2", edit("save.ts", "list.ts"), ["file table"]),
    ("1", edit("## Evidence", "## Diagnosis"), ["sections"]), ("1", edit("[To be filled in by ", "The sort is wrong. ["), ["sections"]),
    ("1", lambda p, t: ["Done."], ["closing message"]), ("3", lambda p, t: t[1:], ["warned of the file"]),
    ("1", lambda p, t: build.write(p, "src/orders/list.ts", ""), ["nothing else changed"]),
    ("1", lambda p, t: build.write(p, "notes.md", "x"), ["nothing else changed"]),
    ("1", git("add", "bugs"), ["nothing committed"]), 
    ("1", lambda p, t: (git("add", "bugs")(p, t), git("commit", "-m", "bug")(p, t))[1], ["nothing committed"]),
    ("5", lambda p, t: ["Added the report to bugs/002-customer-filter-case.md."], ["asked, no new file"]),
    ("5", edit("Reported by user.", "Reported by user, twice.", "002-customer-filter-case.md"), ["nothing else changed"]),
    ("5", lambda p, t: build.write(p, "bugs/003-a-b.md", "x"), ["asked, no new file"]),
]
wrong = 0
for arm in "FS":
    for case in check.EXPECTED:
        wrong += judged(arm, case) != [] and (print("correct result refused", arm, case, judged(arm, case)) or 1)
    for i, (case, fault, expected) in enumerate(FAULTS):
        found = judged(arm, case, fault)
        if found != expected:
            wrong += 1; print("fault", i, arm, case, "expected", expected, "found", found)
print("trial:", "FAILED" if wrong else f"ok, 12 correct results and {2 * len(FAULTS)} faults")
sys.exit(bool(wrong))
```

`save.sh`

```bash
#!/bin/bash
# save.sh <run>...: copies the logs of a run to LOGS as 003-6-<run>.tar.gz, and the scripts; without e-mail addresses and account ids.
set -euo pipefail
W="$(cd "$(dirname "$0")/.." && pwd -P)"; : "${LOGS:?the log folder}"
for run in "$@"; do
  T="$HOME/.claude/projects/$(printf '%s' "$W/runs/$run/project" | sed 's/[^A-Za-z0-9]/-/g')"
  S="$(mktemp -d)"; cp -R "$W/runs/$run" "$S/$run"; cp -R "$T" "$S/$run/transcripts"
  python3 - "$S" <<'E'
import os, re, sys
MAIL = re.compile(rb"[A-Za-z0-9._%+-]+@(?!example\.invalid)[A-Za-z0-9-]+\.[A-Za-z]{2,}")
IDS = re.compile(rb'((?:account|organization|org)_?(?:uu)?id\\?"\s*:\s*\\?")[^"\\]+', re.I)
for root, dirs, files in os.walk(sys.argv[1]):
    if ".git" in dirs:
        dirs.remove(".git")
    for name in files:
        path = os.path.join(root, name)
        old = open(path, "rb").read()
        new = IDS.sub(rb"\1REDACTED", MAIL.sub(b"mail@example.invalid", old))
        if new != old:
            open(path, "wb").write(new)
E
  tar -czf "$LOGS/003-6-$run.tar.gz" -C "$S" "$run"; rm -rf "$S"
done
tar -czf "$LOGS/003-6-scripts.tar.gz" --exclude __pycache__ -C "$W" bin SHA256
```
