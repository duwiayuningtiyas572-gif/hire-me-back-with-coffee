#!/usr/bin/env python3
"""Hire Me Back With Coffee"""

import os
from pathlib import Path

ENTRY = "3 PM: I quit. The plant got watered, the printer got refilled, I got a coffee ring from 9 AM and silence. Hire me back with coffee."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
