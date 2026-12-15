#!/usr/bin/env python3
"""Independent referee check of Proposition 13 (chain series). Shares no code with tools/ or taxed-rs/.
Chain: step(x) = x + 1 + (trailing 1 bits of x). Weights: w = 1 ("all") and w = odd indicator.
Exact tests: Lemma 13.1 (every x < 4096, several b), (a) and (b) against a direct chain run (L <= 20),
the recursions to L < 1500, (c) as exact finite identities and as numerics against the chain,
the listed expansions, and the Remark. Prints "VERDICT: PASS" and exits 0 only if all hold."""
import sys
from fractions import Fraction

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg); print("FAIL:", msg)

def tau(x):
    t = 0
    while x & 1: x >>= 1; t += 1
    return t
def step(x): return x + 1 + tau(x)
W = {"all": lambda x: 1, "odd": lambda x: x & 1}

LMAX = 21
LIM = (1 << LMAX) - 1
chain = [1]
while chain[-1] < LIM: chain.append(step(chain[-1]))
check(chain[:7] == [1, 3, 6, 7, 11, 14, 15], "chain start")
check(chain[-1] == LIM, "chain hits 2^21-1")

def run_from(x, b):
    """terms strictly after x, up to and including 2^b-1, on the chain from x"""
    top = (1 << b) - 1
    out = []
    while x < top:
        x = step(x); out.append(x)
    check(x == top, f"chain from start hits 2^{b}-1 exactly")
    return out

res = {}
for name, w in W.items():
    # direct T(L), Delta(L)
    T = [0] * (LMAX + 1)
    for L in range(1, LMAX + 1):
        T[L] = sum(w(c) for c in chain if c <= (1 << L) - 1)
    Dl = [T[i + 1] - T[i] for i in range(LMAX)]
    if name == "all":
        check(Dl[:8] == [1, 1, 2, 3, 6, 11, 22, 43], "Delta all start")
    a = lambda L: 1 if L == 0 else w(L)
    def P(x):
        s, i = 0, 0
        while x:
            if x & 1: s += Dl[i]
            x >>= 1; i += 1
        return s
    # Lemma 13.1, P defined from its definition P*(x) = T(b) - R_b(x), any b >= bitlength
    for x in range(0, 4096):
        for b in (x.bit_length(), x.bit_length() + 1, x.bit_length() + 3):
            if b >= 16: continue
            R = sum(w(c) for c in run_from(x, b))
            check(T[b] - R == P(x), f"Lemma 13.1 {name} x={x} b={b}")
    # (a) against the direct chain
    for L in range(LMAX):
        check(Dl[L] == a(L) + T[L] - P(L), f"(a) {name} L={L}")
    # (b) formula for e
    def e_formula(L, Dl_, P_):
        t = tau(L)
        if name == "all": return 1 - P_(t)
        if L == 0: return 1
        if L % 2 == 0: return 0
        return 1 + (t & 1) - P_(t)
    for L in range(LMAX - 1):
        e = 2 * Dl[L] - Dl[L + 1]
        check(e == a(L) - a(L + 1) + a(tau(L)) - P(tau(L)), f"(b) general {name} L={L}")
        check(e == e_formula(L, Dl, P), f"(b) special {name} L={L}")
    res[name] = (T, Dl)

# long recursion from (a) alone, both weights, to 1500; all exact integers
N = 1500
long = {}
for name, w in W.items():
    a = lambda L, w=w: 1 if L == 0 else w(L)
    Dl = [1]; T = [0, 1]
    def P(x, Dl=Dl):
        s, i = 0, 0
        while x:
            if x & 1: s += Dl[i]
            x >>= 1; i += 1
        return s
    for L in range(1, N):
        Dl.append(a(L) + T[L] - P(L)); T.append(T[L] + Dl[L])
    # agree with direct run
    check(Dl[:LMAX] == res[name][1], f"recursion = direct, {name}")
    es = []
    for L in range(N - 1):
        e = 2 * Dl[L] - Dl[L + 1]
        t = tau(L)
        if name == "all": f = 1 - P(t)
        else: f = 1 if L == 0 else (0 if L % 2 == 0 else 1 + (t & 1) - P(t))
        check(e == f, f"(b) {name} L={L}")
        es.append(e)
        check(abs(e) <= t + 2, f"|e| bound {name} L={L}")
        check(0 <= Dl[L] <= 2 ** L, f"Delta bound {name} L={L}")
    long[name] = (Dl, T, es)

