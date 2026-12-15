#!/usr/bin/env python3
"""Independent referee check of Proposition 15 (sums of ones, carries counted in base b).

Shares no code with tools/ or taxed-rs/.  Written from the statement and proof in
THEOREMS.md before reading tools/base_proof.py or tools/base_rules.py.  Carries are
counted column by column.  Needs Python 3 and numpy (no bitwise_count).

Parts
  1. Lemma 15.1, exhaustively on a range and on random pairs, bases 2 to 16 (b = 2 included).
  2. S(n) computed from the definition (values capped at X, which is exact for the
     capped set because a (+) c > max(a, c)), in several bases; tests (a), (b), (c), (d),
     S(b^2 - 1) exactly, the unreachable set, and base 2 (the Remark).
  3. Our own transcription of the constructions of Lemma 15.2 and of (d).  Each step is
     checked locally (value, exact carry columns, rule T0-T3, phi additivity, pieces in the
     domain of the lemma, a strictly decreasing measure so the induction is well founded);
     closure (every piece, recursively) on every x up to a range; local checks on large
     numbers with many zero digits or many digits b - 1.
  4. Planted errors (mutations): each must make a check fail.

Prints VERDICT: PASS and exits 0 if everything passed (and every mutation was caught).
"""
import random
import sys
import time

import numpy as np

random.seed(15)
T0 = time.time()
FAILS = []
NOTES = []


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def report(name, fn):
    t = time.time()
    try:
        info = fn()
        print("ok    %-58s %5.1fs %s" % (name, time.time() - t, info or ""))
    except Fail as e:
        FAILS.append((name, str(e)))
        print("FAIL  %-58s %s" % (name, e))


MUT = set()   # planted errors, switched on only in part 4

# ---------------------------------------------------------------- arithmetic


def phi(v, b):
    return v - v // b


def g(n, b):
    if "g_off" in MUT:
        return n + n // (b - 1)
    return n + (n - 1) // (b - 1)


def carry_cols(a, c, b):
    """Columns (0 = units) that carry when a and c are added in base b, column by column."""
    cols = []
    carry = 0
    k = 0
    while a or c or carry:
        s = a % b + c % b + carry
        carry = 1 if s >= b else 0
        if carry:
            cols.append(k)
        a //= b
        c //= b
        k += 1
    return cols


def oplus(a, c, b):
    return a + c + len(carry_cols(a, c, b))


def carries_np(a, c, b):
    """Vectorised column-by-column carry count; also the units carry."""
    a = a.astype(np.int64).copy()
    c = c.astype(np.int64).copy()
    k = np.zeros_like(a)
    cin = np.zeros_like(a)
    units = None
    while a.any() or c.any() or cin.any():
        s = a % b + c % b + cin
        cout = (s >= b).astype(np.int64)
        if units is None:
            units = cout.copy()
        k += cout
        cin = cout
        a //= b
        c //= b
    return k, units


def phi_np(v, b):
    return v - v // b


# ---------------------------------------------------------------- part 1: Lemma 15.1


def lemma151(bases, lim, nrand):
    cnt = 0
    for b in bases:
        A, C = np.meshgrid(np.arange(1, lim + 1), np.arange(1, lim + 1))
        A = A.ravel()
        C = C.ravel()
        rA = np.random.RandomState(b).randint(1, 10 ** 9, nrand)
        rC = np.random.RandomState(b + 100).randint(1, 10 ** 9, nrand)
        A = np.concatenate([A, rA])
        C = np.concatenate([C, rC])
        k, u = carries_np(A, C, b)
        pa, pc = phi_np(A, b), phi_np(C, b)
        mult = 2 if "lemma_strict" in MUT else 1
        need(np.all(phi_np(A + C + k, b) >= pa + pc + (mult - 1)), "phi(a(+)c) >= phi(a)+phi(c) fails, b=%d" % b)
        no = u == 0
        need(np.all(phi_np(A + C, b)[no] == (pa + pc)[no]), "units no carry: phi(a+c)!=phi(a)+phi(c), b=%d" % b)
        yes = u == 1
        need(np.all(phi_np(A + C + 1, b)[yes] == (pa + pc)[yes]), "units carry: phi(a+c+1)!=..., b=%d" % b)
        need(np.all(((A + C + 1) % b)[yes] != 0), "units carry: a+c+1 divisible by b, b=%d" % b)
        # k >= 1 exactly when units carry is not claimed; claim: in case 2, k >= 1
        need(np.all(k[yes] >= 1), "k>=1 when units carry")
        cnt += len(A)
    return "%d pairs" % cnt


