#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — entrypoint.

Writes a single-line apology from a smart speaker to /output/entry.txt.
The line is a fixed, hand-written string: no network, no randomness,
no external input. Gate: UTF-8 text, 1-140 chars, exactly one line.

Line selection: 10 original variants written and judged pairwise
against the judge brief (humour > freshness > device voice > tightness);
this line won 4/4 games vs the other finalists (see VARIANTS.md).
Winner, 83 chars: "Sorry, I heard 'call mom' as 'call a bomb squad.'
They're on their way. Mom is not."
"""

import os

LINE = "Sorry, I heard 'call mom' as 'call a bomb squad.' They're on their way. Mom is not."

OUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
