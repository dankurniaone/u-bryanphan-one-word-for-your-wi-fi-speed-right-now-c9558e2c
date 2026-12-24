#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now."""

import os
from pathlib import Path

LINE = "Custody. I get the router alternate weekends, supervised."


def output_dir() -> Path:
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    if Path("/output").is_dir():
        candidates.append(Path("/output"))
    candidates.append(Path("./output"))

    for candidate in candidates:
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            probe = candidate / ".write-probe"
            probe.write_text("", encoding="utf-8")
            probe.unlink()
            return candidate
        except OSError:
            continue
    # Last resort: current directory, guarded by the caller.
    return Path(".")


def main() -> None:
    target = output_dir() / "entry.txt"
    try:
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
