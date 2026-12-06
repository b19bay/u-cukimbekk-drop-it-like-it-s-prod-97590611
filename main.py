"""Drop It Like It's Prod — make.fun entry program.

Writes the competition entry to entry.txt in MAKEFUN_OUTPUT_DIR.
The entry is one line of at most 280 characters.
"""

import os
import sys

ENTRY = "I dropped the production database at 02:47, restored it from a backup dated last Tuesday, and the 41,000 orders placed since are now a mystery we will solve together, in court."
MIN_CHARS = 1
MAX_CHARS = 280


def main():
    line = ENTRY
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit("entry outside the character gate")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
