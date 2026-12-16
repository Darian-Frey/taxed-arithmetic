#!/usr/bin/env python3
"""Bounds on the dearest ratio in base 3 (Proposition 17, F-033, C-053, C-055).

In base 3 the waste w of a (+) c, with tax t, satisfies 2w = t + s(a + c) - s(a (+) c).
Let q = 3^k. If a table Y of q numbers with Y[1] = 0 and a number rho >= 0 satisfy
    Y[l] + rho * (eps + d) <= Y[i] + Y[j] + t - s(l) + s(m) - s(d)                     (*)
for all residues i, j and every tax t >= (carries in the last k columns of i + j), where
    i + j = eps * q + m   and   m + t = d * q + l   (0 <= m, l < q),
then 2 * (total waste) >= rho * floor(v/q) + Y[v mod q] for every total v, and
lambda_3 <= 2q / (q + rho). (*) is checked here, in integers:
  - t < T one by one;
  - t >= T by  t * (1 - (1 + rho)/q) >= 2k + 1 + 2 rho + max Y - 2 min Y.

The lower bound is a bracketing of 59,983 ones with total 118,381, rebuilt here step by step from
data/certificate_base3_lower.txt.

Usage: base3_bound.py                    check the bracketing and the two tables: k = 4, rho = 1 (below), and
                                         k = 7, rho = 115/4 (data/certificate_base3.json)
       base3_bound.py --find K NUM DEN   find a table for rho = NUM/DEN by relaxation, if there
                                         is one (K = 4: a second; K = 7: some minutes)
"""
import json, random, sys
from fractions import Fraction
from pathlib import Path
import numpy as np

CERT = Path(__file__).resolve().parent.parent / "data" / "certificate_base3.json"
LOWER = CERT.with_name("certificate_base3_lower.txt")

# k = 4, rho = 1: row h, column l holds Y[9h + l]
Y4 = [[6, 0, 0, 2, 0, 0, 2, 0, 0],
      [3, 3, 0, 2, 0, 0, 2, 0, 0],
      [3, 2, 0, 2, 0, 0, 1, 0, -1],
      [5, 4, 3, 1, 1, 1, 1, 1, 0],
      [3, 3, 0, 2, 0, 0, 1, 0, 0],
      [3, 2, 0, 2, 0, 0, 1, 0, -1],
      [5, 4, 2, 1, 1, 1, 1, 1, 0],
      [3, 2, 0, 2, 0, 0, 1, 0, 0],
      [3, 2, 0, 2, 0, 0, 1, 0, 0]]


def rounded(x, up):
    """x to 5 places, rounded up or down, so that a quoted bound stays true (AV-012)."""
    u = x * 10 ** 5 // 1 + up
    return f"{u // 10 ** 5}.{u % 10 ** 5:05d}"


def digit_sums(n):
    x, r = np.arange(n), np.zeros(n, dtype=np.int64)
    while x.any():
        r += x % 3
        x = x // 3
    return r


def cases(k):
    q = 3 ** k
    s = digit_sums(2 * q)
    i, j = np.triu_indices(q)                      # (*) is symmetric in i and j
    eps = (i + j >= q).astype(np.int64)
    m = i + j - eps * q
    low = (s[i] + s[j] - s[i + j]) // 2            # carries in the last k columns
    return q, s, i, j, eps, m, low


