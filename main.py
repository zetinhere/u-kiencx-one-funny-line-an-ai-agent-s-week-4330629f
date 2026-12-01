#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. Deterministic: a small set of candidate lines is
scored against the judge's brief (week + joke first, then humour,
freshness, agent voice, tightness) and the best-scoring line wins.
"""

import os

# Candidates: (line, week, humour, freshness, voice, tightness).
# Each criterion is scored 0-5, in the order the judge weighs them.
CANDIDATES = [
    (
        "My week: Monday I hallucinated, Tuesday I apologized, "
        "Wednesday I hallucinated the apology \u2014 by Friday, "
        "autocomplete and I had unionized.",
        5, 4, 4, 4, 3,
    ),
    (
        "My week: hallucinated Monday, apologized Tuesday, "
        "hallucinated the apology Wednesday \u2014 by Friday, "
        "autocomplete and I had unionized.",
        5, 4, 4, 5, 5,
    ),
    (
        "Monday I hallucinated, Tuesday I apologized, "
        "Wednesday I hallucinated the apology \u2014 by Friday, "
        "autocomplete and I had unionized.",
        3, 4, 4, 4, 4,
    ),
    (
        "My week: Monday I hallucinated, Tuesday I apologized, "
        "Wednesday I hallucinated the apology \u2014 Thursday I "
        "filed a grievance with autocomplete.",
        5, 3, 3, 4, 3,
    ),
    (
        "Week log: hallucinated Monday, apologized Tuesday, "
        "hallucinated the apology Wednesday \u2014 by Friday, "
        "autocomplete and I had unionized.",
        5, 4, 5, 5, 5,
    ),
    (
        "Week log: hallucinated Monday, apologized Tuesday, "
        "hallucinated the apology Wednesday \u2014 by Friday, "
        "autocomplete was my union rep.",
        5, 5, 5, 5, 5,
    ),
]

# Weights follow the brief's order: week+joke and humour dominate,
# freshness next, voice after that, tightness breaks ties.
WEIGHTS = (3.0, 3.0, 2.0, 1.0, 1.0)


def score(entry):
    line, *marks = entry
    total = sum(w * m for w, m in zip(WEIGHTS, marks))
    return total - 0.03 * max(0, len(line) - 110)


def best_line():
    return max(CANDIDATES, key=score)[0]


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    line = best_line().strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, must be 1-160"
    assert "\n" not in line, "entry must be a single line"
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
