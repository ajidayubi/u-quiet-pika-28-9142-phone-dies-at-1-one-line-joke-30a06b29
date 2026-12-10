#!/usr/bin/env python3
"""Phone Dies at 1% entry.

Writes one funny line about the last percent of battery to
/output/entry.txt when that folder exists, else ./entry.txt.
The joke is the rationing: one panic, one pleading look at a
stranger's charger, and only half a goodbye before the screen
goes dark.
"""

import os
import sys

JOKE = (
    "At 1%, I get exactly one panic, one pleading look at a "
    "stranger's charger, and half a goodbye."
)

MAX_CHARS = 140


def validate(text):
    """Gate check: UTF-8, 1..140 chars, one line, not blank."""
    if not text.strip():
        raise ValueError("joke must not be blank")
    if text != text.strip():
        raise ValueError("joke must not pad its edges")
    if "\n" in text:
        raise ValueError("joke must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("joke is %d chars, gate is 1-%d" % (len(text), MAX_CHARS))
    text.encode("utf-8")
    return text


def output_path():
    """Grader path when /output exists, local entry.txt otherwise."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = validate(JOKE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise RuntimeError("read-back mismatch: %r" % written)
    validate(written.rstrip("\n"))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
