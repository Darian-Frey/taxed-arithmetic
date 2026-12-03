#!/usr/bin/env python3
"""Exact check of the upper bound on lambda in THEOREMS.md Proposition 10.

Reads data/certificate_lambda_upper_flag.json: k, A, K and two tables h0, h1 of 2^k exact
fractions, defining the potential
    Phi(x) = A s(x) + h0[x]            if x < 2^k   ("small": x is known exactly)
    Phi(x) = A s(x) + h1[x mod 2^k]    if x >= 2^k  ("large": only the low k bits are seen).

Step 1 (the proof's computed part). Checks E <= K in every case of Lemma 10.1:
  - a, b both small: E = c(a, b) - [Phi(a) + Phi(b) - Phi(a (+) b)], computed exactly
    (a small number is at least 1, so h0[0] is never used);
  - otherwise v = a (+) b is large and E is the Lemma 8.2 bound
      (1 - A) c + A [s(vl) - s(abl) + s((c >> k) + ci)] + h1[vl] - h_fa[al] - h_fb[bl],
    for every ch >= 0 carries above column k - 1, except that ch = 0 when one number is small
    and al + bl < 2^k (then nothing carries into the high part, which is zero in one number).
  Values ch < 2^J0 are checked one by one; larger ones by the tail bound in tail().
  Arithmetic is in integers, scaled by the common denominator D.

Step 2 (a check against slips, not part of the proof). The inequality
c(a, b) <= Phi(a) + Phi(b) - Phi(a (+) b) + K on real pairs, carries counted column by column.

Usage: verify_potential_flag.py
"""
import json, random
from fractions import Fraction
from math import lcm
from pathlib import Path
import numpy as np

cert = json.load(open(Path(__file__).resolve().parent.parent / "data" / "certificate_lambda_upper_flag.json"))
k = cert["k"]; m = 1 << k
A = Fraction(cert["A"]); K = Fraction(cert["K"])
h = [[Fraction(x) for x in cert["h0"]], [Fraction(x) for x in cert["h1"]]]
assert len(h[0]) == len(h[1]) == m and A > 1
D = lcm(A.denominator, K.denominator, *(x.denominator for row in h for x in row))
An, Kn = int(A * D), int(K * D)
hn = np.array([[int(x * D) for x in row] for row in h], dtype=np.int64)
s = lambda x: bin(x).count("1")
pc = np.array([s(x) for x in range(1 << 16)], dtype=np.int64)

# ---- step 1
J0 = 12; ch = np.arange(1 << J0, dtype=np.int64)
worst = None
for fa in (0, 1):
    for fb in (0, 1):
        for al in range(m):
            for bl in range(m):
                if (fa == 0 and al == 0) or (fb == 0 and bl == 0):
                    continue
                cl = carry = 0
                for i in range(k):
                    t = ((al >> i) & 1) + ((bl >> i) & 1) + carry; carry = t >> 1; cl += carry
                abl = (al + bl) % m
                if fa == 0 and fb == 0:                       # both small: exact
                    v = al + bl + cl
                    e = D * cl - (An * (s(al) + s(bl) - s(v)) + hn[0][al] + hn[0][bl] - hn[int(v >= m)][v % m])
                else:
                    chs = ch if (fa and fb) or carry else ch[:1]
                    c = cl + chs
                    vl = (abl + c) % m; ci = (abl + (c % m)) >> k
                    e = ((D - An) * c + An * (pc[vl] - pc[abl] + pc[(c >> k) + ci])
                         + hn[1][vl] - hn[fa][al] - hn[fb][bl]).max()
                worst = int(e) if worst is None else max(worst, int(e))
assert worst <= Kn, f"fails: max E = {Fraction(worst, D)} > K = {K}"


def tail(j):
    """D times an upper bound for E over c in [2^j, 2^(j+1)), any case with a large number.
    s(vl) - s(abl) <= k; (c >> k) + ci <= c, so its digit sum is <= bitlen(c) = j + 1;
    h-terms <= max h - 2 min h over both tables; (1 - A) c <= (1 - A) 2^j since A > 1."""
    return (D - An) * (1 << j) + An * (k + j + 1) + int(hn.max() - 2 * hn.min())


# tail(j + 1) - tail(j) = (D - An) 2^j + An < 0 once (An - D) 2^j > An, so tail decreases from J0 on
assert (An - D) * (1 << J0) > An, "tail not decreasing at J0"
assert tail(J0) <= Kn, f"tail bound {Fraction(tail(J0), D)} > K; raise J0"
bound = 1 + A + h[0][1] + K
print(f"step 1: E <= K = {K} in every case (k = {k}; max E over checked range = {Fraction(worst, D)}; tail from c = 2^{J0}).")
up = -((-bound.numerator * 10 ** 8) // bound.denominator)          # round up: this is an upper bound (AV-012)
print(f"        Hence lambda <= 1 + A + h0(1) + K = {bound} < {up // 10 ** 8}.{up % 10 ** 8:08d}")
assert str(bound) == cert["bound"]


# ---- step 2: direct check on real pairs (not part of the proof)
def carries(a, b):
    c = cy = 0
    while a or b or cy:
        t = (a & 1) + (b & 1) + cy; cy = t >> 1; c += cy; a >>= 1; b >>= 1
    return c


Phi = lambda x: A * s(x) + (h[0][x] if x < m else h[1][x % m])
random.seed(10)
pairs = [(a, b) for a in range(1, 2 * m) for b in range(a, 2 * m)]
pairs += [(random.getrandbits(random.randint(1, 48)) or 1, random.getrandbits(random.randint(1, 48)) or 1) for _ in range(100000)]
for a, b in pairs:
    c = carries(a, b)
    assert c <= Phi(a) + Phi(b) - Phi(a + b + c) + K, (a, b)
print(f"step 2: inequality holds directly on {len(pairs)} real pairs (check against slips only).")
