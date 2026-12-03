"""Search for an upper bound on lambda (THEOREMS.md Proposition 10) by linear programming.

Needs scipy. Like potential_lp.py (Proposition 8), but the potential also knows whether x < 2^k:
    Phi(x) = A s(x) + h0[x]  (x < 2^k),    Phi(x) = A s(x) + h1[x mod 2^k]  (x >= 2^k).
Small + small additions are then exact, and carries above column k - 1 are allowed only where a
real number has bits there. See verify_potential_flag.py for the cases.

Usage: python3 tools/potential_lp_flag.py K [CMAX] [--cert]
  Solves for one k (k = 7: about 3 minutes, 700,000 constraints). With --cert, rounds the solution
  to exact fractions and writes data/certificate_lambda_upper_flag.json; check it with
  tools/verify_potential_flag.py, which decides whether it is a proof.
"""
import json, sys, time
from fractions import Fraction
from math import lcm
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

s = lambda x: bin(x).count("1")


def cases(k, C):
    """(fa, al, fb, bl, c, X, fv, vl): X bounds s(v) - s(a + b) above; f = 1 for large."""
    m = 1 << k
    for fa in (0, 1):
        for fb in (fa, 1):
            for al in range(m):
                for bl in (range(al, m) if fa == fb else range(m)):
                    cl = carry = 0
                    for i in range(k):
                        t = ((al >> i) & 1) + ((bl >> i) & 1) + carry; carry = t >> 1; cl += carry
                    abl = (al + bl) % m
                    if fa == 0 and fb == 0:
                        v = al + bl + cl
                        yield 0, al, 0, bl, cl, s(v) - s(al + bl), int(v >= m), v % m
                        continue
                    for ch in (range(C + 1) if fa or carry else [0]):
                        c = cl + ch; vl = (abl + c) % m; ci = (abl + (c % m)) >> k
                        yield fa, al, fb, bl, c, s(vl) - s(abl) + s((c >> k) + ci), 1, vl


def solve(k, C):
    m = 1 << k; nv = 2 * m + 2                     # A, h0[0..m-1], h1[0..m-1], K
    H = lambda f, x: 1 + f * m + x
    rows, cols, vals, rhs = [], [], [], []; seen = set(); r = 0
    for fa, al, fb, bl, c, X, fv, vl in cases(k, C):
        key = (fa, al, fb, bl, fv, vl, X - c, c)
        if key in seen: continue
        seen.add(key)
        coef = {0: X - c, nv - 1: -1.0}
        for idx, w in ((H(fv, vl), 1), (H(fa, al), -1), (H(fb, bl), -1)):
            coef[idx] = coef.get(idx, 0) + w
        for j, w in coef.items():
            if w: rows.append(r); cols.append(j); vals.append(w)
        rhs.append(-c); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nv))
    obj = np.zeros(nv); obj[0] = 1; obj[H(0, 1)] = 1; obj[nv - 1] = 1
    bounds = [(0, None)] + [(None, None)] * (2 * m + 1)
    bounds[H(0, 0)] = (0, 0)                        # x = 0 never occurs; fixes the free constant
    res = linprog(obj, A_ub=Aub, b_ub=np.array(rhs, float), bounds=bounds, method="highs")
    return res, r


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    k = int(args[0]); C = int(args[1]) if len(args) > 1 else 40; m = 1 << k
    t0 = time.time(); res, r = solve(k, C)
    assert res.status == 0, res.message
    print(f"k={k}: lambda <= {1 + res.fun:.7f} (floating point; A = {res.x[0]:.5f}, {r} constraints, {time.time() - t0:.0f} s)")
    if "--cert" in sys.argv:
        fr = lambda t: Fraction(t).limit_denominator(10 ** 4)
        A = fr(res.x[0]); h0 = [fr(t) for t in res.x[1:1 + m]]; h1 = [fr(t) for t in res.x[1 + m:1 + 2 * m]]
        h0[0] = Fraction(0)
        bound = 1 + A + h0[1]                       # with K = 0; the verifier decides whether K = 0 holds
        json.dump({"description": "Potential Phi(x) = A s(x) + h0[x] (x < 2^k) or A s(x) + h1[x mod 2^k] (x >= 2^k), "
                                  "with c(a,b) <= Phi(a) + Phi(b) - Phi(a (+) b) + K. Gives lambda <= bound (Proposition 10).",
                   "k": k, "A": str(A), "K": "0", "bound": str(bound),
                   "h0": [str(t) for t in h0], "h1": [str(t) for t in h1]},
                  open(Path(__file__).resolve().parent.parent / "data" / "certificate_lambda_upper_flag.json", "w"), indent=0)
        print(f"wrote certificate with bound {bound}; now run tools/verify_potential_flag.py")
