#!/usr/bin/env python3
"""Last Words at 1 Percent — entry program.

Writes one phone's last words at 1% battery to /output/entry.txt.
Python 3, standard library only, deterministic, no network access.
"""

import os

ENTRY = "I held 1% for three hours just to watch you panic. Worth it. Goodbye."

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the file on disk is exactly the entry: one line, 1-200 chars.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match ENTRY"
    assert "\n" not in written and 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
