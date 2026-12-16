#!/usr/bin/env python3
"""Independent referee check of THEOREMS.md Proposition 16 (dearest totals in base b).

Python 3 standard library only; shares no code with tools/ or taxed-rs/.
Carries are always counted column by column.  Set PLANT=<k> in the environment
(k = 1..12) to plant a deliberate error and see the checker fail.
"""
import os, random, sys, time

PLANT = int(os.environ.get("PLANT", "0"))
T0 = time.time()
FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        if len(FAILS) <= 40:
            print("FAIL:", msg)


def carries(a, c, b):
    """Number of columns that carry when a + c is added in base b."""
    n = 0
    k = 0
    while a or c or k:
        s = a % b + c % b + k
        k = 1 if s >= b else 0
        n += k
        a //= b
        c //= b
    if PLANT == 2:
        n += (a == 0 and c == 0 and n > 3)  # off by one on long carry chains
    return n


def digsum(v, b):
    s = 0
    while v:
        s += v % b
        v //= b
    return s


def L(v, b):
    r = 0
    while v >= b:
        v //= b
        r += v
    if PLANT == 5:
        return r - (1 if r > 10 else 0)  # drop a term of Legendre's sum
    return r


def psi(v, b):
    return v - L(v, b)


def oplus(a, c, b):
    return a + c + carries(a, c, b)


def ell(j, b):
    """The landing of the proposition."""
    if j < b:
        return j
    last = 2 if PLANT == 1 else 3
    ds = [1] + [2] * (j - b) + [3, last]
    v = 0
    for d in ds:
        v = v * b + d
    return v


def base_points(x, b):
    """All (M, i): M multiple of b, i = number of trailing zeros of M, M <= x < M + b^i.
    Found directly from the definition for small x via brute force, and by
    truncation for large x (cross-checked in test_good_defn)."""
    out = []
    p = b
    i = 1
    while p <= x:
        if PLANT == 10 and i == 3:
            p *= b
            i += 1
            continue
        q = x // p
        if q % b:
            out.append((q * p, i))
        p *= b
        i += 1
    return out


def good(x, b):
    for M, i in base_points(x, b):
        d = x - M
        if PLANT == 8 and i == 1:
            continue
        if PLANT == 4:
            if d <= ell(i, b):
                return False
        elif d < ell(i, b):
            return False
    return True


def good_brute(x, b):
    M = b
    while M <= x:
        nu = 0
        t = M
        while t % b == 0:
            t //= b
            nu += 1
        if M <= x < M + b ** nu and x - M < ell(nu, b):
            return False
        M += b
    return True


def digits_nonzero(x, b):
    while x:
        if x % b == 0:
            return False
        x //= b
    return True


def construct(x, b):
    """The pair (a, c) of Lemma 16.2 for good x > b, following the text."""
    bp = base_points(x, b)
    A = [(M, i) for M, i in bp if i >= 2 and x - M == ell(i, b)]
    if A:
        M, j = max(A, key=lambda t: t[1])
        if j < b:
            if PLANT == 3:
                return M - 2, 2, "A1"
            return M - 1, 1, "A1"
        n = j - b + 2
        ap = [3 if PLANT != 9 else 2] + [1] * (j - b) + [2]
        cp = [b - 1] + [1] * (j - b) + [b - 2 if PLANT != 6 else b - 3]
        assert len(ap) == n and len(cp) == n
        av = 0
        cv = 0
        for d in ap:
            av = av * b + d
        for d in cp:
            cv = cv * b + d
        return (M - b ** (j - 1)) + av, b ** (j - 1) + cv, "A2"
    r = x % b
    if r >= 2:
        return x - 1, 1, "B1"
    if PLANT == 7:
        return x - 1, 1, "B2"
    return x - 2, 1, "B2"


