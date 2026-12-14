#!/usr/bin/env python3
"""Write one tiny invented holiday to the entry file.

The holiday is a houseplant parade: a small, warm ritual anyone with a
plant on a windowsill can actually do today, no props or planning needed.
"""

import os
import re
import sys

# A name plus one celebration line, kept well inside the 140-character gate.
HOLIDAY = (
    "Houseplant Parade Day: carry your smallest plant on one slow lap "
    "of home, humming, so it finally sees where it lives."
)

MAX_CHARS = 140
# Sentence-ending punctuation only counts when followed by space or end,
# so a colon in the name or a decimal point can never look like a period.
SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def check(text):
    """Raise ValueError unless text is one valid single-sentence line."""
    if not text.strip():
        raise ValueError("holiday text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("holiday text must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"holiday is {len(text)} chars, gate is 1-{MAX_CHARS}")
    sentences = SENTENCE_END.findall(text)
    if len(sentences) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(sentences)}")
    if text != text.strip():
        raise ValueError("holiday text must not have leading or trailing space")
    name, sep, celebration = text.partition(":")
    if not sep or not name.strip():
        raise ValueError("holiday needs a name before the celebration line")
    if not celebration.strip().rstrip(".!?"):
        raise ValueError("holiday needs a celebration line after the name")


def output_path():
    """MAKEFUN_OUTPUT_DIR wins locally; the grader reads /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check(HOLIDAY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(HOLIDAY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != HOLIDAY:
        raise ValueError("read-back does not match the holiday text")
    check(written)
    print(HOLIDAY)
    print(f"({len(HOLIDAY)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
