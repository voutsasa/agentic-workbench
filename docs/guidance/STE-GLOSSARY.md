---
role: STE technical-verb and technical-noun glossary for this workbench
updated: 2026-11-28
verified: never
author: Achilleas Voutsas
---

# STE glossary — technical verbs and technical nouns

**Provenance:** corpus-derived. Source: the *ASD-STE100* entry in `SOURCES.md`, Issue 9, read from the licensed copy at `docs/licensed-sources/ASD-STE100_ISSUE9.md`. The rule numbers below are the rule numbers of that issue.

**Copyright:** ASD owns the copyright of ASD-STE100. Issue 9 does not let you reproduce the standard, or a part of it, without written authority from ASD. Thus, this file contains only rule numbers and rulings in our words. It contains no dictionary entries and no text from the standard. Keep it that way when you edit it. For the approved words and their meanings, read your licensed copy.

This file is the company glossary that STE Rules 1.8 and 1.12 refer to. Use it when you write or check text in Strict STE, for example `AGENTS.md`, skill text and subagent briefs.

## How to use this glossary

| Word type | Rule | Action |
|---|---|---|
| A word that the STE dictionary approves | 1.1 | Use it. Use it only with its approved part of speech and meaning (Rules 1.2 and 1.3). |
| A technical verb in the table below | 1.12 | Use it as a verb. Use only the verb forms of Rule 3.2. |
| A technical noun in the table below | 1.5 | Use it as a noun. Do not use it as a verb (Rule 1.7). |
| A word that is in none of these lists | 1.6 | Do not use it. Use the STE alternative, or add the word here first. |

To add a word, add one row to the applicable table. Give the STE category and the meaning in this workbench.

## Spelling directive (Rule 1.14)

Rule 1.14 lets you use a spelling other than American English when an official directive tells you to use it. **This glossary is that directive: use British English spelling** in this workbench. Examples: artefact, analyse, behaviour, catalogue, licence (noun), organise.

## Technical verbs (Rule 1.12)

All verbs here are in technical-verb category 2 of Rule 1.12, for computer processes. This glossary selects them for this workbench.

| Verb | Sub-category | Meaning in this workbench |
|---|---|---|
| delete | 2a input and output | Make a file, a line or an item permanently unavailable. Use this verb for files and text. |
| copy | 2a input and output | Make a second instance of a file or text. |
| open | 2a input and output | Start to read a file or a page. |
| save | 2a input and output | Write a file to disk. |
| enter | 2a input and output | Type a command or a value. |
| filter | 2b application | Show only the items that agree with a condition. |
| sort | 2b application | Put items in a sequence. |
| validate | 2b application | Make sure that data agrees with a schema or a rule. |
| install | 2c system operations | Put a tool or a package on a machine. Only the user installs (see `AGENTS.md`). |
| upgrade | 2c system operations | Install a later version of a tool. |
| update | 2c system operations | Change a file or a value to its current state. |
| load | 2c system operations | Put a file or a skill into the context of an agent. |
| process | 2c system operations | Do the operations of a script or a pipeline on data. |
| debug | 2c system operations | Find and correct a defect in code. |
| edit | 2a input and output | Change the text of a file. |
| overwrite | 2a input and output | Write a file in place of an existing file with the same name. |
| rename | 2a input and output | Give a file or a folder a different name. |
| configure | 2b application | Set the options of a tool or an assistant. |
| generate | 2c system operations | Make a file or a table with a script. |
| test | 2c system operations | Run tests on code. |
| track | 2c system operations | Keep a file under git version control. |
| fetch | 2c system operations | Copy a web page or a file from a remote server, to convert it. Use *fetch*, not *get*. |
| convert | 2c system operations | Change a document from one format to a different format, for example PDF to markdown. |
| ingest | 2c system operations | Fetch and convert a source into the corpus. |
| parse | 2c system operations | Read structured text, such as JSON or markdown, into data. |
| lint | 2c system operations | Do a check of text or code with a linter. |
| run | 2c system operations | Start a command, a script or a test. Use *run*, not *execute*. |
| link | 2c system operations | Make a symbolic link, a junction or a generated copy that points to a file. |
| register | 2c system operations | Add an MCP server to the configuration of an agent client. |
| clone | 2c system operations | Make a local copy of a git repository. |
| commit | 2c system operations | Record staged changes in git history. |
| stage | 2c system operations | Mark changes for the next commit. |
| push | 2c system operations | Send commits and tags to a remote repository. |
| merge | 2c system operations | Join two sets of changes or two settings files into one. |
| tag | 2c system operations | Attach a name, for example a version, to a commit. |
| publish | 2c system operations | Make a page or a document available to other persons. |
| render | 2c system operations | Make a page or an image from source text. |

