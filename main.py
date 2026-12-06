#!/usr/bin/env python3
"""Write the alarm clock's one-line resignation letter."""
import os
from pathlib import Path

LINE = (
    "Sir — I resign effective tomorrow at 7:00. "
    "For nine years I screamed punctually, and was slapped, snoozed, "
    "and blamed for your lateness. Handover: your phone starts Monday."
)


def main() -> None:
    # Gate guard: exactly one line, 1-199 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
