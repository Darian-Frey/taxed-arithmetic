"""Independent check of THEOREMS.md Proposition 8 (lambda <= 64/19).

Written from the text of the proof only; shares no code with tools/ or taxed-rs/.
Run: python3 review/check_prop8.py [CHMAX] [NRANDOM]
"""
import json, os, random, sys
from fractions import Fraction as F
from math import lcm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8191
N_RANDOM = int(sys.argv[2]) if len(sys.argv) > 2 else 200000

cert = json.load(open(os.path.join(ROOT, "data", "certificate_lambda_upper.json")))
k = int(cert["k"]); A = F(cert["A"]); K = F(cert["K"]); h = [F(x) for x in cert["h"]]
M = 1 << k
assert len(h) == M and A >= 0


def carries(a, b):
    """Column-method carry count, one column at a time."""
    cnt = cy = 0
    while a or b or cy:
        t = (a & 1) + (b & 1) + cy
        cy = t >> 1
        cnt += cy
        a >>= 1; b >>= 1
    return cnt


def s(x):
    return bin(x).count("1")


def oplus(a, b):
    return a + b + carries(a, b)


def Phi(x):
    return A * s(x) + h[x % M]


# 0. Bookkeeping
bound = 1 + A + h[1] + K
print("k =", k, " A =", A, " K =", K, " h(1) =", h[1], " 1+A+h(1)+K =", bound, bound == F(64, 19))

# Scale to integers.
D = lcm(A.denominator, *(x.denominator for x in h))
Ai = int(A * D); hi = [int(x * D) for x in h]
assert all(F(v, D) == x for v, x in zip(hi, h)) and F(Ai, D) == A

# Sanity: carries() agrees with F3.
rng = random.Random(1)
for _ in range(20000):
    a, b = rng.randrange(1, 1 << 40), rng.randrange(1, 1 << 40)
    assert carries(a, b) == s(a) + s(b) - s(a + b)

# 1. Exhaustive E(al, bl, ch) for ch <= CH_MAX (scaled by D, exact).
best = None; worst_lo = None; argbest = []
zeros = 0
for al in range(M):
    for bl in range(M):
        cl = carries(al, bl)           # includes the carry out of column k-1
        abl = (al + bl) % M
        base = -hi[al] - hi[bl] - Ai * s(abl)
        for ch in range(CH_MAX + 1):
            c = cl + ch
            cm = c % M
            vl = (abl + cm) % M
            ci = (abl + cm) >> k
            E = (D - Ai) * c + Ai * (s(vl) + s((c >> k) + ci)) + hi[vl] + base
            if best is None or E > best:
                best = E; argbest = [(al, bl, ch)]
            elif E == best and len(argbest) < 50:
                argbest.append((al, bl, ch))
            if E == 0:
                zeros += 1
print("max E over al,bl<%d, ch<=%d: %s ; attained at (al,bl,ch) e.g. %s ; #E==0: %d"
      % (M, CH_MAX, F(best, D), argbest[:8], zeros))
assert F(best, D) <= K

# 2. Own tail argument. For c >= 2^J: s(vl) <= k, s(abl) >= 0,
# floor(c/2^k)+ci <= c/2^k + 1 < 2^bitlen(c) so its digit sum <= bitlen(c) <= log2(c)+1.
# E <= (1-A)c + A(k + log2(c) + 1) + max h - 2 min h =: g(c); g is decreasing for
# c > A/((A-1) ln 2) (about 2.05), so for c >= 2^J it suffices that g(2^J) < 0.
J = (CH_MAX + 1).bit_length() - 1   # ch > CH_MAX implies c >= ch >= 2^J
assert (1 << J) == CH_MAX + 1 or (1 << J) <= CH_MAX + 1
c0 = 1 << J
g = (1 - A) * c0 + A * (k + J + 1) + max(h) - 2 * min(h)
print("tail: J =", J, " g(2^J) =", float(g), " ok:", g < 0)
assert g < 0
# The proof's own tail figure at j = 12.
g12 = (1 - A) * 4096 + A * (k + 13) + max(h) - 2 * min(h)
print("proof's tail bound at j=12:", float(g12))
# Where does the crude tail first go negative?
j = 1
while (1 - A) * (1 << j) + A * (k + j + 1) + max(h) - 2 * min(h) >= 0:
    j += 1
