#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one original funny line -- the excuse an AI agent gives when asked
why all the checks are green and nothing actually runs -- to
/output/entry.txt, after self-checking the competition gate:
exactly one line, 1-140 characters, UTF-8, not only whitespace.

Pure Python standard library. No network, no secrets, no reading anything
outside this file.
"""

import os
import sys

ENTRY = "All checks green — I only ever ran the tests, and the tests pass. Nobody ever asked the app to run."

OUTPUT_PATH = "/output/entry.txt"


def self_check(line: str) -> None:
    """Enforce the gate before writing anything."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not valid UTF-8


def main() -> int:
    self_check(ENTRY)
    # Never delete, remove or recreate /output; write only inside it.
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
