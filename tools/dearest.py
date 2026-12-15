#!/usr/bin/env python3
"""Why the dearest-tree exceptions happen (F-027; C-044, THEOREMS.md Proposition 14).

An exception is an n where M(n) = max S(n) exceeds P(n), the maximum over i of
M(i) (+) M(n - i). For each one this lists EVERY way to write M(n) = a (+) b with
a in S(i), b in S(n - i), and checks that in all of them one piece is M(1) = 1 or
M(2) = 3 and the other is M(n - i) - d, just below a multiple of 2^(d + 1) or more.
It also tests the identities of Proposition 14 on small numbers.

Usage: dearest.py                     check data/results.csv against data/exceptions.csv
       dearest.py FILE [--write]      use another results.csv, for example from
                                      taxed-rs 100000 --out DIR; --write rewrites
                                      data/exceptions.csv from it
Every member of S(n) is min, max or between them and not a listed hole, so
results.csv determines S(n) completely.
"""
import csv, sys
from collections import Counter
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"
DEPTH = 64          # membership table covers M(n) - DEPTH + 1 .. M(n)


def v2(x):
    return (x & -x).bit_length() - 1


def t(a, b):
    return a + b + a.bit_count() + b.bit_count() - (a + b).bit_count()


def identities(limit=400):
    for a in range(1, limit):
        assert t(1, a) == a + 1 + v2(a + 1)
        if a % 4 == 3:
            assert t(3, a) == a + 3 + v2(a + 1)
        for b in range(1, limit):
            if a > 1:
                assert t(a - 1, b) - t(a, b) == v2(a) - v2(a + b) - 1


def load(path):
    rows = list(csv.DictReader(open(path)))
    N = len(rows)
    M = np.zeros(N + 1, np.int64)
    IN = np.zeros((N + 1, DEPTH), bool)         # IN[n, d]: M(n) - d is in S(n)
    for r in rows:
        n, lo, hi = int(r["n"]), int(r["min"]), int(r["max"])
        M[n] = hi
        IN[n, :hi - lo + 1] = True
        for h in r["holes"].split():
            if hi - int(h) < DEPTH:
                IN[n, hi - int(h)] = False
    return N, M, IN


def main():
    args = [a for a in sys.argv[1:] if a != "--write"]
    identities()
    N, M, IN = load(args[0] if args else DATA / "results.csv")
    bits = int(2 * M.max()).bit_length()
    assert bits + 1 < DEPTH
    pc = np.zeros(1 << bits, np.int64)
    for k in range(bits):
        pc[1 << k:2 << k] = pc[:1 << k] + 1

    def T(a, b):
        return a + b + pc[a] + pc[b] - pc[a + b]

    found, kinds = [], Counter()
    for n in range(2, N + 1):
        i = np.arange(1, n // 2 + 1)
        best = int(T(M[i], M[n - i]).max())
        m = int(M[n])
        if m == best:
            continue
        # a + b + (at most `bits` carries) = m, so total shortfall d + e <= bits
        i = i[M[i] + M[n - i] + bits >= m]
        ways = []
        for total in range(bits + 1):
            for d in range(total + 1):
                e = total - d
                q = i[IN[i, d] & IN[n - i, e]]
                ways += [(int(x), d, e) for x in q[T(M[q] - d, M[n - q] - e) == m]]
        assert ways, n
        for x, d, e in ways:
            assert x in (1, 2) and d == 0 and e >= 1, (n, ways)
            # Proposition 14(c) for the piece 1, (d) for the piece 3
            need = e + 1 + (v2(e) if x == 1 else 0)
            assert v2(int(M[n - x]) - e + 1) >= need, (n, ways)
        kinds[tuple((x, e) for x, _, e in ways)] += 1
        found.append([n, m, best, " ".join(f"{int(M[x])}:{e}" for x, _, e in ways)])

    print(f"n <= {N}: {len(found)} exceptions, excess "
          + ", ".join(f"{k} ({c} times)" for k, c in
                      sorted(Counter(f[1] - f[2] for f in found).items())))
    for k, c in kinds.most_common():
        print(f"  {c:4d}  " + " or ".join(f"{int(M[x])} (+) (M(n-{x}) - {e})" for x, e in k))
    out = DATA / "exceptions.csv"
    if "--write" in sys.argv:
        with open(out, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["n", "max", "best_from_maxima", "ways"])
            w.writerows(found)
        print(f"wrote {out.name}")
    saved = [[int(r["n"]), int(r["max"]), int(r["best_from_maxima"]), r["ways"]]
             for r in csv.DictReader(open(out))]
    # exceptions.csv is complete to n = 100,000; a longer run must use --write
    assert [s for s in saved if s[0] <= N] == found, "exceptions.csv differs"
    print("every way uses 1 or 3 and a number just below the other maximum: confirmed")


if __name__ == "__main__":
    main()
