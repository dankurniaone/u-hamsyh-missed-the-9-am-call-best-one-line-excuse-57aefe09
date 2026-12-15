#!/usr/bin/env python3
"""Missed the 9 AM call: best one-line excuse, round 5.

Mechanism: the profile photo gets admitted first and promoted.
"""

import os

ENTRY = (
    "At 8:59 the host admitted my profile photo, took attendance, "
    "and promoted it to co-host before I got in."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate is 1-120"
    assert "\n" not in ENTRY and "  " not in ENTRY, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
