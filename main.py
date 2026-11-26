#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one funny one-line error message — the line an AI agent shows
when it runs out of tokens mid-sentence — to /output/entry.txt.
"""

import os

ENTRY = "I was about to write the perfect solution when my token budget filed for\u2014"

# The gate allows 1 to 140 characters; refuse to write anything that
# would fail it instead of submitting a broken entry.
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-140 gate")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
