#!/usr/bin/env python3
"""Write a one-line excuse for missing the 9 AM call."""

import os
from pathlib import Path

LINE = (
    "At 8:52 the plumber shut off the water and flooded the kitchen "
    "anyway; I mopped through the 9 AM call with bath towels."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-120 characters")
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
