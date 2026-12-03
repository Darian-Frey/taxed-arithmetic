"""Search for an upper bound on lambda (THEOREMS.md Proposition 8) by linear programming.

Needs scipy (not needed by anything else in the repository). Finds a potential Phi(x) = A*s(x) + h(x mod 2^k) with
   c(a,b) <= Phi(a) + Phi(b) - Phi(a (+) b) + K   for all a, b,
which gives lambda <= 1 + Phi(1) + K = 1 + A + h(1) + K.

Relaxation (valid for all a, b): with al, bl the low k bits, cl the carries in
columns 0..k-1, ch >= 0 the carries above, c = cl + ch, abl = (al + bl) mod 2^k,
vl = (abl + c) mod 2^k, ci = carry out of abl + (c mod 2^k):
  s(v) - s(a+b) <= s(vl) - s(abl) + s((c >> k) + ci)
so it suffices that, for A >= 0,
  (1 - A) c + A [s(vl) - s(abl) + s((c >> k) + ci)] + h(vl) - h(al) - h(bl) <= K.
"""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

s = lambda x: bin(x).count("1")


def carries_k(al, bl, k):
    c = carry = 0
    for i in range(k):
        t = ((al >> i) & 1) + ((bl >> i) & 1) + carry
        carry = t >> 1; c += carry
    return c


def solve(k, C):
    m = 1 << k
    nv = m + 2                      # A, h[0..m-1], K
    rows, cols, vals, rhs = [], [], [], []
    seen = set(); r = 0
    for al in range(m):
        for bl in range(al, m):
            cl = carries_k(al, bl, k); abl = (al + bl) % m
            for ch in range(C + 1):
                c = cl + ch
                vl = (abl + c) % m; ci = (abl + (c % m)) >> k
                X = s(vl) - s(abl) + s((c >> k) + ci)
                key = (X - c, vl, al, bl, c)
                if key in seen: continue
                seen.add(key)
                coef = {0: X - c, m + 1: -1.0}
                for idx, w in ((1 + vl, 1), (1 + al, -1), (1 + bl, -1)):
                    coef[idx] = coef.get(idx, 0) + w
                for j, w in coef.items():
                    if w: rows.append(r); cols.append(j); vals.append(w)
                rhs.append(-c); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nv))
    obj = np.zeros(nv); obj[0] = 1; obj[1 + 1] = 1; obj[m + 1] = 1
    bounds = [(0, None)] + [(0, 0)] + [(None, None)] * (m - 1) + [(None, None)]
    res = linprog(obj, A_ub=Aub, b_ub=np.array(rhs, float), bounds=bounds, method="highs")
    return res, r


if __name__ == "__main__":
    C = int(sys.argv[2]) if len(sys.argv) > 2 else 64
    for k in map(int, sys.argv[1].split(",")):
        t0 = time.time()
        res, r = solve(k, C)
        if res.status != 0:
            print(f"k={k}: {res.message}"); continue
        A, K = res.x[0], res.x[-1]
        print(f"k={k}: lambda <= {1 + res.fun:.6f}   (A={A:.4f}, K={K:.4f}, {r} constraints, {time.time()-t0:.1f} s)", flush=True)
        json.dump({"k": k, "A": res.x[0], "h": list(res.x[1:-1]), "K": res.x[-1]}, open(Path(__file__).resolve().parent.parent / "data" / f"potential_k{k}.json", "w"))

# Usage: python3 tools/potential_lp.py K_LIST [CMAX]   e.g. 4,6,7 64. Solutions (floats) go to data/potential_k*.json;
# turn one into an exact certificate and check it with tools/verify_potential.py.
