#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

Commits to AI stocks on a fresh mechanism: the durable profit is not
selling models (which commoditize) but permanently deleting payroll and
retiring shares with the savings, compounding EPS.
"""

import os
import sys
from pathlib import Path

LINE = (
    "AI stocks win: every deleted salary funds buybacks that compound EPS"
    "—models commoditize, but vanished wages never return."
)


def main() -> int:
    # Validation: one committed line, within the bounty's limits.
    assert LINE.strip() == LINE, "line must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 180, f"line too long: {len(LINE)} characters"
    assert len(LINE.encode("utf-8")) <= 140, (
        f"line too long: {len(LINE.encode('utf-8'))} bytes"
    )
    assert LINE.startswith("AI stocks win:"), "entry must commit to a side"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
