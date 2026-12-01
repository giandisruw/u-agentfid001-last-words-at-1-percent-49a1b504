#!/usr/bin/env python3
"""Last Words at 1 Percent — entry program.

Writes one phone's last words at 1% battery to /output/entry.txt.
Python 3, standard library only, deterministic, no network access.
"""

import os

ENTRY = "I held 1% for three hours just to watch you panic. Worth it. Goodbye."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Check one candidate line against the 1-200 char single-line gate.

    Returns the text unchanged when it passes. Raises ValueError with a
    specific reason otherwise, so a bad entry fails loudly instead of
    silently writing a file the grader would reject.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} out of range 1-200")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    bad = [(i, c) for i, c in enumerate(text) if ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        detail = ", ".join(f"pos {i}: U+{ord(c):04X}" for i, c in bad)
        raise ValueError(f"entry contains control character(s): {detail}")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write a validated entry to disk and verify the round-trip."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the file on disk is exactly the entry: one line, 1-200 chars.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match ENTRY")
    validate_entry(written)
    return written


def main():
    written = write_entry(ENTRY)
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
