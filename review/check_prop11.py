#!/usr/bin/env python3
"""Independent check of THEOREMS.md Proposition 11 (C-040; refutation of C-026).

Written by the reviewer without reading tools/ or taxed-rs/ (AV-002). Uses
only the definitions in SPEC.md: chain(1) = 1, step(x) = x + 1 + tau(x), tau
= number of trailing 1 bits.

What it checks
  1. Lemma 11.1 by brute force: for every y < 2^20 and the least L with
     y < 2^L - 1, step(y) <= 2^L - 1 (this implies it for every larger L).
  2. Merge point: for every s < 2^16, the chain from s meets the chain from 1
     at some m(s) <= 2s - 1 (s >= 1).
  3. Lemma 11.2 by direct comparison for 1 <= L <= 20: the chain terms in
     (2^L - 1, 2^(L+1) - 1] equal {2^L + y : y on the chain from L, y <= 2^L - 1}.
  4. The density by exact integer recursion. W(L) = w-sum of chain terms
     <= 2^L - 1 (w = 1, or w = 1 on odd numbers). Instead of a correction
     term, this computes W(L+1) = W(L) + P_L directly, where P_L is the
     w-sum of the chain from L up to 2^L - 1, obtained as
        (w-sum of chain from L before it meets the chain from 1 at m)
        + W(L) - (w-sum of chain from 1 below m),
     all as Python integers; then D = lim W(L)/2^L lies in
     [W(K)/2^K - t, W(K)/2^K + t] with t = sum_{L>=K} (m(L)-1)/2^(L+1)
     <= sum_{L>=K} L/2^L = (K+1)/2^(K-1). Exact Fractions throughout.
  5. Recursion vs a direct run of the chain: positions of 2^L - 1 and odd
     counts for L <= 26 (about 22 million steps, the slow part).
  6. N(x) - D x along the direct run (sup over x <= 2^26), to see the
     O((log x)^2) claim is plausible.
  7. Decides whether 86/255, 7/30 and 119/172 are excluded; prints the
     differences, T(40), N(2^L-1) - 86(2^L-1)/255 for L = 32..40, the
     Delta sequence and the Fermat-number closed form of the Remark
     (as a numerical comparison only, not a proof).

Run:  python3 review/check_prop11.py      (about 30 s)
Last line is "VERDICT: ..." .
"""
from fractions import Fraction
import sys
import time

import numpy as np


def tau(x):
    # trailing ones of x = bit length of (x ^ (x+1)) - 1
    return (x ^ (x + 1)).bit_length() - 1


def step(x):
    return x + 1 + tau(x)


def trunc(fr, digits):
    """Decimal string of a nonnegative Fraction, truncated (never rounded up)."""
    q = (fr.numerator * 10 ** digits) // fr.denominator
    s = str(q).rjust(digits + 1, "0")
    return s[:-digits] + "." + s[-digits:]


def sci(fr, sig=4):
    """Fraction > 0 to 'a.bcd e-N', truncated."""
    e = 0
    f = Fraction(fr)
    while f >= 10:
        f /= 10
        e += 1
    while f < 1:
        f *= 10
        e -= 1
    return trunc(f, sig - 1) + "e" + str(e)


fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("  FAIL:", msg)


t0 = time.time()

# ---------- 1. Lemma 11.1 (vectorised) ----------
Y = np.arange(0, 1 << 20, dtype=np.int64)
tY = np.zeros_like(Y)
z = Y.copy()
while True:
    mask = (z & 1) == 1
    if not mask.any():
        break
    tY += mask
    z = np.where(mask, z >> 1, 0)
stepY = Y + 1 + tY
# least L with y < 2^L - 1, i.e. 2^L >= y + 2
Lmin = np.ceil(np.log2(Y + 2)).astype(np.int64)
# fix any float slip
Lmin = np.where((1 << Lmin) < Y + 2, Lmin + 1, Lmin)
Lmin = np.where((1 << (Lmin - 1)) >= Y + 2, Lmin - 1, Lmin)
ok1 = bool(np.all(stepY <= (1 << Lmin) - 1))
# spot-check tau against scalar version
for y in (0, 1, 2, 3, 7, 11, 1023, 1022, 12345):
    check(int(tY[y]) == tau(y), f"tau mismatch at {y}")
check(ok1, "Lemma 11.1 fails for some y < 2^20")
print(f"1. Lemma 11.1, all y < 2^20: {'ok' if ok1 else 'FAIL'}")

