#!/usr/bin/env python3
"""Exact chain densities (THEOREMS.md Proposition 11, C-040; refutes C-026).

The chain is 1, 3, 6, 7, 11, ...: x -> step(x) = x + 1 + tau(x), tau = trailing 1 bits.
Proposition 11 shows, for every L >= 1, that the chain terms in (2^L - 1, 2^(L+1) - 1] are
2^L + y for y running along the chain started at L, up to 2^L - 1. Hence, for any weight w
with w(2^L + y) = w(y) (here: 1 for every term, or 1 for odd terms),
    W(L+1) = 2 W(L) + c(L),   W(L) = sum of w over chain terms <= 2^L - 1,
    c(L) = (w-sum of the chain from L before it first meets the main chain, at m)
           - (w-sum of the main-chain terms below m),
with |c(L)| <= 2L. So the limit W(L)/2^L is
    D_w = W(1)/2 + sum_{L>=1} c(L)/2^(L+1) = W(LMAX)/2^LMAX + sum_{L>=LMAX} c(L)/2^(L+1),
and the last sum has absolute value at most sum_{L>=LMAX} L/2^L = (LMAX+1)/2^(LMAX-1).

The script computes c(L) exactly for every L < LMAX (the merge points are small), checks the
recursion against a direct run of the chain, and prints each density, and the share of odd
terms D_odd/D, as an exact interval of rational numbers (digits truncated, AV-012), compared
with the values conjectured in C-026. It also evaluates the closed form
D = 1 - sum_i Delta(i)/(2^(2^i) + 1) of the Remark, as a cross-check only.
Exact integer and Fraction arithmetic throughout. The checks the proof relies on stop the
script with an error; they are not asserts, so python -O cannot skip them.

Usage: chain_density.py [LMAX]   (default 400: intervals of width below 10^-117, about 2 s)
"""
import sys
from fractions import Fraction as F

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400


def require(cond, msg):
    if not cond:
        sys.exit(f"FAILED: {msg}")


def step(x):
    return x + 1 + ((~x & (x + 1)).bit_length() - 1)


main = []
x = 1
while x < 4 * LMAX + 64:           # merge points are at most 2^bitlen(L) - 1 < 2L, so this covers them
    main.append(x)
    x = step(x)
onmain = set(main)


def c(L, w):
    y, own = L, 0
    while y not in onmain:
        own += w(y)
        y = step(y)
    require(y <= 2 * L, f"merge point of L = {L} above 2L")   # Lemma 11.1: meets 2^bitlen(L) - 1 <= 2L - 1
    return own - sum(w(t) for t in main if t < y)


def density(w):
    W = {1: sum(w(t) for t in main if t <= 1)}
    for L in range(1, LMAX):
        cL = c(L, w)
        require(abs(cL) <= 2 * L, f"|c({L})| > 2L")
        W[L + 1] = 2 * W[L] + cL
    # D = W(LMAX)/2^LMAX + sum_{L >= LMAX} c(L)/2^(L+1); |tail| <= sum_{L >= LMAX} L/2^L = (LMAX + 1)/2^(LMAX - 1)
    mid = F(W[LMAX], 2 ** LMAX)
    tail = F(LMAX + 1, 2 ** (LMAX - 1))
    return W, mid - tail, mid + tail


def digits(q, d=30):
    """q rounded down to d decimal places (q >= 0)."""
    n = (q.numerator * 10 ** d) // q.denominator
    return f"{n // 10 ** d}.{n % 10 ** d:0{d}d}"


def sci_down(q):
    """q > 0 as m.mmm x 10^e with the digits truncated, not rounded."""
    e = 0
    while q >= 10: q /= 10; e += 1
    while q < 1: q *= 10; e -= 1
    return f"{digits(q, 3)}e{e}"


# direct check of the recursion (not part of the proof): positions of 2^L - 1 in the chain
x, i, cnt, odd = 1, 1, {}, {}
n_odd = 0
while x < 1 << 24:
    n_odd += x & 1
    if x & (x + 1) == 0:
        cnt[x.bit_length()] = i
        odd[x.bit_length()] = n_odd
    x = step(x)
    i += 1

ok = True
intervals = {}


def compare(name, lo, hi, claim):
    global ok
    side = "above" if lo > claim else ("below" if hi < claim else "NOT SEPARATED from")
    ok &= side != "NOT SEPARATED from"
    gap = min(abs(lo - claim), abs(hi - claim))
    print(f"{name}: limit lies in [{digits(lo)}, {digits(hi)}] (width {sci_down(hi - lo)})")
    print(f"           C-026 claimed {claim} = {digits(claim)}...; the limit is {side} it, by at least {sci_down(gap)}")


for name, w, direct, claim in (("all terms", lambda t: 1, cnt, F(86, 255)),
                               ("odd terms", lambda t: t & 1, odd, F(7, 30))):
    W, lo, hi = density(w)
    require(all(W[L] == direct[L] for L in range(1, 24)), f"{name}: recursion disagrees with the chain")
    intervals[name] = (lo, hi)
    compare(name, lo, hi, claim)
(dlo, dhi), (olo, ohi) = intervals["all terms"], intervals["odd terms"]
compare("odd share D_odd/D", olo / dhi, ohi / dlo, F(119, 172))

# closed form for all terms: D = 1 - sum Delta(i)/(2^(2^i) + 1), Delta(i) = T(i+1) - T(i), T(0) = 0
W, lo, hi = density(lambda t: 1)
T = {0: 0, **W}
closed = 1 - sum(F(T[i + 1] - T[i], 2 ** (2 ** i) + 1) for i in range(0, 8))
require(lo <= closed <= hi + F(1, 2 ** 200), "closed form disagrees")
print(f"closed form 1 - sum Delta(i)/(2^(2^i)+1), i <= 7: {digits(closed)} (agrees)")
print("chain densities: C-026 refuted" if ok else "chain densities: NOT decided")
