#!/usr/bin/env python3
"""Five-Round Decision.

An oversleeping excuse built around a single concrete scene: a dream
fight against a goose. The joke turns on boxing etiquette -- the bout
went the distance, so leaving before the judges' decision would have
been rude, and that politeness is what kept the sleeper in bed.
"""

import os
from pathlib import Path

ENTRY = (
    "My dream fight with a goose went to a five-round decision "
    "and I couldn't walk out on the judges."
)


def main() -> None:
    # Gate is 1-120 characters; no trailing newline, so the byte count
    # stays minimal for the smaller-text tie-break.
    assert 1 <= len(ENTRY) <= 120
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