def verify_pair(x, b, stats):
    a, c, case = construct(x, b)
    stats[case] = stats.get(case, 0) + 1
    ok = a >= 1 and c >= 1 and a < x and c < x
    t = carries(a, c, b)
    ok = ok and a + c + t == x
    ok = ok and psi(a, b) + psi(c, b) == psi(x, b)  # no waste
    ok = ok and good(a, b) and good(c, b)
    if not ok:
        check(False, "pair fails b=%d x=%d case=%s a=%d c=%d t=%d" % (b, x, case, a, c, t))
    return ok


# ---------------------------------------------------------------- tests
def test_two_facts_and_lemma(rng):
    n = 0
    for b in range(2, 11):
        for _ in range(1500):
            e = rng.choice([3, 6, 12, 30, 60])
            a = rng.randrange(1, b ** (e // 3 + 1) + 5) if rng.random() < .5 else b ** rng.randrange(1, e) + rng.randrange(-3, 4)
            c = rng.randrange(1, b ** (e // 3 + 1) + 5) if rng.random() < .5 else b ** rng.randrange(1, e) - rng.randrange(1, 5)
            if rng.random() < .3:
                a = b ** rng.randrange(1, e) - 1
            a = max(a, 1)
            c = max(c, 1)
            k = carries(a, c, b)
            check(digsum(a, b) + digsum(c, b) - digsum(a + c, b) == (b - 1) * k, "fact1 b=%d" % b)
            check(L(a, b) * (b - 1) == a - digsum(a, b), "Legendre b=%d" % b)
            check(L(a + c, b) == L(a, b) + L(c, b) + k, "fact L(x+y) b=%d" % b)
            t = k
            v = a + c + t
            w = L(t, b) + carries(a + c, t, b)
            check(psi(v, b) == psi(a, b) + psi(c, b) - w, "Lemma 16.1 identity b=%d a=%d c=%d" % (b, a, c))
            zero = (t < b and (a + c) % b + t < b)
            check((w == 0) == zero, "Lemma 16.1 zero-waste criterion b=%d a=%d c=%d" % (b, a, c))
            if b >= 3:
                check((b - 2) * v + digsum(v, b) == (b - 1) * psi(v, b), "psi formula b=%d" % b)
            n += 1
    return n


def sets_upto(b, N):
    S = [None, {1}]
    for n in range(2, N + 1):
        r = set()
        for i in range(1, n // 2 + 1):
            for x in S[i]:
                for y in S[n - i]:
                    r.add(oplus(x, y, b))
        S.append(r)
    return S


def test_cap(sets):
    cnt = 0
    for b, S in sets.items():
        for n in range(1, len(S)):
            for v in S[n]:
                check(psi(v, b) <= n, "(a) psi<=n b=%d n=%d v=%d" % (b, n, v))
                if b >= 3:
                    check(v * (b - 2) < (b - 1) * n, "(a) strict bound b=%d n=%d v=%d" % (b, n, v))
                cnt += 1
    return cnt


def test_b_part(sets):
    for b in (4, 5, 6):
        S = sets[b]
        for m in range(1, 20):
            v = b ** m - 1
            nn = ((b - 2) * v + m * (b - 1))
            check(nn % (b - 1) == 0, "n integer b=%d m=%d" % (b, m))
            nn //= b - 1
            check(nn == psi(v, b), "n = psi b=%d m=%d" % (b, m))
            if nn < len(S):
                check(v in S[nn], "(b) b^m-1 in S(psi) b=%d m=%d" % (b, m))


def test_good_defn(rng):
    for b in range(4, 9):
        for x in range(1, 3000):
            check(good(x, b) == good_brute(x, b), "good vs brute b=%d x=%d" % (b, x))
            if x % b == 0:
                check(not good(x, b), "good ends in 0 b=%d x=%d" % (b, x))
            if digits_nonzero(x, b):
                check(good(x, b), "(G) b=%d x=%d" % (b, x))
        for _ in range(400):
            x = 0
            for _ in range(rng.randrange(1, 40)):
                x = x * b + rng.randrange(1, b)
            check(good(x, b), "(G) long b=%d x=%d" % (b, x))
            # landing lengths (L1), (L2)
    for b in range(4, 30):
        for j in range(b, 60):
            l = ell(j, b)
            ln = 0
            t = l
            while t:
                t //= b
                ln += 1
            check(ln == j - b + 3 and ln <= j - 1, "(L1) b=%d j=%d" % (b, j))
            check(l % (b * b) == 3 * b + 3 and b <= 3 * b + 3 < b * b, "(L2) b=%d j=%d" % (b, j))
            check(l >= b ** (ln - 1), "ell leading")


def test_pairs(rng):
    stats = {}
    total = 0
    for b, lim in ((4, 40000), (5, 15000), (6, 6000), (7, 4000), (8, 3000), (9, 2000), (10, 2000), (13, 1200)):
        for x in range(b + 1, lim):
            if good(x, b):
                verify_pair(x, b, stats)
                total += 1
    # long numbers just past high powers, landings, many base points
    for b in range(4, 14):
        for j in range(2, 70):
            for trial in range(6):
                hi = rng.choice([0, 0, 1, rng.randrange(1, b ** 3)])
                d = rng.randrange(1, b)
                M = (hi * b + d) * b ** j
                for off in (ell(j, b), ell(j, b) + 1, ell(j, b) - 1 if ell(j, b) > 1 else 2,
                            ell(j, b) + b, b ** j - 1, rng.randrange(1, b ** min(j, 6))):
                    x = M + off
                    if x > b and x % b and good(x, b):
                        verify_pair(x, b, stats)
                        total += 1
    for b in range(4, 12):
        for _ in range(3000):
            # random digit strings with planted zeros and long runs
            ds = []
            for _ in range(rng.randrange(2, 45)):
                r = rng.random()
                ds.append(0 if r < .25 else rng.randrange(1, b))
            if rng.random() < .5:
                ds[-1] = rng.choice([1, 2, rng.randrange(1, b)])
            x = 0
            for d in ds:
                x = x * b + d
            if x > b and good(x, b):
                verify_pair(x, b, stats)
                total += 1
    # x with M having a single non-zero digit, and x near b^e + b^2 style numbers
    for b in range(4, 12):
        for e in range(3, 40):
            for x0 in (b ** e + b * b, b ** e + b * b + 1, b ** e + ell(e, b), b ** e + ell(e - 1, b) if e > 1 else 1,
                       (b - 1) * b ** (e - 1) + 1, b ** e - 1):
                for dx in range(0, 6):
                    x = x0 + dx
                    if x > b and x % b and good(x, b):
                        verify_pair(x, b, stats)
                        total += 1
    return total, stats


def test_lossless(sets):
    out = {}
    for b, S in sets.items():
        if b < 4:
            continue
        N = len(S) - 1
        cnt = 0
        top = (N + 5) * (b - 1) // (b - 2) + 5
        for x in range(1, top):
            if psi(x, b) <= N and good(x, b):
                check(x in S[psi(x, b)], "good but not in S(psi) b=%d x=%d" % (b, x))
                cnt += 1
        out[b] = cnt
    return out


def test_base3(S3):
    b = 3
    loss = []
    for v in range(1, 400):
        p = psi(v, b)
        if p < len(S3):
            if v in S3[p]:
                loss.append(v)
    check(len(loss) == 40, "40 lossless numbers in base 3, got %d" % len(loss))
    check(max(loss) == 134, "largest lossless base 3 is 134, got %s" % max(loss))
    # the bound 134+134+2 = 270 used for finiteness; psi(400) < len(S3)
    check(psi(399, b) < len(S3), "base-3 table too short")
    ch = 1
    for n in range(2, 20):
        ch = oplus(ch, 1, b)
    check(max(S3[19]) == 33, "M_3(19) = 33, got %d" % max(S3[19]))
    check(ch == 32, "chain_3(19) = 32, got %d" % ch)
    return loss


def chain_first_failure(b, N, W=None):
    """First n with max S(n) > chain(n).  With W set, S(n) keeps only elements of
    waste n - psi(v) <= W: exact for the maximum as long as W >= waste of the chain."""
    S = [None, {1}]
    ch = 1
    first = None
    for n in range(2, N + 1):
        r = set()
        for i in range(1, n // 2 + 1):
            for x in S[i]:
                for y in S[n - i]:
                    v = oplus(x, y, b)
                    if W is None or n - psi(v, b) <= W:
                        r.add(v)
        S.append(r)
        ch = oplus(ch, 1, b)
        if first is None and max(r) > ch:
            first = n
            break
    return first


def test_chain_structure(b, N):
    """The chain never lands on a multiple of b^b, passes each from M-1, and each
    pass wastes at least 1; total waste >= floor(chain/b^b)."""
    ch = 1
    waste = 0
    passed = 0
    bad = 0
    maxtau = 0
    for n in range(2, N + 1):
        t = carries(ch, 1, b)
        maxtau = max(maxtau, t)
        new = ch + 1 + t
        w = L(t, b) + carries(ch + 1, t, b)
        waste += w
        if (ch + 1) % (b ** b) == 0 and ch + 1 > 0:
            pass
        Mm = b ** b
        # multiples of b^b strictly between ch and new, or equal to new
        lo = ch // Mm + 1
        hi = new // Mm
        for _k in range(lo, hi + 1):
            passed += 1
            if (_k * Mm) == new:
                bad += 1
            if ch != _k * Mm - 1:
                bad += 1
        ch = new
        check(n - psi(ch, b) == waste, "waste bookkeeping b=%d n=%d" % (b, n))
        check(waste >= ch // Mm, "waste >= floor(chain/b^b) b=%d n=%d" % (b, n))
    if b >= 4:
        check(bad == 0, "chain passes M from M-1 only, b=%d" % b)
    return maxtau, waste


def main():
    rng = random.Random(16)
    print("Lemma 16.1 and the two facts:", test_two_facts_and_lemma(rng), "random pairs")
    sets = {}
    for b, N in ((2, 120), (3, 210), (4, 300), (5, 160), (6, 90), (7, 70)):
        sets[b] = sets_upto(b, N)
    print("sets from definition built: t=%.1fs" % (time.time() - T0))
    print("(a) cap checked on", test_cap(sets), "totals")
    test_b_part(sets)
    test_good_defn(rng)
    print("good/landing definitions checked: t=%.1fs" % (time.time() - T0))
    tot, st = test_pairs(rng)
    print("Lemma 16.2 pairs verified:", tot, st, "t=%.1fs" % (time.time() - T0))
    print("good numbers lossless from definition:", test_lossless(sets))
    loss = test_base3(sets[3])
    print("base 3: 40 lossless, max", max(loss))
    f2 = chain_first_failure(2, 20)
    f3 = chain_first_failure(3, 100)
    f4 = chain_first_failure(4, 300)
    check(f2 == 4 and f3 == 19 and f4 == 177, "first chain failures 4, 19, 177: got %s %s %s" % (f2, f3, f4))
    print("first chain failures, bases 2..4:", f2, f3, f4, "t=%.1fs" % (time.time() - T0))
    # base 5 with waste-restricted sets (exact for the maximum, see docstring)
    ch = 1
    for n in range(2, 2353):
        ch = oplus(ch, 1, 5)
    W = 2352 - psi(ch, 5)
    f5 = chain_first_failure(5, 2400, W=W)
    check(f5 == 2352, "base 5 first chain failure 2352, got %s (W=%d)" % (f5, W))
    print("base 5 first chain failure:", f5, "(waste cap %d)" % W, "t=%.1fs" % (time.time() - T0))
    for b, N in ((2, 60000), (3, 60000), (4, 60000), (5, 60000), (6, 30000)):
        print("chain structure b=%d: (max tax, waste) =" % b, test_chain_structure(b, N))
    el = time.time() - T0
    print("elapsed %.1fs; failures %d" % (el, len(FAILS)))
    ok = not FAILS
    print("VERDICT: PASS" if ok else "VERDICT: FAIL")
    sys.exit(0 if ok else 1)


main()
