#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single-line product review of being an adult to /output/entry.txt.
Deterministic: the same sentence on every run.
"""
import os

SENTENCE = "One star: adulthood arrived with no manual, no refund, and a back that hurts from sleeping wrong."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)

if __name__ == "__main__":
    main()