# ---------- direct chain from 1 ----------
LMAX_DIRECT = 26
lim = (1 << LMAX_DIRECT) - 1
T_direct = {}
O_direct = {}
n = 0
nodd = 0
x = 1
nextpow = 1  # next L whose 2^L - 1 we wait for
sup_dev_track = []  # sample (x, n) pairs
small_chain = []  # terms below 2^21 for lemma 11.2
SMALL = 1 << 21
while x <= lim:
    n += 1
    nodd += x & 1
    if x < SMALL:
        small_chain.append(x)
    if x == (1 << nextpow) - 1:
        T_direct[nextpow] = n
        O_direct[nextpow] = nodd
        nextpow += 1
    elif x > (1 << nextpow) - 1:
        check(False, f"chain skipped 2^{nextpow}-1")
        nextpow += 1
    if (n & 1023) == 0:
        sup_dev_track.append((x, n, nodd))
    x = step(x)
print(f"   direct chain to 2^{LMAX_DIRECT}-1: {n} terms, {time.time()-t0:.1f} s")
chain1 = set(small_chain)
check(all(L in T_direct for L in range(1, LMAX_DIRECT + 1)),
      "some 2^L - 1 missing from the chain")
print(f"   (a) 2^L - 1 on the chain for all L <= {LMAX_DIRECT}: "
      f"{'ok' if all(L in T_direct for L in range(1, LMAX_DIRECT+1)) else 'FAIL'}")


def merge(s):
    """Walk the chain from s until it hits chain1; return (prefix list, m)."""
    pre = []
    y = s
    while y not in chain1:
        pre.append(y)
        y = step(y)
    return pre, y


# ---------- 2. merge point m(s) <= 2s - 1 ----------
ok2 = True
for s in range(1, 1 << 16):
    _, m = merge(s)
    if m > 2 * s - 1:
        ok2 = False
        check(False, f"m({s}) = {m} > 2s - 1")
        break
print(f"2. m(s) <= 2s-1 for 1 <= s < 2^16: {'ok' if ok2 else 'FAIL'}")

# ---------- 3. Lemma 11.2 ----------
ok3 = True
arr = np.array(small_chain, dtype=np.int64)
for L in range(1, 21):
    lo, hi = (1 << L) - 1, (1 << (L + 1)) - 1
    got = arr[(arr > lo) & (arr <= hi)].tolist()
    want = []
    y = L
    while y <= lo:
        want.append((1 << L) + y)
        y = step(y)
    if got != want:
        ok3 = False
        check(False, f"Lemma 11.2 fails at L = {L}")
    if want[-1] != hi:
        ok3 = False
        check(False, f"Lemma 11.2: last term not 2^(L+1)-1 at L = {L}")
print(f"3. Lemma 11.2, 1 <= L <= 20, direct comparison: {'ok' if ok3 else 'FAIL'}")

# ---------- 4. exact recursion ----------
K = 400
# prefix sums of chain from 1 below m: count and odd count
chain_sorted = small_chain  # increasing
idx = {v: i for i, v in enumerate(chain_sorted)}
odd_prefix = [0]
for v in chain_sorted:
    odd_prefix.append(odd_prefix[-1] + (v & 1))

W = {1: 1}
Wo = {1: 1}
mL = {}
for L in range(1, K):
    pre, m = merge(L)
    mL[L] = m
    check(m <= (1 << L) - 1, f"m(L) > 2^L - 1 at L = {L}")
    i = idx[m]  # number of chain-from-1 terms below m
    P = len(pre) + W[L] - i
    Po = sum(v & 1 for v in pre) + Wo[L] - odd_prefix[i]
    W[L + 1] = W[L] + P
    Wo[L + 1] = Wo[L] + Po

ok5 = all(W[L] == T_direct[L] and Wo[L] == O_direct[L]
          for L in range(1, LMAX_DIRECT + 1))
check(ok5, "recursion disagrees with direct chain")
print(f"5. recursion = direct run for T(L), odd counts, L <= {LMAX_DIRECT}: "
      f"{'ok' if ok5 else 'FAIL'}")

