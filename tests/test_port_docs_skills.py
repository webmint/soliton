"""The skills onboard and refresh-docs and their step file _docs-run are Forge's, ported by the rules of
plans/003-first-skills.md, section 5, with the departures of plans/009-setup.md, section 6 (ON1 to ON3, RD1 to RD5; ON4 is V1 of plans/018-forge-1.85.md), and of
plans/017-forge-1.81.md, section 7 (U2, U8), listed here; the agent tech-writer-opus is the writer of plans/005-fix.md on
another model. The shell commands of a run with several agents are tried here on what the skill's own file holds.

Run: python3 -m unittest discover -s tests -t .
"""
import os
import re
import shutil
import subprocess
import tempfile
import unittest

from tests.port_rules import MODELS, PLUGIN, SKILL_LINE, Departure, check, read
from tests.test_port_implement import RULES_LINE

ONBOARD, REFRESH = "skills/onboard/SKILL.md", "skills/refresh-docs/SKILL.md"
STEP_FILE = "lib/_docs-run.md"
WRITER, WRITER_OPUS = "agents/tech-writer.md", "agents/tech-writer-opus.md"


def head(id, name):
    """The stop, the line of P5 and the line on the general rules, before the prerequisites."""
    stop = ("When the project has no folder `.claude/soliton/`, stop and tell the user: \"This project is not set up for "
            f"Soliton: there is no `.claude/soliton/`. Run `/soliton:setup` first, then `/soliton:{name}` again.\"")
    return Departure(id, "## Prerequisites\n", f"{stop}\n\n{SKILL_LINE}\n\n{RULES_LINE}\n\n## Prerequisites\n")


