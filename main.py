#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe this codebase gives off.

Pure stdlib. Writes the line to /output/entry.txt and chmods it 0644.
"""

import os

LINE = (
    "My codebase is a single Python file that chmods itself 0644 like it "
    "is dressing for a job interview, all to write this one sentence to "
    "/output/entry.txt."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
