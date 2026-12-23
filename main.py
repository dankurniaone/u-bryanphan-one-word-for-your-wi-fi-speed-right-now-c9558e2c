#!/usr/bin/env python3
"""Write the one-word Wi-Fi speed entry to every expected output path."""

import os
from pathlib import Path

ENTRY = "Gigabit. A gig, a bit at a time."


def output_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path.cwd() / "output" / "entry.txt")
    # Keep order, drop duplicates.
    seen = set()
    unique = []
    for path in paths:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def main():
    for path in output_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
