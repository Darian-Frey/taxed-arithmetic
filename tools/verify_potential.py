#!/usr/bin/env python3
"""Exact check of the upper bound on lambda in THEOREMS.md Proposition 8.

Reads data/certificate_lambda_upper.json: k, A, K and h[0 .. 2^k - 1] as exact
fractions, defining the potential Phi(x) = A s(x) + h[x mod 2^k].

Step 1 (the proof's computed part). For every pair of low parts al, bl < 2^k and
every number ch >= 0 of carries above column k - 1, checks
  E = (1 - A) c + A [s(vl) - s(abl) + s((c >> k) + ci)] + h[vl] - h[al] - h[bl] <= K,
where cl = carries of al + bl within k columns, c = cl + ch, abl = (al + bl) mod 2^k,
vl = (abl + c) mod 2^k and ci = (abl + (c mod 2^k)) >> k. Values ch <= 2^J0 - 1 are
checked one by one; all larger c by the tail bound in the docstring of tail().
Arithmetic is in integers, scaled by the common denominator D.

Step 2 (a check against slips, not part of the proof). The inequality
c(a, b) <= Phi(a) + Phi(b) - Phi(a (+) b) + K on real pairs, with carries counted
column by column.

Usage: verify_potential.py
"""
import json, random
from fractions import Fraction
from math import lcm
from pathlib import Path
import numpy as np

cert = json.load(open(Path(__file__).resolve().parent.parent / "data" / "certificate_lambda_upper.json"))
k = cert["k"]; m = 1 << k
A = Fraction(cert["A"]); K = Fraction(cert["K"]); h = [Fraction(x) for x in cert["h"]]
assert len(h) == m and A > 1
D = lcm(A.denominator, K.denominator, *(x.denominator for x in h))
An, Kn = int(A * D), int(K * D)
hn = np.array([int(x * D) for x in h], dtype=np.int64)

# ---- step 1: every low-bit pair, every ch < 2^J0
J0 = 12; CMAX = (1 << J0) - 1
pc = np.array([bin(x).count("1") for x in range(1 << 16)], dtype=np.int64)
ch = np.arange(CMAX + 1, dtype=np.int64)
worst = None
for al in range(m):
    for bl in range(al, m):                      # E is symmetric in al, bl
        cl = carry = 0
        for i in range(k):
            t = ((al >> i) & 1) + ((bl >> i) & 1) + carry; carry = t >> 1; cl += carry
        abl = (al + bl) % m
        c = cl + ch
        vl = (abl + c) % m; ci = (abl + (c % m)) >> k
        E = (D - An) * c + An * (pc[vl] - pc[abl] + pc[(c >> k) + ci]) + hn[vl] - hn[al] - hn[bl]
        e = int(E.max())
        worst = e if worst is None else max(worst, e)
assert worst <= Kn, f"fails: max E = {Fraction(worst, D)} > K = {K}"


def tail(j):
    """D times an upper bound for E over c in [2^j, 2^(j+1)), any al, bl.
    s(vl) - s(abl) <= k; (c >> k) + ci <= c, so s((c >> k) + ci) <= bitlen(c) = j + 1;
    h-terms <= max h - 2 min h; and (1 - A) c <= (1 - A) 2^j since A > 1."""
    return (D - An) * (1 << j) + An * (k + j + 1) + int(hn.max() - 2 * hn.min())


# tail(j + 1) - tail(j) = (D - An) 2^j + An < 0 once (An - D) 2^j > An, so tail decreases from J0 on
assert (An - D) * (1 << J0) > An, "tail not decreasing at J0"
assert tail(J0) <= Kn, f"tail bound {Fraction(tail(J0), D)} > K; raise J0"
bound = 1 + A + h[1] + K
print(f"step 1: E <= K = {K} for all a, b (max E over checked range = {Fraction(worst, D)}; tail from c = 2^{J0}).")
print(f"        Hence lambda <= 1 + A + h(1) + K = {bound} = {bound.numerator * 10**6 // bound.denominator / 10**6:.6f}... (truncated)")
assert str(bound) == cert["bound"]


# ---- step 2: direct check on real pairs (not part of the proof)
def carries(a, b):
    c = cy = 0
    while a or b or cy:
        t = (a & 1) + (b & 1) + cy; cy = t >> 1; c += cy; a >>= 1; b >>= 1
    return c


Phi = lambda x: A * bin(x).count("1") + h[x % m]
random.seed(19)
pairs = [(a, b) for a in range(1, 256) for b in range(a, 256)]
pairs += [(random.getrandbits(random.randint(1, 48)) or 1, random.getrandbits(random.randint(1, 48)) or 1) for _ in range(100000)]
for a, b in pairs:
    c = carries(a, b)
    assert c <= Phi(a) + Phi(b) - Phi(a + b + c) + K, (a, b)
print(f"step 2: inequality holds directly on {len(pairs)} real pairs (check against slips only).")
