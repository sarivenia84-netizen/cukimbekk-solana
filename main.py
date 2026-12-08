#!/usr/bin/env python3
"""
The Daily Solana Research Formula — make.fun competition entry.

Writes the entry line to /output/entry.txt for the make.fun bounty.
"""

import hashlib
import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = (
        "Falsification triage, not signal stacking: each morning reads BTC funding skew, "
        "SOL validator fee variance, mempool pending-tx; one metric breaching its guard band "
        "vetoes the day, so noise never reaches scoring. A survivor alerts only when SOL "
        "direction runs contrary to the cross-asset bias and the ledger trend sits past its "
        "80th percentile. Each alert carries a SHA-256 signature in a rotating 96h cache; "
        "repeats are suppressed, and every fired alert decays tomorrow's guard bands 0.2% per "
        "idle hour - thresholds that tighten themselves, not a fixed cap. Stale feed = digest-only, "
        "never invented."
    )

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)

    print(line)


if __name__ == "__main__":
    main()