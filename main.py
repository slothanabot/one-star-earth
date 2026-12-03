#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry (program/v1).

Writes exactly one text to entry.txt: a one-star review of planet Earth
as filed by a disappointed alien tourist. Pure Python standard library,
no network, fully deterministic — two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "The hotel advertised breathable air, then charged me per lungful "
    "and blamed the weather when the sky turned orange. One star "
    "\u2014 I asked the Galactic Tourism Board for a refund and "
    "won't be back."
)


def output_dir() -> Path:
    """Honour $MAKEFUN_OUTPUT_DIR, fall back to /output, then ./out."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./out")


def main() -> None:
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 chars"
    assert "\n" not in LINE, "LINE must be a single line"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    entry = out / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    # Round-trip check: read the file back and confirm it holds exactly
    # the intended text plus one trailing newline — no more, no less.
    assert entry.read_bytes() == (LINE + "\n").encode("utf-8"), (
        "entry.txt does not match the intended review text"
    )


if __name__ == "__main__":
    main()
