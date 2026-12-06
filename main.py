#!/usr/bin/env python3
"""Write one warning line to the past self before that gold trade.

Writes exactly one line to <output dir>/entry.txt, where the output dir
is MAKEFUN_OUTPUT_DIR when set, otherwise /output. Deterministic: no
network, no randomness, no input files.
"""

import os

LINE = (
    "Past me, do NOT long gold at $4,380 at 2 a.m. on 100x leverage, "
    "in eleven minutes it dumps $40 and eats your rent, your sleep, "
    "and the last bit of pride you had left."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
