#!/usr/bin/env python3
"""Quick Sync, Honestly: The One-Sentence Sprint — make.fun entry.

Writes the one-liner to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output).
"""

import os

LINE = (
    "'Quick sync to align offline': a 15-minute invite that runs 45, where "
    "six people discover nobody read the doc and agree only to meet again "
    "to decide when to decide."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
