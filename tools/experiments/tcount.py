"""EXPERIMENT (2026-12-03), not part of any proof. Proposition 10's potential plus a counter.

For large x the potential also sees t = min(trailing ones of x >> k, T), so the carries when 1
is carried into the high part are forced, and partly what t becomes afterwards. Large + large
additions stay fully relaxed. Floating-point LP by constraint generation, then prints the dual.
Needs scipy. Results: k = 6: 3.3432836 (against 64/19 without t); k = 7, T = 2 and 3: 384/115
again (THEOREMS.md Proposition 10, "What did not help"). T = 0 is not handled correctly.

Usage: python3 tools/experiments/tcount.py k T       e.g. 6 2 (15 s); 7 2 (5 to 8 minutes)
"""
import sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
k, T = int(sys.argv[1]), int(sys.argv[2]); m = 1 << k; C = 40
s = lambda x: bin(x).count("1")
def tz1(H): # trailing ones, capped
    t = 0
    while H & 1 and t < T: H >>= 1; t += 1
    return t
# variables: 0 A, h0[m] at 1.., h1[(l,t)] at 1+m+l*(T+1)+t, K last
NV = 1 + m + m * (T + 1) + 1; KI = NV - 1
H0 = lambda x: 1 + x; H1 = lambda l, t: 1 + m + l * (T + 1) + t
def inc(t):
    """possible (t_after, ds) for H -> H + 1 given t; ds = s(H+1) - s(H) upper bound"""
    if t == 0: return [(t2, 1) for t2 in range(1, T + 1)]
    if t < T: return [(0, 1 - t)]
    return [(0, 1 - T)]          # t >= T: at least T ones flip; trailing ones after: 0
def gen_all():
    """yield constraints as (X - c coefficient on A, c, vstate, astate, bstate) where state = ('s', x) or ('l', l, t)"""
    out = []
    for al in range(1, m):                                   # small + small
        for bl in range(al, m):
            c = s(al) + s(bl) - s(al + bl); v = al + bl + c
            vs = ('s', v) if v < m else ('l', v % m, tz1(v >> k))
            out.append((s(v) - s(al + bl) - c, c, vs, ('s', al), ('s', bl)))
    for a in range(1, m):                                    # small + large
        for bl in range(m):
            cl = s(a) + s(bl) - s(a + bl); co = (a + bl) >> k; abl = (a + bl) % m
            for tb in range(T + 1):
                if co == 0: opts = [(0, tb, 0)]              # (ch, t_sum, dsH from the co increment beyond -ch... )
                else:
                    chs = [tb] if tb < T else range(T, C + 1)
                    opts = [(ch, t2, 0) for ch in chs for (t2, _) in inc(tb)]
                for ch, tsum, _ in opts:
                    c = cl + ch; vl = (abl + c) % m; ci = (abl + c) >> k
                    if ci == 0: outs = [(tsum, 0)]
                    else: outs = inc(tsum)
                    for tv, dsh in outs:
                        X = s(vl) - s(abl) + dsh
                        out.append((X - c, c, ('l', vl, tv), ('s', a), ('l', bl, tb)))
    return out
SL_SS = gen_all()
def coef(item):
    xc, c, vs, as_, bs = item
    d = {0: float(xc), KI: -1.0}
    def idx(st): return H0(st[1]) if st[0] == 's' else H1(st[1], st[2])
    for st, w in ((vs, 1), (as_, -1), (bs, -1)): d[idx(st)] = d.get(idx(st), 0) + w
    return d, float(-c)
# LL cases handled by oracle: ch free 0..C, Xhigh <= ci, tv free
cl_tab = np.array([[s(a) + s(b) - s(a + b) for b in range(m)] for a in range(m)])
def ll_oracle(x):
    A = x[0]; h1 = x[1 + m:1 + m + m * (T + 1)].reshape(m, T + 1); K = x[KI]
    best_tv = h1.max(axis=1); arg_tv = h1.argmax(axis=1)
    new = []; worst = -1e9
    ch = np.arange(C + 1)
    for al in range(m):
        for bl in range(al, m):
            c = cl_tab[al, bl] + ch; abl = (al + bl) % m
            vl = (abl + c) % m; ci = (abl + c) >> k
            X = np.array([s(v) for v in vl]) - s(abl) + ci
            base = (1 - A) * c + A * X + best_tv[vl] - K
            for ta in range(T + 1):
                for tb in range(T + 1):
                    if bl == al and tb < ta: continue
                    E = base - h1[al, ta] - h1[bl, tb]; i = int(E.argmax())
                    worst = max(worst, E[i])
                    if E[i] > 1e-9:
                        new.append((int(X[i] - c[i]), int(c[i]), ('l', int(vl[i]), int(arg_tv[vl[i]])), ('l', al, ta), ('l', bl, tb)))
    return new, worst
cons = [coef(it) for it in SL_SS]
def solve():
    rows, cols, vals, rhs = [], [], [], []
    for r, (d, b) in enumerate(cons):
        for j, w in d.items():
            if w: rows.append(r); cols.append(j); vals.append(w)
        rhs.append(b)
    obj = np.zeros(NV); obj[0] = 1; obj[H0(1)] = 1; obj[KI] = 1
    bounds = [(0, 100)] + [(-100, 100)] * (NV - 2) + [(-100, 100)]; bounds[H0(0)] = (0, 0)
    res = linprog(obj, A_ub=csr_matrix((vals, (rows, cols)), shape=(len(cons), NV)), b_ub=rhs, bounds=bounds, method="highs")
    assert res.status == 0, res.message; return res.x
t0 = time.time(); x = solve()
for rnd in range(300):
    new, worst = ll_oracle(x)
    if not new: break
    cons += [coef(it) for it in set(new)]; x = solve()
print(f"k={k} T={T}: lambda <= {1 + x[0] + x[H0(1)] + x[KI]:.7f}  (A={x[0]:.4f}, {len(cons)} cons, {rnd} rounds, {time.time()-t0:.0f} s)", flush=True)
rows, cols, vals, rhs = [], [], [], []
for r, (d, b) in enumerate(cons):
    for j, w in d.items():
        if w: rows.append(r); cols.append(j); vals.append(w)
    rhs.append(b)
obj = np.zeros(NV); obj[0] = 1; obj[H0(1)] = 1; obj[KI] = 1
bounds = [(0, 100)] + [(-100, 100)] * (NV - 2) + [(-100, 100)]; bounds[H0(0)] = (0, 0)
res = linprog(obj, A_ub=csr_matrix((vals, (rows, cols)), shape=(len(cons), NV)), b_ub=rhs, bounds=bounds, method="highs")
y = -res.ineqlin.marginals; y /= y.sum()
def name(j):
    if 1 <= j <= m: return str(j - 1)
    q = j - 1 - m; return f"L{q // (T + 1)}t{q % (T + 1)}"
for i in np.argsort(-y)[:40]:
    if y[i] < 1e-7: break
    d, b = cons[i]
    terms = sorted(((w, name(j)) for j, w in d.items() if 1 <= j < KI and w), reverse=True)
    out = [n for w, n in terms if w > 0]; ins = [n for w, n in terms for _ in range(int(-w)) if w < 0]
    print(f"{y[i]:.4f}  {' + '.join(ins):>16} -> {','.join(out) or '(same)':>8}  c={-b:.0f} X-c={d.get(0,0):.0f}")
