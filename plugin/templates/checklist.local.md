# Checklist: <gate>, the project's part

**Gate**: on

The general items are in the checklist of the same name in the Soliton plugin. This file belongs to the project, and no update touches it. `off` in the line above skips the whole gate. Three kinds of lines, each on one line:

- an item of the project, with an id from 501 that is never reused: `- **TR-501** <check, worded as a check> — <origin>`. The letters are those of the general items: SG, PG-A, PG-S, PG-Q (`PG-A501`, without a second hyphen), BG, TR, TL;
- a general item that does not hold in this project: `- **TR-NN** off: <reason>`;
- a general item that a defect has shown to be needed again: `- **TR-NN** — <origin>`. It changes nothing in the item.

For `plan-gate`, replace the heading `## Items` by `## Architect lens`, `## Security lens` and `## QA lens`, and put each line under its lens: each reviewer reads only its own.

## Items
