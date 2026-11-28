# Skills — this repo's own

Skills whose procedure is **specific to this workbench**: they name `SOURCES.md`, `docs/landing-zone/`
or the `workstation/` tree, so they would be wrong in any other repo.

That is the line against [`../workstation/agent/skills/`](../workstation/agent/skills/), which holds
the **global** skills, linked into `~/.claude/skills/` by
[`../workstation/scripts/link_config.py`](../workstation/scripts/link_config.py) and shared unmodified
by every machine — its `SKILLS` tuple is the authoritative list. **Never copy it into prose:** an
untested copy goes stale the day a skill is promoted. The one copy allowed is the skill table in the
root `README.md`, which `workstation/scripts/tests/test_readme_skills.py` holds to the tuple and to
this folder. A skill earns promotion there by
being register-free: a caller supplies whatever this repo would have decided. Until it is, it stays
here.

`fetch-to-markdown` was promoted out of this folder on 2026-09-13 — it was the routing and conversion
half of `ingest-source`, and takes its destination path from the caller.

| Skill | What it does |
|---|---|
| [`get-workstation-status/`](get-workstation-status/) | Probe this machine's prerequisites and CLI tools, report versions, and give recorded corrective actions |
| [`ingest-source/`](ingest-source/) | Pull one `SOURCES.md` entry into the corpus: resolve the destination, delegate the conversion to the global `fetch-to-markdown`, record |
| [`ste-vocab/`](ste-vocab/) | Check the word choice of a file against ASD-STE100 Issue 9 and the workbench STE glossary, with word lists made from your licensed PDF |
| [`setup-agents/`](setup-agents/) | Detect the machine and its AI assistants, ask what to set up, describe the changes, then apply the links or hand over the commands |

## Loading them

**Claude Code and Copilot discover `.claude/skills/`, not this folder.** These are versioned here and
linked across, so the skill loads while the source of truth stays in the tracked tree — this repo
authors skills as a deliverable, which is the reason for the second tree. A repo that merely *uses* a
skill should write it straight into `.claude/skills/` and skip the link.

```sh
python workstation/scripts/link_config.py --project --apply   # python3 on macOS
```

Add `--claude-md` in a clone where Claude Code runs; the root README's *Install* section says why a
Copilot-only clone leaves it out.

It links every `skills/<name>/SKILL.md` here into `.claude/skills/<name>` — a symlink on macOS, a
junction on Windows, where the command is `python` — so adding a skill needs no new line in this file.
Without `--apply` it reports and writes nothing. The `setup-agents` skill includes these links in
every run, and a link made by hand with `ln -s ../../skills/<name>` already reads as `linked`.

`fetch-to-markdown` needs no line here — it is global, and `link_config.py --apply` puts it in
`~/.claude/skills/` where every repo sees it.

Per-clone, like the pre-push hook, and never tracked — `.claude/` is gitignored, added on
2026-09-13 when it turned out it never had been and the link was simply absent. Tracking the link
itself is not the alternative: it is a symlink on macOS and a junction on Windows, so a fresh clone
has to re-run the command above.

## Conventions

Same shape as the global skills, so a promotion is a move rather than a rewrite:

```
<skill>/SKILL.md           name: must equal the folder name, or it does not load
<skill>/references/        loaded on demand, for branches most runs never take
<skill>/scripts/           stdlib-only, so they run before any venv exists
<skill>/tests/             unittest; uv run --no-sync python -m unittest discover -s skills/<skill>/tests
```
