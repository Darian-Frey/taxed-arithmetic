"""Independent check of THEOREMS.md Proposition 7 (every total of n ones is <= 4n - 3).

Shares no code with tools/ or taxed-rs/. Carries are counted column by column;
the digit-sum identity is only *checked*, never used to compute the tax.

Run: python3 review/check_prop7.py
"""
import math
import random
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


def carries(a, b):
    """Number of binary columns that produce a carry in a + b (column method)."""
    c = 0
    count = 0
    while a or b or c:
        s = (a & 1) + (b & 1) + c
        c = 1 if s >= 2 else 0
        count += c
        a >>= 1
        b >>= 1
    return count


def tax_add(a, b):
    return a + b + carries(a, b)


def pc(x):
    return bin(x).count("1")


# ---- per-tree statistics -------------------------------------------------
# A tree is 1 (leaf) or a tuple (L, R). stats returns aggregated quantities
# over all additions in the tree:
#   v, n, T (total tax), B1 (sum of first brackets), B2 (sum of second brackets),
#   SC (sum s(c_j)), LG (sum log2(c_j + 1)), cs (list of c_j)
def stats(tree):
    if tree == 1:
        return dict(v=1, n=1, T=0, B1=0, B2=0, SC=0, LG=0.0, cs=[], ok=True)
    L, R = stats(tree[0]), stats(tree[1])
    a, b = L["v"], R["v"]
    c = carries(a, b)
    v = a + b + c
    ok = L["ok"] and R["ok"]
    ok &= c == pc(a) + pc(b) - pc(a + b)          # SPEC identity
    b1 = pc(a) + pc(b) - pc(v)
    b2 = pc(v) - pc(a + b)
    ok &= b1 + b2 == c                            # step 1 split
    ok &= b2 <= pc(c)                             # step 3
    ok &= pc(c) <= math.log2(c + 1) + 1e-12       # step 4
    return dict(v=v, n=L["n"] + R["n"], T=L["T"] + R["T"] + c,
                B1=L["B1"] + R["B1"] + b1, B2=L["B2"] + R["B2"] + b2,
                SC=L["SC"] + R["SC"] + pc(c), LG=L["LG"] + R["LG"] + math.log2(c + 1),
                cs=L["cs"] + R["cs"] + [c], ok=ok)


def check_tree(tree):
    st = stats(tree)
    n, v, T = st["n"], st["v"], st["T"]
    ok = st["ok"]
    ok &= v == n + T                               # v = n + T
    ok &= st["B1"] == n - pc(v)                    # step 2 telescoping
    ok &= T <= (n - 1) + st["LG"] + 1e-9
    if n >= 2:
        t = T / (n - 1)
        ok &= st["LG"] <= (n - 1) * math.log2(t + 1) + 1e-9   # Jensen
        ok &= t <= 1 + math.log2(t + 1) + 1e-9
        ok &= t <= 3
    ok &= v <= 4 * n - 3
    return ok, st


def all_trees(n):
    if n == 1:
        yield 1
        return
    for i in range(1, n):
        for L in all_trees(i):
            for R in all_trees(n - i):
                yield (L, R)


def random_tree(n, rng):
    if n == 1:
        return 1
    i = rng.randint(1, n - 1)
    return (random_tree(i, rng), random_tree(n - i, rng))


