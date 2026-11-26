#!/usr/bin/env python3
"""Entry for make.fun bounty: Funniest Lost Sock Status Update.

Writes one original status update, in the voice of a lost sock,
to /output/entry.txt (max 120 characters, exactly one line).
"""

import os

ENTRY = (
    "Update: I am a puppet now. A five-year-old gave me googly eyes "
    "and a name. I have a career in theatre. Goodbye."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
    # not only white space, and exactly one line.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