# 019-5, points f and h: one message before the writers start. The question is an invention.
OWNER_IS_ASKED = [
    Departure("019-5 h", "the plan goes into its run file, after 1.3.", "the plan goes into its run file, after the answer in "
              "PHASE 2."),
    Departure("019-5 h", """\
Show the user the document plan, each document with its place, and the number of agents. From 50 source files on, the message \
that ends the launching turn does this, with the text in `_docs-run.md` → "The Launch". When there are documents already, say \
that none has to be deleted for a fresh start: what still holds in them is carried over. Then launch""", """\
**One message before the launch**, the last text of its turn. Launch nothing and write no run file before the answer. It holds:
- the document plan, each document with its place, and the number of agents. From 50 source files on only the two numbers, of \
documents and of agents: the message that ends the launching turn shows the plan, with the text in `_docs-run.md` → "The Launch";
- when there are documents already, that none has to be deleted for a fresh start: what still holds in them is carried over;
- that this is the most expensive step of the setup, without a price;
- at its end the question: "Three things the code cannot show me. Which product questions are still open? Which designs were \
considered and rejected, and why? Which risks do you take on purpose? What you name goes into the documents, and "none" is an \
answer too. I start the agents after it."

**The answers** go below the project brief, outside its 50 lines: one sentence each in the user's words, as `Decided by the owner \
(<date>): …`, with the document of the plan it belongs to, `docs/architecture.md` when it concerns several areas. Its writer puts \
it there (`_project-docs.md` → "Writing"). One goes into the memory (3.2) that belongs to no document, or to one that \
is not touched or keeps its free form.

Then launch"""),
    Departure("019-5 f", "[Phase 1.1]\n", "[Phase 1.1, below it the user's answers]\n"),
    Departure("019-5 f", "gets, for all agents, `## Project Brief` and `## Instructions` of the prompt above",
              "gets, for all agents, `## Project Brief`, with the answers, and `## Instructions` of the prompt above"),
    Departure("019-5 f", "what remains is named in the summary.\n\n### 3.2",
              "what remains is named in the summary. With several agents too, look each of the user's answers up in its document "
              "(`grep -n 'Decided by the owner' <the document>`): one that is not there goes back once to the document's writer.\n\n### 3.2"),
    Departure("019-5 f", "Their writers have already compared it with the documents.\n",
              "Their writers have already compared it with the documents.\n"
              "- The user's answers that go into no document, as they stand, under \"Architecture Decisions\".\n"),
]
# 019-5, point g: setup wrote the facts of the layers before anybody had read the whole code. The form is constitute's.
LAYERS_ARE_CORRECTED = [
    Departure("019-5 g", "\n## PHASE 4: Summary\n", """
### 3.4: Correct the Layers

Setup wrote the layers (`.claude/soliton/agents/*.local.md`; none: leave this out) before anybody had read the whole code. Check \
each statement about the project there (paths, names, numbers, which helper or library is used) against the documents, and what \
they contradict or do not say against the code. The code decides. List each contradicted line with its file, old → new, both \
whole, word for word; only what is contradicted changes, the rest stays, general advice too. The list is the last text of its \
turn, with the question: "May I change these lines?" Change those with a yes, as listed. Nothing is contradicted: go on.

## PHASE 4: Summary
"""),
    Departure("019-5 g", "2. Commit `docs/`, `.claude/quality-profile.json` and `.claude/memory/MEMORY.md`:",
              "2. Commit `docs/`, `.claude/quality-profile.json`, `.claude/memory/MEMORY.md` and the layers that changed:"),
]
ONBOARD_DEPARTURES = [
    head("ON1", "onboard"),
    Departure("ON2", "`CLAUDE.md`, agents, settings, memory must exist", "`CLAUDE.md`, settings, memory must exist"),
    # Forge names MODEL_THINK in the half that goes; the message at the launch now tells the user the model.
    Departure("ON3", "Then launch the **tech-writer** agents (not installed: `general-purpose` agents with the same prompt), "
                     "each with the Agent tool's `model` set to `MODEL_THINK` of `.claude/project-config.json` (missing: "
                     "`opus`): the documents",
              "Then launch the **`soliton:tech-writer-opus`** agents, the tech-writer on Opus, or on `MODEL_THINK` of "
              "`.claude/project-config.json` when that is set: the documents"),
    Departure("019-4", "3. Start working: name your first task in a new session (`/soliton:light`)\n",
              "3. Before the first task all of this, with what setup and constitute wrote, has to be on [DEFAULT_BRANCH][wrapper "
              "mode:  of the workspace]: a task's branch starts there [on another branch now: merge it first]\n"
              "4. Start working: name your first task in a new session (`/soliton:light`)\n"),
    *OWNER_IS_ASKED, *LAYERS_ARE_CORRECTED,
]
REFRESH_DEPARTURES = [
    head("RD1", "refresh-docs"),
    Departure("RD2", "Launch the **tech-writer** agent, with only facts in the prompt (`_session-rules.md` → \"Prompts for "
                     "Agents\"). Not installed: a `general-purpose` agent with the same prompt.",
              "Launch the **`soliton:tech-writer`** agent, with only facts in the prompt (`_session-rules.md` → \"Prompts for "
              "Agents\")."),
    Departure("RD3", "has a tech-writer agent of its own", "has a `soliton:tech-writer` agent of its own"),
    Departure("RD4", "Follow the **Commit Convention** section in CLAUDE.md (format and attribution rules).",
              'Follow `_session-state.md` → "Commit Convention" and `CLAUDE.md` → "Attribution".'),
    Departure("RD5", "formed as `_source-repo.md` →", "formed as `${CLAUDE_PLUGIN_ROOT}/lib/_source-repo.md` →"),
    Departure("U2", "`model:` in `.claude/agents/tech-writer.md`", "`model:` in `${CLAUDE_PLUGIN_ROOT}/agents/tech-writer.md`"),
    # 019-11: in a project in a subfolder Git names paths from the root of the repository.
    Departure("019-11", '`git diff HEAD --name-only`',
              '`git diff HEAD --name-only --relative`'),
    Departure("019-11", "from `git status --porcelain -uall` (wrapper mode: also `git -C",
              "from `git status --porcelain -uall` (it names them from the top of the repository: take off what `git rev-parse --show-prefix` prints; one beside the project may be the user's: name it to the user, never revert or commit it; wrapper mode: also `git -C"),
]
DOCS_RUN = [
    Departure("U2", "' <PLUGIN>/lib/_docs-run.md >>", "' \"<PLUGIN>/lib/_docs-run.md\" >>"),
    # Read by its path, the other skill holds the plugin's folder as a variable that no shell knows; the Skill tool fills it in.
    Departure("U8", "also when the user typed the other one: the four steps above.",
              "also when the user typed the other one (load that one with the Skill tool, and do not ask this again): the four "
              "steps above."),
]


