#!/usr/bin/env python3
"""Missed the 9 AM call: one-line excuse, round 7."""

import os

ENTRY = (
    "At 8:59 the train doors closed on my scarf; the conductor freed it "
    "first, and it arrived one stop ahead of me."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry length {len(ENTRY)} outside gate 1-120")
    if "\n" in ENTRY or "  " in ENTRY:
        raise ValueError("entry must be one line with single spaces")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
