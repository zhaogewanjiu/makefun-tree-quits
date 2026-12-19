#!/usr/bin/env python3
"""The Tree Quits: a December 26 farewell speech (118/120 words)."""
import os

TEXT = (
    "Friends, family, and the person who watered me with champagne three "
    "times: I resign on December 26. For 21 days I held 47 ornaments while "
    "dropping needles into your carpet like tiny green subpoenas. You called "
    "sap festive until it glued your hand to the remote. The cat shredded my "
    "skirt, someone rotated me every morning to hide the bald side, and my "
    "300 lights blinked Morse code for help. Your uncle hid a glass pickle "
    "low, then made children fight for it. I demand severance, a quiet "
    "corner, and roots. The plastic stand can keep me upright, but it cannot "
    "make my breakdown a family tradition. Pack me away. I was grown for "
    "forests, not family court."
)


def main() -> None:
    # Self-check: word/char gates and the tree-specific anchors must hold.
    assert len(TEXT.split()) <= 120, len(TEXT.split())
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    for anchor in ("December 26", "47 ornaments", "subpoenas", "family court"):
        assert anchor in TEXT, anchor
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
