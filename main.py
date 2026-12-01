#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

Writes a single sales pitch to /output/entry.txt.
Stdlib only, no network.
"""

import os

LINE = (
    "Last cube of ten-thousand-year-old vintage ice - aged like fine wine, "
    "matches your tuxedo, and the glacier that made it has retired."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
