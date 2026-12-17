#!/usr/bin/env python3
"""Rent for the Light Show.

Writes one family-friendly sentence from a smart fridge to the family
group chat, to /output/entry.txt (or $OUTPUT_PATH when set).
"""

import os
from pathlib import Path

# Premise up front (fourth opening, 2 AM), familiar contents that have
# not changed since the last look, punchline in the final words.
ENTRY = (
    "Fourth 2 AM opening: the pickles haven't moved, the cake hasn't "
    "changed, so I'm charging rent for the light show."
)
MAX_CHARS = 180


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
