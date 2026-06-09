#!/usr/bin/env python3
"""Generate the Ugaritic Keyman lexical-model TSV from DULAT and UDB."""

from __future__ import annotations

import argparse
import collections
import json
import re
import sqlite3
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path


DEFAULT_DULAT_DB = Path("/Users/alexandersosnovschenko/projects/dulat/app/data/dulat_cache.sqlite")
DEFAULT_UDB_DB = Path("/Users/alexandersosnovschenko/projects/dulat/app/udb/udb_cache.sqlite")
DEFAULT_CONCORDANCE_JSON = Path("/Users/alexandersosnovschenko/projects/dulat/app/udb/concordance.json")
DEFAULT_OUTPUT = Path("source/dulat_wordlist.tsv")

ROOT_OR_FRAGMENT_MARKERS = set("/()[]{}<>‹›?=!…—•|-*¨0123456789")
WORD_RE = re.compile(r"^[^\s\t\r\n.,:;!?/()[\]{}<>]+$")
DULAT_TO_UDB = str.maketrans(
    {
        "ả": "a",
        "ỉ": "i",
        "ủ": "u",
        "Ả": "A",
        "Ỉ": "I",
        "Ủ": "U",
        "ʔ": "ʾ",
        "ʕ": "ʿ",
        "ˀ": "ʾ",
        "ˁ": "ʿ",
    }
)
UDB_TO_DULAT = str.maketrans(
    {
        "a": "ả",
        "i": "ỉ",
        "u": "ủ",
        "A": "Ả",
        "I": "Ỉ",
        "U": "Ủ",
        "ʾ": "ʔ",
        "ʿ": "ʕ",
    }
)
CUNEIFORM_TO_DULAT = {
    "𐎀": "ả",
    "𐎁": "b",
    "𐎂": "g",
    "𐎃": "ḫ",
    "𐎄": "d",
    "𐎅": "h",
    "𐎆": "w",
    "𐎇": "z",
    "𐎈": "ḥ",
    "𐎉": "ṭ",
    "𐎊": "y",
    "𐎋": "k",
    "𐎌": "š",
    "𐎍": "l",
    "𐎎": "m",
    "𐎏": "ḏ",
    "𐎐": "n",
    "𐎑": "ẓ",
    "𐎒": "s",
    "𐎓": "ʕ",
    "𐎔": "p",
    "𐎕": "ṣ",
    "𐎖": "q",
    "𐎗": "r",
    "𐎘": "ṯ",
    "𐎙": "ġ",
    "𐎚": "t",
    "𐎛": "ỉ",
    "𐎜": "ủ",
    "𐎝": "ś",
    "𐎟": ".",
}
DULAT_TO_CUNEIFORM = {value: key for key, value in CUNEIFORM_TO_DULAT.items()}
DULAT_TO_CUNEIFORM.update({"ʔ": "𐎀", "ʾ": "𐎀"})


@dataclass
class Candidate:
    word: str
    normalized: str
    sources: set[str] = field(default_factory=set)
    entry_ids: set[int] = field(default_factory=set)
    cuneiform: set[str] = field(default_factory=set)


@dataclass
class Row:
    word: str
    count: int = 0
    comments: set[str] = field(default_factory=set)


def nfc(value: str) -> str:
    return unicodedata.normalize("NFC", value.strip())


def udb_variant(value: str) -> str:
    return nfc(value.translate(DULAT_TO_UDB))


def dulat_variant(value: str) -> str:
    return nfc(value.translate(UDB_TO_DULAT))


def cuneiform_variant(value: str) -> str | None:
    dulat = dulat_variant(value)
    signs: list[str] = []
    for char in dulat:
        if unicodedata.category(char) == "Mn":
            signs.append(char)
            continue
        sign = DULAT_TO_CUNEIFORM.get(char)
        if sign is None:
            return None
        signs.append(sign)
    return "".join(signs)


def concordance_key(value: str) -> str:
    decomposed = unicodedata.normalize("NFD", udb_variant(value))
    stripped = "".join(ch for ch in decomposed if ch != "\u0309")
    return unicodedata.normalize("NFC", stripped.lower())


def is_clean_word(value: str) -> bool:
    if not value:
        return False
    if value == ".":
        return True
    if any(marker in value for marker in ROOT_OR_FRAGMENT_MARKERS):
        return False
    if not WORD_RE.match(value):
        return False
    return any(ch.isalpha() or unicodedata.category(ch).startswith("L") for ch in value)


