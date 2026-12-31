"""The skill light, its step files and the agents scout and spec-reviewer are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/018-forge-1.85.md, section 8 (V2, V7, V8, U8, AG, RV1,
FN8), and of plans/019-roles-and-tickets.md, section 10 (Z6) and row 019-7 (ST), listed here. The forming of the task, the
scout's text and the form of its report have none of their own.

Run: python3 -m unittest discover -s tests -t .
"""
import importlib.util
import os
import re
import tempfile
import unittest

from tests.port_rules import AGENT_LINE, MODELS, PLUGIN, Departure, check, read
from tests.test_port_review import head

LIGHT, PLAN, CLOSE = "skills/light/SKILL.md", "lib/_light-plan.md", "lib/_light-close.md"
ROOT = "${CLAUDE_PLUGIN_ROOT}"
LIGHT_DEPARTURES = [
    Departure("H", "## What Holds to the End\n", f"{head('light')}## What Holds to the End\n"),
    # Z6: Forge's files lie in one folder, the plugin's in two.
    Departure("Z6", "`_x.md` and `/soliton:x` without a path lie in `.claude/commands/`.",
              f"`_<name>.md` without a path lies in `{ROOT}/lib/`; a step of another skill, `/soliton:<name>`, stands in "
              f"`{ROOT}/skills/<name>/SKILL.md`."),
    Departure("V7", "From Step 3 on do what its **Before code** line says before anything else.",
              "From Step 3 on do what its **Before code** line says before anything else; the script it names is "
              f'`python3 "{ROOT}/scripts/light-step.py"`.'),
    # RV1 of plan 008 in a new place: the final review needs both layers, and this session writes the code before it.
    Departure("RV1", " Read `.claude/memory/MEMORY.md`.\n",
              " Read `.claude/memory/MEMORY.md`.\n"
              "2a. When `.claude/soliton/agents/` holds a layer other than `code-review` and `testing`, it holds these two as "
              "well; otherwise STOP: \"This project has layers, but none for [the review | the tests | the review and the "
              "tests]: [each missing file with its path, `.claude/soliton/agents/<name>.local.md`] is missing. Add what is "
              "missing, then run `/soliton:light` with the same arguments again.\"\n"),
    Departure("U8", '(`/soliton:specify` → "0.4")',
              f'(`/soliton:specify` → "0.4", its script as `python3 "{ROOT}/scripts/audit-gate.py"`)'),
    Departure("AG", "no read-only codebase searches by the built-in `Explore`.",
              "no read-only codebase searches by the built-in `Explore` or by `soliton:explorer`."),
    Departure("AG", "launch `scout` (not installed or the project's own: `general-purpose`), and wait,",
              "launch `soliton:scout`, and wait,"),
    Departure("V8", "Launch `spec-reviewer` (`model`: `sonnet` when this session runs Opus, otherwise `opus`) and "
                    "`security-reviewer` in one message (missing, or a `spec-reviewer` of the project's own: "
                    "`general-purpose`).",
              "Launch `soliton:spec-reviewer`, which runs on Sonnet, when this session runs Opus, otherwise "
              "`soliton:spec-reviewer-opus`, and `soliton:security-reviewer` in one message."),
]
LIGHT_PLAN = [
    # The page is a file of the project, where a plugin's path has no place; who reads it knows the plugin's folder.
    Departure("V7", '`python3 "<PLUGIN>/scripts/light-step.py" rules specs/<directory> <step>`',
              "`light-step.py rules specs/<directory> <step>`"),
    Departure("V7", "run the plan's **Before code** command without a step",
              "run the plan's **Before code** command without a step, "
              '`python3 "<PLUGIN>/scripts/light-step.py" rules specs/<directory>`,'),
]
LIGHT_CLOSE = [
    Departure("AG", "Launch `tech-writer` (not installed: `general-purpose`, `model: sonnet`) with",
              "Launch `soliton:tech-writer` with"),
    # The same two folders as in PHASE 2.5 of finalize (FN8).
    Departure("FN8", ".claude/project-config.json .claude/agents` finds",
              ".claude/project-config.json .claude/agents .claude/soliton/agents` finds"),
    Departure("V2", "the message by the Commit Convention of `CLAUDE.md`.",
              'the message by `_session-state.md` → "Commit Convention" and `CLAUDE.md` → "Attribution".'),
]
# ST: row 019-7, an invention: a single ticket.
DOOR = [
    Departure("ST", '1. **The full path**',
              '1. **A ticket or an issue is asked for, not the work** ("write me a ticket for …"), also for something broken: '
              '`/soliton:decompose "<the user\'s words>"`. It starts no work and needs no branch. The user dictated the issue\'s '
              'whole text: create it with these words, without a skill. The blocking themes of an audit: '
              '`<PLUGIN>/skills/audit/report.md` → "Audit Gate".\n2. **The full path**'),
    Departure("ST", "2. **Only text", "3. **Only text"),
    Departure("ST", "In doubt it is line 4.", "In doubt it is line 5."),
    Departure("ST", "3. **Something does", "4. **Something does"),
    Departure("ST", "4. **Everything else**", "5. **Everything else**"),
]
TASK_FORMING = [
    # SH: row 019-10 of plans/019-roles-and-tickets.md, an invention: what is accepted stands last in its turn.
    Departure("SH", '**A question** (`AskUserQuestion`), one in a message, whatever carries it: the situation and why it '
              'is open, each option with what follows from it, the recommended one first (an unclear line has '
              'none). An option holds one decision; what else it would settle stands on its own line. The first '
              'question also shows what was found so far: what is missing, what changes in how many places, what '
              'depends on it, what stays. Never ask whether the user ',
              "**A question** (the first one that rests on what was found, normally the first after the scout's "
              'report, in words; the others with `AskUserQuestion`), one in a message, whatever carries it: the '
              'situation and why it is open, each option with what follows from it, the recommended one first (an '
              'unclear line has none). An option holds one decision; what else it would settle stands on its own '
              'line. That first one also shows what was found so far: what is missing, what changes in how many '
              'places, what depends on it, what stays; it is the last text of its turn, the question and its '
              'options at its end (`_session-flow.md` → "Talking to the User"). Never ask whether the user '),
]
STEP_FILES = {"_door": DOOR, "_task-forming": TASK_FORMING, "_scout": [], "_research-report": [], "_light-plan": LIGHT_PLAN,
              "_light-close": LIGHT_CLOSE}