# listed values
eA = long["all"][2]; eO = long["odd"][2]
check(eA[:16] == [1,0,1,0,1,0,1,-1,1,0,1,0,1,0,1,-1], "listed e(i)")
check(eA[31] == -2, "e(31) = -2")
check([1 - (lambda t: sum(long['all'][0][i] for i in range(t.bit_length()) if t >> i & 1))(t) for t in range(11)]
      == [1,0,0,-1,-1,-2,-2,-3,-2,-3,-3], "e(2^t-1) list")
check(eO[:14] == [1,1,0,0,0,1,0,0,0,1,0,0,0,1], "listed e_odd(i)")
nzA = {i: v for i, v in enumerate(eA) if v not in (0, 1) or i in (7, 15)}
check(all(eA[i] == 1 for i in range(0, 64, 2)) and all(eA[i] in (0, 1, -1, -2, -3) for i in range(0, 64)), "e even i = 1")
check(all(eO[i] == 0 for i in range(2, N - 1, 2)), "e_odd even i >= 2 is 0")
check(all(eO[i] == 1 for i in range(1, N - 1, 4)), "e_odd(i)=1 for i = 1 mod 4")
print("e_odd nonzero up to 60:", [(i, eO[i]) for i in range(60) if eO[i]])
print("e nonzero-not-1 up to 80:", [(i, eA[i]) for i in range(80) if eA[i] != 1 and eA[i] != 0])

# (c): exact finite identities.  M = 2^I
for name in ("all", "odd"):
    Dl, T, es = long[name]
    w = W[name]
    a = lambda L: 1 if L == 0 else w(L)
    def P(x):
        s, i = 0, 0
        while x:
            if x & 1: s += Dl[i]
            x >>= 1; i += 1
        return s
    for I in range(1, 9):
        M = 1 << I
        lhs = sum(Fraction(a(L) - P(L), 2 ** (L + 1)) for L in range(M))
        check(lhs == Fraction(T[M], 2 ** M), f"T(M)/2^M finite identity {name} I={I}")
        sig = 1 - Fraction(1, 2 ** M)
        aa = sum(Fraction(a(L), 2 ** (L + 1)) for L in range(M))
        pp = sum(Fraction(P(L), 2 ** (L + 1)) for L in range(M))
        alt = sum(Fraction(Dl[i], 1) * sig / (2 ** (2 ** i) + 1) for i in range(I))
        check(pp == alt, f"S_i = sigma/(X+1) finite {name} I={I}")
    # telescoping step exactly, per i
    for i in range(0, 11):
        X = 2 ** (2 ** i); X1 = X * X
        lhs = Fraction(Dl[i], X + 1)
        rhs = Fraction(Dl[i], X - 1) - Fraction(Dl[i + 1], X1 - 1) - Fraction(es[i], X1 - 1)
        check(lhs == rhs, f"telescoping step {name} i={i}")
    # the two series agree and match the chain count
    I = 11
    Dsum1 = sum(Fraction(es[i], 2 ** (2 ** (i + 1)) - 1) for i in range(I))
    const = Fraction(0) if name == "all" else Fraction(-1, 6)
    Dval = const + Dsum1
    first = (Fraction(5, 6) if name == "odd" else Fraction(1)) - sum(Fraction(Dl[i], 2 ** (2 ** i) + 1) for i in range(I))
    check(abs(first - Dval) < Fraction(1, 2 ** 2000), f"two forms agree {name}")
    # compare with chain: |T(L) - D 2^L| <= 2(L+1) (Prop 11), L = 21 from the direct run
    T21 = res[name][0][21 - 0] if False else res[name][0][LMAX]
    check(abs(T21 - Dval * 2 ** LMAX) <= 2 * (LMAX + 1), f"series vs direct chain count {name}: {float(T21 - Dval*2**LMAX):.3f}")
    # also at every L<=21 the finite sum identity of the series: T(L)/2^L - D is tiny
    for L in range(8, LMAX + 1):
        check(abs(res[name][0][L] - Dval * 2 ** L) < 2 * L + 2, f"drift {name} L={L}")
    print(name, "D =", float(Dval))
    # expansions
    if name == "all":
        pred = Fraction(1, 3) + Fraction(1, 255) + Fraction(1, 2**32 - 1) + Fraction(1, 2**128 - 1) - Fraction(1, 2**256 - 1) + Fraction(1, 2**512 - 1)
        check(abs(Dval - pred) < Fraction(1, 2 ** 2040), "expansion of D")
        check(abs(Dval - Fraction(86, 255) - Fraction(1, 2**32 - 1) - Fraction(1, 2**128)) < Fraction(1, 2**250), "D near-miss eps")
    else:
        pred = Fraction(-1, 6) + Fraction(1, 3) + Fraction(1, 15) + Fraction(1, 2**64 - 1) + Fraction(1, 2**1024 - 1)
        check(abs(Dval - pred) < Fraction(1, 2 ** 2040), "expansion of D_odd")
    # decimals from Prop 11 as an independent cross-check (truncated, 25 digits)
    ref = {"all": "0.3372549021936149574335699", "odd": "0.2333333333333333333875434"}[name]
    check(abs(Dval - Fraction(ref)) < Fraction(1, 10**24), f"decimal value {name}")
    if name == "all": DA = Dval
    else: DO = Dval
