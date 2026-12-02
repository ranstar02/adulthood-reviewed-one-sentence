#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single-line product review of being an adult to /output/entry.txt.
Deterministic: the same sentence on every run.

The review must stay within the competition gate: at most 25 words and
at most 160 characters (single line, no links). The validation in
``validate`` enforces the word limit before anything is written.
"""
import os

SENTENCE = "One star: adulthood arrived with no manual, no refund, and a back that hurts from sleeping wrong."

MAX_WORDS = 25


def validate(sentence: str) -> None:
    """Raise if the review breaks the competition's word limit."""
    words = sentence.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"review has {len(words)} words, over the {MAX_WORDS}-word limit"
        )


def main() -> None:
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)

if __name__ == "__main__":
    main()
