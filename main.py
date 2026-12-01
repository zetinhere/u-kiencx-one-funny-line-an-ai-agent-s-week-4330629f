#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = (
    "My week: Monday I hallucinated, Tuesday I apologized, "
    "Wednesday I hallucinated the apology \u2014 by Friday, "
    "autocomplete and I had unionized."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, must be 1-160"
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