check(abs(DO / DA - Fraction("0.6918604646")) < Fraction(1, 10**9), "ratio")

# try to break: the claimed constants and a wrong variant must NOT fit
Dl, T, es = long["all"]
bad = sum(Fraction(es[i] if i != 7 else 1, 2 ** (2 ** (i + 1)) - 1) for i in range(11))
check(abs(bad - DA) > Fraction(1, 2 ** 300), "sign flip at i=7 would break D (sanity)")

# (d)/(e) combinatorial core: coefficient of x^n in sum f(i) x^{2^{i+1}}/(1-x^{2^{i+1}}) is g(v2(n)); not eventually
# recurrent for (alpha,beta) in a small set because f(k) != 0 infinitely often
for (al, be) in [(1, 0), (0, 1), (1, 1), (1, -1), (2, 3), (-1, 1)]:
    f = [al * eA[i] + be * eO[i] for i in range(N - 1)]
    if al != 0:
        check(all(f[i] == al for i in range(2, 400, 2)), f"f nonzero at even i, {(al, be)}")
    else:
        check(all(f[i] == be for i in range(1, 400, 4)), f"f nonzero at 1 mod 4, {(al, be)}")
    g = [0]
    for i in range(400): g.append(g[-1] + f[i])
    def coef(n):
        v = (n & -n).bit_length() - 1
        return g[v]
    # sanity of the coefficient formula: brute force
    for n in range(1, 300):
        c = sum(f[i] for i in range(9) if n % (2 ** (i + 1)) == 0)
        check(c == coef(n), "coefficient formula")
    # equal strings after 2^k and 2^{k+1}, and the j = 2^k mismatch g(k+1) vs g(k) <=> f(k) != 0
    for k in range(10, 40):
        for j in (1, 2, 3, 7, 100):
            check(coef(2**k + j) == coef(2**(k+1) + j), "shift equality")
        check(coef(2**(k+1)) - coef(3 * 2**k) == f[k], "mismatch equals f(k)")

# the divisibility used in (d): X_{i+1}-1 | X_I - 1 for i < I
for I in range(1, 8):
    for i in range(I):
        check((2 ** (2 ** I) - 1) % (2 ** (2 ** (i + 1)) - 1) == 0, "divisibility")

if fails:
    print("VERDICT: FAIL", len(fails)); sys.exit(1)
print("VERDICT: PASS"); sys.exit(0)
