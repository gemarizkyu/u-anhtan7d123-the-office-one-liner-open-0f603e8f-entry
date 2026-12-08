#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes one short joke about office life to /output/entry.txt.

The entry is a single fixed line: fully deterministic, no wall clock,
no randomness, no network, no input data — every run writes the same bytes.
"""

import os
import sys

# The joke: the only thing that ever arrives on time is the invite to the
# meeting about why nothing arrives on time. Office life, an earned
# recursive twist, no stock lines, tight, in a real coworker's voice.
# Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
JOKE = (
    "The only thing that ships on time around here is the meeting invite "
    "for the meeting about why nothing ships on time."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    text = JOKE.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
