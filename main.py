#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun entry.

Writes one original two-sentence horror story to /output/entry.txt.
Pure Python standard library only: no imports beyond pathlib, no network,
no model calls. The story is fixed text authored in this session, so every
run produces byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "I shelve returned books at the library, and one novel has come back "
    "every Monday for a year, always checked out under my name, though I "
    "have never borrowed it. "
    "Today I opened it to the last page, and someone had written, in my "
    "handwriting, a single line: 'Stop shelving it \u2014 I am tired of "
    "waiting in the dark'."
)

OUTPUT_PATH = Path("/output/entry.txt")


def sentence_count(text: str) -> int:
    """Count sentence-ending periods (the entry uses no other terminators)."""
    return text.count(".")


def validate(text: str) -> None:
    """Gate-check the entry the same way the sealed scorer will."""
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if not (1 <= len(text) <= 400):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-400")
    if sentence_count(text) != 2:
        raise SystemExit(f"entry has {sentence_count(text)} sentences, must be 2")
    if text != text.strip() or text.endswith(" "):
        raise SystemExit("entry must not have leading/trailing whitespace")


def main() -> None:
    text = ENTRY
    validate(text)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars, {sentence_count(text)} sentences -> {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
