#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse for Missing a Meeting".

Writes one fixed English sentence (at most 20 words, 1-150 characters)
to the path named by the ENTRY_OUTPUT environment variable, defaulting
to /output/entry.txt, then reads it back and verifies it.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry, boss, my reminder came so early I forgot "
    "the meeting ahead of schedule."
)

MAX_WORDS = 20
MIN_CHARS = 1
MAX_CHARS = 150


def check(text: str) -> None:
    """Raise ValueError unless text is one sentence within the limits."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have leading, trailing, or double spaces")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in a period")


def main() -> int:
    check(LINE)

    target = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8").strip()
    if written != LINE:
        raise RuntimeError(f"read-back mismatch: {written!r} != {LINE!r}")
    check(written)

    print(f"wrote {target}: {len(written.split())} words, {len(written)} characters")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
