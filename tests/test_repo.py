"""Repository invariants: the marketplace lists the plugin it ships, Orca's hook exists, and every file of the plugin
keeps the rules of the port (plans/003-first-skills.md, sections 5 and 8).

Run: python3 -m unittest discover -s tests -t .
"""
import json
import os
import re
import unittest

from tests.port_rules import AGENT_LINE, MODELS, NOT_PORTED, PLUGIN, REPO, SKILL_LINE, THIS_PLAN, read

# Names and paths that only exist in a Forge install or in the snapshot (P2, P4).
FORGE_NAMES = re.compile(r"reference/forge-|scripts/forge/|\.claude/commands/_|\.claude/commands/frg/|"
                         r"\.claude/templates/|frg:|frg/|\.claude/hooks/forge/|\.claude/checklists/|"
                         r"\.claude/storage-rules\.md|FORGE_|forge/")
# (file, what the line has to hold, reason)
FORGE_NAMES_ALLOWED = [
    ("scripts/check-canonical-sources.py", "plan HARD GATE,",
     "a plan approved under Forge records its HARD GATE in Forge's form"),
    ("scripts/project-docs.py", "OLD_FORGE_HEADINGS",
     "the headings by which the script tells a document that Forge wrote in its older formats"),
    ("scripts/spec_lint.py", "# src/devforge/lib/_",
     "the files of Forge's 2.0 branch that the script's constants come from"),
    ("skills/setup/SKILL.md", "There is no `.claude/template-version`",
     "what to remove, and what may still refer to it, in a project that runs Forge"),
]

# The development setup (P13). "worker" and "orchestrator" alone are Forge's words for other things.
DEVELOPMENT = re.compile(r"\borca|claude-budget|coordinator|\.claude/harness|worker_done|worker\s+session|"
                         r"worker['’]s\s+role", re.I)

MODEL_ID = re.compile(r"(?<![\w-])claude-(?:[a-z0-9.]+-)*(?:opus|sonnet|haiku|fable|\d)[\w.-]*(?:\[1m\])?")
# In lower case the bare name is an alias; "Opus" in a sentence names the family. A `model:` line chooses a model.
MODEL_ALIAS = re.compile(r"(?<![\w-])(?:opus|sonnet|haiku|fable)\b")
MODEL_LINE = re.compile(r"^model:[ \t]*(.*?)[ \t]*$", re.M)
PRICES = "scripts/model-prices.json"
MODELS_NOT_CHECKED = {PRICES: "the price table names older versions too"}
# Where an alias may stand: the project's choice is one, because the Agent tool takes nothing else (plans/011-agent-models.md).
ALIASES_ALLOWED = {
    "skills/setup/SKILL.md": "Question 7 offers them",
    "hooks/mix-layer.py": "the hook knows which words a launch takes",
    "README.md": "it says what the keys of the choice take",
    "scripts/session-tier.py": "it compares families, and the command line that it prints takes the words of the choice",
}
# The one agent that runs on the model of the session, as in Forge: who decides by a report reads with the same eyes.
INHERITS = {"agents/scout.md": "inherit"}

# Where the name of the variable may stand without braces (P5, P6).
BARE_VARIABLE = {
    "scripts/ratchet.py": "sets it for the project's commands",
    "scripts/count-tools.py": "its usage lines are copied into the project's binding",
    "scripts/quality_profile.py": "its description says how a ratchet command names a script",
    "scripts/check-enforcement-map.py": "its example shows how the binding names a checklist of the plugin",
    "lib/_review-pr-config.md": "its example for a wrapper project is a command of the project",
    "hooks/general-rules.py": "it says what the variable is in a skill that is read as a file",
    "skills/review-pr/SKILL.md": "sets it for the project's command that runs the tests of a pull request",
    "skills/setup/SKILL.md": "its message to a project of Forge says how a command of the binding names a script",
    "README.md": "it says how a project's own check names a script",
}
NAMES_A_STEP_FILE_OR_SCRIPT = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/(?:lib|scripts|checklists|skills)/|"
                                         r"(?<![\w-])_[a-z][a-z-]*\.md")
# A reviewer that opens checklists reports a failed item by its id.
OPENS_A_CHECKLIST = re.compile(r"checklist id|checklists/")
# A text of the plugin that an agent reads; a script is run, not read.
READS_A_TEXT = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/((?:lib|checklists|skills)/[\w/-]+\.md)")

