#!/usr/bin/env python3
"""Taxed arithmetic: a (+) b = a + b + (binary carries when adding a and b).

Computes S(n), the set of values obtainable by bracketing n ones, for n <= N.
Writes, in the data/ folder:
  results.csv    n, size, min, max, chain, holes
  witnesses.csv  n, value, i, a, b   meaning value = a (+) b with a in S(i), b in S(n-i)

Usage: taxed.py [N]            (default 400); progress and ETA go to stderr
       taxed.py show n value   print a bracketing of n ones that gives value
       taxed.py exceptions     list every n in results.csv where M(n) exceeds
                               the maximum over i of M(i) (+) M(n-i)  (F-008)
"""
import csv, sys, time
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"   # repository data folder


def carries(a, b):
    """Kummer: carries = s(a) + s(b) - s(a+b), s = binary digit sum."""
    return a.bit_count() + b.bit_count() - (a + b).bit_count()


def tadd(a, b):
    return a + b + carries(a, b)


def compute(N, progress=False):
    t0 = time.time()
    lim = 4 * N + 64
    pc = np.array([x.bit_count() for x in range(2 * lim)], dtype=np.int64)
    S = [None, np.array([1], dtype=np.int64)]
    W = [None, {1: None}]                      # value -> (i, a, b)
    for n in range(2, N + 1):
        vals, wi, wa, wb = [], [], [], []
        for i in range(1, n // 2 + 1):
            A, B = S[i], S[n - i]
            s = A[:, None] + B[None, :]
            v = s + pc[A][:, None] + pc[B][None, :] - pc[s]
            u, idx = np.unique(v.ravel(), return_index=True)
            vals.append(u)
            wi.append(np.full(len(u), i))
            wa.append(A[idx // len(B)])
            wb.append(B[idx % len(B)])
        vals, wi, wa, wb = map(np.concatenate, (vals, wi, wa, wb))
        u, idx = np.unique(vals, return_index=True)
        S.append(u)
        W.append({int(x): (int(wi[k]), int(wa[k]), int(wb[k])) for x, k in zip(u, idx)})
        if progress and (n % 25 == 0 or n == N):
            el = time.time() - t0                  # total work grows as n^4
            eta = el * ((N / n) ** 4 - 1)
            print(f"n = {n}/{N}  elapsed {el/60:.1f} min  "
                  f"about {eta/60:.1f} min left", file=sys.stderr, flush=True)
    return S, W


def exceptions(path=DATA / "results.csv"):
    """n where max S(n) is not max over i of M(i) (+) M(n - i)."""
    M = {int(r["n"]): int(r["max"]) for r in csv.DictReader(open(path))}
    out = []
    for n in range(2, max(M) + 1):
        best = max(tadd(M[i], M[n - i]) for i in range(1, n // 2 + 1))
        if M[n] > best:
            out.append((n, M[n], best))
    return out, max(M)


def bracket(W, n, v):
    if n == 1:
        return "1"
    i, a, b = W[n][v]
    return "(" + bracket(W, i, a) + bracket(W, n - i, b) + ")"


def evaluate(expr):
    """Evaluate a bracketing string such as ((11)(11)) independently of compute()."""
    stack = []
    for ch in expr:
        if ch == "1":
            stack.append(1)
        elif ch == ")":
            b = stack.pop(); a = stack.pop()
            stack.append(tadd(a, b))
    assert len(stack) == 1
    return stack[0]


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "show":
        n, v = int(sys.argv[2]), int(sys.argv[3])
        S, W = compute(n)
        if v not in W[n]:
            sys.exit(f"{v} is not in S({n})")
        e = bracket(W, n, v)
        print(e, "=", evaluate(e))
        return
    if len(sys.argv) > 1 and sys.argv[1] == "exceptions":
        out, N = exceptions()
        print(f"dearest-tree exceptions for n <= {N}: {len(out)}")
        for n, m, best in out:
            print(f"  n = {n}: M(n) = {m}, best M(i) (+) M(n-i) = {best}")
        return
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    S, W = compute(N, progress=True)
    chain = [None, 1]
    for n in range(2, N + 1):
        chain.append(tadd(chain[-1], 1))
    with open(DATA / "results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "size", "min", "max", "chain", "holes"])
        for n in range(1, N + 1):
            s = set(S[n].tolist()); lo, hi = min(s), max(s)
            holes = [x for x in range(lo, hi + 1) if x not in s]
            w.writerow([n, len(s), lo, hi, chain[n], " ".join(map(str, holes))])
    with open(DATA / "witnesses.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "value", "i", "a", "b"])
        for n in range(2, N + 1):
            for v in sorted(W[n]):
                w.writerow([n, v, *W[n][v]])
    return S, W


if __name__ == "__main__":
    main()
