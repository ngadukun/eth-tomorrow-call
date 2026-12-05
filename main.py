#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun entry.

Design (written from scratch): a one-line forecast for ETH over the next
day, built on the tape as of 5 December 2026 ~17:10 UTC — ETH near $1,310
after a ~15% one-day slide, a record $3.76B liquidation cascade, day low
about $1,243, day open $1,414. The call is a relief bounce, not a trend
reversal: the flush has exhausted the forced sellers, so dip buyers
defending the $1,250 area can lift price back toward $1,380 by tomorrow's
close. The invalidation is checkable and tight: losing $1,240 — below
today's low — means the sellers are not done and the call is wrong.

The program writes entry.txt holding exactly that one line: the price
call, the thesis, and the invalidation level.
"""

import os

# The call: $1,380 by tomorrow's close, from ~$1,310 now.
CALL = "$1,380"
# The thesis: the liquidation flush is done; buyers defend $1,250.
THESIS = (
    "the record $3.76B liquidation flush has exhausted forced sellers "
    "and dip buyers are defending $1,250"
)
# The invalidation: below today's low, the sellers are not done.
INVALIDATION = "$1,240"

LINE = (
    "ETH %s by tomorrow's close \u2014 %s; wrong if it loses %s."
    % (CALL, THESIS, INVALIDATION)
)

MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def output_dir() -> str:
    """Where the grader wants the deliverable.

    MAKEFUN_OUTPUT_DIR in the grading sandbox; the script's own directory
    as a fallback so `python3 main.py` works by hand too.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    target = os.path.join(output_dir(), OUTPUT_NAME)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    # Self-check: exactly one line, within the cap, carrying the price call,
    # the thesis and a checkable invalidation level.
    with open(target, "r", encoding="utf-8") as handle:
        text = handle.read()
    assert text.count("\n") == 1, "entry.txt must hold exactly one line"
    assert text.strip() == LINE, "entry.txt must hold the forecast line"
    assert len(LINE) <= MAX_CHARS, "forecast exceeds the character cap"
    assert CALL in LINE, "the price call must be in the line"
    assert INVALIDATION in LINE, "the invalidation level must be in the line"


if __name__ == "__main__":
    main()
