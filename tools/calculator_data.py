#!/usr/bin/env python3
"""Write docs/sets-base2.txt, the data the calculator reads (F-012), from data/results.csv.

Line n (after the comment lines) is: min max holes..., the least and greatest totals of n ones
and the totals missing between them. With --check, confirm that the file matches the data
instead of writing it.
"""
import csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "sets-base2.txt"


def text():
    lines = ["# S(n) in base 2 for n = 1, 2, ...: least total, greatest total, then the missing totals.",
             "# From data/results.csv (exhaustive computation; see the taxed-arithmetic repository)."]
    for n, r in enumerate(csv.DictReader(open(ROOT / "data" / "results.csv")), 1):
        assert int(r["n"]) == n
        lines.append(" ".join([r["min"], r["max"]] + r["holes"].split()))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    t = text()
    if sys.argv[1:] == ["--check"]:
        sys.exit(0 if OUT.read_text() == t else "docs/sets-base2.txt is out of date: run tools/calculator_data.py")
    OUT.write_text(t)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(t) - t.count(chr(10))} characters, {t.count(chr(10)) - 2} lines")
