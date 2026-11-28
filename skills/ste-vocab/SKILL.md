---
name: ste-vocab
description: Check the word choice of a markdown file against ASD-STE100 Issue 9 and the workbench STE glossary. Reports words that the dictionary rejects, words that have no dictionary entry, and words with an ambiguous part of speech. Use when asked to check STE vocabulary or dictionary compliance of AGENTS.md, a skill or a brief. Not for sentence structure — that is the ste-lint.py linter of the asd-ste100 plugin.
author: Achilleas Voutsas
version: 0.8.0
---

# Check STE vocabulary

`scripts/ste_vocab.py` does the check. It is deterministic and uses only the Python standard library.

## 1. Make the word lists (one time for each clone)

The dictionary is licensed content, and git must not track it. Make the word lists from your licensed copy of the standard:

```sh
python3 skills/ste-vocab/scripts/ste_vocab.py extract docs/licensed-sources/ASD-STE100_ISSUE9.pdf
```

This command needs `pdftotext` (Poppler, `workstation/cli/poppler/`). It writes `docs/licensed-sources/ste-dict.json`, which `.gitignore` ignores. Do not copy this file into a tracked folder.

## 2. Check a file

```sh
python3 skills/ste-vocab/scripts/ste_vocab.py check AGENTS.md
```

| Result | Meaning | Exit code |
|---|---|---|
| `rejected` | The dictionary or a workbench ruling rejects the word. The line gives the alternatives. | 1 |
| `no-entry` | The word is not in the dictionary and not in `docs/guidance/STE-GLOSSARY.md`. | 1 |
| `ambiguous` | The dictionary approves the word as one part of speech and rejects it as a different one. | 0, or 1 with `--strict` |
| no word lists | `ste-dict.json` is not there. Do step 1. | 2 |

## 3. Act on the result

The script has no part-of-speech tagger. Thus, you must examine each finding:

- For `rejected`, use the alternative.
- For `no-entry`, use an approved word. If the word is a technical noun or a technical verb of this workbench, add it to `docs/guidance/STE-GLOSSARY.md` first.
- For `ambiguous`, read the sentence. Keep the word only if it is the approved part of speech.

Do not copy dictionary text into the glossary or into a tracked file. The glossary contains only rulings in our words.

## Limits

- The script skips acronyms, mid-sentence proper nouns and number words. It does not check them.
- A capitalized word at the start of a sentence is checked. A product name there, for example *Copilot*, gives a `no-entry` finding.
- The inflection rules are simple. A rare form can give a false `no-entry` finding.
