#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single original line promoting Indonesia to the world
to /output/entry.txt. Pure Python 3 standard library, deterministic
(two runs produce byte-identical output), no network access.
"""

import os

ENTRY = (
    "At dawn on Mount Bromo, the crater glows orange beneath a sea of "
    "clouds, and a warung owner hands you sweet tea and mie goreng while "
    "Indonesia wakes up below you \u2014 book the flight."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
