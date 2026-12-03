#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a houseplant sends its owner after a week
without water to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise ./out
(the grader runs with MAKEFUN_OUTPUT_DIR=/output).
"""

import os
from pathlib import Path

ENTRY = "Seven days without water and my roots just filed for emancipation."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
