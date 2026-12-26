"""Umbrella excuse entry for make.fun.

Writes one sentence (the umbrella's own excuse, 200 characters or fewer)
to entry.txt in the output directory and prints it.
"""
import os
from pathlib import Path

LINE = (
    "I didn't break, I clocked out: after a hundred drizzles of unpaid "
    "overtime, one sideways gust, a flooded crosswalk, and your 'we're "
    "almost there' sprint to a meeting, I filed for workers' comp."
)
MAX_CHARS = 200


def main() -> int:
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