def main():
    rng = random.Random(7)
    # 1. exhaustive over all bracketings, n <= 12
    worst = (0, None)
    total = 0
    eq_cases = 0
    for n in range(1, 13):
        for tr in all_trees(n):
            ok, st = check_tree(tr)
            total += 1
            assert ok, (n, tr)
            if st["v"] == 4 * n - 3:
                eq_cases += 1
            if n >= 2:
                t = st["T"] / (n - 1)
                if t > worst[0]:
                    worst = (t, n, st["v"])
    print(f"exhaustive n<=12: {total} bracketings, all steps OK; "
          f"equality v=4n-3 cases: {eq_cases} (n=1 only); max avg tax {worst[0]:.4f} at n={worst[1]} v={worst[2]}")

    # 2. exact M(n) by set recursion, n <= 70, with avg tax (M-n)/(n-1)
    S = {1: {1}}
    best = (0, None)
    for n in range(2, 71):
        s = set()
        for i in range(1, n // 2 + 1):
            for a in S[i]:
                for b in S[n - i]:
                    s.add(tax_add(a, b))
        S[n] = s
        M = max(s)
        assert M <= 4 * n - 3 and (n == 1 or M < 4 * n - 3)
        t = (M - n) / (n - 1)
        if t > best[0]:
            best = (t, n, M)
    print(f"exact M(n), n<=70: all M(n) < 4n-3; max avg tax {best[0]:.4f} at n={best[1]} (M={best[2]}); "
          f"M(70)={max(S[70])}, avg tax {(max(S[70]) - 70) / 69:.4f}")

    # 3. adversarial: dearest-halves recursion with tree kept, n <= 4000;
    #    aggregate step quantities via memoised sums (DAG with sharing).
    N = 4000
    Lv = [0, 1]
    split = [0, 0]
    for n in range(2, N + 1):
        bv, bi = -1, 0
        for i in range(1, n // 2 + 1):
            w = tax_add(Lv[i], Lv[n - i])
            if w > bv:
                bv, bi = w, i
        Lv.append(bv)
        split.append(bi)
    agg = [None, dict(T=0, B1=0, B2=0, SC=0, LG=0.0, maxc=0)]
    maxratio = (0, 0)
    bestt = (0, 0)
    maxc_overall = 0
    for n in range(2, N + 1):
        i = split[n]
        A, B = agg[i], agg[n - i]
        a, b = Lv[i], Lv[n - i]
        c = carries(a, b)
        v = a + b + c
        assert v == Lv[n]
        b1 = pc(a) + pc(b) - pc(v)
        b2 = pc(v) - pc(a + b)
        assert b2 <= pc(c) <= math.log2(c + 1) + 1e-12
        d = dict(T=A["T"] + B["T"] + c, B1=A["B1"] + B["B1"] + b1, B2=A["B2"] + B["B2"] + b2,
                 SC=A["SC"] + B["SC"] + pc(c), LG=A["LG"] + B["LG"] + math.log2(c + 1),
                 maxc=max(A["maxc"], B["maxc"], c))
        agg.append(d)
        assert v == n + d["T"] and d["B1"] == n - pc(v)
        t = d["T"] / (n - 1)
        assert d["LG"] <= (n - 1) * math.log2(t + 1) + 1e-6 and t <= 3
        maxc_overall = max(maxc_overall, d["maxc"])
        if t > bestt[0]:
            bestt = (t, n)
        r = v / (4 * n - 3)
        if n >= 100 and r > maxratio[0]:
            maxratio = (r, n)
    dN = agg[N]
    print(f"dearest-halves n<={N}: all steps OK; max avg tax {bestt[0]:.5f} at n={bestt[1]}; "
          f"max v/(4n-3) for n>=100: {maxratio[0]:.4f} at n={maxratio[1]}; largest single tax {maxc_overall}")
    print(f"  at n={N}: v={Lv[N]}, T/(n-1)={dN['T'] / (N - 1):.4f}, "
          f"(sum s(c_j))/(n-1)={dN['SC'] / (N - 1):.4f}, (sum log2(c_j+1))/(n-1)={dN['LG'] / (N - 1):.4f}, "
          f"slack in step 2: s(v)-1={pc(Lv[N]) - 1}")

    # 4. random bracketings
    bt = 0
    for _ in range(2000):
        n = rng.randint(2, 600)
        ok, st = check_tree(random_tree(n, rng))
        assert ok
        bt = max(bt, st["T"] / (n - 1))
    print(f"random 2000 trees n<=600: all steps OK; max avg tax {bt:.4f}")


if __name__ == "__main__":
    main()
