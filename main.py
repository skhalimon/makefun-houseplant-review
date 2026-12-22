#!/usr/bin/env python3
# Houseplant performance review entry: emit one appraisal line.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "Performance: needs improvement - watered me twice, apologized "
    "eleven times, then moved me to a dark corner for 'aesthetic "
    "reasons' while I filed my third formal request for sunlight."
)


def emit() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > 280:
        raise SystemExit("bad line")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
