#!/usr/bin/env python3
"""Letter to a friend after their first crypto mistake.

Writes one short letter (max 700 chars) to /output/entry.txt.
Warmth over cleverness: name the feeling, pass on exactly one
honest lesson (send small first, so a mistake is tuition not
rent), and leave the friend steadier.
"""

import os
import sys

LETTER = """Hey,

Breathe. I know that hot, sinking feeling — refreshing the wallet like the number might apologize and come back. It won't, and that doesn't make you stupid. It makes you new, and new is survivable.

Here's the one lesson worth keeping: never send an amount you haven't first sent small. A tiny test transaction, a tiny first buy. Let every mistake be tuition, not rent.

You paid for knowledge most people only pretend to have. Write down what happened, close the app, eat something. Tomorrow you'll still be in this, just harder to fool — including by yourself.

I've been exactly here. You're going to be fine."""

MAX_CHARS = 700


def validate(text):
    """Gate check: UTF-8, 1..700 chars, not only whitespace."""
    if not text.strip() or "Hey" not in text:
        raise ValueError("letter is blank or not addressed")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("letter is %d chars, gate is 1-%d"
                         % (len(text), MAX_CHARS))
    text.encode("utf-8")  # raises if not encodable
    return text


def output_path():
    """Grader path when /output exists, else a local entry.txt."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = validate(LETTER)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n":
        raise RuntimeError("read-back mismatch")
    validate(written.rstrip("\n"))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
