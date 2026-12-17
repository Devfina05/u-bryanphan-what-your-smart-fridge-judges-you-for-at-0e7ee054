#!/usr/bin/env python3
"""Rent for the Light Show — entry program. Writes the entry text to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = "Fourth 2 AM opening: the pickles haven't moved, the cake is still cake, and I'm now charging rent for the light show."
MAX_CHARS = 180

def main():
    assert ENTRY.strip() and len(ENTRY) <= MAX_CHARS
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out}")

if __name__ == "__main__":
    main()
