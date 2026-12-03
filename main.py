"""Doomsday prediction entry: Valentine's breakup.

Writes a single one-line doomsday prediction to entry.txt.
The line is the entry itself: a funny, concrete prediction with a
specific date, a human-scale event, and a bureaucratic punchline.
"""

import os

PREDICTION = (
    "February 14, 2031: Earth breaks up with the Moon over text, "
    "and the tides file for custody of the oceans."
)

# --- Configuration -------------------------------------------------------
# Output location: the grader sets MAKEFUN_OUTPUT_DIR; otherwise we write
# to the conventional /output directory. The entry is exactly one line.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(path, text):
    """Write a single prediction line to path (UTF-8, trailing newline)."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_FILE, PREDICTION)


if __name__ == "__main__":
    main()
