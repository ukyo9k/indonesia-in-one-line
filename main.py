#!/usr/bin/env python3
"""Indonesia in One Line — entry for make.fun bounty
u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes a single 245-character line promoting Indonesia to the world
to /output/entry.txt. Stdlib only, no network, no secrets.
"""

import os

LINE = (
    "Sunrise over Bromo's smoking crater, a scooter ride past emerald "
    "rice terraces, then bare feet on black-sand beaches and nasi goreng "
    "from a street cart as the sun sinks into the Indian Ocean \u2014 "
    "Indonesia doesn't invite you, it dares you to leave."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
