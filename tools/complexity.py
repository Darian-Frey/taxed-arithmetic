#!/usr/bin/env python3
"""Taxed complexity (ROADMAP Phase 3): for each m, the fewest 1s whose bracketing totals m.

Reads data/witnesses.csv (make it with `taxed-rs N --witnesses` or `python3 tools/taxed.py N`). By Theorem 1, m in S(n)
needs 2n - 1 <= m, so the values are exact for every m <= 2N - 1.
Writes data/complexity.csv: m, complexity (empty for the five unreachable numbers).

Also compares the complexity with inv_M(m) = the least n with max S(n) >= m,
which is a lower bound for it: n ones cannot total more than M(n).

Usage: complexity.py
"""
import csv, sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"   # repository data folder

try:
    rows = csv.DictReader(open(DATA / "witnesses.csv"))
except FileNotFoundError:
    sys.exit("data/witnesses.csv not found: run `taxed-rs N --witnesses` first (D-012)")
cx, M = {1: 1}, {1: 1}
for r in rows:
    n, v = int(r["n"]), int(r["value"])
    if v not in cx:                  # rows come in increasing n, so the first is least
        cx[v] = n
    M[n] = max(M.get(n, 0), v)
N = max(M)
top = 2 * N - 1

with open(DATA / "complexity.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["m", "complexity"])
    for m in range(1, top + 1):
        w.writerow([m, cx.get(m, "")])

inv, n = {}, 1
for m in range(1, top + 1):
    while M[n] < m:
        n += 1
    inv[m] = n

print(f"exact for m <= {top} (data to n = {N})")
print("first 60:", ", ".join(str(cx.get(m, "-")) for m in range(1, 61)))
print("unreachable:", [m for m in range(1, top + 1) if m not in cx])
gap = {m: cx[m] - inv[m] for m in cx if m <= top}
assert min(gap.values()) >= 0
from collections import Counter
print("complexity - inv_M:", dict(sorted(Counter(gap.values()).items())))
print("  m with complexity > inv_M (first 30):", [m for m in sorted(gap) if gap[m] > 0][:30])
drops = [m for m in range(2, top + 1) if m in cx and m - 1 in cx and cx[m] < cx[m - 1]]
print("m where complexity drops below that of m - 1:", len(drops), drops[:20])
for lo in (100, 500, 1000, 1900):
    print(f"  complexity(m)/m at m = {lo}: {cx[lo] / lo:.4f}")
print("record setters (m whose complexity exceeds every smaller m's):",
      [m for m in range(2, top + 1) if m in cx and cx[m] > max(cx.get(k, 0) for k in range(1, m))][:25])