# How a text names a file of the plugin, and a section of Forge's CLAUDE.md.
PLUGIN_PATH = re.compile(r"(?:\$\{CLAUDE_PLUGIN_ROOT\}|\$CLAUDE_PLUGIN_ROOT|<PLUGIN>)\"?/"
                         r"([\w./-]*(?:\{[\w,-]+\}[\w.-]*)?)|"
                         r"(?<![\w./>}-])((?:skills|agents|hooks|layers|lib|checklists|scripts)/[\w/-]+"
                         r"\.(?:md|py|sh|json))\b")
STEP_FILE = re.compile(r"(?<![\w-])(_[a-z][a-z-]*\.md)")
# Not `review-p[r]`: a pattern that finds a process and not its own search.
CALLED = re.compile(r"(/?)\bsoliton:([a-z][a-z-]*)(?![a-z\[-])")
# The general rules are the plugin's, the rest of CLAUDE.md the project's (plans/004-general-part.md, section 4).
GENERAL_RULES = ("lib/_session-rules.md", "lib/_session-flow.md", "lib/_session-state.md")
PROJECTS_CLAUDE_MD = "templates/CLAUDE.project.md"
GENERAL_SECTION = re.compile(r'(?<![\w-])(_session-(?:rules|flow|state)\.md)`? → "([^"]+)"')
# An agent of the plugin in bold is one that is launched, and a launch needs its prefix (P9; plans/017-forge-1.81.md, section 7).
BOLD_NAME = re.compile(r"\*\*`?([A-Za-z][a-z]*(?:-[a-z]+)*)`?\*\*")
# (file, what the line has to hold): places that launch nothing.
BOLD_NAMES_ALLOWED = [
    ("skills/review-pr/SKILL.md", "adds a constitution and architecture pass"),  # the introduction
    ("skills/onboard/SKILL.md", "agents read the code and write; this session plans"),  # the introduction
    ("lib/_implement-pipeline.md", "the inputs of the **code-reviewer**"),  # "Code Review"
]
CLAUDE_SECTION = re.compile(r"CLAUDE\.md`? → \"([^\"]+)\"|\*\*([^*\n]+)\*\*(?: section)? in `?CLAUDE\.md")


def load(path):
    with open(os.path.join(REPO, path), encoding="utf-8") as handle:
        return json.load(handle)


def plugin_files():
    """(path in the plugin, text) of every text file of the plugin."""
    for root, _dirs, files in os.walk(PLUGIN):
        for name in files:
            path = os.path.join(root, name)
            try:
                yield os.path.relpath(path, PLUGIN).replace(os.sep, "/"), read(path)
            except UnicodeDecodeError:
                continue


def is_skill(path):
    return os.path.basename(path) == "SKILL.md"


def is_agent(path):
    return path.startswith("agents/") and path.endswith(".md")


# Each rule takes a file's path in the plugin and its text, and gives (place in the text, what is wrong) for each
# offence.

def forge_names(path, text):
    for match in FORGE_NAMES.finditer(text):
        line = text[text.rfind("\n", 0, match.start()) + 1:].split("\n", 1)[0]
        if not any(path == file and held in line for file, held, _reason in FORGE_NAMES_ALLOWED):
            yield match.start(), f"a name of Forge, {match.group()}"


def development_names(_path, text):
    for match in DEVELOPMENT.finditer(text):
        yield match.start(), f"a name of the development setup, {match.group()}"


def model_names(path, text):
    if path in MODELS_NOT_CHECKED:
        return
    for match in MODEL_ID.finditer(text):
        if match.group().rstrip(".-") not in MODELS.values():
            yield match.start(), f"{match.group()} is not in MODELS"
    for match in MODEL_ALIAS.finditer(text) if path not in ALIASES_ALLOWED else ():
        yield match.start(), f"the alias {match.group()} instead of a full id"
    for match in MODEL_LINE.finditer(text):
        if match.group(1).strip("\"'") not in (*MODELS.values(), INHERITS.get(path)):
            yield match.start(), f"no id of MODELS in: {match.group()}"


