#!/usr/bin/env python3
"""Late Again: write one excuse for arriving late.

Deterministic and offline. The line is printed to stdout and written to
/output/entry.txt, overridable with the ENTRY_OUTPUT environment variable.
The program always exits 0, even when the output file cannot be written.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late: I silenced my phone to get ready faster, then spent "
    "twenty minutes searching for it by calling it with itself."
)
MAX_CHARS = 140


def main() -> int:
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= MAX_CHARS:
        text = text[:MAX_CHARS].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError:
        pass
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
