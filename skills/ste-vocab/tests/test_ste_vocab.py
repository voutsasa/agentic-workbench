"""Tests for ste_vocab.py.

The fixture below imitates the layout that ``pdftotext -layout`` gives for the
dictionary pages. Its entries are invented for the tests and contain no text
from ASD-STE100.
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import ste_vocab as sv

FOOTER = "Issue 9                Part 2 - Dictionary                Page 2-1-{}\n2025-01-15\n"

DICTIONARY_PAGE = (
    "Word               Approved meaning/\n"
    "(part of speech)   ALTERNATIVES          STE EXAMPLE          Non-STE example\n"
    "BLINK (v),         To go on and off      THE LAMP BLINKS.\n"
    "BLINKS, BLINKED,\n"
    "BLINKED\n"
    "BRIGHT (adj)       That gives much       THE LAMP IS BRIGHT.\n"
    "(BRIGHTER,         light\n"
    "BRIGHTEST)\n"
    "BE (v),            To exist              THE LAMP IS ON.\n"
    "IS, WAS\n"
    "(also ARE, WERE)\n"
    "glow (v)           SHINE (v)             THE LAMP SHINES.     The lamp glows.\n"
    "                   LIGHT (n)\n"
    "STEADILY\n"
    "(adv)              Without change        IT BURNS STEADILY.\n"
    "halt (from) (v)    STOP (v)              STOP THE PUMP.       Halt the pump.\n"
    "LAMP (n)           A device for light    REPLACE THE LAMP.\n"
    "lamp (v)           LIGHT (v)             LIGHT THE AREA.      Lamp the area.\n"
    + FOOTER.format("B1")
)

OTHER_PAGE = "Rule 1.1 Use words that are:\nflicker (v)        not a dictionary page\nPage 1-1-1\n"

GLOSSARY = """\
## Technical verbs (Rule 1.12)

| Verb | Sub-category | Meaning in this workbench |
|---|---|---|
| fetch | 2c system operations | Copy a page. |

## Technical nouns (Rule 1.5)

| Noun | STE category | Meaning in this workbench | Do not use |
|---|---|---|---|
| machine note | 15 documentation | A file. | |

## Modifiers in technical nouns (Rule 1.6)

| Modifier | Technical nouns |
|---|---|
| per-clone | per-clone link |
| default | by default (the setting that a tool uses) |

## Workbench rulings for general words