class SkillsTest(unittest.TestCase):
    maxDiff = None

    def test_onboard_is_forges_command(self):
        check(".claude/commands/frg/onboard.md", ONBOARD, ONBOARD_DEPARTURES)

    def test_refresh_docs_is_forges_command(self):
        check(".claude/commands/frg/refresh-docs.md", REFRESH, REFRESH_DEPARTURES)

    def test_the_step_file_is_forges(self):
        check(".claude/commands/_docs-run.md", STEP_FILE, DOCS_RUN)

    def test_each_skill_launches_its_own_writer(self):
        for skill, agent in ((ONBOARD, "tech-writer-opus"), (REFRESH, "tech-writer")):
            with self.subTest(skill):
                self.assertEqual(set(re.findall(r"soliton:(tech-writer[a-z-]*)", read(os.path.join(PLUGIN, skill)))), {agent})


class RunFilesTest(unittest.TestCase):
    """The shell commands of a run with several agents, with the cases of Forge's test_new_document_rules.py; the plugin lies
    in a folder with a space here, so that the quotes of U2 count."""

    def setUp(self):
        self.launch = read(os.path.join(PLUGIN, STEP_FILE))

    def shell(self, start):
        """The one command of the step file that begins so, as it is printed there."""
        [found] = re.findall(rf"`({re.escape(start)}[^`]+)`", self.launch)
        return found

    def test_the_commands_do_what_the_text_says(self):
        with tempfile.TemporaryDirectory() as folder:
            root, plugin = os.path.join(folder, "project"), os.path.join(folder, "the plugin")
            os.makedirs(os.path.join(plugin, "lib"))
            os.mkdir(root)
            shutil.copy(os.path.join(PLUGIN, STEP_FILE), os.path.join(plugin, STEP_FILE))

            def run(command):
                return subprocess.run(["bash", "-c", command.replace("<PLUGIN>", plugin)], cwd=root, capture_output=True,
                                      text=True, check=True).stdout

            def write(name, text):
                with open(os.path.join(root, name), "w", encoding="utf-8") as handle:
                    handle.write(text)

            run("git init -q .")
            run(self.shell("mkdir -p .docs-run"))
            write(".docs-run/plan.md", "# Run of /soliton:onboard\n")
            run(self.shell("sed -n "))
            plan = read(os.path.join(root, ".docs-run", "plan.md"))
            self.assertTrue(plan.startswith("# Run of /soliton:onboard\n## For Every Agent of the Run\n"))
            self.assertIn("## For the project memory\n", plan)
            self.assertNotIn("<PLUGIN>", plan)  # the agents read the run file, where nothing says what that is
            write(".docs-run/agent-1.md", "## Documents\nd1\n\n## Not covered\nn1\n\n## For the project memory\nm1\n")
            write(".docs-run/agent-2.md", "## Read\nr2\n\n## Not covered\nn2\n\n## For the project memory\nm2\n")
            printed = [line for line in run(self.shell("grep ")).splitlines() if line and line[0] not in "#-"]
            self.assertEqual(printed, ["n1", "m1", "n2", "m2"])
            run("git add -A")
            self.assertEqual(run("git status --porcelain -uall"), "", "the run files stay out of git")

    def test_no_command_has_a_wildcard_outside_quotes(self):
        for path in (STEP_FILE, ONBOARD, REFRESH):
            for command in re.findall(r"`((?:awk|sed|grep|rm|cat|ls|git|mkdir|python3) [^`]*)`", read(os.path.join(PLUGIN, path))):
                self.assertNotRegex(re.sub(r"'[^']*'", "", command), r"[*?]", path)


class WriterTest(unittest.TestCase):
    """An invention (plans/009-setup.md, section 2), forced by P14: the Agent tool takes only an alias as a model."""

    def parts(self, path):
        _empty, front, body = read(os.path.join(PLUGIN, path)).split("---\n", 2)
        return dict(line.split(": ", 1) for line in front.splitlines()), body

    def test_the_writer_on_opus_is_the_writer(self):
        (writer, body), (opus, opus_body) = self.parts(WRITER), self.parts(WRITER_OPUS)
        self.assertEqual(opus_body, body)
        self.assertEqual(opus["name"], "tech-writer-opus")
        self.assertEqual((writer["model"], opus["model"]), (MODELS["verify"], MODELS["think"]))
        self.assertIn("/soliton:onboard", opus["description"])
        changed = {"name", "description", "model"}
        self.assertEqual({k: v for k, v in opus.items() if k not in changed},
                         {k: v for k, v in writer.items() if k not in changed})


if __name__ == "__main__":
    unittest.main()