def clean_editorial_form(value: str) -> str:
    return nfc(value.replace("!", ""))


def is_cuneiform_text(value: str) -> bool:
    return bool(value) and all(
        "\U00010380" <= char <= "\U0001039f" or unicodedata.category(char) == "Mn"
        for char in value
    )


def load_frequencies(udb_db: Path, concordance_json: Path) -> dict[str, int]:
    frequencies: dict[str, int] = {}
    if udb_db.exists():
        with sqlite3.connect(udb_db) as conn:
            for word, data in conn.execute("select word, data from concordance"):
                count = 0
                if data:
                    try:
                        count = int(json.loads(data).get("occurrences_count") or 0)
                    except (TypeError, ValueError, json.JSONDecodeError):
                        count = 0
                frequencies[concordance_key(word)] = max(frequencies.get(concordance_key(word), 0), count)
        return frequencies

    with concordance_json.open(encoding="utf-8") as handle:
        for item in json.load(handle):
            word = item.get("word")
            if word:
                frequencies[concordance_key(word)] = max(
                    frequencies.get(concordance_key(word), 0),
                    int(item.get("occurrences_count") or 0),
                )
    return frequencies


def load_udb_words(udb_db: Path, concordance_json: Path) -> dict[str, int]:
    words: dict[str, int] = {}
    if udb_db.exists():
        with sqlite3.connect(udb_db) as conn:
            for word, data in conn.execute("select word, data from concordance"):
                count = 0
                if data:
                    try:
                        count = int(json.loads(data).get("occurrences_count") or 0)
                    except (TypeError, ValueError, json.JSONDecodeError):
                        count = 0
                word = nfc(word)
                if is_clean_word(word):
                    words[word] = max(words.get(word, 0), count)
        return words

    with concordance_json.open(encoding="utf-8") as handle:
        for item in json.load(handle):
            word = nfc(item.get("word") or "")
            if is_clean_word(word):
                words[word] = max(words.get(word, 0), int(item.get("occurrences_count") or 0))
    return words


def add_candidate(
    candidates: dict[str, Candidate],
    word: str | None,
    source: str,
    entry_id: int | None = None,
    cuneiform: str | None = None,
    clean_editorial: bool = False,
) -> None:
    if word is None:
        return
    word = nfc(word)
    if clean_editorial:
        word = clean_editorial_form(word)
    if not is_clean_word(word):
        return
    normalized = concordance_key(word)
    candidate = candidates.setdefault(word, Candidate(word=word, normalized=normalized))
    candidate.sources.add(source)
    if entry_id is not None:
        candidate.entry_ids.add(entry_id)
    if cuneiform:
        cuneiform = nfc(cuneiform)
        if cuneiform:
            candidate.cuneiform.add(cuneiform)


def load_candidates(dulat_db: Path) -> dict[str, Candidate]:
    candidates: dict[str, Candidate] = {}
    lemma_cuneiform: dict[tuple[int, str], set[str]] = collections.defaultdict(set)
    entry_cuneiform: dict[int, set[str]] = collections.defaultdict(set)

    with sqlite3.connect(dulat_db) as conn:
        for entry_id, translit, ug in conn.execute(
            "select entry_id, translit, ug from lemmas where translit is not null"
        ):
            add_candidate(candidates, translit, "lemma", entry_id, ug)
            if translit and ug:
                key = (entry_id, concordance_key(translit))
                lemma_cuneiform[key].add(nfc(ug))
                entry_cuneiform[entry_id].add(nfc(ug))

        lemma_forms_by_entry: dict[int, list[str]] = collections.defaultdict(list)
        for entry_id, kind, value in conn.execute(
            "select entry_id, kind, value from lemma_forms where value is not null"
        ):
            if kind == "translit":
                lemma_forms_by_entry[entry_id].append(value)
                add_candidate(candidates, value, "lemma_form", entry_id)
            elif kind == "ug":
                entry_cuneiform[entry_id].add(nfc(value))

        for entry_id, values in lemma_forms_by_entry.items():
            for value in values:
                key = concordance_key(value)
                candidate = candidates.get(nfc(value))
                if candidate:
                    candidate.cuneiform.update(lemma_cuneiform.get((entry_id, key), set()))
                    if not candidate.cuneiform:
                        candidate.cuneiform.update(entry_cuneiform.get(entry_id, set()))

        for entry_id, text in conn.execute("select entry_id, text from forms where text is not null"):
            add_candidate(candidates, text, "form", entry_id, clean_editorial=True)
            candidate = candidates.get(clean_editorial_form(text))
            if candidate:
                candidate.cuneiform.update(lemma_cuneiform.get((entry_id, candidate.normalized), set()))

        for entry_id, lemma in conn.execute("select entry_id, lemma from entries where lemma is not null"):
            add_candidate(candidates, lemma, "entry", entry_id)

    return candidates


