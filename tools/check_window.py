#!/usr/bin/env python3
"""Machine check of the induction in THEOREMS.md (Theorem 2).

Claim: for every n >= 9 and j in -1..5, the integer 2n+j is in S(n).
decompose(n, j) returns (i, a, b) with a in window(i), b in window(n-i) or b = 1,
following the four cases of the proof. check() follows the recursion down to the
computed base cases 9 <= n <= BASE and confirms a (+) b = 2n+j at every step.
"""
import random, sys
import taxed
sys.setrecursionlimit(100000)
BASE = 64
S, _ = taxed.compute(BASE)
SETS = [None] + [set(s.tolist()) for s in S[1:]]

def decompose(n, j):
    """Return ((i, a), (k, b)) with i + k = n and a (+) b = 2n + j."""
    t = 2 * n + j
    if j == -1:                                   # Case A
        return (1, 1), (n - 1, 2 * n - 2)
    L = t.bit_length() - 1
    e = t - (1 << L)
    if e == 0:                                    # Case B: t is a power of two
        da, db = {0: (-1, -1), 2: (-1, 1), 4: (1, 1)}[j]
        a, b = (1 << (L - 1)) + 3, (1 << (L - 1)) - 5
        return ((a - da) // 2, a), ((b - db) // 2, b)
    if e <= 22:                                   # Case C
        a, b = 1 << (L - 1), (1 << (L - 1)) + e - 1
        return (a // 2, a), ((b - (j - 1)) // 2, b)
    a, b = 1 << L, e                              # Case D
    return (a // 2, a), ((b - j) // 2, b)

seen = set()
def check(n, v):
    """Confirm v is in S(n) by the proof's recursion."""
    if (n, v) in seen: return
    if n <= BASE:
        assert v in SETS[n], (n, v)
    else:
        j = v - 2 * n
        assert -1 <= j <= 5
        (i, a), (k, b) = decompose(n, j)
        assert i + k == n and i >= 1 and k >= 1
        assert taxed.tadd(a, b) == v, (n, j, a, b)
        for m, x in ((i, a), (k, b)):
            assert m == 1 and x == 1 or (m >= 9 and -1 <= x - 2 * m <= 5), (n, j, m, x)
            check(m, x)
    seen.add((n, v))

for n in range(9, BASE + 1):                      # base cases
    assert all(2 * n + j in SETS[n] for j in range(-1, 6)), n
print("base cases 9..%d hold" % BASE)
N = 200000
for n in range(BASE + 1, N + 1):
    for j in range(-1, 6):
        check(n, 2 * n + j)
print("induction step checked for every n up to", N)
random.seed(1)
for _ in range(20000):
    L = random.randint(18, 200)
    n = random.choice([1 << L, (1 << L) + random.randint(-40, 40), random.randint(1 << L, 2 << L)])
    for j in range(-1, 6):
        check(n, 2 * n + j)
print("and for 20000 random n up to 2^201, including neighbours of powers of two")
# Theorem 1 (lower bound) and small cases
S2, _ = taxed.compute(300)
assert all(int(S2[n].min()) >= 2 * n - 1 for n in range(1, 301))
print("min S(n) for n = 1..8:", [int(S2[n].min()) for n in range(1, 9)])
small = set().union(*[set(S2[n].tolist()) for n in range(1, 9)])
print("unreachable below 17:", [x for x in range(1, 17) if x not in small])
