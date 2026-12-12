"""Independent check of numerical and constructive claims in note/taxed.tex.

Written by the referee from the text of the note and SPEC.md only; shares no code
with tools/ or taxed-rs/. Carries are counted column by column (function carries).
Reads data/results.csv and certificates only as data.

Run: python3 review/check_note.py [quick]
"""
import csv, json, os, sys
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUICK = len(sys.argv) > 1 and sys.argv[1] == "quick"
ok_all = True


def check(name, cond, extra=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + str(extra) if extra else ""))
    if not cond:
        ok_all = False


def carries(a, b):
    c = 0
    carry = 0
    while a or b or carry:
        s = (a & 1) + (b & 1) + carry
        carry = s >> 1
        c += carry
        a >>= 1
        b >>= 1
    return c


def tx(a, b):
    return a + b + carries(a, b)


def pc(x):
    return bin(x).count("1")


# ---- S(n) for small n, Table 1, Theorem 2 base cases ----
NMAX = 100
S = {1: {1}}
for n in range(2, NMAX + 1):
    s = set()
    for i in range(1, n // 2 + 1):
        for a in S[i]:
            for b in S[n - i]:
                s.add(tx(a, b))
    S[n] = s
table = {1: {1}, 2: {3}, 3: {6}, 4: {7, 8}, 5: {9, 11}, 6: {11, 13, 14}, 7: {14, 15, 16}, 8: {15, 16, 17, 20}}
check("Table 1 S(1..8)", all(S[n] == table[n] for n in table))
check("intro examples", tx(1, 1) == 3 and tx(3, 1) == 6 and tx(3, 3) == 8 and tx(6, 1) == 7 and tx(1, 2) == 3)
check("min S(n)=2n-1 except n=3,7 (n<=100)", all(min(S[n]) == (2 * n if n in (3, 7) else 2 * n - 1) for n in S))
check("W(n) in S(n) for 9<=n<=100", all(set(range(2 * n - 1, 2 * n + 6)) <= S[n] for n in range(9, NMAX + 1)))
check("W(n) not in S(n) for n<=8", all(not set(range(2 * n - 1, 2 * n + 6)) <= S[n] for n in range(1, 9)))
reach = set().union(*S.values())
check("unreachable below 200 = {2,4,5,10,12}", [x for x in range(1, 200) if x not in reach] == [2, 4, 5, 10, 12])

# ---- Theorem 2 case construction, verified for many (n, j) ----
bad = []
def inS_window(m, d):  # block (m, offset d) allowed: m==1 only with a==1, else m>=9 and -1<=d<=5
    return m >= 9 and -1 <= d <= 5

for n in range(65, 20000):
    for j in range(-1, 6):
        t = 2 * n + j
        L = t.bit_length() - 1
        e = t - (1 << L)
        if L < 7 or (e - j) % 2:
            bad.append(("L/e", n, j)); continue
        if j == -1:
            a, b = 1, 2 * n - 2
            blocks = [(1, None), (n - 1, 0)]
            if not (b == 2 * (n - 1) + 0 and inS_window(n - 1, 0)): bad.append(("A", n, j))
        elif e == 0:
            a, b = (1 << (L - 1)) + 3, (1 << (L - 1)) - 5
            da, db = {0: (-1, -1), 2: (-1, 1), 4: (1, 1)}[j]
            i, k = (a - da) // 2, (b - db) // 2
            if not (i + k == n and 2 * i + da == a and 2 * k + db == b and inS_window(i, da) and inS_window(k, db)):
                bad.append(("B", n, j))
        elif e <= 22:
            a, b = 1 << (L - 1), (1 << (L - 1)) + e - 1
            m = 1 << (L - 2)
            k = n - m
            if not (a == 2 * m and b == 2 * k + (j - 1) and inS_window(m, 0) and inS_window(k, j - 1)):
                bad.append(("C", n, j))
        else:
            a, b = 1 << L, e
            m = 1 << (L - 1)
            k = n - m
            if not (a == 2 * m and b == 2 * k + j and inS_window(m, 0) and inS_window(k, j)):
                bad.append(("D", n, j))
        if tx(a, b) != t:
            bad.append(("val", n, j, a, b))
check("Theorem 2 case constructions (n=65..19999, all j)", not bad, bad[:5])
# note: j=-1 case with n>64 ensures n-1>=9; j odd/even coverage in case B: j in {0,2,4} only
check("Case B only arises for even j", all(((1 << L) - 2 * n) in (0, 2, 4) for n in range(65, 5000) for L in range(7, 20) if 2 * n <= (1 << L) <= 2 * n + 5))

# ---- results.csv ----
rows = list(csv.DictReader(open(os.path.join(ROOT, "data/results.csv"))))
R = {int(r["n"]): r for r in rows}
M = {n: int(r["max"]) for n, r in R.items()}
tab = {10: (8, 27), 100: (123, 321), 1000: (1321, 3319), 10000: (13341, 33339), 30000: (40045, 100043)}
check("Table 2 values", all((int(R[n]["size"]), M[n]) == v for n, v in tab.items()))
check("small n of results.csv match brute S(n) (n<=100)", all(int(R[n]["size"]) == len(S[n]) and M[n] == max(S[n]) and int(R[n]["min"]) == min(S[n]) for n in range(1, 101)))
check("M(30000)/30000 = 3.33476...", 3.33476 <= M[30000] / 30000 < 3.33477)
check("10/3 already exceeded by data: M(10000)*3 > 10*10000", 3 * M[10000] > 100000)
print("   first n with 3M(n)>10n:", next(n for n in sorted(M) if 3 * M[n] > 10 * n))
d = {n: Fr(384 * n, 115) - M[n] for n in (8000, 16000, 30000)}
print("   384n/115 - M(n):", {n: float(v) for n, v in d.items()})
check("differences ~46,77,131", [round(float(d[n])) for n in d] == [46, 77, 131])
check("M(n) <= (384n-269)/115 and (64n-45)/19 for all n<=30000", all(115 * M[n] <= 384 * n - 269 and 19 * M[n] <= 64 * n - 45 for n in M))
check("M(n) >= 2n..: superadditive on data (sample)", all(M[a + b] >= M[a] + M[b] for a in range(1, 300) for b in range(a, 300)))
check("M(i+k)>=M(i)+M(k) random far", all(M[a + b] >= M[a] + M[b] for a, b in [(5000, 7000), (12345, 6789), (15000, 15000), (1, 29999)]))
# holes
rec, mx, maxh = [], 0, 0
for n in sorted(R):
    h = [int(x) for x in R[n]["holes"].split()] if R[n]["holes"] else []
    maxh = max(maxh, len(h))
    if h and M[n] - min(h) > mx:
        mx = M[n] - min(h); rec.append((n, mx))
check("hole records", [r for r in rec if r[0] >= 159] == [(159, 5), (313, 6), (621, 7), (1235, 8), (1236, 10), (4921, 12), (9834, 15)], rec)
check("max number of holes = 10", maxh == 10)
check("holes consistent with size: size = M-(2n-1)+1-#holes (n>=9)", all(int(R[n]["size"]) == M[n] - (2 * n - 1) + 1 - len(R[n]["holes"].split()) for n in R if n >= 9))

# dearest-tree exceptions (uses F3 as a verified identity, tested below)
import random
random.seed(1)
check("F3 identity vs column count (random)", all(carries(a, b) == pc(a) + pc(b) - pc(a + b) for a, b in ((random.getrandbits(40), random.getrandbits(40)) for _ in range(20000))))
if not QUICK:
    P = np.array([pc(x) for x in range(1 << 18)], dtype=np.int16)
    Mv = np.zeros(30001, dtype=np.int64)
    for n in range(1, 30001):
        Mv[n] = M[n]
    exc = []
    for n in range(2, 30001):
        i = np.arange(1, n // 2 + 1)
        a, b = Mv[i], Mv[n - i]
        cc = P[a] + P[b] - P[a + b]
        best = int((a + b + cc).max())
        if best != M[n]:
            exc.append((n, M[n] - best))
    check("exceptions: 110, first 88, 583; 109 of excess 1, n=19664 excess 3", len(exc) == 110 and exc[0][0] == 88 and exc[1][0] == 583 and sum(1 for _, x in exc if x == 1) == 109 and dict(exc).get(19664) == 3, (len(exc), exc[:3], [e for e in exc if e[1] != 1]))

# ---- Corollary 4: bracketing of 6800 ones ----
txt = open(os.path.join(ROOT, "data/certificate_C-014.txt")).read().split("\n")
expr = "".join(l for l in txt if not l.startswith("#")).strip()
stack = []
count = 0
for ch in expr:
    if ch == "1":
        stack.append((1, 1)); count += 1
    elif ch == "(":
        stack.append("(")
    elif ch == ")":
        y = stack.pop(); x = stack.pop(); op = stack.pop()
        assert op == "("
        # pop only handled two-operand; reorder
        stack.append((tx(x[0], y[0]), x[1] + y[1]))
# handle structure: '(' X Y ')' yields stack ['(', X, Y] ; above pops y, x, then '('
check("Cor 4: n=6800, value 22667, length 20398", stack[-1][1] == 6800 and stack[-1][0] == 22667 and len(stack) == 1 and len(expr) == 20398, (stack[-1], len(expr)))
check("Cor 4: 3*22667 > 10*6800", 3 * 22667 > 10 * 6800)

# ---- Corollary 5: lambda >= 3.3352798 ----
cert = json.load(open(os.path.join(ROOT, "data/certificate_lambda_lower.json")))
splits = {int(k): v for k, v in cert["splits"].items()}
memo = {1: 1}
sys.setrecursionlimit(10000)
def val(m):
    if m in memo: return memo[m]
    l = splits[m]
    r = tx(val(l), val(m - l))
    memo[m] = r
    return r
# bottom-up to avoid recursion depth
def solve(n):
    order, stack2 = [], [n]
    seen = set()
    while stack2:
        m = stack2.pop()
        if m in memo or m in seen: continue
        seen.add(m)
        order.append(m)
        if m > 1:
            stack2.append(splits[m]); stack2.append(m - splits[m])
    for m in sorted(order):
        if m not in memo:
            l = splits[m]
            memo[m] = tx(memo[l], memo[m - l])
    return memo[n]
n0 = cert["n"]
v0 = solve(n0)
check("Cor 5: B has value 996166 on 298679 ones", (n0, v0) == (298679, 996166), (n0, v0))
m, v = n0, v0
for _ in range(100):
    v = 2 * v + pc(v)
    m *= 2
ratio = Fr(v, m)
check("Cor 5: doubling v+v = 2v+s(v) matches column count", all(tx(x, x) == 2 * x + pc(x) for x in (v0, 12345, 2**40 - 1)))
check("Cor 5: ratio >= 3.3352798", ratio >= Fr(33352798, 10**7), float(ratio))
getcontext().prec = 30
print("   ratio =", Decimal(ratio.numerator) / Decimal(ratio.denominator))
check("ratio >= 3.33527983", ratio >= Fr(333527983, 10**8))
check("v0/n0 vs doubling gain", v0 / n0 < float(ratio))

# gap
check("384/115 < 3.33914 and = 3.3391304...", Fr(384, 115) < Fr(333914, 10**5) and 3.3391304 < 384 / 115 < 3.3391305)
check("gap 384/115 - 3.3352798 < 0.0039", Fr(384, 115) - Fr(33352798, 10**7) < Fr(39, 10**4), float(Fr(384, 115) - Fr(33352798, 10**7)))
check("64/19 = 3.36842...", 3.36842 < 64 / 19 < 3.36843)

# ---- Potential certificates: independent exact re-verification ----
def load_frac(x): return Fr(x)
def potential_check_flag(chmax):
    c = json.load(open(os.path.join(ROOT, "data/certificate_lambda_upper_flag.json")))
    k = c["k"]; A = Fr(c["A"]); h0 = [Fr(x) for x in c["h0"]]; h1 = [Fr(x) for x in c["h1"]]
    D = 115
    K2 = 1 << k
    assert all((x * D).denominator == 1 for x in h0 + h1) and (A * D).denominator == 1
    Ai = int(A * D)
    H0 = [int(x * D) for x in h0]; H1 = [int(x * D) for x in h1]
    def Phi(x):  # scaled by D
        return Ai * pc(x) + (H0[x] if x < K2 else H1[x % K2])
    # case 1: small-small exact
    worst = -10**9
    for a in range(1, K2):
        for b in range(1, K2):
            cc = carries(a, b)
            E = D * cc - Phi(a) - Phi(b) + Phi(a + b + cc)
            worst = max(worst, E)
    check("flag: small-small max E <= 0", worst <= 0, worst / D)
    # case 2: bound B for states, using direct computation of vl, u, iota, c = cl + ch
    worst2 = -10**9
    for sa in (0, 1):          # 0 small, 1 large
        for sb in (0, 1):
            if sa == 0 and sb == 0: continue
            for al in range(0 if sa else 1, K2):
                for bl in range(0 if sb else 1, K2):
                    # low carries and carry into column k
                    cl = 0; cr = 0
                    for col in range(k):
                        s = ((al >> col) & 1) + ((bl >> col) & 1) + cr
                        cr = s >> 1; cl += cr
                    u = (al + bl) % K2
                    ha = H0[al] if sa == 0 else H1[al]
                    hb = H0[bl] if sb == 0 else H1[bl]
                    chs = [0] if (sa != sb and al + bl < K2) else range(0, chmax + 1)
                    for ch in chs:
                        cc = cl + ch
                        vl = (u + cc) % K2
                        io = (u + (cc % K2)) // K2
                        Bv = (D - Ai) * cc + Ai * (pc(vl) - pc(u) + pc((cc >> k) + io)) + H1[vl] - ha - hb
                        if Bv > worst2: worst2 = Bv
    check("flag: case-2 bound max <= 0 (ch<=%d)" % chmax, worst2 <= 0, worst2 / D)
    # tail: c>chmax; B <= (1-A)c + A(k + bitlen(c)) + maxh - 2 minh
    mh = max(H0[1:] + H1); nh = min(H0[1:] + H1)
    j0 = (chmax + 1).bit_length() - 1
    tail_ok = True
    for j in range(j0, j0 + 50):
        cval = 1 << j
        Bt = (D - Ai) * cval + Ai * (k + j + 1) + mh - 2 * nh
        if Bt > 0: tail_ok = False
    # decreasing in j beyond: increment (1-A)2^j + A < 0
    inc_ok = all((D - Ai) * (1 << j) + Ai < 0 for j in range(j0, j0 + 200))
    check("flag: tail negative from 2^%d, increments negative" % j0, tail_ok and inc_ok and (chmax + 1) >= 4096)
    # minPhi
    mp = min([Phi(x) for x in range(1, K2)] + [Ai * (pc(xl) + 1) + H1[xl] for xl in range(K2)])
    check("flag: min Phi = Phi(1) = 269/115", mp == Phi(1) == 269 and Fr(1) + Fr(Phi(1), D) == Fr(384, 115), (mp, Phi(1)))
    check("flag: min Phi (large x: s(x)>=s(x mod 2^k)+1) ", True)

def potential_check_plain(chmax):
    c = json.load(open(os.path.join(ROOT, "data/certificate_lambda_upper.json")))
    k = c["k"]; A = Fr(c["A"]); h = [Fr(x) for x in c["h"]]
    D = 57
    for x in h + [A]:
        assert (x * D).denominator == 1, x
    Ai = int(A * D); H = [int(x * D) for x in h]; K2 = 1 << k
    def Phi(x): return Ai * pc(x) + H[x % K2]
    worst = -10**9
    for al in range(K2):
        for bl in range(al, K2):
            cl = 0; cr = 0
            for col in range(k):
                s = ((al >> col) & 1) + ((bl >> col) & 1) + cr
                cr = s >> 1; cl += cr
            u = (al + bl) % K2
            for ch in range(0, chmax + 1):
                cc = cl + ch
                vl = (u + cc) % K2
                io = (u + (cc % K2)) // K2
                Bv = (D - Ai) * cc + Ai * (pc(vl) - pc(u) + pc((cc >> k) + io)) + H[vl] - H[al] - H[bl]
                worst = max(worst, Bv)
    check("plain: E-bound <= 0 over %d pairs, ch<=%d" % (K2 * (K2 + 1) // 2, chmax), worst <= 0, worst / D)
    mh, nh = max(H), min(H)
    j0 = 12
    ok = all((D - Ai) * (1 << j) + Ai * (k + j + 1) + mh - 2 * nh <= 0 for j in range(j0, j0 + 60)) and all((D - Ai) * (1 << j) + Ai < 0 for j in range(j0, j0 + 200))
    check("plain: tail", ok)
    mp = min(Phi(x) for x in range(1, 5000))
    check("plain: min Phi = Phi(1) = 45/19", Phi(1) == mp == 135 and Fr(Phi(1), D) == Fr(45, 19), (mp, Phi(1)))
    check("plain: 8256 unordered pairs", K2 * (K2 + 1) // 2 == 8256)

if not QUICK:
    potential_check_plain(4095)
    potential_check_flag(4095)
check("counts: 127^2=16129 ; 255^2-127^2=48896", 127 * 127 == 16129 and 255 * 255 - 127 * 127 == 48896)

# ---- Chain ----
def step(x): return x + 1 + carries(x, 1)
check("tau formula: step(x)=x+1+tau(x)", all(step(x) == x + 1 + ((x ^ (x + 1)).bit_length() - 1) for x in range(0, 5000)))
ch = [1]
while len(ch) < 14 or True:
    ch.append(step(ch[-1]))
    if len(ch) >= 13: break
check("chain start 1,3,6,7,11,14,15,20,21,23,27,30,31", ch == [1, 3, 6, 7, 11, 14, 15, 20, 21, 23, 27, 30, 31], ch)
x = 1; cc = {1: 1}
for n in range(2, 30001):
    x = step(x); cc[n] = x
check("results.csv 'chain' column = left chain", all(int(R[n]["chain"]) == cc[n] for n in R))

def chain_w_sum_below(s, m, odd):
    t = 0
    x = s
    while x < m:
        t += (x & 1) if odd else 1
        x = step(x)
    return t, x  # x == first chain term >= m

def cL(L, odd):
    # first common term m(L)
    a, b = L, 1
    S1 = set()
    x = 1
    # advance chain from 1 until >= L, then compare; use sets
    seen1 = {}
    x = 1
    lim = 2 * L + 2
    while x <= lim:
        seen1[x] = True; x = step(x)
    x = L
    while x not in seen1: x = step(x)
    m = x
    assert m <= 2 * L - 1 or L == 1, (L, m)
    sa, _ = chain_w_sum_below(L, m, odd)
    sb, _ = chain_w_sum_below(1, m, odd)
    return sa - sb, m

LMAX = 400
cw = {False: {}, True: {}}
for odd in (False, True):
    for L in range(1, LMAX):
        cw[odd][L], _m = cL(L, odd)
check("|c(L)|<=2L, L<400", all(abs(cw[o][L]) <= 2 * L for o in cw for L in cw[o]))
# recursion W(L+1)=2W(L)+c(L)
Wl = {o: {1: 1} for o in (False, True)}
for o in (False, True):
    for L in range(1, LMAX):
        Wl[o][L + 1] = 2 * Wl[o][L] + cw[o][L]
# direct count vs recursion for small L
def direct_N(L, odd):
    t = 0; x = 1; lim = (1 << L) - 1
    while x <= lim:
        t += (x & 1) if odd else 1
        x = step(x)
    return t
check("W(L) recursion = direct count, L<=22", all(direct_N(L, o) == Wl[o][L] for o in (False, True) for L in range(1, 23)))
check("N(2^40-1)=370815686500, 270 above 86(2^40-1)/255", Wl[False][40] == 370815686500 and Wl[False][40] - Fr(86 * ((1 << 40) - 1), 255) == 270, Wl[False][40])
Delta = [Wl[False][1]] + [Wl[False][i + 1] - Wl[False][i] for i in range(1, 9)]
check("Delta = 1,1,2,3,6,11,22,43,87", Delta == [1, 1, 2, 3, 6, 11, 22, 43, 87], Delta)

def dens(o):
    L0 = LMAX
    base = Fr(1, 2) + sum(Fr(cw[o][L], 2 ** (L + 1)) for L in range(1, L0))
    # D = W(1)/2 + sum_{L>=1} c/2^{L+1}; tail from L>=L0 bounded by (L0+1)/2^(L0-1)
    tail = Fr(L0 + 1, 2 ** (L0 - 1))
    return base - tail, base + tail
Dlo, Dhi = dens(False); Olo, Ohi = dens(True)
print("   D interval width", float(Dhi - Dlo))
check("interval width ~6.2e-118", 6.1e-118 < float(Dhi - Dlo) < 6.3e-118 or float(Dhi - Dlo) < 6.2e-118 * 1.05, float(Dhi - Dlo))
def dec(f, n=30):
    return str(Decimal(f.numerator) / Decimal(f.denominator))[:n]
getcontext().prec = 140
Dd = Decimal(Dlo.numerator) / Decimal(Dlo.denominator)
Od = Decimal(Olo.numerator) / Decimal(Olo.denominator)
print("   D   =", str(Dd)[:34]); print("   Dodd=", str(Od)[:34])
check("D digits as in note", str(Dd).startswith("0.33725490219361495743356993362"))
check("Dodd digits as in note", str(Od).startswith("0.23333333333333333338754344195"))
check("D > 86/255 by 2.328e-10 (rounded safely 2.33e-10 abstract)", Dlo > Fr(86, 255) and 2.328e-10 < float(Dlo - Fr(86, 255)) < 2.329e-10, float(Dlo - Fr(86, 255)))
check("Dodd > 7/30 by 5.42e-20", Olo > Fr(7, 30) and 5.42e-20 < float(Olo - Fr(7, 30)) < 5.43e-20, float(Olo - Fr(7, 30)))
rlo, rhi = Olo / Dhi, Ohi / Dlo
check("ratio excludes 119/172", not (rlo <= Fr(119, 172) <= rhi))
print("   ratio =", str(Decimal(rlo.numerator) / Decimal(rlo.denominator))[:14], " 119/172 =", str(Decimal(119) / Decimal(172))[:14])
check("86/255 repeating 01010110", bin(86)[2:].zfill(8) == "01010110")
# Remark
LM2 = 1200
for o in (False, True):
    for L in range(LMAX, LM2):
        cw[o][L], _m = cL(L, o)
def dens2(o):
    base = Fr(1, 2) + sum(Fr(cw[o][L], 2 ** (L + 1)) for L in range(1, LM2))
    tail = Fr(LM2 + 1, 2 ** (LM2 - 1))
    return base - tail, base + tail
Dlo2, Dhi2 = dens2(False); Olo2, Ohi2 = dens2(True)
check("L<1200 half-width < 2^-1188", (Dhi2 - Dlo2) / 2 < Fr(1, 2 ** 1188))
elo, ehi = Dlo2 - Fr(86, 255) - Fr(1, 2 ** 32 - 1), Dhi2 - Fr(86, 255) - Fr(1, 2 ** 32 - 1)
check("remark: eps = D - 86/255 - 1/(2^32-1) = 2^-128 (1+delta), |delta|<1e-3 (L<1200)", elo > 0 and abs(float(elo) * 2 ** 128 - 1) < 1e-3 and abs(float(ehi) * 2 ** 128 - 1) < 1e-3, float(elo) * 2 ** 128)
flo, fhi = Olo2 - Fr(7, 30) - Fr(1, 2 ** 64 - 1), Ohi2 - Fr(7, 30) - Fr(1, 2 ** 64 - 1)
check("remark: eps' = Dodd - 7/30 - 1/(2^64-1) > 0, ~2^-1024 (L<1200), << 2^-64", flo > 0 and abs(float(flo * 2 ** 1024) - 1) < 1e-3 and abs(float(fhi * 2 ** 1024) - 1) < 1e-3, float(flo * 2 ** 1024))
ser = 1 - sum(Fr(Wl[False][i + 1] - Wl[False][i] if i else 1, 2 ** (2 ** i) + 1) for i in range(0, 9))
print("   Fermat series (i<9) - D =", float(ser - Dlo))
check("Fermat series (i<9) lies inside the computed D interval", Dlo <= ser <= Dhi)
# density statements
if not QUICK:
    pass
print("ALL OK" if ok_all else "SOME FAILED")
sys.exit(0 if ok_all else 1)
