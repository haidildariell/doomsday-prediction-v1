#!/usr/bin/env python3
"""Doomsday prediction v1: writes a single one-liner to /output/entry.txt."""

import os

LINE = "February 14, 2031: Earth breaks up with the Moon over text, and the tides file for custody of the oceans."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