OWNED = "# Forge-owned: update.sh replaces this file\n"
SCOUT = [
    Departure("P2", OWNED, ""),
    Departure("P5", "No build, no test, no other change.\n", f"No build, no test, no other change.\n\n{AGENT_LINE}\n"),
]


def spec_reviewer(name, tier):
    return [
        Departure("P2", OWNED, ""),
        Departure("V8", "name: spec-reviewer\n", f"name: {name}\n"),
        Departure("V8", "disallowedTools: Edit, NotebookEdit, Agent\n",
                  f"model: {MODELS[tier]}\ndisallowedTools: Edit, NotebookEdit, Agent\n"),
        Departure("P5", "before you say that it agrees.\n", f"before you say that it agrees.\n\n{AGENT_LINE}\n"),
    ]


class PortTest(unittest.TestCase):
    maxDiff = None

    def test_the_skill_is_forges_command(self):
        check(".claude/commands/frg/light.md", LIGHT, LIGHT_DEPARTURES)

    def test_the_step_files_are_forges(self):
        for name, departures in STEP_FILES.items():
            with self.subTest(name):
                check(f".claude/commands/{name}.md", f"lib/{name}.md", departures)

    def test_the_agents_are_forges(self):
        check(".claude/agents/scout.md", "agents/scout.md", SCOUT)
        for name, tier in (("spec-reviewer", "verify"), ("spec-reviewer-opus", "think")):
            with self.subTest(name):
                check(".claude/agents/spec-reviewer.md", f"agents/{name}.md", spec_reviewer(name, tier))


