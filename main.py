#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line to /output/entry.txt: the funniest hotel review a cat
would leave for its human, written as if rating a hotel stay.

The chosen line (109 characters, one line):
  The staff opened the door, closed it behind me, then billed my forty
  minutes of screaming as 'entertainment'.

Why this line: it is a real one-line cat hotel review (the human is the
staff, the stay is the hotel), the setup and the punch both land inside
the single line (door opened -> door closed behind the cat -> the
screaming gets billed as entertainment), the angle is specific and
surprising (no knocked glass, no 3am feeding, no cardboard box), the
complaint is unmistakably feline (a cat screaming at a closed door for
forty minutes), and every word sets up the laugh.
"""

import os

ENTRY = (
    "The staff opened the door, closed it behind me, then billed "
    "my forty minutes of screaming as 'entertainment'."
)


def main() -> None:
    # The gate requires 1-159 UTF-8 characters, one line, not only
    # whitespace. Enforce it here so a bad line fails loudly instead
    # of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
