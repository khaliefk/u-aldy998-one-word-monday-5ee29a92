#!/usr/bin/env python3
"""One Word Monday: what is my Monday, in exactly one word.

Monday is re-entry. The weekend lets you drift weightless, and Monday
is the burn of coming back down into gravity, alarms, and work.
"""

import os

ENTRY = "re-entry"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 16 characters,
    # a single word, not only whitespace.
    assert 1 <= len(ENTRY) <= 16, f"entry is {len(ENTRY)} chars, outside the 1-16 gate"
    assert ENTRY.strip() == ENTRY and " " not in ENTRY, "entry must be a single word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
