#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — writes the entry line to entry.txt."""

import os

ENTRY = "One star. Stunning views, but the landlord never fixes the weather, the neighbours have been fighting for 5,000 years, and checkout is death."

MAX_CHARS = 159


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: written file differs from ENTRY")

    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
