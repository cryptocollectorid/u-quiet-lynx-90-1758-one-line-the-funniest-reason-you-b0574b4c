#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today (program/v1)."""
import os
from pathlib import Path

LINE = "My houseplant staged an intervention and legally I had to hear all 47 grievances before anyone was allowed to leave."


def validate(line: str) -> str:
    """Enforce the full one-line gate, not just its length.

    A length-only check would still pass a string containing a newline
    (two lines on disk) or padding that wastes the 200-character budget,
    so reject both before writing anything.
    """
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1-200 gate")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file + rename so a crash mid-write can
    # never leave a truncated entry.txt behind for the grader to read.
    tmp = out_dir / "entry.txt.tmp"
    tmp.write_text(line + "\n", encoding="utf-8")
    tmp.replace(out_dir / "entry.txt")
    print(line)


if __name__ == "__main__":
    main()
