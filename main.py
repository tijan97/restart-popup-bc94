#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart popup line to /output/entry.txt.
"""
import os

LINE = (
    "Restart required to install updates. We'll close your 40 unsaved tabs, "
    "the report due in an hour, and the password you never wrote down. "
    "[Restart now] [Snooze \u2014 we'll ask again mid-sentence]"
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
