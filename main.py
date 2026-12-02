#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — Round 2 entry.

The GPS quits mid-drive and hands navigation over to a local.
One line, spoken by the GPS itself: flat, a little passive-aggressive.
Deterministic, no network, no file reads outside this repo.
"""

import os

ENTRY = "I'm on break. Ask the guy at the corner, he actually lives here, and frankly he's better at this than I am."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
