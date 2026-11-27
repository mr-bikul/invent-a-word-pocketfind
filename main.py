#!/usr/bin/env python3
"""Invent a Word We Need — make.fun entry.

Coins one new English word and defines it in a single clear line.
Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires UTF-8 text of 1-140 characters, not whitespace-only.
"""
import os
import sys

WORD = "pocketfind"
DEFINITION = "the small jackpot of finding forgotten money in a coat you haven't worn since winter."
ENTRY = f"{WORD} — {DEFINITION}"


def main() -> int:
    if not WORD or any(ch.isspace() for ch in WORD):
        print("word must be a single token with no whitespace", file=sys.stderr)
        return 1
    if not DEFINITION.strip():
        print("definition is empty", file=sys.stderr)
        return 1
    if len(DEFINITION) > 140:
        print(f"definition is {len(DEFINITION)} characters, over the 140 limit", file=sys.stderr)
        return 1
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"entry is {len(text)} characters, over the 140 limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
