#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes the chosen voicemail greeting, exactly as recorded by the cat,
to /output/entry.txt and prints it.
"""

import os

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"

GREETING = (
    "You've reached the cat. I watched your call ring out, "
    "and I chose to ignore it. Leave a message \u2014 I'll ignore that too."
)


def validate(greeting: str) -> None:
    """Check the assembled greeting fits the competition rules."""
    if len(greeting) > MAX_CHARS:
        raise SystemExit(
            f"greeting is {len(greeting)} characters, over the {MAX_CHARS}-char limit"
        )
    if "\n" in greeting or "\r" in greeting:
        raise SystemExit("greeting must be a single line, no line breaks")



def main() -> None:
    validate(GREETING)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(GREETING)
    print(GREETING)


if __name__ == "__main__":
    main()
