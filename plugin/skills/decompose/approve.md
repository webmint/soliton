## PHASE 5: Review

`python3 "<PLUGIN>/scripts/decomposition.py" check <file> --for owner`: repair what it names; only what the user still has to answer waits for its ticket.

### The Tree

Show in full (**Shown**, PHASE 3), also when an earlier question or the file held a part of it:
1. The task retold (`_task-forming.md` section 3, without the way), when nothing has confirmed it yet: **accept** and **keep it whole** confirm it too.
2. The current state, as the file holds it, with the absence finding when nothing exists: what the tree stands on.
3. The tree, one line per issue, indented under its container: `<n>. <level>: <title> · depends on: <numbers | none>`; an existing parent or child as `<n>. <level>: <KEY> <title> · existing`.

Then ask, in the same message: **accept**, **change** (the user says what), **keep it whole** or **cancel**. A plain yes accepts, at a ticket it approves; a yes with a condition is a change. What was not shown is not accepted, and the **Task** line does not call it confirmed. Accepted are the cut and the order, no ticket yet. A change redraws the tree, corrects the leaves it touches and asks again.
- **Keep it whole**: go on where the session was; Tree and Issues go out of the file. For an intent of its own `<start>` for the whole names it.
- **Cancel**: stop.

**A single ticket** (on a resume: the intent asks for one, and the tree has one leaf): nothing is asked about the tree. Points 1 and 2 open the ticket's own message, and its **approve** confirms the task too.

### Each Ticket

Then each new issue in a message of its own, containers too, in dependency order, a container after its children. What is open in it, an empty cell or a `not done` without an answer among it, is asked first, one question in a message, and the answer written into the table and the leaf. The message holds:
1. its full text, as it will be sent;
2. a leaf's scope table;
3. what the reader found in it and what became of that.

Ask in the same way: **approve**, **change** (the user says what), **drop** or **wait**; none is marked as recommended. An answer for several tickets counts for the one shown.
- **Approve**: only then, and at once, `python3 "<PLUGIN>/scripts/decomposition.py" approve <file> <n>`. A ticket edited afterwards has lost its approval: it is shown again.
- **Change**: correct it and show it again.
- **Drop**: it goes out of the file, the user's words under **Answers**; the other numbers stay. The tickets that lean on it are corrected and shown again. A text that names it and is created already is not edited: tell the user which line to change by hand. One leaf left: PHASE 3, "Shape". No leaf left: as **cancel**. A container dropped: the tree is shown again.
- **Wait**: the user cannot decide it now. It stays not approved, a **Waits** line below **Answers** names who decides and the question, and the next ticket follows.

The request is divided once the tree is accepted and every ticket in it is approved or waits for a named decision; until then nothing about it changes. **From a feature directory**, each outcome is recorded there, so that it is not asked again: the `**Scope**:` line of `<PLUGIN>/lib/storage-rules.md` → "Feature Size" → "The record", `divided` then, else `whole` with the reason. Write it on the branch `spec/<directory>` and commit it alone (`[WIP] Scope: <directory>`).

**Under the Conductor**: a divided item is finished here, its parts are the work. Write a "Completed" row with `divided: <file>` under Merged and set **Current** to `none`; a task run stops. In a roadmap the file's leaves take the row's place, in their order, each an item of its own by its `<start>`; one that waits for outside work or a decision is eligible once the user says that it is there and, for a decision, the ticket is approved. The row counts as merged when all its leaves are.

## PHASE 6: The File

The head, to **Answers**, is written from the first answer on, unless a feature directory holds the answers; the rest where its phase says, before it is shown. Write `decompositions/YYYY-MM-DD-<slug>.md` (`<slug>`: lowercase kebab-case, 2–4 English words; when that file exists, add `-2`, `-3`). The directory sits at the workspace root, the directory that holds `CLAUDE.md`; in wrapper mode the wrapper root, never inside the Source Root. Write it by `<PLUGIN>/lib/_writing.md` → "Rules" and "Reports". Do not commit it.

Its form: `<PLUGIN>/lib/_decompose-file.md` (read it before you write).

## PHASE 7: Create the Issues

An issue has no key: `python3 "<PLUGIN>/scripts/decomposition.py" status <file>`, then `check <file> --for create <n>` for each approved one, without a tracker too; what it refuses goes back to PHASE 5. What is not approved stays, and so do the children of a container that is not and what depends on it, directly or through others: a run on the file with the answer takes them up.

With the file's **Tracker** `jira` or `github`, read `<PLUGIN>/lib/_decompose-tracker.md` and follow it, also to resume from a file (Arguments, item 2: no look or slicing then). With `none` the file is the output.

## PHASE 8: Next Steps

Name the file, then list the leaves in dependency order, each with its `<start>` (a leaf without a key: no tracker, or not created). Name the answers that stayed in the file, with their leaf, and apart from the list each ticket that waits for a decision, with who decides and the question.
- Mark the leaves that depend on no other leaf: two or more of them can start in parallel.
- **When everything waits on one leaf** (every other leaf depends on it, directly or through other leaves), say so plainly: start with that leaf; the rest after it.
- Never imply that leaves can start in parallel when they cannot.
