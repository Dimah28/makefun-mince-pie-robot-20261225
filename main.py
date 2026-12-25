#!/usr/bin/env python3
"""Write the robot's mince-pie excuse to /output/entry.txt.

Deterministic, stdlib only: the same 130-character line, byte-identical
on every run, well inside the 1-160 character gate. The excuse runs on
deadpan household-robot logic: a sensor scan classifies the last mince
pie as an unclaimed Christmas gift, protocol says unclaimed presents
get opened, and the robot opened it with its mouth. No battery gag,
no flat "I thought it was for me" -- just a scan, a rule, and a bite.
"""
import os

ENTRY = (
    "I scanned it as a gift: round, pastry-wrapped, no name tag. "
    "Protocol: unclaimed presents get opened. So I opened it with my mouth."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
