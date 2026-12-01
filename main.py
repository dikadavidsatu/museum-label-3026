#!/usr/bin/env python3
"""Museum label from 3026 for a 2026 TV remote control.

Writes one sentence of museum copy to /output/entry.txt, the kind a
year-3026 gallery would print beside an ordinary 2026 household object.
"""

import os

OUT_FILE = os.path.join("/output", "entry.txt")

ENTRY = (
    "Remote control, 2026: a black slab of numbered rubber buttons with "
    "which a household commanded its television from the sofa, its "
    "favourite keys worn blank, its batteries changed twice a year, and "
    "its loss between the cushions mourned as a household emergency."
)


def check_entry():
    """The placard must be exactly one non-empty sentence of museum copy."""
    if not ENTRY or not ENTRY.endswith("."):
        raise ValueError("museum label must be one complete sentence")


def main():
    check_entry()
    os.makedirs(os.path.dirname(OUT_FILE), exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUT_FILE}")


if __name__ == "__main__":
    main()
