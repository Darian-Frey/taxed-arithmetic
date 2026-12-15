#!/usr/bin/env python3
"""Taxed arithmetic: a (+) b = a + b + (binary carries when adding a and b).

Computes S(n), the set of values obtainable by bracketing n ones, for n <= N.
Writes, in the data/ folder:
  results.csv    n, size, min, max, chain, holes
  witnesses.csv  n, value, i, a, b   meaning value = a (+) b with a in S(i), b in S(n-i)

With --base B the carries are counted in base B (default 2), and the files are
results_baseB.csv and witnesses_baseB.csv (F-007).

Usage: taxed.py [N] [--base B]   (default 400, base 2); progress and ETA go to stderr
       taxed.py show n value   print a bracketing of n ones that gives value
       taxed.py exceptions     list every n in results.csv where M(n) exceeds
                               the maximum over i of M(i) (+) M(n-i)  (F-008)
"""
import csv, sys, time
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"   # repository data folder


def digit_sum(x, base=2):
    if base == 2:
        return x.bit_count()
    s = 0
    while x:
        x, d = divmod(x, base)
        s += d
    return s


def carries(a, b, base=2):
    """carries = (s(a) + s(b) - s(a+b)) / (base - 1), s = digit sum: each carry
    turns `base` units of one column into 1 of the next."""
    return (digit_sum(a, base) + digit_sum(b, base) - digit_sum(a + b, base)) // (base - 1)


def tadd(a, b, base=2):
    return a + b + carries(a, b, base)


def compute(N, progress=False, base=2):
    t0 = time.time()
    lim = 4 * N + 64
    # a + b + (digits of the sum) <= 4n is proved for base 2; the assert guards other bases
    pc = np.array([digit_sum(x, base) for x in range(2 * lim)], dtype=np.int64)
    S = [None, np.array([1], dtype=np.int64)]
    W = [None, {1: None}]                      # value -> (i, a, b)
    for n in range(2, N + 1):
        vals, wi, wa, wb = [], [], [], []
        for i in range(1, n // 2 + 1):
            A, B = S[i], S[n - i]
            s = A[:, None] + B[None, :]
            v = s + (pc[A][:, None] + pc[B][None, :] - pc[s]) // (base - 1)
            u, idx = np.unique(v.ravel(), return_index=True)
            vals.append(u)
            wi.append(np.full(len(u), i))
            wa.append(A[idx // len(B)])
            wb.append(B[idx % len(B)])
        vals, wi, wa, wb = map(np.concatenate, (vals, wi, wa, wb))
        u, idx = np.unique(vals, return_index=True)
        assert u[-1] < lim, "table too small"
        S.append(u)
        W.append({int(x): (int(wi[k]), int(wa[k]), int(wb[k])) for x, k in zip(u, idx)})
        if progress and (n % 25 == 0 or n == N):
            el = time.time() - t0                  # total work grows as n^4
            eta = el * ((N / n) ** 4 - 1)
            print(f"n = {n}/{N}  elapsed {el/60:.1f} min  "
                  f"about {eta/60:.1f} min left", file=sys.stderr, flush=True)
    return S, W


def exceptions(path=DATA / "results.csv", base=2):
    """n where max S(n) is not max over i of M(i) (+) M(n - i)."""
    M = {int(r["n"]): int(r["max"]) for r in csv.DictReader(open(path))}
    out = []
    for n in range(2, max(M) + 1):
        best = max(tadd(M[i], M[n - i], base) for i in range(1, n // 2 + 1))
        if M[n] > best:
            out.append((n, M[n], best))
    return out, max(M)


def bracket(W, n, v):
    if n == 1:
        return "1"
    i, a, b = W[n][v]
    return "(" + bracket(W, i, a) + bracket(W, n - i, b) + ")"


def evaluate(expr, base=2):
    """Evaluate a bracketing string such as ((11)(11)) independently of compute()."""
    stack = []
    for ch in expr:
        if ch == "1":
            stack.append(1)
        elif ch == ")":
            b = stack.pop(); a = stack.pop()
            stack.append(tadd(a, b, base))
    assert len(stack) == 1
    return stack[0]


def main():
    base = 2
    if "--base" in sys.argv:
        k = sys.argv.index("--base")
        base = int(sys.argv[k + 1])
        if base < 2:
            sys.exit("the base must be at least 2")
        del sys.argv[k:k + 2]
    tag = "" if base == 2 else f"_base{base}"
    if len(sys.argv) > 1 and sys.argv[1] == "show":
        n, v = int(sys.argv[2]), int(sys.argv[3])
        S, W = compute(n, base=base)
        if v not in W[n]:
            sys.exit(f"{v} is not in S({n})")
        e = bracket(W, n, v)
        print(e, "=", evaluate(e, base))
        return
    if len(sys.argv) > 1 and sys.argv[1] == "exceptions":
        out, N = exceptions(DATA / f"results{tag}.csv", base)
        print(f"dearest-tree exceptions for n <= {N}: {len(out)}")
        for n, m, best in out:
            print(f"  n = {n}: M(n) = {m}, best M(i) (+) M(n-i) = {best}")
        return
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    S, W = compute(N, progress=True, base=base)
    chain = [None, 1]
    for n in range(2, N + 1):
        chain.append(tadd(chain[-1], 1, base))
    with open(DATA / f"results{tag}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "size", "min", "max", "chain", "holes"])
        for n in range(1, N + 1):
            s = set(S[n].tolist()); lo, hi = min(s), max(s)
            holes = [x for x in range(lo, hi + 1) if x not in s]
            w.writerow([n, len(s), lo, hi, chain[n], " ".join(map(str, holes))])
    with open(DATA / f"witnesses{tag}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "value", "i", "a", "b"])
        for n in range(2, N + 1):
            for v in sorted(W[n]):
                w.writerow([n, v, *W[n][v]])
    return S, W


if __name__ == "__main__":
    main()
