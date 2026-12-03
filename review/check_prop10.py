"""Independent check of THEOREMS.md Proposition 10 (lambda <= 384/115, C-039).

Written by the reviewer from the text of the proof and SPEC.md only; it shares
no code with tools/ or taxed-rs/ (AV-002). All arithmetic on the potential is
exact: every value is scaled by the common denominator D of the certificate.

What it checks, reading data/certificate_lambda_upper_flag.json:

  Potential: Phi(x) = A s(x) + h0[x]            if x <  2^k  ("small"),
             Phi(x) = A s(x) + h1[x mod 2^k]    if x >= 2^k  ("large").
  Target:    E(a, b) = c(a, b) - Phi(a) - Phi(b) + Phi(a (+) b) <= K.

  1. Case 1 (a, b both small): E computed exactly for all 127^2 pairs.
  2. Case 2 (at least one large; then a (+) b is large): the Lemma 8.2 bound
       B = (1-A)c + A[s(vl) - s(abl) + s(c >> k + ci)] + h1[vl] - h(a) - h(b)
     with c = cl + ch, for every state (al, flag_a, bl, flag_b) and every
     ch in 0..CHMAX (only ch = 0 when one is small and al + bl < 2^k, by
     Lemma 10.1(3)). Small states have al >= 1 (a >= 1); large have al >= 0.
     B depends on (al, bl) only via cl, abl and h(a) + h(b), so it is
     tabulated as F[abl][c] and maximised over c-windows.
  3. Tail, c > CHMAX (c >= ch > CHMAX >= 2^12 - 1): on 2^j <= c < 2^(j+1),
     B <= (1-A) 2^j + A (k + j + 1) + max h1 - 2 min(h0[1:], h1); checked
     negative at the first j, and step (1-A) 2^j + A checked negative.
  4. lambda <= 1 + Phi(1) + K, and min Phi (small x one by one; large x via
     s(x) >= s(x mod 2^k) + 1, attained at x = 2^k + xl), and the explicit
     bound M(n) <= (n (1 + Phi(1) + K) - min Phi - K).
  5. Direct tests of E <= K on real pairs, carries counted column by column:
     exhaustive a, b < EXH; random pairs; adversarial pairs (near powers of 2,
     small a with long runs of 1s in b from column k, both large with equal or
     overlapping high parts). Also tests Lemma 10.1(3) and Lemma 8.2 on them.
  6. M(n) <= (384 n - 269)/115 for every row of data/results.csv.

Run: python3 review/check_prop10.py [CHMAX] [EXH] [NRANDOM]
     defaults 8191, 400, 200000; about a minute.
"""
import csv, json, os, random, sys, time
from fractions import Fraction as Fr
from math import lcm

import numpy as np

T0 = time.time()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8191
EXH = int(sys.argv[2]) if len(sys.argv) > 2 else 400
NRANDOM = int(sys.argv[3]) if len(sys.argv) > 3 else 200000

cert = json.load(open(os.path.join(ROOT, "data", "certificate_lambda_upper_flag.json")))
k = int(cert["k"]); M = 1 << k
A = Fr(cert["A"]); K = Fr(cert["K"])
h0 = [Fr(x) for x in cert["h0"]]; h1 = [Fr(x) for x in cert["h1"]]
assert len(h0) == M and len(h1) == M
assert A > 1, "tail argument needs A > 1"
D = lcm(A.denominator, K.denominator, *(x.denominator for x in h0 + h1))
Ai = int(A * D); Ki = int(K * D)
H0 = [int(x * D) for x in h0]; H1 = [int(x * D) for x in h1]
fails = []


def pc(x):
    return bin(x).count("1")


def carries(a, b):
    """Carries of the column method, one column at a time (SPEC.md 1)."""
    n = cy = 0
    while a or b or cy:
        t = (a & 1) + (b & 1) + cy
        cy = t >> 1
        n += cy
        a >>= 1; b >>= 1
    return n


def phi(x):  # scaled by D
    return Ai * pc(x) + (H0[x] if x < M else H1[x & (M - 1)])


