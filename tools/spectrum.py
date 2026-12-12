#!/usr/bin/env python3
"""Total non-associativity of taxed addition (THEOREMS.md Proposition 12, C-017, C-025).

Usage: python3 tools/spectrum.py [NMAX] [PAIRMAX]     (defaults 11 and 8; about 20 s)

Three checks, none of them needed by the proof (which is by hand), all guarding against slips:

1. The witness: (1 + 2) + 3 = 8 but 1 + (2 + 3) = 7 under taxed addition.
2. For every n <= PAIRMAX and every pair of different bracketings T, T' of x1 ... xn, the input
   built in the proof (x_i, x_j, x_k = 1, 2, 3 at the first triple i < j < k where T and T'
   differ, and distinct powers 2^4, 2^5, ... elsewhere) gives values differing by exactly 1, and
   the value is the restricted value plus the sum of the powers (the marker lemma).
3. For every n <= NMAX, all Catalan(n - 1) bracketings give different vectors of values on R random
   inputs (entries below 2^40; R grows until the vectors are all different), so they are pairwise
   different functions. One input is not enough: the values differ only through the carries,
   so different bracketings often agree on a single input. This is the check behind
   C-017 (whose original script was not kept), extended.
"""
import random
import sys
from itertools import combinations

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 11
PAIRMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8


def s(x):
    return bin(x).count("1")


def tx(a, b):
    """a (+) b = a + b + carries, carries = s(a) + s(b) - s(a + b) (F3)."""
    return a + b + s(a) + s(b) - s(a + b)