# ---------------------------------------------------------------- part 2: S(n) from the definition


def compute_S(b, X):
    """S[n] = sorted np array of the elements of S(n) that are <= X, for n = 1..X."""
    S = [None, np.array([1], dtype=np.int64)]
    for n in range(2, X + 1):
        res = set()
        for i in range(1, n // 2 + 1):
            A = S[i]
            C = S[n - i]
            if len(A) == 0 or len(C) == 0:
                continue
            if A[0] + C[0] > X:
                continue
            if len(A) * len(C) <= 4:
                for x in A:
                    for y in C:
                        v = oplus(int(x), int(y), b)
                        if v <= X:
                            res.add(v)
            else:
                a = A[:, None] + np.zeros((1, len(C)), dtype=np.int64)
                c = C[None, :] + np.zeros((len(A), 1), dtype=np.int64)
                a = a.ravel()
                c = c.ravel()
                keep = a + c <= X
                a = a[keep]
                c = c[keep]
                if len(a):
                    k, _ = carries_np(a, c, b)
                    v = a + c + k
                    res.update(int(t) for t in np.unique(v[v <= X]))
        S.append(np.array(sorted(res), dtype=np.int64))
    return S


SETS = {}


def get_S(b, X):
    if (b, X) not in SETS:
        SETS[(b, X)] = compute_S(b, X)
    return SETS[(b, X)]


def expect_min(n, b):
    gn = g(n, b)
    return gn + 1 if b * b - b + 1 <= n <= b * b - 1 else gn


def sets_tests(b, X):
    S = get_S(b, X)
    b2 = b * b
    # (a), all b including 2: every element >= g(n)
    for n in range(1, X + 1):
        if len(S[n]):
            need(S[n][0] >= g(n, b), "(a) b=%d n=%d min %d < g=%d" % (b, n, S[n][0], g(n, b)))
        else:
            need(g(n, b) > X or False, "(a) b=%d n=%d empty although g(n)=%d <= X" % (b, n, g(n, b)))
    # reachable set and unreachable set up to X
    reach = np.zeros(X + 1, dtype=bool)
    for n in range(1, X + 1):
        reach[S[n]] = True
    unreach = [x for x in range(1, X + 1) if not reach[x]]
    if b == 2:
        need(unreach == [2, 4, 5, 10, 12], "base 2 unreachable set is %s" % unreach)
        mins = [n for n in range(1, X + 1) if len(S[n]) and S[n][0] != 2 * n - 1]
        need(mins == [3, 7], "base 2 exceptions to min = 2n-1: %s" % mins)
        # sizes: S(n) has one element for n <= 3 and two at n = 4 (C-049 for b = 2)
        sizes = [len(S[n]) for n in range(1, 6)]
        need(sizes[:3] == [1, 1, 1] and sizes[3] == 2, "base 2 sizes %s" % sizes)
        return "unreachable %s, min exceptions %s" % (unreach, mins)
    claim = list(range(b, b2 + 1, b)) + [b2 + 1]
    if "claim_d_short" in MUT:
        claim = list(range(b, b2 + 1, b))
    need(unreach == claim, "(d) b=%d unreachable %s vs claimed %s" % (b, unreach[:20], claim[:20]))
    # (b) and (c)
    for n in range(1, X + 1):
        e = expect_min(n, b)
        if e <= X:
            need(len(S[n]) and S[n][0] == e, "(b) b=%d n=%d min %s vs %d" % (b, n, S[n][:1], e))
        else:
            need(len(S[n]) == 0, "(b) b=%d n=%d nonempty although min should exceed X" % (b, n))
    for n in range(1, b2 - 1):
        need(len(S[n]) == 1, "(c) b=%d n=%d has %d elements" % (b, n, len(S[n])))
        if n <= b2 - b:
            need(S[n][0] == g(n, b) and g(n, b) < b2, "(c) value n=%d" % n)
        else:
            s = n - (b2 - b)
            need(S[n][0] == b2 + s + 1, "(c) b=%d n=%d value %d != b^2+s+1" % (b, n, S[n][0]))
    want = [b2 + b] if "claim_c_single" in MUT else [b2 + b, b2 + b + 1]
    need(list(S[b2 - 1]) == want, "(c) S(b^2-1) = %s, claimed %s" % (list(S[b2 - 1]), want))
    # first n with two totals is b^2 - 1
    first = next(n for n in range(1, X + 1) if len(S[n]) > 1)
    need(first == b2 - 1, "(c) first n with more than one total is %d" % first)
    # a reachable x never reached by n < x is irrelevant; also all of S(n), n >= b^2, is >= g(b^2)
    need(g(b2, b) == b2 + b + 1, "g(b^2)")
    return "X=%d unreachable %d numbers" % (X, len(unreach))


# ---------------------------------------------------------------- part 3: constructions


def is_pow(w, b):
    if w < 1:
        return False
    while w % b == 0:
        w //= b
    return w == 1


def ilog(w, b):
    e = 0
    while w > 1:
        w //= b
        e += 1
    return e


def kind(z, b):
    """Which kind of tight number z is, in the proof of Lemma 15.2, or None."""
    b2 = b * b
    if z < 1:
        return None
    if z % b:
        if b2 < z < b2 + b:
            return None
        return "nd"
    if z == b2 + b:
        return "bb"
    if z % b2 == 0:
        H = z // b2
        if H >= 2 and H % b != 1:
            return "Hb2"
    w = z - b2
    if w >= b ** 3 and is_pow(w, b):
        return "y"
    return None


def measure(z, b):
    return (z // (b * b), 1 if kind(z, b) == "nd" else 0, z)


def decompose(z, b):
    """Return (rule, a, c, expected carry columns) as in the text; None for the leaf 1."""
    b2 = b * b
    k = kind(z, b)
    need(k is not None, "%d (b=%d) is outside the domain of Lemma 15.2" % (z, b))
    if k == "bb":
        return ("T2", b2 - 1, b - 1, [0, 1])
    if k == "Hb2":
        H = z // b2
        return ("T2", (H - 1) * b2 - 1, b2 - 1, [0, 1])
    if k == "y":
        e = ilog(z - b2, b)
        a = (b - 1) * b ** (e - 1) + (b - 2) * b + (b - 2)
        c = b ** (e - 1) + b + 1
        if "y_col" in MUT:
            a += b ** e - b ** (e - 1) * (b - 1) + (b - 1) * b ** e  # nonsense planted error
        return ("T3", a, c, [e - 1])
    # nd
    if z == 1:
        return None
    H = z // b2
    L = z % b2
    t = L // b
    r = L % b
    if H == 0:
        if t == 0:
            return ("T0", z - 1, 1, [])
        return ("T1", t * b - 1, r, [0])
    if H == 1:
        need(t >= 1, "H=1, t=0 reached")
        return ("T0", b2 + b, (t - 1) * b + r, [])
    if H % b != 1 or "drop_H_cond" in MUT:
        return ("T0", H * b2, L, [])
    m = (H - 1) // b
    if t >= 1:
        return ("T0", b2 + b, m * b ** 3 + (t - 1) * b + r, [])
    if is_pow(m, b):
        return ("T0", b ** (3 + ilog(m, b)) + b2, r, [])
    # m is not a power of b: split off one power of b (we alternate lowest / highest digit)
    m1 = None
    ds = []
    mm = m
    pos = 0
    while mm:
        if mm % b:
            ds.append((pos, mm % b))
        mm //= b
        pos += 1
    need(sum(d for _, d in ds) >= 2, "digit sum of m < 2")
    if z % 2:
        m1 = b ** ds[0][0]
    else:
        m1 = b ** ds[-1][0]
    m2 = m - m1
    need(m2 >= 1, "m2 < 1")
    return ("T0", m1 * b ** 3 + b2 + r, m2 * b ** 3, [])


def local_check(z, b):
    """Verify one step of the proof for the tight number z; return its pieces."""
    d = decompose(z, b)
    if d is None:
        return []
    rule, a, c, exp = d
    need(a >= 1 and c >= 1, "non-positive piece for %d" % z)
    cols = carry_cols(a, c, b)
    need(a + c + len(cols) == z, "b=%d: %d (+) %d = %d, not %d" % (b, a, c, a + c + len(cols), z))
    need(cols == exp, "b=%d z=%d rule %s: carries in columns %s, text says %s" % (b, z, rule, cols, exp))
    if rule == "T0":
        need(cols == [], "T0")
    elif rule == "T1":
        need(cols == [0], "T1")
    elif rule == "T2":
        need(len(cols) == 2 and cols[0] == 0 and z % b == 0, "T2 conditions")
    else:
        need(len(cols) == 1 and cols[0] != 0 and z % b == 0, "T3 conditions")
    need(phi(z, b) == phi(a, b) + phi(c, b), "phi additivity for %d = %d (+) %d" % (z, a, c))
    mz = measure(z, b)
    for p in (a, c):
        need(kind(p, b) is not None, "b=%d: piece %d of %d is outside the domain" % (b, p, z))
        need(measure(p, b) < mz, "b=%d: piece %d of %d does not decrease the measure" % (b, p, z))
    if kind(z, b) == "nd":
        need(g(phi(z, b), b) == z, "nd tight number is not g(phi)")
    return [a, c]


def closure(z0, b, seen):
    stack = [z0]
    while stack:
        z = stack.pop()
        if z in seen:
            continue
        seen.add(z)
        stack.extend(local_check(z, b))


def nd_ok(x, b):
    return x % b != 0 and not (b * b < x < b * b + b)


def lemma152_closure(b, lim):
    seen = set()
    cnt = 0
    for x in range(1, lim + 1):
        if nd_ok(x, b):
            closure(x, b, seen)
            cnt += 1
    return "b=%d: %d numbers, %d pieces checked" % (b, cnt, len(seen))


def digits_to_int(ds, b):
    v = 0
    for d in reversed(ds):
        v = v * b + d
    return v


def rand_pattern(b, rng):
    n = rng.randint(4, 40)
    mode = rng.choice(["sparse", "top", "dense", "mixed", "pow"])
    if mode == "pow":
        e = rng.randint(3, 60)
        return b ** e + rng.choice([0, 1, b * b, b * b + rng.randint(1, b - 1), rng.randint(1, b - 1)])
    ds = []
    for _ in range(n):
        if mode == "sparse":
            ds.append(rng.randint(1, b - 1) if rng.random() < 0.12 else 0)
        elif mode == "top":
            ds.append(b - 1 if rng.random() < 0.85 else rng.randint(0, b - 1))
        elif mode == "dense":
            ds.append(rng.randint(0, b - 1))
        else:
            ds.append(rng.choice([0, 0, 1, b - 2, b - 1]))
    return digits_to_int(ds, b) + rng.choice([0, 0, 1, b - 1])


def lemma152_large(b, N, rng):
    cnt = 0
    for _ in range(N):
        x = rand_pattern(b, rng)
        if x < 1:
            continue
        if nd_ok(x, b):
            local_check(x, b)
            cnt += 1
        # also the structured shapes of the proof: H = b*m + 1, t = 0 with m of every digit shape
        m = rand_pattern(b, rng) % (b ** 30) + 1
        x = m * b ** 3 + b * b + rng.randint(1, b - 1)
        local_check(x, b)
        x = (b * m + rng.choice([0, 1])) * b * b + rng.randint(0, b * b - 1)
        if nd_ok(x, b):
            local_check(x, b)
        cnt += 2
    # the H == 1 mod b, t = 0 boundary shapes with every e, small and large
    for e in range(3, 40):
        for r in range(1, b):
            local_check(b ** e + b * b + r, b)
            local_check(2 * b ** e + b * b + r, b)
            local_check((b ** e + b) * b * b + r, b) if nd_ok((b ** e + b) * b * b + r, b) else None
        cnt += 3
    return "b=%d: %d large numbers" % (b, cnt)


# ---- (d)


def mult_pieces(x, b):
    """The two summands used for x = K b, K >= b + 1.  Returns (a, c, expected columns)."""
    K = x // b
    q = K - 1
    qd = []
    t = q
    while t:
        qd.append(t % b)
        t //= b
    p = next(i for i in range(1, len(qd)) if qd[i] != 0)
    j = p - 1
    q0 = qd[0]
    hi = digits_to_int(qd[p:], b) * b ** p  # digit p and above of q, aligned with q
    A = hi - b ** p                          # digit p less 1, all higher digits
    if j == 0 or q0 >= 1 or "d_no_case2" in MUT:
        if j == 0:
            A += b - 1
            C = q0
            cols = [0, 1]
        else:
            A += q0 - 1 + b ** j
            C = (b - 1) * b ** j
            cols = [0, j + 1]
        return (A * b + b - 1, C * b + b - 1, cols)
    A += b ** j
    C = (b - 1) * b ** j
    return (A * b + b - 2, C * b + 1, [j + 1])


EXC30 = []


def reachable_local(p, b, seen):
    """p is a claimed reachable number: either tight and not divisible by b, or b^2 + r (2 <= r <= b-1)."""
    b2 = b * b
    if p == b2 + b:          # the x = 30 alternative uses b^2 + b, a tight multiple of b
        closure(p, b, seen)
        return
    need(p % b != 0 and p != b2 + 1, "piece %d is unreachable" % p)
    if b2 < p < b2 + b:
        r = p - b2
        need(r >= 2, "b^2+1")
        cols = carry_cols(b2 - 1, r - 1, b)     # (b^2 - 1) (+) (r - 1): our own witness for (c)
        need(cols == [0, 1] and b2 - 1 + r - 1 + 2 == p, "witness for b^2+r")
        closure(b2 - 1, b, seen)
        closure(r - 1, b, seen) if r - 1 >= 1 else None
        need(phi(p, b) == phi(b2 - 1, b) + phi(r - 1, b) + 1, "b^2+r should have phi one above the ones used (not tight)")
    else:
        closure(p, b, seen) if len(seen) < 3_000_000 else local_check(p, b)


def mult_check(x, b, seen, full):
    a, c, cols_exp = mult_pieces(x, b)
    need(a % b != 0 and c % b != 0, "b=%d x=%d: a piece is divisible by b" % (b, x))
    cols = carry_cols(a, c, b)
    need(a + c + len(cols) == x, "b=%d x=%d: %d (+) %d = %d" % (b, x, a, c, a + c + len(cols)))
    need(cols == cols_exp, "b=%d x=%d: carry columns %s, text claims %s" % (b, x, cols, cols_exp))
    b2 = b * b
    if a == b2 + 1 or c == b2 + 1:
        need(b == 3 and x == 30, "b=%d x=%d: a piece is b^2+1 (only x=30 in base 3 is claimed)" % (b, x))
        EXC30.append(x)
        a, c = b2 + b, b2 + 2 * b + 1
        cols = carry_cols(a, c, b)
        need(a + c + len(cols) == x and len(cols) == 2, "x=30 alternative")
    for p in (a, c):
        if full:
            reachable_local(p, b, seen)
        else:
            if p == b2 + b:
                local_check(p, b)
                continue
            need(p % b != 0 and p != b2 + 1, "piece unreachable")
            need(not (b2 < p < b2 + b) or p - b2 >= 2, "piece b^2+1")
            if nd_ok(p, b):
                local_check(p, b)
    return True


def part_d(b, lim, nrand, rng):
    seen = set()
    EXC30.clear()
    for K in range(b + 1, lim // b + 1):
        mult_check(K * b, b, seen, True)
    n = lim // b - b
    for _ in range(nrand):
        K = rand_pattern(b, rng)
        if K < b + 1:
            continue
        mult_check(K * b, b, seen, False)
        n += 1
    # shapes: q with a single non-zero digit above the units, all j, q0, and q = b^p
    for p in range(1, 40):
        for q0 in range(0, b):
            for top in (1, 2, b - 1):
                q = top * b ** p + q0
                mult_check((q + 1) * b, b, seen, False)
                n += 1
    if b == 3:
        need(set(EXC30) == {30}, "exceptions found: %s" % EXC30)
    else:
        need(not EXC30, "unexpected exceptions %s" % EXC30)
    return "b=%d: %d multiples of b" % (b, n)


# ---------------------------------------------------------------- driver


def run_main():
    rng = random.Random(1515)
    report("Lemma 15.1, b=2..16, a,c<=160 and 40000 random pairs each",
           lambda: lemma151(range(2, 17), 160, 40000))
    plan = {2: 260, 3: 600, 4: 400, 5: 300, 6: 300, 7: 360, 8: 400, 10: 500, 11: 500, 13: 600}
    for b, X in plan.items():
        report("S(n) from definition, (a)-(d), base %d, values <= %d" % (b, X), lambda b=b, X=X: sets_tests(b, X))
    for b, lim in [(3, 6000), (4, 4000), (5, 4000), (7, 3000), (10, 3000), (6, 2500), (8, 2500), (12, 2000)]:
        report("Lemma 15.2 closure, base %d, every x <= %d" % (b, lim), lambda b=b, lim=lim: lemma152_closure(b, lim))
    for b in (3, 4, 5, 6, 7, 10, 16):
        report("Lemma 15.2 large numbers, base %d" % b, lambda b=b: lemma152_large(b, 400, rng))
    for b, lim in [(3, 6000), (4, 4000), (5, 4000), (7, 3000), (10, 3000), (6, 2500), (8, 2500), (12, 2000)]:
        report("(d) multiples of b, base %d, K up to %d" % (b, lim // b), lambda b=b, lim=lim: part_d(b, lim, 600, rng))
    # cross-check the constructions against the computed reachable sets
    for b in (3, 4, 5, 7, 10):
        X = plan[b]
        S = get_S(b, X)

        def cross(b=b, X=X, S=S):
            reach = set()
            for n in range(1, X + 1):
                reach.update(int(v) for v in S[n])
            seen = set()
            for x in range(1, X + 1):
                if x % b and nd_ok(x, b):
                    closure(x, b, seen)
                    need(x in reach, "constructed %d not in computed reach (b=%d)" % (x, b))
                    # tightness: x in S(phi(x))
                    need(int(x) in set(int(v) for v in S[phi(x, b)]), "x not in S(phi(x)) b=%d x=%d" % (b, x))
            return "b=%d consistent to %d" % (b, X)
        report("constructions vs computed S(n), base %d" % b, cross)


def expect_caught(name, flags, fn):
    MUT.clear()
    MUT.update(flags)
    try:
        fn()
    except Fail:
        print("ok    mutation %-40s caught" % name)
    else:
        FAILS.append(("mutation " + name, "NOT caught"))
        print("FAIL  mutation %-40s NOT caught" % name)
    finally:
        MUT.clear()


def run_mutations():
    rng = random.Random(7)
    expect_caught("Lemma 15.1 with strict inequality", {"lemma_strict"}, lambda: lemma151([3, 5], 40, 100))
    expect_caught("g(n) off by one", {"g_off"}, lambda: sets_tests(3, 600))
    expect_caught("(d) claim without b^2+1", {"claim_d_short"}, lambda: sets_tests(5, 300))
    expect_caught("(c) claim S(b^2-1) a single value", {"claim_c_single"}, lambda: sets_tests(4, 400))
    expect_caught("H = 1 mod b not excluded in Hb^2", {"drop_H_cond"}, lambda: lemma152_closure(3, 200))
    expect_caught("wrong piece in the y construction", {"y_col"}, lambda: lemma152_closure(3, 600))
    expect_caught("(d) case q0 = 0, j >= 1 dropped", {"d_no_case2"}, lambda: part_d(5, 600, 10, rng))
    # base 2 breaks the constructions (the Remark): digit b-2 = 0 gives multiples of b
    expect_caught("constructions run in base 2", set(), lambda: lemma152_closure(2, 200))
    expect_caught("(d) constructions run in base 2", set(), lambda: part_d(2, 400, 10, rng))
    expect_caught("(b),(c),(d) claims tested in base 2", set(), lambda: base2_as_b3_claims())


def base2_as_b3_claims():
    """The b >= 3 statements applied to b = 2 must be refuted by the data."""
    b = 2
    S = get_S(2, 260)
    unreach = [x for x in range(1, 261) if not any(x in set(map(int, S[n])) for n in range(1, x + 1))]
    need(unreach == [2, 4, 5], "base 2: pattern 'b, ..., b^2, b^2+1' would give 2,4,5 but data give %s" % unreach)


def main():
    run_main()
    print("--- planted errors ---")
    run_mutations()
    dt = time.time() - T0
    print("total time %.1fs" % dt)
    if FAILS:
        print("FAILURES:")
        for n, m in FAILS:
            print("  ", n, "->", m)
        print("VERDICT: FAIL")
        sys.exit(1)
    print("VERDICT: PASS")


if __name__ == "__main__":
    main()
