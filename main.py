#!/usr/bin/env python3
"""Your Session Has Expired — the one-line version that hurts.

Writes the rewritten expired-session notice to entry.txt: a 3-hour form,
all 47 fields, gone at 2:47 AM, and the only way back is retyping it
from memory."""

import os

ENTRY = "Session expired at 2:47 AM. Your 3-hour form, all 47 fields, is gone. Please log in again and retype it from memory."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
