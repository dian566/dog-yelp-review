#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes one line (max 199 characters) to /output/entry.txt: a dog
reviewing its owner the way a diner reviews a restaurant -- the
rating, the complaint, and the reason it keeps coming back.

The joke: four stars, not five. The owner is emotionally leaky
(cries into the dog's neck after calls with his mother) and so
polite he apologizes to furniture he bumps into. The dog's terms
are clear: the couch is already the dog's, the last chicken nugget
is still up for negotiation -- and despite everything, the lease
gets renewed. That last line is the reason it stays.
"""

import os

ENTRY = (
    "★★★★☆ Four stars: he cries into my neck after calls with his mother, "
    "then apologizes to the vacuum he tripped over. The couch is mine, the "
    "last chicken nugget is negotiable. Renewing my lease."
)


MAX_LEN = 199  # gate: UTF-8 text of 1 to 199 characters, not only whitespace


def validate(entry):
    """Fail loudly before writing anything the gate would reject."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if "\t" in entry:
        raise ValueError("entry must not contain tab characters")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