def load_attestation_counts(dulat_db: Path) -> dict[int, int]:
    counts: dict[int, int] = {}
    with sqlite3.connect(dulat_db) as conn:
        for entry_id, count in conn.execute(
            "select entry_id, count(*) from attestations group by entry_id"
        ):
            counts[entry_id] = count
    return counts


def add_row(rows: dict[str, Row], word: str, count: int, comment: str) -> None:
    row = rows.setdefault(word, Row(word=word))
    row.count = max(row.count, count)
    row.comments.add(comment)


def write_wordlist(
    candidates: dict[str, Candidate],
    frequencies: dict[str, int],
    attestation_counts: dict[int, int],
    output: Path,
) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    rows: dict[str, Row] = {}
    for candidate in candidates.values():
        count = frequencies.get(candidate.normalized, 0)
        if count <= 0:
            count = sum(attestation_counts.get(entry_id, 0) for entry_id in candidate.entry_ids)
        if count <= 0:
            count = 1

        generated_cuneiform = cuneiform_variant(candidate.word)
        valid_cuneiforms = {cuneiform for cuneiform in candidate.cuneiform if is_cuneiform_text(cuneiform)}
        if generated_cuneiform:
            valid_cuneiforms.add(generated_cuneiform)
        if not valid_cuneiforms:
            continue

        comment_parts = [
            f"norm={candidate.normalized}",
            "sources=" + ",".join(sorted(candidate.sources)),
        ]
        if valid_cuneiforms:
            comment_parts.append("ug=" + ",".join(sorted(valid_cuneiforms)))
        if candidate.entry_ids:
            entry_ids = ",".join(str(entry_id) for entry_id in sorted(candidate.entry_ids))
            comment_parts.append("entries=" + entry_ids)
        comment = "; ".join(comment_parts)
        add_row(rows, candidate.word, count, comment)

        variant = udb_variant(candidate.word)
        if variant != candidate.word and is_clean_word(variant):
            add_row(rows, variant, count, "variant=udb; " + comment)

        variant = dulat_variant(candidate.word)
        if variant != candidate.word and is_clean_word(variant):
            add_row(rows, variant, count, "variant=dulat; " + comment)

        for cuneiform in valid_cuneiforms:
            add_row(rows, cuneiform, count, f"variant=cuneiform; translit={candidate.word}; " + comment)

    sorted_rows = sorted(rows.values(), key=lambda row: (-row.count, row.word))
    with output.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Ugaritic wordlist generated from DULAT with UDB concordance counts.\n")
        handle.write("# Includes DULAT transliteration, UDB-style transliteration, UDB-only words, and cuneiform variants.\n")
        handle.write("# Columns: word<TAB>count<TAB>comment\n")
        for row in sorted_rows:
            comment = " | ".join(sorted(row.comments))
            handle.write(f"{row.word}\t{row.count}\t{comment}\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dulat-db", type=Path, default=DEFAULT_DULAT_DB)
    parser.add_argument("--udb-db", type=Path, default=DEFAULT_UDB_DB)
    parser.add_argument("--concordance-json", type=Path, default=DEFAULT_CONCORDANCE_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    candidates = load_candidates(args.dulat_db)
    frequencies = load_frequencies(args.udb_db, args.concordance_json)
    attestation_counts = load_attestation_counts(args.dulat_db)
    for word, count in load_udb_words(args.udb_db, args.concordance_json).items():
        add_candidate(candidates, word, "udb_concordance")
        frequencies[concordance_key(word)] = max(frequencies.get(concordance_key(word), 0), count)
    write_wordlist(candidates, frequencies, attestation_counts, args.output)

    matched = sum(1 for candidate in candidates.values() if frequencies.get(candidate.normalized, 0) > 0)
    rows = sum(1 for line in args.output.read_text(encoding="utf-8").splitlines() if line and not line.startswith("#"))
    print(f"wrote {len(candidates)} entries to {args.output}")
    print(f"generated {rows} suggestion rows")
    print(f"matched {matched} entries to UDB concordance counts")


if __name__ == "__main__":
    main()
