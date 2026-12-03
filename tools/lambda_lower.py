#!/usr/bin/env python3
"""Lower bound on lambda from an explicit bracketing plus repeated doubling (C-038).

Search (slow, optional):  lambda_lower.py search N
    Runs the dearest-halves recursion L(1) = 1, L(n) = max over i <= n/2 of L(i) (+) L(n - i)
    up to N with numpy (time grows as N^2: about 100 s for N = 300,000), takes the 3,000
    best ratios L(n)/n, and for each applies J doublings. Writes the best as
    data/certificate_lambda_lower.json: n, J, and the split used at every block size.

Check (fast, the proof):  lambda_lower.py
    Reads the certificate, rebuilds the bracketing of n ones from its splits, evaluates it
    with a carry counter that adds column by column, then doubles J times (joining a
    bracketing to a copy of itself: v -> v (+) v, a bracketing of twice as many ones).
    The result is an explicit bracketing of 2^J n ones with total V, so by Proposition 5
    lambda >= V / (2^J n), an exact fraction.
"""
import json, sys
from fractions import Fraction
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
CERT = DATA / "certificate_lambda_lower.json"


def carries_columns(a, b):
    """Carries in binary a + b, counted column by column."""
    c = carry = 0
    while a or b or carry:
        t = (a & 1) + (b & 1) + carry
        carry = t >> 1; c += carry
        a >>= 1; b >>= 1
    return c


def tadd(a, b):
    return a + b + carries_columns(a, b)


def search(N, J=100):
    import numpy as np
    bits = int(3.4 * 2 * N).bit_length() + 1
    pc = np.zeros(1 << bits, dtype=np.int8)
    for b in range(bits):
        pc[1 << b:2 << b] = pc[0:1 << b] + 1
    pc = pc.astype(np.int64)
    L = np.zeros(N + 1, dtype=np.int64); L[1] = 1
    split = np.zeros(N + 1, dtype=np.int64)
    for n in range(2, N + 1):
        a = L[1:n // 2 + 1]; b = L[n - 1:n - n // 2 - 1:-1]
        v = a + b + pc[a] + pc[b] - pc[a + b]
        i = int(v.argmax()); L[n] = v[i]; split[n] = i + 1
        if n % 50000 == 0:
            print(f"  n = {n}/{N}", file=sys.stderr, flush=True)

    def doubled(v, n):
        for _ in range(J):
            v = 2 * v + bin(v).count("1"); n *= 2
        return Fraction(v, n)

    r = L[1:] / np.arange(1, N + 1)
    cand = [int(x) + 1 for x in np.argsort(r)[-3000:]]
    best, n = max((doubled(int(L[m]), m), m) for m in cand)
    sizes, stack = {}, [n]                     # the splits actually used in n's bracketing
    while stack:
        m = stack.pop()
        if m > 1 and m not in sizes:
            sizes[m] = int(split[m]); stack += [sizes[m], m - sizes[m]]
    json.dump({"description": "Bracketing of n ones: at block size m (key) the left part has splits[m] ones. "
                              "Then J doublings. Gives lambda >= V / (2^J n) (C-038).",
               "n": n, "J": J, "N_searched": N, "splits": {str(m): i for m, i in sorted(sizes.items())}},
              open(CERT, "w"), indent=0)
    print(f"searched to N = {N}: best doubled bound {float(best):.7f} from n = {n}; "
          f"{len(sizes)} block sizes written to {CERT.name}")


def floor_digits(x, d):
    """x rounded down to d decimal places, as a string (a lower bound must not be rounded up)."""
    q = (x.numerator * 10 ** d) // x.denominator
    return f"{q // 10 ** d}.{q % 10 ** d:0{d}d}"


def check():
    cert = json.load(open(CERT))
    n, J = cert["n"], cert["J"]
    splits = {int(m): i for m, i in cert["splits"].items()}
    val = {1: 1}
    for m in sorted(splits):                   # every block is smaller than its parent
        i = splits[m]
        assert 1 <= i < m and i in val and m - i in val, m
        val[m] = tadd(val[i], val[m - i])
    v, ones = val[n], n
    for _ in range(J):
        v, ones = tadd(v, v), 2 * ones
    bound = Fraction(v, ones)
    print(f"bracketing of n = {n} ones totals {val[n]} (ratio {val[n] / n:.7f}); "
          f"after {J} doublings: {ones.bit_length() - 1}-bit number of ones, "
          f"lambda >= {floor_digits(bound, 9)} (digits truncated, not rounded)")
    return bound


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "search":
        search(int(sys.argv[2]) if len(sys.argv) > 2 else 300000)
    check()
