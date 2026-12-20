"""One Line: The Funniest Excuse for Calling in Sick — make.fun entry.

Writes one line to /output/entry.txt: the funniest one-line excuse for
calling in sick to work. Stdlib only, no network, deterministic.

Why this line: it is a real excuse (a fever) with a joke built into the
cause — the fever arrives the moment the job is remembered. Universal,
one reading, punchline lands on the last five words.
"""

import os
import sys

MAX_CHARS = 160

ENTRY = (
    "I woke up feeling fine, then I remembered I have a job, "
    "and now I have a fever."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
