#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes the chosen voicemail greeting, exactly as recorded by the cat,
to /output/entry.txt and prints it.
"""

import os

GREETING = (
    "You've reached the cat. I watched your call ring out, "
    "and I chose to ignore it. Leave a message \u2014 I'll ignore that too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(GREETING)
    print(GREETING)


if __name__ == "__main__":
    main()
