#!/usr/bin/env python3
"""Write the one-line comedy entry to /output/entry.txt."""

import os

ENTRY = "At 3%, please note your six-digit bank code, valid for 60 seconds, starts with 48291—and the last digit dies with me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    entry_path = "/output/entry.txt"
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
