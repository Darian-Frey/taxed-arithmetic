"""EXPERIMENT (2026-12-03), not part of any proof. Hybrid potential for the upper bound on lambda.

Phi(x) = L cx(x) - x for x < X0 = 2^K0 (cx = taxed complexity, from data/results.csv), and
Phi(x) = A s(x) + h1[x mod 2^k] for x >= X0. Small + small additions then hold automatically.
Floating-point LP by constraint generation, then prints the LP dual. Needs scipy.
Result: lambda <= 384/115 again for k = 7 and K0 = 10, 13, 15 (THEOREMS.md Proposition 10,
"What did not help"). A proof from it would also depend on results.csv (AV-002).

Usage: python3 tools/experiments/hybrid.py k K0      e.g. 7 10 (about 30 s)
"""
import sys, csv, re, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
k = int(sys.argv[1]); K0 = int(sys.argv[2]); X0 = 1 << K0; m = 1 << k; C = 40
VTOP = 2 * X0 + 2 * K0 + 4
# --- cx from results.csv
INF = 10 ** 9; cx = np.full(VTOP + 1, INF, dtype=np.int64)
for r in csv.DictReader(open(__import__('pathlib').Path(__file__).resolve().parents[2] / 'data' / 'results.csv')):
    n, lo, hi = int(r['n']), int(r['min']), min(int(r['max']), VTOP)
    if lo > VTOP: break
    seg = cx[lo:hi + 1]; new = seg == INF; seg[new] = n
    for h in map(int, re.findall(r'\d+', r['holes'])):
        if h <= VTOP and cx[h] == n: cx[h] = INF
assert cx[1] == 1 and cx[3] == 2
pc = lambda x: np.vectorize(lambda t: bin(int(t)).count("1"))(x) if np.ndim(x) else bin(int(x)).count("1")
P = np.array([bin(i).count("1") for i in range(1 << 18)], dtype=np.int64)
s = lambda x: bin(x).count("1")
# variable layout: 0 L, 1 A, 2..2+m h1, 2+m K
NV = m + 3; LI, AI, KI = 0, 1, m + 2; H = lambda x: 2 + x
cons = []   # (coef dict, rhs) meaning coef.x <= rhs
# (ii) crossings: L cx(v) - A s(v) - h1[vl] + K >= v  ->  -L cx - ... <= -v
for v in range(X0, VTOP + 1):
    if cx[v] >= INF: continue
    cons.append(({LI: -float(cx[v]), AI: float(s(v)), H(v % m): 1.0, KI: -1.0}, -float(v)))
low_cl = np.zeros((m, m), dtype=np.int64)
for al in range(m):
    for bl in range(m):
        low_cl[al, bl] = s(al) + s(bl) - s(al + bl)
avals = np.arange(1, X0); acx = cx[1:X0]; As = P[avals]
def sl_terms(al, bl, ch):
    cl = low_cl[al, bl]; abl = (al + bl) % m; c = cl + ch
    vl = (abl + c) % m; ci = (abl + c % m) >> k
    return c, s(vl) - s(abl) + s((c >> k) + ci), vl
def oracle(x):
    L, A, h1, K = x[LI], x[AI], x[2:2 + m], x[KI]
    new = []; worst = -1e9
    # SL: worst a per (al, class)
    score = avals + A * As - L * acx          # a + A s(a) - L cx(a)
    for al in range(m):
        idx = np.nonzero((avals % m) == al)[0]
        if len(idx) == 0: continue
        groups = []
        tiny = idx[avals[idx] < m]; big = idx[avals[idx] >= m]
        if len(tiny): groups.append((tiny[np.argmax(score[tiny])], True))
        if len(big): groups.append((big[np.argmax(score[big])], False))
        for ai, restricted in groups:
            a = int(avals[ai])
            for bl in range(m):
                co = (al + bl) >> k
                best = None
                for ch in ([0] if restricted and not co else range(C + 1)):
                    c, X, vl = sl_terms(al, bl, ch)
                    E = c - L * cx[a] + a + A * (s(a) - c + X) + h1[vl] - h1[bl] - K
                    if best is None or E > best[0]: best = (E, c, X, vl)
                worst = max(worst, best[0])
                if best[0] > 1e-9:
                    E, c, X, vl = best
                    d = {LI: -float(cx[a]), AI: float(s(a) - c + X), KI: -1.0}
                    d[H(vl)] = d.get(H(vl), 0) + 1; d[H(bl)] = d.get(H(bl), 0) - 1
                    new.append((d, float(-c - a)))
    # LL
    for al in range(m):
        for bl in range(al, m):
            best = None
            for ch in range(C + 1):
                c, X, vl = sl_terms(al, bl, ch)
                E = c + A * (X - c) + h1[vl] - h1[al] - h1[bl] - K
                if best is None or E > best[0]: best = (E, c, X, vl)
            worst = max(worst, best[0])
            if best[0] > 1e-9:
                E, c, X, vl = best
                d = {AI: float(X - c), KI: -1.0}
                for i, w in ((H(vl), 1), (H(al), -1), (H(bl), -1)): d[i] = d.get(i, 0) + w
                new.append((d, float(-c)))
    return new, worst
def solve():
    rows, cols, vals, rhs = [], [], [], []
    for r, (d, b) in enumerate(cons):
        for j, w in d.items():
            if w: rows.append(r); cols.append(j); vals.append(w)
        rhs.append(b)
    obj = np.zeros(NV); obj[LI] = 1; obj[KI] = 1
    bounds = [(0, 10), (0, 100)] + [(-100, 100)] * m + [(0, 100)]
    res = linprog(obj, A_ub=csr_matrix((vals, (rows, cols)), shape=(len(cons), NV)), b_ub=rhs, bounds=bounds, method="highs")
    assert res.status == 0, res.message
    return res.x
t0 = time.time(); x = solve()
for rnd in range(200):
    new, worst = oracle(x)
    print(f"  round {rnd}: {len(cons)} cons, {len(new)} violated, LP bound {x[LI] + x[KI]:.7f}, valid bound {x[LI] + max(x[KI], x[KI] + worst):.7f}, {time.time()-t0:.0f} s", flush=True)
    if not new: break
    cons += new; x = solve()
print(f"k={k} X0=2^{K0}: lambda <= {x[LI] + x[KI]:.7f}  (L={x[LI]:.6f} A={x[AI]:.4f} K={x[KI]:.6f}, max|h1|={np.abs(x[2:2+m]).max():.2f})")
# ---- dual
rows, cols, vals, rhs = [], [], [], []
for r, (d, b) in enumerate(cons):
    for j, w in d.items():
        if w: rows.append(r); cols.append(j); vals.append(w)
    rhs.append(b)
obj = np.zeros(NV); obj[LI] = 1; obj[KI] = 1
res = linprog(obj, A_ub=csr_matrix((vals, (rows, cols)), shape=(len(cons), NV)), b_ub=rhs, bounds=[(0, 10), (0, 100)] + [(-100, 100)] * m + [(0, 100)], method="highs")
y = -res.ineqlin.marginals; print("dual mass", y.sum())
for i in np.argsort(-y)[:30]:
    if y[i] < 1e-9: break
    d, b = cons[i]
    hs = {j - 2: w for j, w in d.items() if 2 <= j < 2 + m and w}
    print(f"{y[i]:.4f}  Lcoef={d.get(LI,0):6.0f} Acoef={d.get(AI,0):5.0f} rhs={b:9.0f}  h1 terms {hs}")
