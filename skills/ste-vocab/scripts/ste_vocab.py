"""Check the word choice of a text against ASD-STE100 Issue 9 and the workbench glossary.

Two commands:

``extract PDF [--out JSON]``
    Run ``pdftotext -layout`` on your licensed copy of the standard, parse the
    dictionary pages (printed page numbers ``2-1-…``) and write the word lists as
    JSON. The default output is ``ste-dict.json`` beside the PDF. The lists are
    licensed content: keep them out of git.

``check FILE... [--dict JSON] [--glossary MD] [--strict]``
    Report each word that the dictionary rejects, each word that has no entry,
    and (with ``--strict`` as failures) each word that the dictionary approves
    only as a different part of speech. Exit 0 when nothing fails, 1 when a
    finding fails, 2 when the word lists are missing.

Stdlib only. There is no part-of-speech tagger, so a word that is approved as
one part of speech and rejected as another is reported as ``ambiguous``. A
person decides those.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

POS = r"n|v|adj|adv|prep|conj|pron|art|TN|TV"
HEADWORD = re.compile(
    rf"^\s{{0,3}}([A-Za-z][A-Za-z'-]*(?: [A-Za-z'.-]+){{0,3}})((?: \([a-z .]+\))*) \(({POS})\)"
)
# A long headword that wraps its part of speech onto the next line.
WRAPPED_HEAD = re.compile(
    r"^(\s{0,3}[A-Za-z][A-Za-z'-]*(?: [A-Za-z'.-]+){0,3})(\s{2,}.*)?$"
)
WRAPPED_POS = re.compile(rf"^\s{{0,3}}\(({POS})\)")
ALTERNATIVE = re.compile(rf"\b([A-Z][A-Z'-]*(?: [A-Z'-]+){{0,3}}) \(({POS})\)")
# A first-column line that holds only verb or adjective forms: "IS, WAS", "(also ARE, WERE)".
FORM_LINE = re.compile(r"^\s{0,3}((?:\(?(?:also )?[A-Z][A-Z'-]+[,)]*\s?)+)(?:\s{2,}|$)")
DICTIONARY_PAGE = re.compile(r"Page 2-1-[A-Z]\d+")

NUMBER_WORDS = frozenset(
    [
        "zero",
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
        "ten",
        "eleven",
        "twelve",
        "twenty",
        "hundred",
        "thousand",
        "first",
        "second",
        "third",
        "fourth",
        "fifth",
    ]
)

DEFAULT_GLOSSARY = Path("docs/guidance/STE-GLOSSARY.md")
DEFAULT_DICT = Path("docs/licensed-sources/ste-dict.json")


# ---------------------------------------------------------------- extract


def parse_dictionary(text: str) -> dict:
    """Parse ``pdftotext -layout`` output into approved, forms and rejected lists."""
    approved: dict[str, set[str]] = {}
    forms: dict[str, str] = {}
    rejected: dict[str, dict[str, set[str]]] = {}

    for page in text.split("\f"):
        if not DICTIONARY_PAGE.search(page):
            continue
        current: tuple[str, str, bool] | None = None  # (word, pos, is_approved)
        collecting_forms = False
        for line in _join_wrapped(page.splitlines()):
            match = HEADWORD.match(line)
            if match:
                word, phrase, pos = match.group(1), match.group(2), match.group(3)
                is_approved = word.upper() == word
                key = _entry_key(word, phrase)
                current = (key, pos, is_approved)
                if is_approved:
                    approved.setdefault(key, set()).add(pos)
                    rest = line[match.end() :].split("  ", 1)[0]
                    for form in re.findall(r"[A-Z][A-Z'-]+", rest):
                        forms[form.lower()] = key
                    collecting_forms = True
                else:
                    entry = rejected.setdefault(
                        key, {"pos": set(), "alternatives": set()}
                    )
                    entry["pos"].add(pos)
                    rest = line[match.end() :]
                    entry["alternatives"].update(_alternatives(rest))
                    collecting_forms = False
                continue
            if current is None:
                continue
            key, pos, is_approved = current
            if is_approved and collecting_forms:
                form = FORM_LINE.match(line)
                if form:
                    for word in re.findall(r"[A-Z][A-Z'-]+", form.group(1)):
                        if word.lower() != key:
                            forms[word.lower()] = key
                    continue
                collecting_forms = False
            if not is_approved:
                rejected[key]["alternatives"].update(_alternatives(line))

    return {
        "approved": {k: sorted(v) for k, v in sorted(approved.items())},
        "forms": dict(sorted(forms.items())),
        "rejected": {
            k: {"pos": sorted(v["pos"]), "alternatives": sorted(v["alternatives"])}
            for k, v in sorted(rejected.items())
        },
    }


def _entry_key(word: str, phrase: str) -> str:
    """The lookup key of an entry: "prevent (from)" is "prevent from", not "prevent".

    When the parenthesis contains the headword, as in "case (in case of)", the
    parenthesis is the phrase. A single word in the text never matches a phrase key.
    """
    key = word.lower()
    for part in re.findall(r"\(([a-z .]+)\)", phrase):
        part = part.strip()
        key = part if key in part.split() else f"{key} {part}"
    return key


def _join_wrapped(lines: list[str]) -> list[str]:
    """Put a part of speech that wrapped onto the next line back after its headword."""
    out: list[str] = []
    skip = False
    for i, line in enumerate(lines):
        if skip:
            skip = False
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        head = WRAPPED_HEAD.match(line)
        pos = WRAPPED_POS.match(nxt)
        if head and pos and not HEADWORD.match(line):
            rest = (head.group(2) or "") + "  " + nxt[pos.end() :]
            out.append(f"{head.group(1)} ({pos.group(1)}){rest}")
            skip = True
            continue
        out.append(line)
    return out


def _alternatives(fragment: str) -> set[str]:
    return {f"{m.group(1)} ({m.group(2)})" for m in ALTERNATIVE.finditer(fragment)}


def extract(pdf: Path, out: Path) -> dict:
    if shutil.which("pdftotext") is None:
        raise SystemExit(
            "ste_vocab: pdftotext is not on PATH (Poppler, workstation/cli/poppler/)."
        )
    result = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    data = parse_dictionary(result.stdout)
    out.write_text(
        json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return data


# ---------------------------------------------------------------- glossary


@dataclass
class Glossary:
    allowed: set[str]
    rulings: dict[str, str]
    # Rulings limited to one use, such as "check (as verbs)" or "follow, for a rule".
    # The script cannot see the use, so it reports these as ambiguous.
    qualified: set[str] = field(default_factory=set)


def parse_glossary(text: str) -> Glossary:
    """Read the technical-verb, technical-noun, modifier and ruling tables."""
    allowed: set[str] = set()
    rulings: dict[str, str] = {}
    qualified: set[str] = set()
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].lower()
            continue
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        first = re.sub(r"[*`]", "", cells[0])
        if first.lower() in {"verb", "noun", "modifier", "do not use", "word type"}:
            continue
        if section.startswith(("technical verbs", "technical nouns", "modifiers")):
            words = [first]
            if section.startswith("modifiers") and len(cells) > 1:
                words.append(cells[1])
            for chunk in words:
                # A parenthesis explains the term. Its words are not glossary terms.
                chunk = re.sub(r"\([^)]*\)", "", chunk)
                for word in re.findall(r"[A-Za-z][A-Za-z'-]*", chunk):
                    allowed.add(word.lower())
        elif section.startswith("workbench rulings") and len(cells) > 1:
            limited = bool(re.search(r"\(|\b(for|as)\b", first))
            for part in first.split(","):
                word = re.sub(r"\(.*?\)|,? *(for|as) .*$", "", part).strip().lower()
                if word:
                    rulings[word] = cells[1]
                    if limited:
                        qualified.add(word)
    return Glossary(allowed, rulings, qualified)


# ---------------------------------------------------------------- tokens

FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.DOTALL)
FENCE = re.compile(r"^(```|~~~).*?^\1", re.DOTALL | re.MULTILINE)
INLINE_CODE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
URL = re.compile(r"https?://\S+")
WORD = re.compile(r"[A-Za-z][A-Za-z'-]*[A-Za-z]|[A-Za-z]")


def _blank(match: re.Match) -> str:
    return re.sub(r"[^\n]", " ", match.group(0))


def tokens(text: str):
    """Yield (line, column, word, sentence_start) for each prose word."""
    text = FRONTMATTER.sub(_blank, text)
    text = FENCE.sub(_blank, text)
    text = INLINE_CODE.sub(_blank, text)
    text = LINK.sub(
        lambda m: m.group(1) + " " * (len(m.group(0)) - len(m.group(1))), text
    )
    text = URL.sub(_blank, text)
    for number, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("|") and set(line.strip()) <= set("|-: "):
            continue
        previous_end = 0
        for match in WORD.finditer(line):
            before = line[previous_end : match.start()]
            stripped_prefix = line[: match.start()].strip(" |#>*-_0123456789.")
            sentence_start = (
                not stripped_prefix
                or bool(re.search(r"[.!?:]\W*$", before))
                or before.strip().endswith(("|", "—"))
            )
            previous_end = match.end()
            yield number, match.start() + 1, match.group(0), sentence_start


# ---------------------------------------------------------------- check


@dataclass
class Finding:
    line: int
    column: int
    word: str
    kind: str  # rejected | no-entry | ambiguous
    hint: str


def candidates(word: str) -> list[str]:
    """The word and the base forms that simple English inflection gives."""
    w = word.lower().strip("'")
    w = w.removesuffix("'s")
    out = [w]
    if w.endswith("ies"):
        out.append(w[:-3] + "y")
    if w.endswith("ied"):
        out.append(w[:-3] + "y")
    if w.endswith("es"):
        out.append(w[:-2])
    if w.endswith("s"):
        out.append(w[:-1])
    if w.endswith("ed"):
        out += [w[:-2], w[:-1]]
        if len(w) > 4 and w[-3] == w[-4]:
            out.append(w[:-3])
    if w.endswith("ing"):
        out += [w[:-3], w[:-3] + "e"]
        if len(w) > 5 and w[-4] == w[-5]:
            out.append(w[:-4])
    if w.endswith("ly"):
        out.append(w[:-2])
    return list(dict.fromkeys(out))


def classify(word: str, data: dict, glossary: Glossary) -> tuple[str, str] | None:
    """Return (kind, hint) for a word that is not clearly approved, else None."""
    approved, forms, rejected = data["approved"], data["forms"], data["rejected"]
    parts = (
        [word]
        if word.lower() in glossary.allowed or "-" not in word
        else word.split("-")
    )
    results = [
        _classify_one(p, approved, forms, rejected, glossary) for p in parts if p
    ]
    for result in results:
        if result is not None:
            return result
    return None


def _classify_one(word, approved, forms, rejected, glossary):
    base = word.lower()
    if base in glossary.rulings:
        kind = "ambiguous" if base in glossary.qualified else "rejected"
        return kind, f"workbench ruling: {glossary.rulings[base]}"
    # A comparative is a form only of an approved adjective: "user" is not "use" + "-er".
    for suffix, cuts in (("er", (2, 1)), ("est", (3, 2))):
        if base.endswith(suffix) and any(
            "adj" in approved.get(base[:-n], []) for n in cuts
        ):
            return None
    for cand in candidates(word):
        if cand in glossary.allowed:
            return None
        if cand in forms:
            return None
        if cand in approved:
            if cand in rejected:
                ok = "/".join(approved[cand])
                bad = "/".join(rejected[cand]["pos"])
                alts = ", ".join(rejected[cand]["alternatives"]) or "see the dictionary"
                return "ambiguous", f"approved as {ok}, rejected as {bad}: {alts}"
            return None
    for cand in candidates(word):
        if cand in rejected:
            alts = ", ".join(rejected[cand]["alternatives"]) or "see the dictionary"
            return "rejected", alts
    return "no-entry", "not in the dictionary or the glossary"


def check_text(text: str, data: dict, glossary: Glossary) -> list[Finding]:
    findings = []
    for line, column, word, sentence_start in tokens(text):
        if any(c.isupper() for c in word[1:]):
            continue  # an acronym or a product name, for example MCP or GitHub
        if word[0].isupper() and not sentence_start:
            continue  # a proper noun in mid-sentence
        if word.lower() in NUMBER_WORDS:
            continue  # numbers are technical nouns (Rule 1.5, category 9)
        result = classify(word, data, glossary)
        if result:
            findings.append(Finding(line, column, word, *result))
    return findings


# ---------------------------------------------------------------- cli


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ste_vocab",
        description="Check word choice against ASD-STE100 and the glossary.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_extract = sub.add_parser(
        "extract", help="build the word lists from your licensed PDF"
    )
    p_extract.add_argument("pdf", type=Path)
    p_extract.add_argument(
        "--out", type=Path, help="default: ste-dict.json beside the PDF"
    )

    p_check = sub.add_parser("check", help="check the word choice of markdown files")
    p_check.add_argument("files", nargs="+", type=Path)
    p_check.add_argument("--dict", type=Path, default=DEFAULT_DICT)
    p_check.add_argument("--glossary", type=Path, default=DEFAULT_GLOSSARY)
    p_check.add_argument(
        "--strict",
        action="store_true",
        help="also fail on ambiguous part-of-speech findings",
    )

    args = parser.parse_args(argv)

    if args.command == "extract":
        out = args.out or args.pdf.with_name("ste-dict.json")
        data = extract(args.pdf, out)
        print(
            f"ste_vocab: {len(data['approved'])} approved, {len(data['forms'])} forms, "
            f"{len(data['rejected'])} rejected -> {out}"
        )
        return 0

    if not args.dict.is_file():
        print(
            f"ste_vocab: no word lists at {args.dict}. Run: "
            "python3 skills/ste-vocab/scripts/ste_vocab.py extract <your licensed PDF>",
            file=sys.stderr,
        )
        return 2
    data = json.loads(args.dict.read_text(encoding="utf-8"))
    glossary = (
        parse_glossary(args.glossary.read_text(encoding="utf-8"))
        if args.glossary.is_file()
        else Glossary(set(), {})
    )

    failing = 0
    counts = {"rejected": 0, "no-entry": 0, "ambiguous": 0}
    for path in args.files:
        for f in check_text(path.read_text(encoding="utf-8"), data, glossary):
            counts[f.kind] += 1
            fails = f.kind != "ambiguous" or args.strict
            failing += fails
            print(f"{path}:{f.line}:{f.column} {f.kind}: {f.word} — {f.hint}")
    print(
        f"\n{counts['rejected']} rejected, {counts['no-entry']} no-entry, "
        f"{counts['ambiguous']} ambiguous ({'failing' if args.strict else 'advisory'})"
    )
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
