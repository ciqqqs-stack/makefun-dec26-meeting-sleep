#!/usr/bin/env python3
"""Funniest One-Line Excuse — write the meeting doze-off line.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Sorry, that was a live demo: this is what a human looks like "
    "after the fourth consecutive slide titled 'Quick Update'."
)
MAX_CHARS = 160


def main():
    # One clean line: no padding, single full stop at the end.
    if (not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE
            or LINE != LINE.strip() or LINE.count(".") != 1
            or not LINE.endswith(".")):
        print(f"error: line must be one line, 1-{MAX_CHARS} chars",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
