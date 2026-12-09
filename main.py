#!/usr/bin/env python3
"""Build the make.fun entry for 'How to Make Madam Moiselle Perfume'.

Writes a short DIY perfume recipe to /output/entry.txt.
Python standard library only; fully deterministic.
"""

import os

ENTRY = (
    "DIY Madam Moiselle: 15ml alcohol. "
    "Top 3 orange, 2 mandarin, 2 bergamot, 1 orange blossom. "
    "Heart 2 Turkish rose, 2 jasmine, ylang ylang, mimosa. "
    "Base 2 patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4 wks dark, shake daily, filter. "
    "Patch-test; never neat oils."
)

OUTPUT_PATH = "/output/entry.txt"

# All 14 public notes of Madam Moiselle — verified present before writing.
NOTES = (
    "orange",
    "mandarin",
    "bergamot",
    "orange blossom",
    "Turkish rose",
    "jasmine",
    "ylang ylang",
    "mimosa",
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    for note in NOTES:
        assert note in ENTRY, f"missing note: {note}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match ENTRY"
    print("Madam Moiselle perfume recipe entry")
    print(f"Wrote {OUTPUT_PATH}: {len(ENTRY)} characters, no trailing newline")


if __name__ == "__main__":
    main()