# rigorous interval, with the stated tail bound (K+1)/2^(K-1)
cen = Fraction(W[K], 1 << K)
ceno = Fraction(Wo[K], 1 << K)
tail = Fraction(K + 1, 1 << (K - 1))
Dlo, Dhi = cen - tail, cen + tail
Olo, Ohi = ceno - tail, ceno + tail
print(f"4. exact recursion to K = {K}, tail bound {sci(tail)}")
print(f"   D     in [{trunc(Dlo, 70)},\n            {trunc(Dhi, 70)}]")
print(f"   D_odd in [{trunc(Olo, 70)},\n            {trunc(Ohi, 70)}]")
# also at the author's cut-off 200
c200 = Fraction(W[200], 1 << 200)
t200 = Fraction(201, 1 << 199)
print(f"   with K = 200 only: width {sci(2*t200)}; D in "
      f"[{trunc(c200 - t200, 62)}, {trunc(c200 + t200, 62)}]")

# ---------- 7. decisions ----------
d1lo, d1hi = Dlo - Fraction(86, 255), Dhi - Fraction(86, 255)
d2lo, d2hi = Olo - Fraction(7, 30), Ohi - Fraction(7, 30)
rlo, rhi = Olo / Dhi, Ohi / Dlo
excl1 = d1lo > 0
excl2 = d2lo > 0
excl3 = rhi < Fraction(119, 172) or rlo > Fraction(119, 172)
check(excl1, "86/255 not excluded")
check(excl2, "7/30 not excluded")
check(excl3, "119/172 not excluded")
print(f"7. D - 86/255     in [{sci(d1lo,6)}, {sci(d1hi,6)}]  excluded: {excl1}")
print(f"   D_odd - 7/30   in [{sci(d2lo,6)}, {sci(d2hi,6)}]  excluded: {excl2}")
print(f"   D_odd/D in [{trunc(rlo, 15)}, {trunc(rhi, 15)}];"
      f" 119/172 = {trunc(Fraction(119,172), 15)}  excluded: {excl3}")
print(f"   (D-86/255)*2^32 = {trunc(d1lo * 2**32, 4)}..,"
      f" (D_odd-7/30)*2^64 = {trunc(d2lo * 2**64, 4)}..")
print(f"   T(40) by recursion = {W[40]}  (author's Rust: 370815686500;"
      f" match: {W[40] == 370815686500})")
check(W[40] == 370815686500, "T(40) differs from author's Rust figure")
devs = ", ".join(f"L={L}: {float(W[L] - Fraction(86*((1<<L)-1), 255)):.1f}"
                 for L in range(28, 41, 2))
print(f"   N(2^L-1) - 86(2^L-1)/255: {devs}")
Delta = [W.get(i + 1, 0) - (W[i] if i >= 1 else 0) for i in range(0, 12)]
print(f"   Delta(0..11) = {Delta}")
max_c = max(abs((W[L+1] - 2*W[L])) for L in range(1, K))
max_ratio = max(abs(W[L+1] - 2*W[L]) / L for L in range(1, K))
print(f"   max |c(L)| = {max_c}, max |c(L)|/L = {max_ratio:.3f} (bound 2)")
check(max_ratio <= 2, "|c(L)| <= 2L fails")

# Remark's closed form, numerical comparison only
Tfull = [0] + [W[L] for L in range(1, K + 1)]
Dl = [Tfull[i + 1] - Tfull[i] for i in range(0, 12)]
cf = Fraction(1) - sum(Fraction(Dl[i], 2 ** (2 ** i) + 1) for i in range(0, 9))
# terms i >= 9 are < 2^(i+1)/2^(2^i), negligible beyond 10^-150
print(f"   Remark closed form (9 terms) - centre = {float(cf - cen):.3e}"
      f" (|.| < 1e-58 expected; agrees: {abs(cf - cen) < Fraction(1, 10**58)})")

# ---------- 6. N(x) - D x along the direct run ----------
Df = float(cen)
Do = float(ceno)
sup = max(abs(nn - Df * xx) for xx, nn, _ in sup_dev_track)
supo = max(abs(oo - Do * xx) for xx, _, oo in sup_dev_track)
print(f"6. sup |N(x) - D x| over sampled x <= 2^{LMAX_DIRECT}: {sup:.2f};"
      f" odd: {supo:.2f}  ((log2 x)^2 = {LMAX_DIRECT**2})")

print(f"Runtime {time.time()-t0:.1f} s")
if fails:
    print("VERDICT: FAIL -", "; ".join(fails))
    sys.exit(1)
print("VERDICT: PASS - lemmas hold in range, recursion matches direct chain, "
      "86/255, 7/30 and 119/172 all excluded")