class LightTest(unittest.TestCase):
    def setUp(self):
        self.text = read(os.path.join(PLUGIN, LIGHT))

    def test_the_stop_for_a_missing_layer_is_the_one_of_review(self):
        def stop(name):
            found = re.findall(r"^\d+a?\. (When `\.claude/soliton/agents/` holds .*? with the same arguments again\.\")$",
                               read(os.path.join(PLUGIN, f"skills/{name}/SKILL.md")), re.M)
            self.assertEqual(len(found), 1, name)
            return found[0].replace(f"/soliton:{name}`", "/soliton:<name>`")
        self.assertEqual(stop("light"), stop("review"))

    def test_the_page_names_no_folder_of_the_plugin(self):
        """V7: the page is a file of the project."""
        form = read(os.path.join(PLUGIN, PLAN)).split("```markdown\n", 1)[1].split("\n```\n", 1)[0]
        self.assertIn("`light-step.py rules specs/<directory> <step>`", form)
        self.assertNotIn("PLUGIN", form)

    def test_the_session_may_start_it(self):
        """The door sends a request in plain words here with the Skill tool."""
        self.assertNotIn("disable-model-invocation", self.text.split("\n---\n", 1)[0])


def script(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(PLUGIN, "scripts", f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FormsTest(unittest.TestCase):
    """The forms that the texts show are those the scripts read: the cases of Forge's tests/templates (test_rules_home.py,
    test_light.py, test_new_document_rules.py) that run a script on a text. The comparison above proves the others."""

    def lib(self, name):
        return read(os.path.join(PLUGIN, "lib", f"{name}.md"))

    def test_the_business_rules_have_the_form_that_project_docs_reads(self):
        docs = script("project-docs")
        writing = self.lib("_writing").split("\n## Business Rules\n", 1)[1]
        entries, wrong = docs.agreed(writing.split("```markdown\n", 1)[1].split("```", 1)[0])
        self.assertEqual(([entry.kind for entry in entries], wrong), (["add", "change", "drop"], []))
        for name, heading in (("skills/specify/SKILL.md", "## 3a. Business Rules"), ("lib/_light-plan.md", "## Business Rules"),
                              ("lib/_fix-change.md", "### Business Rules")):
            with self.subTest(name):
                self.assertIn(f"\n{heading}\n", read(os.path.join(PLUGIN, name)))
                self.assertIsNotNone(docs.agreed_text(f"{heading}\nnone\n"))

    def test_a_reviewer_gets_the_rules_for_the_files_of_the_plan(self):
        """From the prompt of a reviewer that names the plan, and the plan in the form that the step file shows."""
        form = self.lib("_light-plan").split("```markdown\n", 1)[1].split("\n```\n", 1)[0]
        line = "- <path, or several with commas between them> (new | changed) \u2014 <what changes>"
        self.assertIn(line, form)
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "specs", "001-a"))
            with open(os.path.join(root, "specs", "001-a", "light-plan.md"), "w", encoding="utf-8") as handle:
                handle.write(form.replace(line, "- src/db/orders.ts, src/api/orders.ts (new) \u2014 x"))
            self.assertEqual(script("rules-for").spec_files("The plan: specs/001-a/light-plan.md.", root),
                             ["src/db/orders.ts", "src/api/orders.ts"])

    def test_the_report_on_documents_has_the_forms_that_project_docs_reads(self):
        docs = script("project-docs")
        report = self.lib("_project-docs").split("\n## The Report\n", 1)[1].split("\n## ", 1)[0]
        forms = re.findall(r"^- `(file: .*?)`(?:: |\.$)", report, re.M)
        self.assertEqual(len(forms), 4)
        answers = [docs._ANSWER_RE.match(form).group(2) for form in forms]
        self.assertTrue(docs._CITED_RE.match(answers[0]))
        self.assertTrue(docs._BELONGS_RE.match(answers[2].replace('<document, or "no document">', "docs/x.md")))
        self.assertEqual((answers[1], answers[3][:8]), ("nothing", "not read"))


if __name__ == "__main__":
    unittest.main()
