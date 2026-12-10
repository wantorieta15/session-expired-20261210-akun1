#!/usr/bin/env python3
"""Your Session Has Expired — the one-line version that hurts.

Writes the rewritten expired-session notice to entry.txt: a 3-hour form,
all 47 fields, gone at 2:47 AM, and the only way back is retyping it
from memory.

The entry is kept under the 199-character one-line limit; the length
check below guards that bound on every run."""

import os

# The entry is assembled from its sentences so the structure stays
# readable without touching a single character of the final text.
ENTRY_PARTS = (
    "Session expired at 2:47 AM.",
    "Your 3-hour form, all 47 fields, is gone.",
    "Please log in again and retype it from memory.",
)


def build_entry():
    """Join the entry's sentences into the exact submitted text."""
    return " ".join(ENTRY_PARTS)


ENTRY = build_entry()

# One-line bounty limit: the entry must stay within 199 characters.
assert len(ENTRY) <= 199, f"entry too long: {len(ENTRY)} chars"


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
    if written.endswith(b"\n"):
        raise SystemExit("entry.txt must not end with a newline")


if __name__ == "__main__":
    main()
