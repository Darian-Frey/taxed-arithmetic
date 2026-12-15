#!/usr/bin/env python3
"""Test the rules for sums of n ones when the carries are counted in base b (F-029, C-047 to C-049).

For each base b >= 3 and every n <= N:
  minimum      min S(n) = n + floor((n-1)/(b-1)), the n-th number not divisible by b, except
               that it is 1 more for b^2 - b + 1 <= n <= b^2 - 1
  unreachable  exactly b, 2b, ..., b^2 and b^2 + 1 (checked up to N)
  first split  S(n) has one element for n < b^2 - 1 and more than one at n = b^2 - 1,
               where it is {b^2 + b, b^2 + b + 1}
Proved by hand in THEOREMS.md Proposition 15; this compares them with the sets S(n).

Usage: base_rules.py                  bases 3 to 12, N = b^2 + 60, computed here with taxed.py
       base_rules.py FILE BASE ...    results_baseB.csv files from taxed-rs N --base B --out DIR
"""
import csv, sys
import numpy as np
from taxed import compute


def rows_here(b, N):
    S, _ = compute(N, base=b)
    return [(n, set(S[n].tolist())) for n in range(1, N + 1)]


def rows_file(path):
    for r in csv.DictReader(open(path)):
        lo, hi = int(r["min"]), int(r["max"])
        yield int(r["n"]), set(range(lo, hi + 1)) - set(map(int, r["holes"].split()))


def test(b, rows):
    reached, errors, first, N = np.zeros(1, bool), [], None, 0
    for n, s in rows:
        if n == b * b - 1 and s != {b * b + b, b * b + b + 1}:
            errors.append(f"S({n}) = {sorted(s)}")
        N, lo, hi = n, min(s), max(s)
        want = n + (n - 1) // (b - 1) + (b * b - b + 1 <= n <= b * b - 1)
        if lo != want:
            errors.append(f"min S({n}) = {lo}, not {want}")
        if first is None and len(s) > 1:
            first = n
        if hi >= len(reached):
            reached = np.concatenate([reached, np.zeros(2 * hi, bool)])
        reached[list(s)] = True
    # a total of m ones is at least m, so nothing up to N can first appear after n = N
    missing = [x for x in range(1, N + 1) if not reached[x]]
    if missing != [b * k for k in range(1, b + 1)] + [b * b + 1]:
        errors.append(f"unreachable {missing[:20]}")
    if first != b * b - 1:
        errors.append(f"first split at n = {first}")
    print(f"base {b}: n <= {N}, " + ("all rules hold" if not errors else "FAILS: " + "; ".join(errors[:5])))
    return not errors


if __name__ == "__main__":
    args = sys.argv[1:]
    if args:
        ok = all([test(int(b), rows_file(f)) for f, b in zip(args[::2], args[1::2])])
    else:
        ok = all([test(b, rows_here(b, b * b + 60)) for b in range(3, 13)])
    print("base rules: " + ("confirmed" if ok else "FAILED"))
    sys.exit(not ok)
