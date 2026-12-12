#!/usr/bin/env python3
"""Independent referee check of Proposition 12 (total non-associativity).

Shares no code with tools/ or taxed-rs/.  Carries are counted column by column.
Trees: a leaf is an int (variable index); an inner node is a tuple (L, R).
Prints VERDICT: PASS and exits 0 if every check passes, else exits 1.
"""
import itertools
import random
import sys

random.seed(12)
FAILS = []


def fail(msg):
    FAILS.append(msg)
    if len(FAILS) < 15:
        print("FAIL:", msg)


def carries(a, b):
    c = 0
    carry = 0
    while a or b or carry:
        s = (a & 1) + (b & 1) + carry
        carry = s >> 1
        c += carry
        a >>= 1
        b >>= 1
    return c


def tax(a, b):
    assert a > 0 and b > 0
    return a + b + carries(a, b)


def val(t, env):
    if isinstance(t, int):
        return env[t]
    return tax(val(t[0], env), val(t[1], env))


def leaves(t):
    return [t] if isinstance(t, int) else leaves(t[0]) + leaves(t[1])


def canon(t):
    if isinstance(t, int):
        return t
    a, b = canon(t[0]), canon(t[1])
    return (a, b) if repr(a) <= repr(b) else (b, a)


def restrict(t, S):
    if isinstance(t, int):
        return t if t in S else None
    a, b = restrict(t[0], S), restrict(t[1], S)
    if a is None:
        return b
    if b is None:
        return a
    return (a, b)


def all_trees(vs):
    """all rooted binary trees (unordered) on the list vs"""
    vs = list(vs)
    if len(vs) == 1:
        return [vs[0]]
    out = []
    first, rest = vs[0], vs[1:]
    for r in range(0, len(rest)):
        for comb in itertools.combinations(rest, r):
            A = [first] + list(comb)
            B = [x for x in rest if x not in comb]
            for ta in all_trees(A):
                for tb in all_trees(B):
                    out.append((ta, tb))
    return out


def inorder_trees(lo, hi):
    if lo == hi:
        return [lo]
    return [(l, r) for m in range(lo, hi) for l in inorder_trees(lo, m) for r in inorder_trees(m + 1, hi)]


def rand_tree(vs):
    vs = list(vs)
    if len(vs) == 1:
        return vs[0]
    random.shuffle(vs)
    k = random.randint(1, len(vs) - 1)
    return (rand_tree(vs[:k]), rand_tree(vs[k:]))


def dfact(m):
    r = 1
    while m > 1:
        r *= m
        m -= 2
    return r


# ---- own constructive version of Lemma 12.2 (returns (i,j,k): i,j same side in T, k opposite) ----
def triple(T, U):
    """T, U non-equivalent trees on same leaves. Return a 3-set {i,j,k} on which restrictions differ."""
    assert canon(T) != canon(U)
    A, B = set(leaves(T[0])), set(leaves(T[1]))
    A2, B2 = set(leaves(U[0])), set(leaves(U[1]))
    if {frozenset(A), frozenset(B)} == {frozenset(A2), frozenset(B2)}:
        if A != A2:
            U = (U[1], U[0])
        if canon(T[0]) != canon(U[0]):
            return triple(T[0], U[0])
        return triple(T[1], U[1])
    for X in (A, B):
        Y = B if X is A else A
        for i, j in itertools.combinations(sorted(X), 2):
            if (i in A2) != (j in A2):
                k = sorted(Y)[0]
                return (i, j, k)
    raise AssertionError("no triple found")


# 1. three values by hand-independent recomputation
def check_triples():
    v1 = tax(tax(1, 2), 3)
    v2 = tax(tax(1, 3), 2)
    v3 = tax(tax(2, 3), 1)
    if (v1, v2, v3) != (8, 10, 7):
        fail("triple values %r" % ((v1, v2, v3),))
    # commutativity sanity
    for a in range(1, 64):
        for b in range(1, 64):
            if tax(a, b) != tax(b, a):
                fail("not commutative")
    print("triples:", v1, v2, v3)


