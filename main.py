#!/usr/bin/env python3
"""Write the one-line excuse for calling in sick to /output/entry.txt.

Stdlib only. The excuse must be exactly one line: non-empty, at most
160 characters, and free of newline or carriage-return characters.
"""

import sys
from pathlib import Path

EXCUSE = "I woke up feeling fine, then I remembered I have a job, and now I have a fever."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    line = EXCUSE
    if not line:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(line) > 160:
        print(f"error: excuse is {len(line)} chars, over the 160-char limit", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: excuse must not start or end with whitespace", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