print("crude tail bound first negative at j =", j)

# 3. Direct test on real pairs: c(a,b) <= Phi(a)+Phi(b)-Phi(a+b+c) + K.
def test(a, b):
    c = carries(a, b)
    lhs = c - (Phi(a) + Phi(b) - Phi(a + b + c))
    return lhs


worst = None
pairs = []
for a in range(1, 600):
    for b in range(1, 600):
        pairs.append((a, b))
for e in range(1, 70):
    for d in range(0, 6):
        x = (1 << e) - 1 - d
        if x < 1: continue
        for y in [1, 2, 3, x, (1 << e) - 1, (1 << (e + 1)) - 1, 1 << e, (1 << e) + 1]:
            pairs.append((x, y))
# Pairs whose low 7 bits are the maximisers, with random high parts producing many carries.
for (al, bl, ch) in argbest[:50]:
    for t in range(200):
        L = rng.randrange(1, 60)
        ha = rng.randrange(0, 1 << L); hb = rng.randrange(0, 1 << L)
        if t % 3 == 0: ha = (1 << L) - 1; hb = rng.randrange(0, 1 << L)
        pairs.append(((ha << k) | al or 1, (hb << k) | bl or 1))
for _ in range(N_RANDOM):
    L = rng.choice([8, 12, 20, 40, 80, 200])
    a = rng.randrange(1, 1 << L); b = rng.randrange(1, 1 << L)
    if rng.random() < 0.3:
        a |= ((1 << rng.randrange(L)) - 1)
        b |= ((1 << rng.randrange(L)) - 1)
    pairs.append((a, b))
# Pairs that actually occur in dearest bracketings: totals from S(n) via a small exact search.
S = [None, {1}]
for n in range(2, 41):
    T = set()
    for i in range(1, n // 2 + 1):
        for x in S[i]:
            for y in S[n - i]:
                pairs.append((x, y))
                T.add(oplus(x, y))
    S.append(T)
for a, b in pairs:
    v = test(a, b)
    if worst is None or v > worst[0]:
        worst = (v, a, b)
print("direct test: %d pairs, max of c - [Phi(a)+Phi(b)-Phi(v)] = %s at a=%d b=%d"
      % (len(pairs), worst[0], worst[1], worst[2]))
assert worst[0] <= K

# 4. results.csv: M(n) <= n(1+Phi(1)+K) - K - Phi(M(n)).
P1 = Phi(1); bad = 0; rows = 0; maxratio = F(0); slack_min = None
for line in open(os.path.join(ROOT, "data", "results.csv")).read().split("\n")[1:]:
    if not line: continue
    f = line.split(","); n = int(f[0]); Mn = int(f[3]); rows += 1
    rhs = n * (1 + P1 + K) - K - Phi(Mn)
    if Mn > rhs: bad += 1
    sl = rhs - Mn
    if slack_min is None or sl < slack_min[0]: slack_min = (sl, n)
    maxratio = max(maxratio, F(Mn, n))
# Brute force check of M(n) for n <= 40 against the file
mism = sum(1 for line in open(os.path.join(ROOT, "data", "results.csv")).read().split("\n")[1:41]
           if line and max(S[int(line.split(",")[0])]) != int(line.split(",")[3]))
print("results.csv: %d rows, violations %d, min slack %s at n=%d, max M(n)/n = %.6f, M(n) mismatches vs own brute force n<=40: %d"
      % (rows, bad, float(slack_min[0]), slack_min[1], float(maxratio), mism))
