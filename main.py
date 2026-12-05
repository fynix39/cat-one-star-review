#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single original one-star review, in the voice of a house cat,
of its owner's work-from-home setup, to /output/entry.txt.

The review is a fixed text: the program takes no input, makes no
network calls, and writes the same bytes on every run.
"""

import os

REVIEW = (
    "One star. He bought a standing desk, then stood on my keyboard "
    "all day. I have not been fed since Tuesday. The box was better."
)

# Sealed gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 130
# characters, not only white space. Refuse to write an invalid entry.
assert 1 <= len(REVIEW) <= 130, "review outside the 1-130 character gate"
assert REVIEW.strip(), "review must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
