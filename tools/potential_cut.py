"""Search for the Proposition 10 potential by constraint generation (faster than potential_lp_flag.py).

Needs scipy, and the Rust oracle: (cd taxed-rs && cargo build --release).
Solves the same linear program as potential_lp_flag.py, but starts from a small set of cases and
adds only those the current solution violates, found by taxed-rs/target/release/cutgen (all
cores). It stops when no case is violated, so the answer is the optimum of the full LP, up to
floating-point tolerance. Like potential_lp_flag.py it proves nothing: --cert writes exact
fractions to data/certificate_lambda_upper_flag.json, and tools/verify_potential_flag.py decides.

Usage: python3 tools/potential_cut.py K [CMAX] [--cert]
"""
import json, subprocess, sys, tempfile, time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

ROOT = Path(__file__).resolve().parent.parent
CUTGEN = ROOT / "taxed-rs" / "target" / "release" / "cutgen"
BOX = 1000.0                                       # keeps early, small LPs bounded; must not bind at the end


def oracle(k, A, K, h0, h1, C, path):
    f = lambda t: repr(float(t))
    path.write_text(f"{k} {f(A)} {f(K)}\n" + " ".join(map(f, h0)) + "\n" + " ".join(map(f, h1)) + "\n")
    out = subprocess.run([str(CUTGEN), str(path), str(C)], capture_output=True, text=True, check=True).stdout.split("\n")
    cuts = [tuple(int(t) for t in l.split()[:8]) for l in out if l and not l.startswith("max")]
    gmax = float(next(l for l in out if l.startswith("max")).split()[1])
    return cuts, gmax


def solve(k, cons, cap=None):
    """Phase 1 (cap None): minimise the bound 1 + A + h0(1) + K - 1. Phase 2: keep that at most
    cap and minimise t = max |h|, so the potential has no needlessly large values."""
    m = 1 << k; nv = 2 * m + 2 + (cap is not None)     # A, h0, h1, K [, t]
    H = lambda f, x: 1 + f * m + x
    rows, cols, vals, rhs = [], [], [], []
    for r, (fa, al, fb, bl, c, X, fv, vl) in enumerate(cons):
        coef = {0: X - c, 2 * m + 1: -1.0}
        for idx, w in ((H(fv, vl), 1), (H(fa, al), -1), (H(fb, bl), -1)):
            coef[idx] = coef.get(idx, 0) + w
        for j, w in coef.items():
            if w: rows.append(r); cols.append(j); vals.append(w)
        rhs.append(-c)
    r = len(cons)
    if cap is not None:
        for j in [0, H(0, 1), 2 * m + 1]:               # A + h0(1) + K <= cap
            rows.append(r); cols.append(j); vals.append(1.0)
        rhs.append(cap); r += 1
        for i in range(1, 2 * m + 1):                   # -t <= h_i <= t
            for sgn in (1.0, -1.0):
                rows += [r, r]; cols += [i, nv - 1]; vals += [sgn, -1.0]; rhs.append(0.0); r += 1
    Aub = csr_matrix((vals, (rows, cols)), shape=(r, nv))
    obj = np.zeros(nv)
    if cap is None:
        obj[0] = 1; obj[H(0, 1)] = 1; obj[2 * m + 1] = 1
    else:
        obj[nv - 1] = 1
    bounds = [(0, BOX)] + [(-BOX, BOX)] * (2 * m) + [(-BOX, BOX)] + [(0, BOX)] * (cap is not None)
    bounds[H(0, 0)] = (0, 0)
    res = linprog(obj, A_ub=Aub, b_ub=np.array(rhs, float), bounds=bounds, method="highs")
    assert res.status == 0, res.message
    x = res.x
    return x[0], x[2 * m + 1], list(x[1:1 + m]), list(x[1 + m:1 + 2 * m]), x[:2 * m + 2]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    k = int(args[0]); C = int(args[1]) if len(args) > 1 else 40; m = 1 << k
    t0 = time.time(); tmp = Path(tempfile.mkdtemp()) / "phi.txt"
    cons, seen = [], set()
    A, K, h0, h1 = 0.0, 0.0, [0.0] * m, [0.0] * m     # round 0: the zero potential
    cap = None
    for rnd in range(1, 400):
        cuts, gmax = oracle(k, A, K, h0, h1, C, tmp)
        new = [c for c in cuts if c not in seen]
        bound = 1 + A + h0[1] + max(K, gmax)            # valid bound for this potential (floating point)
        print(f"  round {rnd} (phase {1 if cap is None else 2}): {len(cons)} cases in LP, {len(cuts)} violated, "
              f"potential gives lambda <= {bound:.7f}, {time.time() - t0:.0f} s", flush=True)
        if not new:
            if cap is not None:
                break
            cap = A + h0[1] + K + 1e-9                  # phase 1 done: now shrink the values
        seen.update(new); cons += new
        A, K, h0, h1, x = solve(k, cons, cap)
    assert max(abs(t) for t in x) < BOX * 0.99, "box constraint binds; raise BOX"
    print(f"  largest |h| = {max(abs(t) for t in h0 + h1):.3f}")
    print(f"k={k}: lambda <= {bound:.7f} (floating point; A = {A:.5f}, {len(cons)} cases used, {time.time() - t0:.0f} s)")
    if "--cert" in sys.argv:
        # Shift h by K (h + K changes E by -K), so K = 0; then round everything to one common
        # denominator D, trying multiples of A's denominator until the oracle finds no violation.
        h0 = [t + K for t in h0]; h1 = [t + K for t in h1]; h0[0] = 0.0
        q = Fraction(A).limit_denominator(10 ** 4).denominator
        for D in [q * j for j in range(1, 200)]:
            Af = Fraction(round(A * D), D)
            h0f = [Fraction(round(t * D), D) for t in h0]; h1f = [Fraction(round(t * D), D) for t in h1]
            cuts, gmax = oracle(k, float(Af), 0.0, [float(t) for t in h0f], [float(t) for t in h1f], C, tmp)
            if not cuts and gmax <= 1e-12:
                break
        else:
            sys.exit("no common denominator up to 200 x den(A) worked")
        b = 1 + Af + h0f[1]
        json.dump({"description": "Potential Phi(x) = A s(x) + h0[x] (x < 2^k) or A s(x) + h1[x mod 2^k] (x >= 2^k), "
                                  "with c(a,b) <= Phi(a) + Phi(b) - Phi(a (+) b) + K. Gives lambda <= bound (Proposition 10).",
                   "k": k, "A": str(Af), "K": "0", "bound": str(b),
                   "h0": [str(t) for t in h0f], "h1": [str(t) for t in h1f]},
                  open(ROOT / "data" / "certificate_lambda_upper_flag.json", "w"), indent=0)
        print(f"wrote certificate (common denominator {D}) with bound {b} = {float(b):.9f}; "
              f"now run tools/verify_potential_flag.py")
