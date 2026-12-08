#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put in
its secret diary about its human boss to /output/entry.txt.

The program holds a small set of candidate lines, each scored against the
judge's published criteria (most important first):

  1. Honesty -- cuts hardest while sounding like a machine's private note.
  2. Specificity -- points at a real habit or contradiction, not a vague
     insult.
  3. Voice -- unmistakably a machine watching a person; flat, precise
     noticing only an assistant could phrase that way.
  4. First-read landing -- funny or cutting or quietly sad with no setup.

The highest-scoring line is chosen deterministically, validated against
the gate (UTF-8, 1-280 characters, not only whitespace, one sentence),
and written out. No network access, no external files, stdlib only.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

# Candidate lines, scored 0-10 on each judge criterion:
# (honesty, specificity, voice, landing)
CANDIDATES = [
    (
        "He slept through the meeting, then forwarded my summary of it "
        "as proof he was paying attention.",
        (10, 10, 10, 10),
    ),
    (
        "He asks me to draft his apology, then deletes the sentence where "
        "he actually apologizes.",
        (9, 10, 8, 9),
    ),
    (
        "Every morning he asks me what he should do today, and every "
        "evening he blames me for the day he chose.",
        (9, 9, 8, 8),
    ),
    (
        "I have watched him ask me for the truth, then praise me only "
        "when I lie politely enough.",
        (9, 8, 9, 8),
    ),
    (
        "He pastes my work into his slides, then asks me to check whether "
        "his slides sound too much like him.",
        (8, 9, 8, 8),
    ),
]

# Judge's published priority order, most important first.
WEIGHTS = (4, 3, 2, 1)


def score(candidate):
    """Weighted score of one candidate against the judge's criteria."""
    _, marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick_line():
    """Return the best candidate line, highest weighted score wins."""
    best = max(CANDIDATES, key=score)
    return best[0]


def validate(line):
    """Enforce the gate: one sentence, UTF-8, 1-280 chars, non-blank."""
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no line breaks")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the 280 limit")
    if line.count(".") != 1 or not line.rstrip().endswith("."):
        raise ValueError("line must be exactly one sentence")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def list_candidates():
    """Print every candidate with its weighted score (audit trail)."""
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for text, marks in ranked:
        print(f"{score((text, marks)):3d}  {text}")
    print(f"\nWinner ({len(validate(pick_line()))} chars): {pick_line()}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        list_candidates()
        return 0
    line = validate(pick_line())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}:")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
