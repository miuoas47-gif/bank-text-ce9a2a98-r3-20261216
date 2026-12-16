#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner — make.fun bounty entry.

Writes exactly one line (the text your bank sends you at 2 a.m.)
to entry.txt in the output directory.
"""

import os
import sys

LINE = (
    "2:07 AM ALERT: Your $3.42 balance triggered our $2.99 low-balance fee. "
    "You're now $0.43 rich. Sleep tight!"
)


def output_dir() -> str:
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> int:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
