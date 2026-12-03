#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun bounty entry.

Writes the tournament-winning two-sentence one-star review of planet
Earth, filed by a disappointed alien tourist, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The review is the champion of a 16-candidate internal pairwise
tournament judged against the published judge brief (see TOURNAMENT.md):
an alien tourist's POV, a visitor's fresh eyes on a hotel amenity, one
specific vivid grievance, deadpan understatement, and a verdict-style
close. 144 characters, 2 sentences, no exclamation marks — inside the
gate's 1–250 characters. Deterministic: same text every run.
"""

import os
import sys

ENTRY = (
    "The bathroom had two taps, one scalding and one freezing, and the "
    "locals call this a feature. One star; I have bathed in more "
    "forgiving nebulae."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