| Do not use | Use in this workbench |
|---|---|
| verify, check (as verbs) | make sure |
| follow, for a rule | obey |
| glimmer | shine |
"""


def build() -> tuple[dict, sv.Glossary]:
    data = sv.parse_dictionary(OTHER_PAGE + "\f" + DICTIONARY_PAGE)
    return data, sv.parse_glossary(GLOSSARY)


class ParseDictionary(unittest.TestCase):
    def setUp(self):
        self.data, _ = build()

    def test_upper_case_headword_is_approved(self):
        self.assertEqual(self.data["approved"]["lamp"], ["n"])

    def test_lower_case_headword_is_rejected_with_alternatives(self):
        entry = self.data["rejected"]["glow"]
        self.assertEqual(entry["pos"], ["v"])
        self.assertEqual(entry["alternatives"], ["LIGHT (n)", "SHINE (v)"])

    def test_verb_forms_on_following_lines_are_forms(self):
        for form in ("blinks", "blinked"):
            self.assertEqual(self.data["forms"][form], "blink")

    def test_several_forms_on_one_line_and_also_forms(self):
        for form in ("is", "was", "are", "were"):
            self.assertEqual(self.data["forms"][form], "be")

    def test_comparatives_in_parentheses_are_forms(self):
        self.assertEqual(self.data["forms"]["brighter"], "bright")
        self.assertEqual(self.data["forms"]["brightest"], "bright")

    def test_part_of_speech_that_wraps_to_the_next_line(self):
        self.assertEqual(self.data["approved"]["steadily"], ["adv"])

    def test_parenthesised_phrase_is_part_of_the_key(self):
        self.assertIn("halt from", self.data["rejected"])
        self.assertNotIn("halt", self.data["rejected"])

    def test_pages_without_a_dictionary_page_number_are_ignored(self):
        self.assertNotIn("flicker", self.data["rejected"])

    def test_same_word_can_be_approved_and_rejected(self):
        self.assertIn("lamp", self.data["approved"])
        self.assertIn("lamp", self.data["rejected"])


class ParseGlossary(unittest.TestCase):
    def setUp(self):
        _, self.glossary = build()

    def test_verbs_nouns_and_modifiers_are_allowed(self):
        for word in ("fetch", "machine", "note", "per-clone", "link", "default"):
            self.assertIn(word, self.glossary.allowed)

    def test_words_in_an_explanation_are_not_allowed(self):
        for word in ("setting", "tool", "uses"):
            self.assertNotIn(word, self.glossary.allowed)

    def test_rulings_split_on_commas_and_drop_qualifiers(self):
        self.assertEqual(self.glossary.rulings["verify"], "make sure")
        self.assertEqual(self.glossary.rulings["check"], "make sure")
        self.assertEqual(self.glossary.rulings["follow"], "obey")

    def test_rulings_limited_to_one_use_are_qualified(self):
        self.assertEqual(self.glossary.qualified, {"verify", "check", "follow"})


class Tokens(unittest.TestCase):
    def words(self, text):
        return [t[2] for t in sv.tokens(text)]

    def test_frontmatter_code_and_urls_are_skipped(self):
        text = "---\nname: x\n---\n\nRun `glow` now.\n\n```\nglow\n```\nSee https://x.org/glow ok.\n"
        self.assertEqual(self.words(text), ["Run", "now", "See", "ok"])

    def test_link_text_is_kept_and_target_dropped(self):
        self.assertEqual(
            self.words("Read [the lamp](docs/glow.md)."), ["Read", "the", "lamp"]
        )

    def test_positions_are_one_based(self):
        line, column, word, _ = next(sv.tokens("  lamp"))
        self.assertEqual((line, column, word), (1, 3, "lamp"))


class Check(unittest.TestCase):
    def setUp(self):
        self.data, self.glossary = build()

    def kinds(self, text):
        return {(f.word, f.kind) for f in sv.check_text(text, self.data, self.glossary)}

    def test_approved_words_forms_and_inflections_pass(self):
        text = "Is bright. It blinked. Blinks were brighter, steadily.\n"
        flagged = {word for word, _ in self.kinds(text)}
        for word in (
            "Is",
            "bright",
            "blinked",
            "Blinks",
            "were",
            "brighter",
            "steadily",
        ):
            self.assertNotIn(word, flagged)
        self.assertIn("It", flagged)  # the fixture has no entry for "it"

    def test_rejected_word_reports_its_alternatives(self):
        findings = sv.check_text("lamps glow\n", self.data, self.glossary)
        glow = next(f for f in findings if f.word == "glow")
        self.assertEqual(glow.kind, "rejected")
        self.assertIn("SHINE (v)", glow.hint)

    def test_word_with_no_entry_is_reported(self):
        self.assertIn(("flicker", "no-entry"), self.kinds("lamps flicker\n"))

    def test_word_approved_and_rejected_is_ambiguous(self):
        self.assertIn(("lamp", "ambiguous"), self.kinds("lamp\n"))

    def test_glossary_words_and_rulings(self):
        kinds = self.kinds("fetch the machine note, then verify it, lamps glimmer\n")
        self.assertNotIn(("fetch", "no-entry"), kinds)
        self.assertNotIn(("machine", "no-entry"), kinds)
        self.assertIn(("glimmer", "rejected"), kinds)
        # A ruling for one use only cannot be applied without the part of speech.
        self.assertIn(("verify", "ambiguous"), kinds)

    def test_hyphenated_glossary_modifier_passes_as_a_whole(self):
        self.assertNotIn(
            "per-clone", {f.word for f in sv.check_text("per-clone\n", *build())}
        )

    def test_comparative_only_for_an_approved_adjective(self):
        self.data["approved"]["use"] = ["v"]
        self.assertIn(("user", "no-entry"), self.kinds("lamp user\n"))
        self.assertNotIn(("brighter", "no-entry"), self.kinds("brighter\n"))

    def test_acronyms_proper_nouns_and_numbers_are_skipped(self):
        self.assertEqual(
            self.kinds("lamps of MCP in GitHub at Brussels, two\n")
            & {
                ("MCP", "no-entry"),
                ("GitHub", "no-entry"),
                ("Brussels", "no-entry"),
                ("two", "no-entry"),
            },
            set(),
        )


class Cli(unittest.TestCase):
    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = sv.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_missing_word_lists_exit_2_with_the_command_to_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp, "a.md")
            doc.write_text("lamp\n")
            code, _, err = self.run_cli(
                "check", str(doc), "--dict", str(Path(tmp, "none.json"))
            )
        self.assertEqual(code, 2)
        self.assertIn("extract", err)

    def test_exit_codes_for_clean_failing_and_strict(self):
        data, _ = build()
        with tempfile.TemporaryDirectory() as tmp:
            dict_path = Path(tmp, "d.json")
            dict_path.write_text(json.dumps(data))
            gloss = Path(tmp, "g.md")
            gloss.write_text(GLOSSARY)
            clean, bad, amb = Path(tmp, "c.md"), Path(tmp, "b.md"), Path(tmp, "a.md")
            clean.write_text("lamps blinked\n")
            bad.write_text("lamps glow\n")
            amb.write_text("lamp\n")
            common = ("--dict", str(dict_path), "--glossary", str(gloss))
            self.assertEqual(self.run_cli("check", str(clean), *common)[0], 0)
            self.assertEqual(self.run_cli("check", str(bad), *common)[0], 1)
            self.assertEqual(self.run_cli("check", str(amb), *common)[0], 0)
            self.assertEqual(self.run_cli("check", str(amb), *common, "--strict")[0], 1)


if __name__ == "__main__":
    unittest.main()
