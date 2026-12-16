#!/usr/bin/env python3
"""Check Proposition 16: the dearest totals of n ones in base b >= 3 (F-032, C-051 to C-054).

Write L(v) = floor(v/b) + floor(v/b^2) + ..., psi(v) = v - L(v), and t for the tax on a + c.
  1. waste      psi(a (+) c) = psi(a) + psi(c) - waste, where
                waste = L(t) + (carries when t is added to a + c) >= 0. So psi(v) <= n for v in S(n).
  2. lossless   for b >= 4, every "good" number is built from smaller good numbers with no waste,
                by the pair the proof gives (split below follows the proof case by case).
  3. base 3     exactly 40 lossless numbers, the largest 134.
  4. the chain  wastes something at every multiple of b^b.
Steps 1, 2 and 4 guard against slips; the proof does not depend on them. Step 3 is a computation
the statement about base 3 rests on.
"""
import random
from taxed import carries, compute, tadd


def L(v, b):
    s = 0
    while v:
        v //= b
        s += v
    return s


def psi(v, b):
    return v - L(v, b)


def waste(a, c, b):
    t = carries(a, c, b)
    return L(t, b) + carries(a + c, t, b)


def nu(x, b):
    k = 0
    while x % b == 0:
        x //= b
        k += 1
    return k


def landing(j, b):
    """l_j: j for j < b; for j >= b the number 1 2 ... 2 3 3 with j - b + 3 digits."""
    if j < b:
        return j
    x = 1
    for d in [2] * (j - b) + [3, 3]:
        x = x * b + d
    return x


def base_points(x, b):
    """(M, j): positive multiples M of b, j = nu(M), with M <= x < M + b^j; largest j first."""
    out, p = {}, b
    while p <= x:
        M = x - x % p
        out[M] = nu(M, b)
        p *= b
    return sorted(out.items(), key=lambda e: -e[1])


def good(x, b):
    return x >= 1 and all(x - M >= landing(j, b) for M, j in base_points(x, b))


def split(x, b):
    """The proof's pair (a, c) for a good x >= 2."""
    for M, j in base_points(x, b):
        if j >= 2 and x - M == landing(j, b):
            if j < b:
                return M - 1, 1
            if j == b:
                a, c = [3, 2], [b - 1, b - 2]
            else:
                a, c = [3] + [1] * (j - b) + [2], [b - 1] + [1] * (j - b) + [b - 2]
            va = vc = 0
            for d, e in zip(a, c):
                va, vc = va * b + d, vc * b + e
            p = b ** (j - 1)
            return M - p + va, p + vc
    return (x - 2, 1) if x >= b and x % b == 1 else (x - 1, 1)


def check_split(x, b):
    a, c = split(x, b)
    assert 1 <= a < x and 1 <= c < x and good(a, b) and good(c, b), (b, x, a, c)
    assert tadd(a, c, b) == x and waste(a, c, b) == 0, (b, x, a, c)


def lossless(b, X):
    """All lossless v <= X, from the definition: 1, and a (+) c for lossless a, c with no waste."""
    Z = [1]
    isin = [False] * (X + 1)
    isin[1] = True
    for v in range(2, X + 1):
        for t in range(v % b + 1):                  # no waste forces t <= the last digit of v
            if any(isin[v - t - a] and carries(a, v - t - a, b) == t and waste(a, v - t - a, b) == 0
                   for a in Z if 2 * a <= v - t):
                isin[v] = True
                Z.append(v)
                break
    return Z


if __name__ == "__main__":
    rng = random.Random(1)
    for b in range(2, 14):
        for _ in range(20000):
            a, c = (rng.randrange(1, b ** rng.randint(1, 30)) for _ in "ac")
            assert psi(tadd(a, c, b), b) == psi(a, b) + psi(c, b) - waste(a, c, b)
    for b, N in ((3, 300), (4, 300), (5, 250), (6, 200), (7, 200)):
        S, _ = compute(N, base=b)
        assert all(psi(v, b) <= n for n in range(1, N + 1) for v in S[n].tolist())
    print("psi(v) <= n for every total v of n ones: no exception in bases 3 to 7")

    n = 0
    for b in range(4, 13):
        for x in range(2, 20000):
            if good(x, b):
                check_split(x, b)
                n += 1
        for m in range(1, 200):                     # b^m - 1 and 11...1 are good; long numbers
            for x in (b ** m - 1, (b ** m - 1) // (b - 1)):
                assert good(x, b)
        for _ in range(300):                        # just past multiples of high powers
            x = rng.randrange(1, b ** 4)
            for _ in range(rng.randint(1, 3)):
                j = rng.randint(2, 40)
                x = x * b ** j + landing(j, b) + rng.choice((0, 0, 1, 2, b, b * b))
            for x in (x, x + 1):
                if good(x, b):
                    check_split(x, b)
                    n += 1
    print(f"lossless pairs: {n} good numbers in bases 4 to 12, all correct")
    for b in (4, 5):
        Z = set(lossless(b, 1500))
        assert all(x in Z for x in range(1, 1501) if good(x, b))

    Z = lossless(3, 1000)
    assert len(Z) == 40 and Z[-1] == 134
    print("base 3: 40 lossless numbers, the largest 134")   # none in 135..270, so none above

    for b in (3, 4, 5):
        c, total, K = 1, 0, 0
        while c < 6 * b ** b:
            if (c + 1) % b ** b == 0:
                assert waste(c, 1, b) >= 1
                K += 1
            total += waste(c, 1, b)
            c = tadd(c, 1, b)
        assert K == c // b ** b <= total
    print("the chain wastes at every multiple of b^b: confirmed in bases 3 to 5")
    print("Proposition 16: confirmed")