def needs_its_line(path, text):
    """The place in a skill or an agent that asks for the line of P5 on <PLUGIN>, or None."""
    if is_skill(path):
        return next(NAMES_A_STEP_FILE_OR_SCRIPT.finditer(text), None)
    read_by_it = (match for match in READS_A_TEXT.finditer(text)
                  if exists(match.group(1)) and "<PLUGIN>" in read(os.path.join(PLUGIN, match.group(1))))
    return next(OPENS_A_CHECKLIST.finditer(text), None) or next(read_by_it, None)


def plugin_folder(path, text):
    """`${CLAUDE_PLUGIN_ROOT}` where Claude Code replaces it, `<PLUGIN>` everywhere else (P5)."""
    skill, agent = is_skill(path), is_agent(path)
    if not (skill or agent or path == "hooks/hooks.json"):
        for match in re.finditer(r"\$\{CLAUDE_PLUGIN_ROOT\}", text):
            yield match.start(), "${CLAUDE_PLUGIN_ROOT} is not replaced in this file"
    if path not in BARE_VARIABLE:
        for match in re.finditer(r"(?<!\$\{)CLAUDE_PLUGIN_ROOT|\$\{CLAUDE_PLUGIN_ROOT(?!\})", text):
            yield match.start(), "CLAUDE_PLUGIN_ROOT without braces"
    if skill or agent:
        line = SKILL_LINE if skill else AGENT_LINE
        for match in re.finditer("<PLUGIN>", text.replace(line, " " * len(line))):
            yield match.start(), "<PLUGIN> outside its line of P5"
        needs = needs_its_line(path, text)
        if needs and line not in text:
            yield needs.start(), "the line of P5 on <PLUGIN> is missing"


def exists(target):
    """A path in the plugin."""
    return os.path.exists(os.path.join(PLUGIN, target))


def sections(path):
    return re.findall(r"^#+ (.+)$", read(os.path.join(PLUGIN, path)), re.M)


def general_sections(_path, text):
    """A section of the general rules is named with the file that has it, and never as one of CLAUDE.md."""
    for match in GENERAL_SECTION.finditer(text):
        if match.group(2) not in sections(f"lib/{match.group(1)}"):
            yield match.start(), f"{match.group(1)} has no section {match.group(2)}"
    # Of the headings that both have, only the list of the project's own agents is asked for in CLAUDE.md.
    general = {name for path in GENERAL_RULES for name in sections(path)} - {"Available Agents"}
    for match in CLAUDE_SECTION.finditer(text):
        name = match.group(1) or match.group(2)
        if name in general or name not in sections(PROJECTS_CLAUDE_MD):
            yield match.start(), f"{name} is no section of the project's CLAUDE.md"


def agents_without_prefix(path, text):
    """An agent of the plugin in bold has its prefix, but where nothing is launched."""
    for match in BOLD_NAME.finditer(text):
        line = text[text.rfind("\n", 0, match.start()) + 1:].split("\n", 1)[0]
        if exists(f"agents/{match.group(1).lower()}.md") and not any(path == file and held in line
                                                                     for file, held in BOLD_NAMES_ALLOWED):
            yield match.start(), f"{match.group()} without soliton:"


def spelled_out(path):
    """`checklists/{a,b}.md` names two files."""
    before, brace, rest = path.partition("{")
    names, _, after = rest.partition("}")
    return [before + name + after for name in names.split(",")] if brace else [path]


def references(_path, text):
    """Whatever the text names exists or is on one of the two lists (P11)."""
    named = [(match.start(), [path.rstrip(".")])
             for match in PLUGIN_PATH.finditer(text) for path in spelled_out(match.group(1) or match.group(2) or "")]
    named += [(match.start(), [f"lib/{match.group(1)}"]) for match in STEP_FILE.finditer(text)]
    named += [(match.start(), [f"skills/{match.group(2)}/SKILL.md"] +
               ([] if match.group(1) else [f"agents/{match.group(2)}.md"])) for match in CALLED.finditer(text)]
    for place, targets in named:
        if not any(target in NOT_PORTED or target in THIS_PLAN or exists(target) for target in targets):
            yield place, f"{' or '.join(targets)} does not exist and is not on the list of P11"


class MarketplaceTest(unittest.TestCase):
    def test_every_listed_plugin_exists_with_the_same_name(self):
        market = load(".claude-plugin/marketplace.json")
        self.assertTrue(market["plugins"])
        for entry in market["plugins"]:
            source = os.path.normpath(os.path.join(REPO, entry["source"]))
            manifest = os.path.join(source, ".claude-plugin", "plugin.json")
            self.assertTrue(os.path.isfile(manifest), manifest)
            self.assertEqual(load(os.path.relpath(manifest, REPO))["name"], entry["name"])