# 2. Lemma 12.1
def check_lemma1(trials=6000):
    cnt = 0
    for _ in range(trials):
        n = random.randint(2, 12)
        T = rand_tree(range(n))
        sz = random.randint(1, n)
        S = set(random.sample(range(n), sz))
        mode = random.random()
        env = {}
        for x in S:
            if mode < 0.3:
                env[x] = random.randint(1, 8)
            elif mode < 0.6:
                env[x] = (1 << random.randint(1, 7)) - 1  # all-ones: heavy carrying
            else:
                env[x] = random.randint(1, 300)
        TS = restrict(T, S)
        r = val(TS, env)
        Kmin = r.bit_length() if r.bit_length() > 0 else 1
        # r < 2^K needs K >= bit_length(r); use K = bit_length (just big enough), or bigger
        K = Kmin + random.choice([0, 0, 0, 1, 3])
        others = [x for x in range(n) if x not in S]
        es = random.sample(range(K, K + len(others) + 6), len(others))
        for x, e in zip(others, es):
            env[x] = 1 << e
        tot = val(T, env)
        want = r + sum(1 << e for e in es)
        if tot != want:
            fail("Lemma 12.1 n=%d K=%d tree=%r S=%r" % (n, K, T, S))
        cnt += 1
        # K one too small must be allowed to fail (sanity that the hypothesis matters)
    # adversarial: K too small should sometimes break it (shows test has teeth)
    broke = 0
    for _ in range(2000):
        n = random.randint(3, 8)
        T = rand_tree(range(n))
        S = set(random.sample(range(n), random.randint(2, n - 1)))
        env = {x: (1 << random.randint(1, 5)) - 1 for x in S}
        r = val(restrict(T, S), env)
        K = max(1, r.bit_length() - 1)  # violates r < 2^K
        others = [x for x in range(n) if x not in S]
        es = random.sample(range(K, K + len(others) + 3), len(others))
        e2 = dict(env)
        for x, e in zip(others, es):
            e2[x] = 1 << e
        if val(T, e2) != r + sum(1 << e for e in es):
            broke += 1
    print("lemma 12.1 random trials:", cnt, "; hypothesis-violating trials that break it:", broke)
    if broke == 0:
        fail("test has no teeth (violating K never breaks)")


def assign(n, trip, ordered_roles):
    """values: 1,2,3 on trip variables, powers 2^4.. elsewhere"""
    env = {}
    for v, x in zip(trip, (1, 2, 3)):
        env[v] = x
    e = 4
    for v in range(n):
        if v not in env:
            env[v] = 1 << e
            e += 1
    return env


# 3. in-order separation by the proof's construction
def check_inorder(maxn=7):
    for n in range(3, maxn + 1):
        trees = inorder_trees(0, n - 1)
        from math import comb
        if len(trees) != comb(2 * (n - 1), n - 1) // n:
            fail("catalan count")
        bad_sorted = 0
        unsorted_not_one = 0
        pairs = 0
        for T, U in itertools.combinations(trees, 2):
            pairs += 1
            tri = triple(T, U)
            # in-order: sorted assignment
            srt = sorted(tri)
            e1 = assign(n, srt, True)
            d = abs(val(T, e1) - val(U, e1))
            if d != 1:
                bad_sorted += 1
            # raw lemma roles (i,j,k) as the proof literally states
            e2 = assign(n, tri, False)
            d2 = abs(val(T, e2) - val(U, e2))
            if d2 == 0:
                fail("raw roles failed to separate")
            if d2 != 1:
                unsorted_not_one += 1
        if bad_sorted:
            fail("in-order sorted assignment not exactly 1: %d" % bad_sorted)
        print("in-order n=%d: %d bracketings, %d pairs; unsorted-role assignment gives |diff|!=1 in %d pairs"
              % (n, len(trees), pairs, unsorted_not_one))


# 4. labelled trees up to equivalence
def check_labelled(maxn_all=5, rnd_n=(6, 7, 8), rnd_pairs=20000):
    for n in range(1, maxn_all + 1):
        trees = all_trees(range(n))
        if len(trees) != dfact(2 * n - 3):
            fail("(2n-3)!! count n=%d: %d" % (n, len(trees)))
        classes = {canon(t) for t in trees}
        if len(classes) != len(trees):
            fail("all_trees produced duplicates n=%d" % n)
        # note: values on arbitrary 3-input; use the proof's input per pair
        pairs = 0
        for T, U in itertools.combinations(trees, 2):
            tri = triple(T, U)
            env = assign(n, tri, False)
            a, b = val(T, env), val(U, env)
            if a == b or abs(a - b) > 3:
                fail("labelled separation n=%d %r %r" % (n, T, U))
            r = restrict(T, set(tri))
            if canon(r) == canon(restrict(U, set(tri))):
                fail("lemma 12.2 triple restrictions equivalent")
            pairs += 1
        print("labelled n=%d: %d classes, %d pairs separated" % (n, len(trees), pairs))
    for n in rnd_n:
        for _ in range(rnd_pairs // len(rnd_n)):
            T, U = rand_tree(range(n)), rand_tree(range(n))
            if canon(T) == canon(U):
                continue
            tri = triple(T, U)
            env = assign(n, tri, False)
            a, b = val(T, env), val(U, env)
            if a == b or abs(a - b) > 3:
                fail("random labelled separation n=%d" % n)
        print("labelled n=%d: random pairs ok" % n)
    # all 10395 classes at n=6 distinct under the family of proof-style inputs (all ordered triples)
    trees = all_trees(range(6))
    envs = [assign(6, tri, False) for tri in itertools.permutations(range(6), 3)]
    sigs = {tuple(val(t, e) for e in envs) for t in trees}
    if len(sigs) != len(trees):
        fail("n=6: proof-style inputs failed to separate all %d classes (got %d)" % (len(trees), len(sigs)))
    print("n=6: all %d classes separated by the %d proof-style inputs" % (len(sigs), len(envs)))


def main():
    check_triples()
    check_lemma1()
    check_inorder()
    check_labelled()
    if FAILS:
        print("VERDICT: FAIL (%d)" % len(FAILS))
        sys.exit(1)
    print("VERDICT: PASS")
    sys.exit(0)


if __name__ == "__main__":
    main()
