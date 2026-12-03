"""Independent check of THEOREMS.md Corollary 9 / C-038 (lambda lower bound).

Shares no code with tools/ or taxed-rs/. Run: python3 review/check_cor9.py [LMAX]
LMAX (default 20000) is the range of the optional dearest-halves sanity check.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

CERT = Path(__file__).resolve().parent.parent / "data" / "certificate_lambda_lower.json"


def carries(a, b):
    """Carries in the column-method binary addition of a and b (from the definition)."""
    c = 0
    count = 0
    while a or b or c:
        s = (a & 1) + (b & 1) + c
        c = 1 if s >= 2 else 0
        count += c
        a >>= 1
        b >>= 1
    return count


def tax(a, b):
    return a + b + carries(a, b)


def popcount(x):
    return bin(x).count("1")


def main():
    lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    d = json.loads(CERT.read_text())
    n, J = d["n"], d["J"]
    splits = {int(k): int(v) for k, v in d["splits"].items()}
    assert all(str(int(k)) == k for k in d["splits"]), "non-canonical key"
    print(f"n={n} J={J} entries={len(splits)}")

    # 1. well-formedness
    bad = [m for m, i in splits.items() if not (1 <= i < m)]
    assert not bad, f"bad splits at {bad[:5]}"
    assert 1 not in splits
    # reachability from n, with cycle check (sizes strictly decrease, so no cycle possible)
    reach, stack = set(), [n]
    while stack:
        m = stack.pop()
        if m == 1 or m in reach:
            continue
        assert m in splits, f"block size {m} reached but missing"
        reach.add(m)
        i = splits[m]
        assert i < m and m - i < m
        stack += [i, m - i]
    unreach = set(splits) - reach
    print(f"reachable sizes={len(reach)} unreachable={len(unreach)}"
          + (f" e.g. {sorted(unreach)[:5]}" if unreach else ""))
    left_le_half = sum(1 for m in reach if splits[m] <= m // 2)
    print(f"splits with left <= m/2: {left_le_half}/{len(reach)}")

    # 2. evaluate bottom-up (increasing size), carries column by column
    val = {1: 1}
    for m in sorted(reach):
        i = splits[m]
        a, b = val[i], val[m - i]
        v = tax(a, b)
        assert v == a + b + popcount(a) + popcount(b) - popcount(a + b)  # F3 cross-check
        val[m] = v
    # count ones in the tree as a direct check that the root has n leaves
    leaves = {1: 1}
    for m in sorted(reach):
        leaves[m] = leaves[splits[m]] + leaves[m - splits[m]]
    assert leaves[n] == n
    v0 = val[n]
    print(f"value of certificate bracketing: {v0}  ratio {v0/n:.10f}")

    # 3. doubling: v (+) v = 2v + s(v); check with the column counter
    V = v0
    for _ in range(J):
        W = tax(V, V)
        assert W == 2 * V + popcount(V)
        V = W
    N = (1 << J) * n
    r = Fraction(V, N)
    bound = Fraction(33352798, 10**7)
    print(f"V bits={V.bit_length()}  V/(2^J n) >= 3.3352798: {r >= bound}")
    print(f"V/(2^J n) = {r.numerator * 10**15 // r.denominator}e-15 (truncated)")
    print(f"ratio - 3.3352798 = {float(r - bound):.3e};  vs 3.33528: {r >= Fraction(333528, 10**5)}")
    print(f"V = {V}")

    # 7. dearest-halves recursion L, compared with certificate blocks <= lmax
    L = np.zeros(lmax + 1, dtype=np.int64)
    L[1] = 1

    def pc(x):
        x = x.copy()
        c = np.zeros_like(x)
        while x.any():
            c += x & 1
            x >>= 1
        return c

    for m in range(2, lmax + 1):
        i = np.arange(1, m // 2 + 1)
        a, b = L[i], L[m - i]
        t = a + b + pc(a) + pc(b) - pc(a + b)
        L[m] = t.max()
    checked = [m for m in reach if m <= lmax]
    mism = [m for m in checked if L[m] != val[m]]
    print(f"dearest-halves L vs certificate blocks <= {lmax}: {len(checked)} compared, "
          f"{len(mism)} mismatches" + (f" e.g. {mism[:5]}" if mism else ""))
    best = max(range(1, lmax + 1), key=lambda m: Fraction(int(L[m]), m))
    print(f"best L(m)/m for m <= {lmax}: m={best} L={L[best]} ratio {L[best]/best:.8f}; L(lmax)/lmax {L[lmax]/lmax:.8f}")


if __name__ == "__main__":
    main()