class OrcaTest(unittest.TestCase):
    def test_setup_hook_script_exists(self):
        with open(os.path.join(REPO, "orca.yaml"), encoding="utf-8") as handle:
            text = handle.read()
        scripts = re.findall(r"show-toplevel\)/([^\"]+)\"", text)
        self.assertIn("scripts/orca/setup.sh", scripts)
        for script in scripts:
            self.assertTrue(os.path.isfile(os.path.join(REPO, script)), script)


class PluginFilesTest(unittest.TestCase):
    def assert_kept(self, rule):
        offences = [f"plugin/{path}:{text.count(chr(10), 0, place) + 1}: {wrong}"
                    for path, text in plugin_files() for place, wrong in rule(path, text)]
        self.assertEqual(offences, [], "\n" + "\n".join(offences))

    def test_no_name_or_path_of_forge_is_left(self):
        self.assert_kept(forge_names)

    def test_no_name_of_the_development_setup(self):
        self.assert_kept(development_names)

    def test_every_model_is_a_full_id_of_the_list(self):
        self.assert_kept(model_names)

    def test_every_model_of_the_list_has_a_price(self):
        if exists(PRICES):
            for model in MODELS.values():
                self.assertIn(f'"{model}"', read(os.path.join(PLUGIN, PRICES)))

    def test_the_plugin_folder_is_named_in_the_form_of_the_file(self):
        self.assert_kept(plugin_folder)

    def test_every_reference_leads_somewhere_or_is_on_the_list(self):
        self.assert_kept(references)

    def test_a_section_of_the_general_rules_is_named_with_its_file(self):
        self.assert_kept(general_sections)

    def test_an_agent_in_bold_has_its_prefix(self):
        self.assert_kept(agents_without_prefix)

    def test_no_target_on_the_list_exists(self):
        self.assertEqual([target for target in NOT_PORTED if exists(target)], [], "ported by now: remove the entry")


