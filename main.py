#!/usr/bin/env python3
"""One Word, One Username, One Reward.

Writes the entry exactly to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output), with no trailing newline.
"""

import os
import sys

ENTRY = "lucky-lynx-71"


def main() -> int:
    if not ENTRY or any(ch.isspace() for ch in ENTRY):
        print("entry must be a single word", file=sys.stderr)
        return 1
    if len(ENTRY) > 30:
        print("entry must be at most 30 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
