#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to entry.txt.

The tag is a single fixed line: a front-garden inflatable snowman
witnessed a parcel theft, but as a witness it has a hard expiry --
it deflates at dawn. Deterministic, standard library only.
"""

import os
import sys
from pathlib import Path

LINE = (
    "To: the neighbours. From: the inflatable snowman. "
    "I saw who took your parcel. I deflate at dawn."
)


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main(argv: list[str]) -> int:
    if argv:
        print(f"unknown arguments: {' '.join(argv)}", file=sys.stderr)
        return 2
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        print("line outside 1-120 character gate", file=sys.stderr)
        return 1
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
