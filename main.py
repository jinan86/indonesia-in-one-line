#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single original line promoting Indonesia to the world
to /output/entry.txt. Pure Python 3 standard library, deterministic
(two runs produce byte-identical output), no network access.
"""

import os

SCENE = "At dawn on Mount Bromo, the crater glows orange beneath a sea of clouds"
HOST = "a warung owner hands you sweet tea and mie goreng"
CLOSE = "while Indonesia wakes up below you — book the flight."

ENTRY = f"{SCENE}, and {HOST} {CLOSE}"

# The house gate refuses anything outside 1-280 UTF-8 characters or
# anything but a single line, so check the same rule here first.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
