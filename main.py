#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

The router speaks for itself at the exact moment the download hits
99% and the connection dies: a specific domestic grievance (its
antennas bent into a crown) paid back with one smug act of betrayal
on the final word.
"""

import os
from pathlib import Path

LINE = "You bent my antennas into a sad little crown, so at 99% I abdicated."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
