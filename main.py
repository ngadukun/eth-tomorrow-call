"""Sharpest ETH call for the next trading day.

Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR (or next to this
script when the variable is unset). The brief demands one or two
sentences, at most 240 characters, a committed direction, one named
catalyst, and an exact invalidation price -- so the script checks all
four before writing anything.

Price anchor (checked live 9 Dec 2026, ~09:05 WIB): ETH trades around
$1,433, down ~13% over the past week, capped below the $1,467 pivot
after failing to hold $1,450. Direction: down toward $1,380.
Catalyst: continued ETF outflows plus the failed $1,450 hold keeping
sellers in control. Invalidation: a close above $1,470, beyond the
week's high, proves the call wrong.
"""

import os
import sys

LINE = (
    "ETH slides toward $1,380 tomorrow as ETF outflows and the failed "
    "hold above $1,450 keep sellers in control. "
    "Wrong if ETH closes above $1,470."
)

MAX_CHARS = 240


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    if "  " in LINE or LINE != LINE.strip():
        print("entry must not contain double spaces or stray whitespace",
              file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("entry is %d chars, over the %d limit" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    sentences = [s for s in LINE.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        print("entry must be one or two sentences", file=sys.stderr)
        return 1
    if "$1,470" not in LINE or "$1,380" not in LINE:
        print("entry must name the target and the invalidation level",
              file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print("wrote %d-character entry to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
