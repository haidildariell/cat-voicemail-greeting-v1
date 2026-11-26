#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes a one-line voicemail greeting recorded by a cat to
/output/entry.txt, then prints the line and its character count.
No dependencies; Python 3.13 standard library only.
"""

import os

GREETING = "Hi, it's Momo."
MISHAP = "I knocked the phone off the counter, so talk fast."
CLOSING = "I'll be asleep in the box till you bring snacks."

ENTRY = " ".join([GREETING, MISHAP, CLOSING])

MAX_CHARS = 120

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
