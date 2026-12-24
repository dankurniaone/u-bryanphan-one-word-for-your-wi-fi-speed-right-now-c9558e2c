#!/usr/bin/env python3
"""One word for my Wi-Fi speed right now.

I pay for it every month, it decides who gets in, ignores every
complaint, and still acts like it owns the place: Landlord.
"""

import os
from pathlib import Path

LINE = "Landlord"


def pick_output_dir() -> Path:
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"]
    for candidate in candidates:
        if not candidate:
            continue
        path = Path(candidate)
        try:
            path.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        if path.is_dir() and os.access(path, os.W_OK):
            return path
    raise OSError("no writable output directory found")


def main() -> None:
    output_dir = pick_output_dir()
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