def E(a, b):  # scaled by D
    c = carries(a, b)
    return c * D - phi(a) - phi(b) + phi(a + b + c)


# ---- 1. both small, exact ----
e1 = max(E(a, b) for a in range(1, M) for b in range(1, M))
print(f"case 1: {(M-1)**2} small pairs, max E = {Fr(e1, D)}")
if e1 > Ki: fails.append("case 1")

# ---- 2. at least one large, Lemma 8.2 bound with ch in 0..CHMAX ----
CMAX = (k) + CHMAX  # cl <= k
cs = np.arange(CMAX + 1, dtype=np.int64)
pcv = np.vectorize(pc, otypes=[np.int64])
H1a = np.array(H1, dtype=np.int64)
F = np.empty((M, CMAX + 1), dtype=np.int64)  # F[abl][c] = B + h(a) + h(b)
for abl in range(M):
    t = abl + (cs & (M - 1))
    vl = t & (M - 1); ci = t >> k
    F[abl] = (D - Ai) * cs + Ai * (pcv(vl) - pc(abl) + pcv((cs >> k) + ci)) + H1a[vl]
# windowed max over c in [cl, cl + CHMAX], cl in 0..k
WMAX = np.array([[F[abl, cl:cl + CHMAX + 1].max() for cl in range(k + 1)] for abl in range(M)])

e2 = None; npairs = 0; worst2 = None
states = [(x, 0) for x in range(1, M)] + [(x, 1) for x in range(M)]
for al, fa in states:
    ha = H1[al] if fa else H0[al]
    for bl, fb in states:
        if not (fa or fb):
            continue
        npairs += 1
        hb = H1[bl] if fb else H0[bl]
        cl = carries(al, bl); abl = (al + bl) & (M - 1)
        if (not fa or not fb) and al + bl < M:
            val = F[abl, cl]  # ch = 0 forced (Lemma 10.1(3))
        else:
            val = WMAX[abl, cl]
        val = int(val) - ha - hb
        if e2 is None or val > e2:
            e2 = val; worst2 = (al, fa, bl, fb)
print(f"case 2/3: {npairs} state pairs x ch in 0..{CHMAX}, max bound = {Fr(e2, D)} at (al,large?,bl,large?) = {worst2}")
if e2 > Ki: fails.append("case 2")

# ---- 3. tail c > CHMAX ----
j0 = CHMAX.bit_length() if CHMAX + 1 == 1 << CHMAX.bit_length() else None
assert j0 is not None, "CHMAX must be 2^j - 1"
mx1 = max(h1); mn = min(h0[1:] + h1)
Dh = mx1 - 2 * mn
Tj = (1 - A) * 2 ** j0 + A * (k + j0 + 1) + Dh
step = (1 - A) * 2 ** j0 + A
print(f"tail: c >= 2^{j0}: max h1 - 2 min h = {Dh} ({float(Dh):.3f}); bound at 2^{j0} = {Tj} ({float(Tj):.2f}); step = {float(step):.2f}")
if not (Tj <= K and step < 0): fails.append("tail")
# smallest j for which the tail argument would already work
jmin = next(j for j in range(1, 64) if (1 - A) * 2 ** j + A * (k + j + 1) + Dh <= K and (1 - A) * 2 ** j + A < 0)
print(f"      (tail would already close from c >= 2^{jmin})")

# ---- 4. bound and min Phi ----
phi1 = A + h0[1]
lam = 1 + phi1 + K
small_min = min((A * pc(x) + h0[x], x) for x in range(1, M))
large_min = min((A * (pc(xl) + 1) + h1[xl], xl) for xl in range(M))
minphi = min(small_min[0], large_min[0])
print(f"Phi(1) = {phi1}; lambda <= 1 + Phi(1) + K = {lam} = {float(lam):.10f}")
print(f"min Phi small = {small_min[0]} at x={small_min[1]}; min Phi large = {large_min[0]} at x={M + large_min[1]}")
print(f"explicit: M(n) <= {lam} n - ({minphi + K})")
if lam != Fr(384, 115) or minphi != Fr(269, 115) or phi1 != minphi: fails.append("bound/minphi")
# safe decimal: round 384/115 up at 5 places
print(f"384/115 = {float(Fr(384,115)):.12f}; rounded up to 5 dp: 3.33914 {'OK' if Fr(333914,100000) >= Fr(384,115) else 'WRONG'}")

