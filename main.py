#!/usr/bin/env python3
"""One-line call: AI stocks vs Bitcoin, one year out.

Writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output), per the bounty rules: UTF-8 text, 1-180
characters, not only white space.
"""

import os
import sys

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "AI depreciates GPUs over six years, obsolete in two — "
    "accountants collect the other four from earnings."
)

MAX_CHARS = 180


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(LINE)} characters; limit is {MAX_CHARS}"
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
