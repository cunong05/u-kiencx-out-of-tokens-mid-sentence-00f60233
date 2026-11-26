#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one funny one-line error message — the line an AI agent shows
when it runs out of tokens mid-sentence — to /output/entry.txt.
"""

ENTRY = "I was about to write the perfect solution when my token budget filed for\u2014"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
