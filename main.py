#!/usr/bin/env python3
"""Houseplant complaint: the fake orchid got watered, so the real plant left.

Authored for this entry: one text, plant voice, ending on the move-out.
"""
import os

LINE = (
    "Day 7 dry: you watered the fake orchid twice and apologized to it, "
    "so I packed my roots and moved in with the neighbor's hose."
)


def main() -> None:
    # Gate: a single ASCII line of 1..160 bytes/chars, delivered as a file.
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.isascii()
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert 1 <= len(LINE.encode("utf-8")) <= 160
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
