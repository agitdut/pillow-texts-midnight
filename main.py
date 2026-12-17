#!/usr/bin/env python3
"""Write one midnight text from a pillow to /output/entry.txt."""

import os
from pathlib import Path

# The pillow has watched the whole routine: three alarms set with
# great optimism, then an hour of scrolling straight past midnight.
# Its only question is about who takes the blame at 6:01.
ENTRY = (
    "quick question: you set 3 alarms, scrolled past midnight, "
    "so why am I getting punched at 6:01."
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    # The gate counts characters in UTF-8 text; keep the line plain
    # ASCII so character and byte counts can never drift apart.
    text.encode("ascii")


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        if os.access(primary.parent, os.W_OK):
            return primary
    except OSError:
        pass
    fallback = Path("output/entry.txt")
    fallback.parent.mkdir(parents=True, exist_ok=True)
    return fallback


def main() -> None:
    validate(ENTRY)
    output_path().write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
