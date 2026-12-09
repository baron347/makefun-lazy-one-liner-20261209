#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single original one-liner about laziness to /output/entry.txt.
Fully deterministic: no randomness, no clock, no network, no model call.
"""

import os
import sys

JOKE = "My to-do list and I broke up — irreconcilable differences: it wanted to be done, I wanted to stay horizontal."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = JOKE.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of range 1-200", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
