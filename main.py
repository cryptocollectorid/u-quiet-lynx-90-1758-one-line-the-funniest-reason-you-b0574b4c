#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today (program/v1)."""
import os
from pathlib import Path

LINE = "My houseplant staged an intervention and legally I had to hear all 47 grievances before anyone was allowed to leave."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200 gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
