#!/usr/bin/env python3
"""Run the constructions in the proof of Proposition 15 (F-030, C-047 to C-049).

For base b >= 3 the proof gives, for every reachable x > 1, an explicit pair with
a (+) c = x built from smaller reachable numbers. pair(x, b) below follows the proof case
by case. Checked here, with carries counted column by column:
  - phi(a (+) c) >= phi(a) + phi(c) for all a, c < 3b^2, in bases 2 to 16;
  - for every x in range, and for random large x, that the pair gives x, that its members
    are smaller and reachable, and, if x is claimed tight, that they are tight and
    phi adds up exactly, so that x is in S(phi(x)).
This guards against slips. The proof does not depend on it.
"""
import random


def phi(v, b):
    """How many of 1..v are not divisible by b."""
    return v - v // b


def add(a, c, b):
    total, carry, n = a + c, 0, 0
    while a or c:
        carry = a % b + c % b + carry >= b
        n += carry
        a //= b
        c //= b
    return total + n


def tight(x, b):
    """The x proved to lie in S(phi(x)): non-multiples of b outside b^2 + r, and some multiples."""
    if x % b:
        return not b * b < x < b * b + b
    if x == b * b + b:
        return True
    H = x // (b * b)
    return x % (b * b) == 0 and H >= 2 and (H % b != 1 or power(H // b, b) is not None)


def power(m, b):
    """e with m = b^e, or None."""
    e = 0
    while m and m % b == 0:
        m //= b
        e += 1
    return e if m == 1 else None


def pair(x, b):
    B = b * b
    H, L = divmod(x, B)
    t, r = divmod(L, b)
    if x % b:
        if H == 0:
            # one digit: add 1. Two digits: exactly one carry, from the units
            return (x - 1, 1) if t == 0 else ((t - 1) * b + b - 1, r)
        if H == 1:
            if t == 0:
                return (B - 1, r - 1)                     # b^2 + r, r >= 2: reachable, not tight
            return (B + b, (t - 1) * b + r)
        if H % b != 1:
            return (H * B, L)
        m = H // b
        if t >= 1:
            return (B + b, m * b ** 3 + (t - 1) * b + r)
        if power(m, b) is not None:
            return (H * B, r)
        top = 1                                           # split off one unit of the lowest digit of m
        while m % (top * b) == 0:
            top *= b
        return (top * b ** 3 + B + r, (m - top) * b ** 3)
    if x == B + b:
        return (B - 1, b - 1)
    if L == 0 and H >= 2 and H % b != 1:
        return ((H - 1) * B - 1, B - 1)
    if L == 0 and power(H // b, b) is not None:           # b^e + b^2, e >= 3
        p = H // b * B
        return ((b - 1) * p + (b - 2) * b + b - 2, p + b + 1)
    # the other multiples of b above b^2 + b: reachable, not claimed tight
    if (b, x) == (3, 30):
        return (12, 16)
    q = x // b - 1
    j = 0
    while q // b ** (j + 1) % b == 0:
        j += 1
    q0, high = q % b, q // b ** (j + 1) - 1               # one carry, out of column j of q
    high *= b ** (j + 1)
    if j == 0:
        A, C = high + b - 1, q0                           # with the carry in: b - 1 + q0 + 1 = b + q0
    elif q0 >= 1:
        A, C = high + b ** j + q0 - 1, (b - 1) * b ** j
    else:
        A, C = high + b ** j, (b - 1) * b ** j
        return (A * b + b - 2, C * b + 1)                 # no carry from the units
    return (A * b + b - 1, C * b + b - 1)


def reachable(x, b):
    return x >= 1 and not (x % b == 0 and x <= b * b) and x != b * b + 1


def check(x, b):
    a, c = pair(x, b)
    assert 1 <= a < x and 1 <= c < x and add(a, c, b) == x, (b, x, a, c)
    assert reachable(a, b) and reachable(c, b), (b, x, a, c)
    if tight(x, b):
        assert tight(a, b) and tight(c, b) and phi(a, b) + phi(c, b) == phi(x, b), (b, x, a, c)


if __name__ == "__main__":
    for b in range(2, 17):
        for a in range(1, 3 * b * b):
            for c in range(1, a + 1):
                assert phi(add(a, c, b), b) >= phi(a, b) + phi(c, b)
    rng, n = random.Random(1), 0
    for b in range(3, 21):
        for x in range(2, 30000):
            if reachable(x, b):
                check(x, b)
                n += 1
        for _ in range(3000):                             # large x with many zero digits
            digits = [rng.choice((0, 0, 0, 1, b - 1, rng.randrange(b))) for _ in range(rng.randint(5, 40))]
            x = sum(d * b ** k for k, d in enumerate(digits))
            if x > b ** 3:
                check(x, b)
                n += 1
    for b in range(3, 31):                                # (b^2 - 1) (+) s, and the split at b^2 - 1
        assert all(add(b * b - 1, s, b) == b * b + s + 1 for s in range(1, b))
        assert add(b * b + 2, b - 2, b) == b * b + b + 1
    print(f"Proposition 15 constructions: {n} numbers in bases 3 to 20, all correct")