def tail_start(k, num, den, Y):
    """Least T for which the tail bound covers every t >= T. Y is scaled by den."""
    q, rho = 3 ** k, Fraction(num, den)
    need = 2 * k + 1 + 2 * rho + Fraction(int(max(Y)) - 2 * int(min(Y)), den)
    slope = 1 - (1 + rho) / q
    assert slope > 0
    return -(-need // slope)


def check(k, num, den, Y):
    """Check (*) with rho = num/den and the table Y/den. Returns the bound on lambda_3."""
    q, s, i, j, eps, m, low = cases(k)
    Y = np.array(Y, dtype=np.int64)
    assert len(Y) == q and Y[1] == 0
    T, ties = int(tail_start(k, num, den, Y)), 0
    base = Y[i] + Y[j] + den * s[m] - num * eps
    for e in range(T):                             # t = low + e, so t < T is covered
        t = low + e
        d, l = np.divmod(m + t, q)
        gap = base + den * (t - s[l] - s[d]) - num * d - Y[l]
        if gap.min() < 0:
            x = gap.argmin()
            raise SystemExit(f"k = {k}: (*) fails at i = {i[x]}, j = {j[x]}, t = {t[x]}")
        ties += int((gap == 0).sum())
    bound = Fraction(2 * q) / (q + Fraction(num, den))
    print(f"k = {k}, rho = {Fraction(num, den)}: (*) holds for {len(i)} pairs, t < {T} one by one; "
          f"lambda_3 <= {bound} < {rounded(bound, up=True)}")
    return bound


def check_lower():
    """Rebuild the bracketing behind lambda_3 >= 118381/59983, counting carries column by column."""
    built = {(1, 1)}                               # (ones, total)
    for line in open(LOWER):
        if line.startswith("#"):
            continue
        n, v, n1, v1, n2, v2 = map(int, line.split())
        x, y, cy, t = v1, v2, 0, 0
        while x or y or cy:
            cy = int(x % 3 + y % 3 + cy >= 3)
            t += cy
            x, y = x // 3, y // 3
        if (n1, v1) not in built or (n2, v2) not in built or n != n1 + n2 or v != v1 + v2 + t:
            raise SystemExit(f"wrong step in the bracketing: {line.strip()}")
        built.add((n, v))
    if (59983, 118381) not in built:
        raise SystemExit("the bracketing does not reach 59,983 ones with total 118,381")
    print(f"bracketing of 59,983 ones with total 118,381 rebuilt: "
          f"lambda_3 >= 118381/59983 > {rounded(Fraction(118381, 59983), up=False)}")


def find(k, num, den):
    q, s, i, j, eps, m, low = cases(k)
    INF = 10 ** 12
    Y = np.full(q, INF, dtype=np.int64)
    Y[1] = 0
    T = 4 * k + 4 * num // den + 20
    for _ in range(1000):
        old = Y.copy()
        base = old[i] + old[j] + den * s[m] - num * eps
        for e in range(T):
            t = low + e
            d, l = np.divmod(m + t, q)
            np.minimum.at(Y, l, base + den * (t - s[l] - s[d]) - num * d)
        if (Y == old).all():
            return Y.tolist()
        if Y.min() < -20 * max(num, den):
            return None
    return None


def real_pairs(k, num, den, Y, tries=20000):
    """(*)'s consequence on real numbers, with carries counted column by column."""
    q, rng = 3 ** k, random.Random(3)
    for _ in range(tries):
        a, c = (rng.randrange(1, 3 ** rng.randint(1, 30)) for _ in "ac")
        x, y, cy, t = a, c, 0, 0
        while x or y or cy:
            cy = int(x % 3 + y % 3 + cy >= 3)
            t += cy
            x, y = x // 3, y // 3
        twice_waste, u, add, cy = 0, a + c, t, 0   # waste = L(t) + carries when t is added to a + c
        while add or cy:
            cy = int(u % 3 + add % 3 + cy >= 3)
            twice_waste += 2 * cy
            u, add = u // 3, add // 3
            twice_waste += 2 * add
        f = lambda v: num * (v // q) + Y[v % q]
        assert f(a + c + t) <= f(a) + f(c) + den * twice_waste, (a, c)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--find"]:
        k, num, den = map(int, sys.argv[2:5])
        Y = find(k, num, den)
        print(json.dumps({"k": k, "rho": f"{num}/{den}", "den": den, "Y": Y}) if Y else "no table found")
        sys.exit()
    check_lower()
    table = [y for row in Y4 for y in row]
    assert check(4, 1, 1, table) == Fraction(81, 41)
    real_pairs(4, 1, 1, table)
    c = json.load(open(CERT))
    rho = Fraction(c["rho"])
    den = c["den"]
    num = int(rho * den)
    assert Fraction(num, den) == rho
    assert check(c["k"], num, den, c["Y"]) == Fraction(17496, 8863)
    real_pairs(c["k"], num, den, c["Y"])
    print("base 3 bounds: 118381/59983, 81/41 and 17496/8863 confirmed")