# ---- 5. direct tests on real pairs ----
rng = random.Random(10)
worst = (None, None); n_tested = 0; maxE = None; l83 = l82 = 0


def test(a, b):
    global maxE, worst, n_tested, l83, l82
    e = E(a, b); n_tested += 1
    if maxE is None or e > maxE:
        maxE, worst = e, (a, b)
    # Lemma 10.1(3) and Lemma 8.2 on this pair
    al, bl = a & (M - 1), b & (M - 1); c = carries(a, b); cl = carries(al, bl); ch = c - cl
    if (a < M or b < M) and al + bl < M and ch != 0: l83 += 1
    abl = (a + b) & (M - 1); vl = (abl + (c & (M - 1))) & (M - 1); ci = (abl + (c & (M - 1))) >> k
    if pc(a + b + c) - pc(a + b) > pc(vl) - pc(abl) + pc((c >> k) + ci): l82 += 1


for a in range(1, EXH):
    for b in range(1, EXH):
        test(a, b)
n_exh = n_tested
for _ in range(NRANDOM):
    t = rng.randrange(6)
    if t == 0:
        a = rng.randrange(1, 1 << rng.randrange(1, 64)); b = rng.randrange(1, 1 << rng.randrange(1, 64))
    elif t == 1:  # near powers of two
        a = max(1, (1 << rng.randrange(1, 40)) + rng.randrange(-200, 200))
        b = max(1, (1 << rng.randrange(1, 40)) + rng.randrange(-200, 200))
    elif t == 2:  # small a, b with a run of 1s from column k
        a = rng.randrange(1, M)
        b = (((1 << rng.randrange(1, 30)) - 1) << k) | rng.randrange(M)
        b ^= rng.randrange(2) << (k + rng.randrange(40))
        b = max(b, 1)
    elif t == 3:  # both large, equal high parts
        hi = rng.randrange(1, 1 << rng.randrange(1, 40))
        a = (hi << k) | rng.randrange(M); b = (hi << k) | rng.randrange(M)
    elif t == 4:  # both large, overlapping all-ones high parts
        a = (((1 << rng.randrange(1, 40)) - 1) << k) | rng.randrange(M)
        b = (((1 << rng.randrange(1, 40)) - 1) << k) | rng.randrange(M)
    else:  # a large, b = a or a +- small
        a = rng.randrange(M, 1 << rng.randrange(8, 50)); b = max(1, a + rng.randrange(-3, 4))
    test(a, b)
# also: sums of reachable-looking values (both small, sum large) handled by exhaustive part
print(f"direct: {n_tested} real pairs ({n_exh} exhaustive a,b < {EXH}), max E = {Fr(maxE, D)} at {worst}; "
      f"Lemma 10.1(3) violations {l83}, Lemma 8.2 violations {l82}")
if maxE > Ki or l83 or l82: fails.append("direct")

# ---- 6. results.csv ----
bad = 0; rows = 0; tight = None
with open(os.path.join(ROOT, "data", "results.csv")) as f:
    for r in csv.DictReader(f):
        n, m = int(r["n"]), int(r["max"]); rows += 1
        if 115 * m > 384 * n - 269: bad += 1
        gap = Fr(384 * n - 269, 115) - m
        if n > 1 and (tight is None or gap < tight[0]): tight = (gap, n)
print(f"results.csv: {rows} rows, {bad} with M(n) > (384n-269)/115; smallest slack for n>1: {float(tight[0]):.3f} at n={tight[1]}")
if bad: fails.append("results.csv")

print(f"\nVERDICT: {'ALL CHECKS PASS' if not fails else 'FAILED: ' + ', '.join(fails)}  ({time.time() - T0:.1f} s)")