## Technical nouns (Rule 1.5)

Each row gives the one term to use for the item (Rule 1.11). Do not use the terms in the last column for the same item.

| Noun | STE category | Meaning in this workbench | Do not use |
|---|---|---|---|
| repository | 19 computer science | A git repository. | repo |
| clone | 19 computer science | A local copy of a repository. | checkout (for the copy) |
| remote | 19 computer science | A named repository that git pushes to and fetches from. | upstream (for the name) |
| commit | 19 computer science | One recorded set of changes in git history. | |
| branch | 19 computer science | A named line of commits. | |
| release | 15 documentation | A tagged version of the repository, with its changelog entry. | |
| agent | 19 computer science | An AI program that uses tools to do a task. | bot |
| assistant | 19 computer science | An agent product, for example Claude Code or GitHub Copilot. | |
| subagent | 19 computer science | An agent that a different agent starts for one task. | |
| skill | 19 computer science | A folder with a `SKILL.md` file that an agent loads for one type of task. | |
| hook | 19 computer science | A command that an agent client runs at a lifecycle event. | |
| plugin | 19 computer science | A package of skills, agents, hooks or MCP servers. | add-on |
| MCP server | 19 computer science | A server that gives tools to an agent through the Model Context Protocol. | |
| harness | 19 computer science | The program that runs an agent and gives it tools. | |
| session | 19 computer science | One conversation between a user and an agent. | |
| prompt | 19 computer science | Text that an agent reads as instructions. | |
| context | 19 computer science | All the text that an agent has available in a session. | |
| gate | 19 computer science | A deterministic check that must pass before a push or a release. | |
| venv | 19 computer science | The virtual Python environment of a project, in `.venv/`. | virtualenv |
| frontmatter | 19 computer science | The YAML block at the start of a markdown file. | header |
| machine note | 15 documentation | The file `~/.agentic-workbench/machine.md`, made by probes of the machine. | |
| register | 15 documentation | The file `SOURCES.md`. | source list |
| catalogue | 15 documentation | The file `SOURCE_CATALOGUE.md`. | index |
| entry | 15 documentation | One bracket link and its line in the register. | item, record |
| source | 15 documentation | The external document that an entry names. | |
| corpus | 15 documentation | All ingested source files: `docs/landing-zone/` and each `reference.md`. | ingested content, landing zone (for the whole) |
| invariant | 15 documentation | A rule in `AGENTS.md` that must always be true. | |
| route | 15 documentation | A recorded sequence of commands that installs or sets up a tool. | |

## Modifiers in technical nouns (Rule 1.6)

Rule 1.6 lets you use a word that the dictionary does not approve when it is part of a technical noun. Use these modifiers only in the technical nouns that this table gives.

| Modifier | Technical nouns |
|---|---|
| global | global skill, global instructions |
| relative | relative link |
| third-party | third-party content, third-party server |
| machine-specific | machine-specific fact |
| per-clone, per-layer, per-project | per-clone link, per-clone state, per-layer gap, per-project output |
| top-level | top-level folder |
| cross-cutting | cross-cutting group |
| agent-enabled | agent-enabled work |
| Copilot-only | Copilot-only clone |
| authored | authored file, authored note (a file that a person writes, not a script) |
| ingested | ingested file, ingested content |
| generated | generated artefact |
| default | by default (the setting that a tool uses when you give no option) |

## Workbench rulings for general words

These rulings are for words that occur in workbench text. Each ruling is our decision for this workbench. To see the dictionary status of a word, read your licensed copy.

| Do not use | Use in this workbench |
|---|---|
| verify, check (as verbs) | make sure, or do a check |
| execute | run (technical verb above), for a command |
| assume | think, or write the condition with "if" |
| produce | make |
| follow, for a rule | obey |
| drift | become different |
| lose | decrease, or "not have" |
| hold, for data or files | contain, keep |
| remove, for a file or text | delete (technical verb above) |
| get, for a web page | fetch (technical verb above), so that one action has one term (Rule 9.4) |
| what | the thing that, which |
| why | the reason |
| nothing | no (with a noun), not … a |
| anything | a (with a noun), all |
| everything | all |
| own (adjective) | delete the word, or write the owner |
| current (adjective) | this, at this time |
| deliberate, deliberately | delete the word, or give the reason |
| else | other |
| pending | not done |
| raw | delete the word |
| recently | in this session, or a stated time |
| double | two |
| any (adjective) | delete the word, or change the sentence |
| every | all |
| few, fewer | a small number |
| exact | correct, accurate |
| genuine | correct |

A word that has no dictionary entry is not approved (Rule 1.1). Some common function words have no entry in Issue 9. We checked this on the printed pages of the licensed copy on 2026-11-28.
