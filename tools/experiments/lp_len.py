"""EXPERIMENT (2026-12-03), not part of any proof. Proposition 10's potential plus B len(x).

len(x) is the number of binary digits; B >= 0 keeps Lemma 8.1 valid. Full floating-point LP,
small k only. Needs scipy. Result: the optimum has B = 0 at k = 4, 5, 6, so the term adds
nothing (THEOREMS.md Proposition 10, "What did not help").

Usage: python3 tools/experiments/lp_len.py 4,5,6
"""
import sys, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
s = lambda x: bin(x).count("1"); L = lambda x: x.bit_length()
def cases(k, C):
    m = 1 << k
    for fa in (0, 1):
        for fb in (fa, 1):
            for al in range(m):
                for bl in (range(al, m) if fa == fb else range(m)):
                    if (fa == 0 and al == 0) or (fb == 0 and bl == 0): continue
                    cl = s(al) + s(bl) - s(al + bl); co = (al + bl) >> k; abl = (al + bl) % m
                    if fa == 0 and fb == 0:
                        v = al + bl + cl
                        yield 0, al, 0, bl, cl, s(v) - s(al + bl), int(v >= m), v % m, L(al) + L(bl) - L(v)
                        continue
                    dl = (L(al) - 1) if fa == 0 else k      # least possible len(a)+len(b)-len(v)
                    for ch in (range(C + 1) if fa or co else [0]):
                        c = cl + ch; vl = (abl + c) % m; ci = (abl + (c % m)) >> k
                        yield fa, al, fb, bl, c, s(vl) - s(abl) + s((c >> k) + ci), 1, vl, dl
def solve(k, C=30, useB=True):
    m = 1 << k; nv = 2 * m + 3                      # A, h0, h1, K, B
    H = lambda f, x: 1 + f * m + x; KI, BI = 2 * m + 1, 2 * m + 2
    rows, cols, vals, rhs = [], [], [], []; seen = set(); r = 0
    for fa, al, fb, bl, c, X, fv, vl, dl in cases(k, C):
        key = (fa, al, fb, bl, fv, vl, X - c, c, dl)
        if key in seen: continue
        seen.add(key)
        # c <= A(c - X) + h(a) + h(b) - h(v) + B*dl + K   ->   A(X - c) + h(v) - h(a) - h(b) - B*dl - K <= -c
        coef = {0: X - c, KI: -1.0, BI: -dl}
        for idx, w in ((H(fv, vl), 1), (H(fa, al), -1), (H(fb, bl), -1)):
            coef[idx] = coef.get(idx, 0) + w
        for j, w in coef.items():
            if w: rows.append(r); cols.append(j); vals.append(w)
        rhs.append(-c); r += 1
    obj = np.zeros(nv); obj[0] = 1; obj[H(0, 1)] = 1; obj[KI] = 1; obj[BI] = 1   # Phi(1) = A + h0(1) + B
    bounds = [(0, None)] + [(None, None)] * (2 * m) + [(None, None), (0, None if useB else 0)]
    bounds[H(0, 0)] = (0, 0)
    res = linprog(obj, A_ub=csr_matrix((vals, (rows, cols)), shape=(r, nv)), b_ub=np.array(rhs, float), bounds=bounds, method="highs")
    return res
for k in map(int, sys.argv[1].split(",")):
    for useB in (False, True):
        t = time.time(); res = solve(k, useB=useB)
        print(f"k={k} B {'free' if useB else '= 0'}: lambda <= {1 + res.fun:.7f}  A={res.x[0]:.4f} B={res.x[-1]:.4f}  ({time.time()-t:.0f} s)", flush=True)
