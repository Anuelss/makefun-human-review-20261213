#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

Pure Python standard library only; no arguments, no input, no network.
The review is a single sentence of 25 words or fewer, closing with a
star rating, inside the 180-character gate.
"""

import os

REVIEW = (
    "Stunning graphics, but the battery dies by 3pm, it cries at "
    "adverts, and every update breaks the knees slightly more: "
    "★★☆☆☆."
)

OUTPUT_PATH = "/output/entry.txt"


def verify_written() -> None:
    """Read the entry back and check it against the published gate."""
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read().strip()
    assert written == REVIEW, "entry.txt does not match the review"
    assert 1 <= len(written) <= 180, "entry.txt outside 1-180 characters"
    assert len(written.split()) <= 25, "review is over 25 words"
    assert "★" in written, "review is missing its star rating"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    verify_written()


if __name__ == "__main__":
    main()
