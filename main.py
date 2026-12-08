#!/usr/bin/env python3
"""The Office One-Liner — print the one-line entry.

The entry is a single sentence: the office printer only jams on urgent
documents, which is suspiciously middle-management behaviour.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def read_entry() -> str:
    """Return the entry line exactly as submitted.

    The entry lives in entry.txt next to this file, so the printed line is
    always the submitted line.
    """
    return ENTRY_FILE.read_text(encoding="utf-8").strip()


def main() -> None:
    print(read_entry())


if __name__ == "__main__":
    main()