def require(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


_cache = {}


def trees(lo, hi):
    """All bracketings of leaves lo..hi (inclusive), as nested tuples; a leaf is an int."""
    key = (lo, hi)
    if key not in _cache:
        if lo == hi:
            _cache[key] = [lo]
        else:
            _cache[key] = [(L, R) for m in range(lo, hi) for L in trees(lo, m) for R in trees(m + 1, hi)]
    return _cache[key]


def ev(t, x):
    if isinstance(t, int):
        return x[t]
    return tx(ev(t[0], x), ev(t[1], x))


def leaves(t):
    return [t] if isinstance(t, int) else leaves(t[0]) + leaves(t[1])


def restrict(t, S):
    """The bracketing of the leaves in S induced by t (None if t has no leaf in S)."""
    if isinstance(t, int):
        return t if t in S else None
    a, b = restrict(t[0], S), restrict(t[1], S)
    if a is None:
        return b
    if b is None:
        return a
    return (a, b)


# 1. the witness
require(tx(tx(1, 2), 3) == 8 and tx(1, tx(2, 3)) == 7, "witness (1+2)+3 = 8, 1+(2+3) = 7")
print("1. witness: (1 (+) 2) (+) 3 = 8, 1 (+) (2 (+) 3) = 7")

# 2. the proof's separating inputs, every pair, n <= PAIRMAX
total_pairs = 0
for n in range(3, PAIRMAX + 1):
    ts = trees(1, n)
    triples = list(combinations(range(1, n + 1), 3))
    rest = {t: [restrict(t, set(tr)) for tr in triples] for t in ts}
    for t1, t2 in combinations(ts, 2):
        diff = [q for q, tr in enumerate(triples) if rest[t1][q] != rest[t2][q]]
        require(diff, f"n = {n}: two different bracketings with the same triples: {t1} {t2}")
        i, j, k = triples[diff[0]]
        x = {i: 1, j: 2, k: 3}
        e = 4
        for m in range(1, n + 1):
            if m not in x:
                x[m] = 2 ** e
                e += 1
        markers = sum(v for m, v in x.items() if m not in (i, j, k))
        v1, v2 = ev(t1, x), ev(t2, x)
        for t in (t1, t2):
            r = restrict(t, {i, j, k})
            require(ev(t, x) == ev(r, x) + markers, f"marker lemma fails for {t} on {x}")
        require(abs(v1 - v2) == 1, f"n = {n}: values {v1}, {v2} for {t1}, {t2}")
        total_pairs += 1
print(f"2. proof's inputs separate all {total_pairs:,} pairs of bracketings for 3 <= n <= {PAIRMAX}, "
      "each by exactly 1, and the marker lemma holds on all of them")

# 3. random separation, n <= NMAX
rng = random.Random(20261212)
for n in range(1, NMAX + 1):
    ts = trees(1, n)
    inputs, vecs = [], [() for _ in ts]
    while len(set(vecs)) < len(ts):
        require(len(inputs) < 40, f"n = {n}: 40 random inputs do not separate the bracketings")
        x = {m: rng.randrange(1, 2 ** 40) for m in range(1, n + 1)}
        inputs.append(x)
        vecs = [v + (ev(t, x),) for v, t in zip(vecs, ts)]
    print(f"3. n = {n:2d}: {len(ts):6,} bracketings, all different on {len(inputs)} random inputs")
    _cache.clear()
print(f"associative spectrum = Catalan numbers for n <= {NMAX}: confirmed")


# 4. commutative version: unordered bracketings with labelled leaves ((2n - 3)!! of them)
def canon(t):
    if isinstance(t, int):
        return t
    a, b = canon(t[0]), canon(t[1])
    return (a, b) if minleaf(a) < minleaf(b) else (b, a)


def minleaf(t):
    return t if isinstance(t, int) else min(minleaf(t[0]), minleaf(t[1]))


def utrees(labels):
    """All unordered rooted binary trees with the given leaf labels, in canonical form."""
    labels = sorted(labels)
    if len(labels) == 1:
        return [labels[0]]
    first, rest = labels[0], labels[1:]
    out = []
    for mask in range(0, 2 ** len(rest) - 1):          # rest minus at least one element joins `first`
        A = [first] + [r for q, r in enumerate(rest) if mask >> q & 1]
        B = [r for q, r in enumerate(rest) if not mask >> q & 1]
        out += [(L, R) for L in utrees(A) for R in utrees(B)]
    return out


vals3 = {"12|3": tx(tx(1, 2), 3), "13|2": tx(tx(1, 3), 2), "23|1": tx(tx(2, 3), 1)}
require(sorted(vals3.values()) == [7, 8, 10], f"triple values {vals3}")
print(f"4. the three bracketings of 1, 2, 3 up to commutativity give {vals3}")
UPAIRMAX = PAIRMAX - 2
upairs = 0
for n in range(3, UPAIRMAX + 1):
    ts = utrees(range(1, n + 1))
    dfact = 1
    for q in range(1, 2 * n - 2, 2):
        dfact *= q
    require(len(ts) == dfact, f"n = {n}: {len(ts)} unordered trees, expected {dfact}")
    triples = list(combinations(range(1, n + 1), 3))
    rest = {t: [canon(restrict(t, set(tr))) for tr in triples] for t in ts}
    for t1, t2 in combinations(ts, 2):
        diff = [q for q in range(len(triples)) if rest[t1][q] != rest[t2][q]]
        require(diff, f"n = {n}: different trees with the same triples: {t1} {t2}")
        i, j, k = triples[diff[0]]
        x = {i: 1, j: 2, k: 3}
        e = 4
        for m in range(1, n + 1):
            if m not in x:
                x[m] = 2 ** e
                e += 1
        v1, v2 = ev(t1, x), ev(t2, x)
        require(v1 != v2 and abs(v1 - v2) <= 3, f"n = {n}: values {v1}, {v2} for {t1}, {t2}")
        upairs += 1
print(f"4. proof's inputs separate all {upairs:,} pairs of unordered labelled bracketings for 3 <= n <= {UPAIRMAX}")
for n in range(1, NMAX - 3 + 1):
    ts = utrees(range(1, n + 1))
    inputs, vecs = 0, [() for _ in ts]
    while len(set(vecs)) < len(ts):
        require(inputs < 60, f"n = {n}: 60 random inputs do not separate the unordered bracketings")
        x = {m: rng.randrange(1, 2 ** 40) for m in range(1, n + 1)}
        inputs += 1
        vecs = [v + (ev(t, x),) for v, t in zip(vecs, ts)]
    print(f"4. n = {n:2d}: {len(ts):7,} unordered bracketings, all different on {inputs} random inputs")
print(f"spectrum up to commutativity = (2n - 3)!! for n <= {NMAX - 3}: confirmed")
