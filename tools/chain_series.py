#!/usr/bin/env python3
"""The series for the chain densities (THEOREMS.md Proposition 13, C-042).

Usage: python3 tools/chain_series.py [LMAX]     (default 1200; about 2 s)

Proposition 13 is proved by hand; everything here guards against slips. For both weights (all
terms; odd terms only), in exact arithmetic:

1. Delta(i), counted on a direct run of the chain, against Delta(L) = a(L) + T(L) - P(L), i < 22.
2. The digit rule P(x) = sum of Delta(i) over the 1 bits i of x, for every x < 2^12, where P(x) is
   computed from its definition by running the chain from x.
3. Delta(L) from the merge of the chain from L with the main chain, for every L < LMAX, against the
   same recursion, and e(L) = 2 Delta(L) - Delta(L + 1) against its formula in tau(L).
4. The partial sums of the series against the interval for the density obtained from T(LMAX).
"""
import sys
from fractions import Fraction as F

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1200
DIRECT, XBITS = 22, 12


def require(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def tau(x):
    """number of trailing 1 bits"""
    return (~x & (x + 1)).bit_length() - 1


def step(x):
    return x + 1 + tau(x)


def run(name, w, const, target):
    a = lambda L: 1 if L == 0 else w(L)
    # the recursion of Proposition 13
    delta, T = [], [0]

    def P(x):
        return sum(delta[i] for i in range(x.bit_length()) if x >> i & 1)

    for L in range(LMAX + 1):
        delta.append(a(L) + T[L] - P(L))
        T.append(T[L] + delta[L])

    # 1. direct run of the chain
    count, x = [0] * DIRECT, 1
    while x < 2 ** DIRECT:
        count[x.bit_length() - 1] += w(x)
        x = step(x)
    require(count == delta[:DIRECT], f"{name}: direct Delta {count} against {delta[:DIRECT]}")

    # 2. the digit rule, P from its definition
    for x0 in range(2 ** XBITS):
        after, y = 0, x0
        while y < 2 ** XBITS - 1:
            y = step(y)
            after += w(y)
        require(y == 2 ** XBITS - 1 and T[XBITS] - after == P(x0), f"{name}: digit rule at x = {x0}")

    # 3. Delta from the merge points, and the formula for e
    main, total, s, x = {0: 0}, {}, 0, 1
    while x < 4 * LMAX + 64:
        s += w(x)
        main[x] = s                                     # w-sum of chain terms <= x
        x = step(x)
    for L in range(1, LMAX + 1):
        own, y = 0, L
        while y not in main:
            own += w(y)
            y = step(y)
        require(own + T[L] - (main[y] - w(y)) == delta[L], f"{name}: Delta({L}) from the merge point")
    e = [2 * delta[L] - delta[L + 1] for L in range(LMAX)]
    for L in range(LMAX):
        t = tau(L)
        require(e[L] == a(L) - a(L + 1) + a(t) - P(t), f"{name}: formula for e({L})")
        require(abs(e[L]) <= t + 2, f"{name}: |e({L})| > tau + 2")

    # 4. the series against the interval from T(LMAX), tail bound (L + 1)/2^(L - 1)
    mid, tail = F(T[LMAX], 2 ** LMAX), F(LMAX + 1, 2 ** (LMAX - 1))
    m, part = 0, const
    while 2 ** (m + 1) <= 2 * LMAX:
        part += F(e[m], 2 ** 2 ** (m + 1) - 1)
        m += 1
        if m == target[0]:
            require(part == target[1], f"{name}: first {m} terms give {part}, not {target[1]}")
    require(abs(part - mid) <= tail, f"{name}: partial sum outside the interval")
    bad = part - 2 * F(e[7], 2 ** 256 - 1) if e[7] else None
    require(bad is None or abs(bad - mid) > tail, f"{name}: the sign at i = 7 is not tested")
    print(f"{name}: Delta = {', '.join(map(str, delta[:12]))}, ...")
    print(f"   e(0..31) = {e[:32]}")
    print(f"   e(2^t - 1), t = 0..{(LMAX).bit_length() - 1}: {[e[2 ** t - 1] for t in range(LMAX.bit_length())]}")
    print(f"   first {target[0]} terms = {target[1]}; {m} terms lie within (L + 1)/2^(L - 1), L = {LMAX}, of T(L)/2^L")


run("D    ", lambda x: 1, F(0), (3, F(86, 255)))
run("D_odd", lambda x: x & 1, F(-1, 6), (2, F(7, 30)))
print(f"Proposition 13: formulas and series confirmed for L < {LMAX}")