class RulesTest(unittest.TestCase):
    """The rules above on made-up texts: most files they are for do not exist yet."""

    def assert_found(self, rule, path, *texts):
        for text in texts:
            with self.subTest(path=path, text=text):
                self.assertEqual(len(list(rule(path, text))), 1)

    def assert_clean(self, rule, path, *texts):
        for text in texts:
            with self.subTest(path=path, text=text):
                self.assertEqual(list(rule(path, text)), [])

    def test_forge_names(self):
        self.assert_found(forge_names, "lib/_a.md", "run /frg:fix", "see frg/fix.md", ".claude/hooks/forge/",
                          "$FORGE_X", ".claude/checklists/", ".claude/storage-rules.md", "refs/forge/squash",
                          ".claude/commands/_a.md")
        self.assert_clean(forge_names, "lib/_a.md", "before Forge 1.70.8", "`.claude/commands/**/*.md`")
        gate = 'r"\\(/(?:frg:|soliton:)?plan HARD GATE,"'
        self.assert_clean(forge_names, "scripts/check-canonical-sources.py", gate)
        self.assert_found(forge_names, "scripts/check-canonical-sources.py", "run /frg:plan")
        self.assert_found(forge_names, "scripts/ratchet.py", gate)

    def test_development_names(self):
        self.assert_found(development_names, "lib/_a.md", "Orca", "ORCA_X", "claude-budget status", "a Coordinator",
                          ".claude/harness/x", "worker_done", "a worker\nsession", "the worker's role file")
        self.assert_clean(development_names, "lib/_a.md", "a web worker", "You are the orchestrator")

    def test_model_names(self):
        self.assert_found(model_names, "lib/_a.md", "claude-opus-5-5", "claude-opus-5-6[1m]",
                          "claude-3-5-haiku-20241022", "on `sonnet`", '"model": "opus"')
        self.assert_found(model_names, "agents/a.md", "model: {{MODEL_DO}}", "model: inherit")
        self.assert_clean(model_names, "agents/scout.md", "model: inherit\n")
        self.assert_clean(model_names, "agents/a.md", *(f"model: {model}\n" for model in MODELS.values()))
        self.assert_clean(model_names, "lib/_a.md", "It runs claude-opus-5-6.", "when this session runs Opus",
                          "`claude -p`", "claude-code")
        self.assert_clean(model_names, PRICES, "claude-opus-4-6")
        for path in ALIASES_ALLOWED:
            self.assert_clean(model_names, path, "`opus`, `sonnet`, `haiku` or `fable`")
            self.assert_found(model_names, path, "`opus` or claude-opus-5-5", "model: sonnet\n")

    def test_plugin_folder(self):
        root = "${CLAUDE_PLUGIN_ROOT}"
        for path in ("lib/_a.md", "checklists/a.md", "scripts/a.py", "skills/a/part.md"):
            self.assert_found(plugin_folder, path, f"{root}/lib/_a.md", "$CLAUDE_PLUGIN_ROOT/lib")
            self.assert_clean(plugin_folder, path, "<PLUGIN>/lib/_a.md")
        self.assert_clean(plugin_folder, "scripts/ratchet.py", 'env["CLAUDE_PLUGIN_ROOT"]')
        self.assert_clean(plugin_folder, "hooks/hooks.json", f"{root}/hooks/a.py")
        skill, agent = "skills/a/SKILL.md", "agents/a.md"
        self.assert_found(plugin_folder, skill, f"{root}/lib/_a.md", f"{root}/scripts/a.py", "`_a.md` → B",
                          f"{SKILL_LINE}\n{root}/lib/_a.md\n<PLUGIN>/lib/_a.md")
        self.assert_clean(plugin_folder, skill, "no file", f"{SKILL_LINE}\n{root}/lib/_a.md")
        self.assert_found(plugin_folder, agent, "[checklist id or rule name]", "<PLUGIN>", f"{root}/lib/_project-docs.md")
        self.assert_clean(plugin_folder, agent, f"{root}/lib/_test-rules.md", f"{root}/scripts/project-docs.py",
                          f"{AGENT_LINE}\n[checklist id or rule name]", f"{AGENT_LINE}\n{root}/lib/_project-docs.md")

    def test_agents_without_prefix(self):
        self.assert_found(agents_without_prefix, "lib/_a.md", "Launch the **code-reviewer** agent", "the **`qa-engineer`** judges",
                          "**Tech-writer** agents", "the inputs of the **code-reviewer**")
        self.assert_clean(agents_without_prefix, "lib/_a.md", "the **`soliton:code-reviewer`** agent", "**soliton:engineer**",
                          "**Which engineer** it is", "the **db-engineer**", "the code-reviewer")
        for path, held in BOLD_NAMES_ALLOWED:
            self.assert_clean(agents_without_prefix, path, f"the **code-reviewer** {held}")
            self.assert_found(agents_without_prefix, path, f"{held}\nLaunch the **code-reviewer** agent")

    def test_references(self):
        self.assert_found(references, "lib/_a.md", "/soliton:nothing", "soliton:nothing", "`_nothing.md`",
                          "<PLUGIN>/scripts/nothing.py", "`scripts/nothing.py`", "<PLUGIN>/nothing/",
                          "<PLUGIN>/lib/{_test-rules,_nothing}.md")
        self.assert_found(references, "skills/a/SKILL.md", "${CLAUDE_PLUGIN_ROOT}/scripts/nothing.py")
        # An agent is no skill.
        self.assert_found(references, "lib/_a.md", "/soliton:engineer")
        self.assert_clean(references, "lib/_a.md", "soliton:engineer", "`_test-rules.md`",
                          "<PLUGIN>/lib/_test-rules.md", "<PLUGIN>", "src/scripts/nothing.py", "/soliton:<name>", *(f"`{t}`" for t in NOT_PORTED))

    def test_general_sections(self):
        self.assert_found(general_sections, "lib/_a.md", '`CLAUDE.md` → "Nothing"', 'CLAUDE.md → "After a Compaction"',
                          "the **Key Rules** section in CLAUDE.md", "the **Commit Convention** in CLAUDE.md",
                          '`_session-rules.md` → "After a Compaction"', '`<PLUGIN>/lib/_session-flow.md` → "Key Rules"')
        self.assert_clean(general_sections, "lib/_a.md", '`CLAUDE.md` → "Attribution"',
                          '`CLAUDE.md` → "Available Agents"', '`_session-state.md` → "Commit Convention"', '`_session-state.md` → "After a Compaction"')


if __name__ == "__main__":
    unittest.main()
