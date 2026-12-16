#!/usr/bin/env python3
"""Independent referee checker for Proposition 17 (base 3 dearest ratio).

Shares no code with tools/ or taxed-rs/ and imports nothing from them.
Reads the 81-entry table from the text of THEOREMS.md and the 2,187-entry
table from data/certificate_base3.json.  Exit status 0 and the line
"VERDICT: PASS" only if every check passes (planted errors must be caught).
"""
import json
import os
import random
import re
import sys
from fractions import Fraction as Fr

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAILS = []


def note(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        FAILS.append(msg)


# ---------------------------------------------------------------- base 3 basics
def s3(x):
    t = 0
    while x:
        t += x % 3
        x //= 3
    return t


def carries3(a, b):
    """carries when a and b are added in base 3, counted column by column"""
    c = 0
    n = 0
    while a or b or c:
        c = 1 if (a % 3 + b % 3 + c) >= 3 else 0
        n += c
        a //= 3
        b //= 3
    return n


def L3(v):
    t = 0
    while v:
        v //= 3
        t += v
    return t


def oplus(a, b):
    t = carries3(a, b)
    return a + b + t, t


def waste(a, c):
    """w = L(t) + carries(t, a+c), straight from the definition of Lemma 16.1"""
    t = carries3(a, c)
    return L3(t) + carries3(t, a + c), t


# ---------------------------------------------------------------- the tables
def read_table_a():
    txt = open(os.path.join(ROOT, "THEOREMS.md"), encoding="utf-8").read()
    i = txt.index("## Proposition 17")
    j = txt.index("## The sets S(1) to S(8)")
    sec = txt[i:j]
    i0 = sec.index("**Proof of (a).**")
    sec = sec[i0:sec.index("**Proof of (b).**")]
    rows = []
    for line in sec.splitlines():
        m = re.match(r"\s+(\d+)[–-](\d+)\s+(.*)$", line)
        if m:
            vals = [int(x.replace("−", "-")) for x in m.group(3).split()]
            assert len(vals) == 9, line
            assert int(m.group(1)) == 9 * len(rows) and int(m.group(2)) == 9 * len(rows) + 8
            rows.append(vals)
    assert len(rows) == 9
    return [v for r in rows for v in r], sec


def read_table_b():
    d = json.load(open(os.path.join(ROOT, "data", "certificate_base3.json")))
    return d


# ---------------------------------------------------------------- inequality (*)
def tail_cutoff(k, rho, Ymax, Ymin, plus=1):
    """least integer T0 such that (3) holds for all t >= T0 (own derivation).

    (*) needs  Y(l)+rho(eps+d) <= Y(i)+Y(j)+t+s(m)-s(l)-s(d).
    Use Y(l)<=Ymax, eps<=1, Y(i)+Y(j)>=2Ymin, s(m)>=0, s(l)<=2k,
    s(d)<=d, and d=floor((m+t)/q) <= (q-1+t)/q < 1+t/q, rho>=0:
       t(1-(1+rho)/q) >= 2k+1+2rho+Ymax-2Ymin.
    """
    q = 3 ** k
    coef = 1 - Fr(1 + rho) / q
    assert coef > 0
    rhs = 2 * k + plus + 2 * rho + Ymax - 2 * Ymin
    t0 = rhs / coef
    T0 = -((-t0.numerator) // t0.denominator)  # ceil
    return max(T0, 0)


def pair_check(k, Yn, D, rhoN, tcut, cmin_shift=0, stop_early=True):
    """check (*) for all residues i<=j and all tax t in [cmin, tcut), exact integers.
    Yn = D*Y (integers), rhoN = D*rho (integer). Returns number of failing (i,j,t) found."""
    q = 3 ** k
    Y = np.array(Yn, dtype=np.int64)
    I, J = np.triu_indices(q)
    I = I.astype(np.int64)
    J = J.astype(np.int64)
    carry = np.zeros(len(I), dtype=np.int64)
    cmin = np.zeros(len(I), dtype=np.int64)
    a, b = I.copy(), J.copy()
    for _ in range(k):
        carry = ((a % 3 + b % 3 + carry) >= 3).astype(np.int64)
        cmin += carry
        a //= 3
        b //= 3
    eps = carry
    m = I + J - eps * q
    cmin = np.maximum(cmin + cmin_shift, 0)
    top = q + tcut + 5
    sd = np.zeros(top, dtype=np.int64)
    for x in range(1, top):
        sd[x] = sd[x // 3] + x % 3
    Yi = Y[I]
    Yj = Y[J]
    sm = sd[m]
    bad = 0
    for t in range(0, tcut):
        sel = np.nonzero(cmin <= t)[0]
        mt = m[sel] + t
        d = mt // q
        l = mt % q
        lhs = Y[l] + rhoN * (eps[sel] + d)
        rhs = Yi[sel] + Yj[sel] + D * (t + sm[sel] - sd[l] - sd[d])
        nb = int(np.count_nonzero(lhs > rhs))
        bad += nb
        if nb and stop_early:
            return bad
    return bad


def check_table(name, k, Yn, D, rhoN, tcut_claimed, claimed_bound, stop_early=True,
                quiet=False):
    """full certification of one table; returns True/False and prints"""
    q = 3 ** k
    rho = Fr(rhoN, D)
    ok = True
    ok &= len(Yn) == q
    ok &= Yn[1] == 0
    Ymax = Fr(max(Yn), D)
    Ymin = Fr(min(Yn), D)
    T0 = tail_cutoff(k, rho, Ymax, Ymin)
    ok_tail = tcut_claimed >= T0
    ok_pairs = pair_check(k, Yn, D, rhoN, tcut_claimed, stop_early=stop_early) == 0
    bound = Fr(2 * q) / (q + rho)
    ok_bound = bound <= claimed_bound
    if not quiet:
        note(len(Yn) == q and Yn[1] == 0, f"{name}: table has q={q} entries, Y(1)=0")
        note(ok_tail, f"{name}: tail (3) holds from t>={T0} (claimed cut-off {tcut_claimed})")
        note(ok_pairs, f"{name}: (*) holds for all {q*(q+1)//2} pairs and all t < {tcut_claimed}")
        note(ok_bound, f"{name}: lambda_3 <= {bound} = {float(bound):.9f}")
    return ok and ok_tail and ok_pairs and ok_bound, T0, bound


# ---------------------------------------------------------------- S(n) from the definition
def F_fun(v, k, Yn, D, rhoN):
    q = 3 ** k
    return rhoN * (v // q) + D * 0 + Yn[v % q]  # scaled by D


def check_small_sets(tables, nmax=13):
    """S(n) with the waste of each bracketing, from the definition only."""
    S = {1: {(1, 0)}}
    okA = True
    for n in range(2, nmax + 1):
        cur = set()
        for i in range(1, n):
            for (a, wa) in S[i]:
                for (c, wc) in S[n - i]:
                    v, t = oplus(a, c)
                    w, t2 = waste(a, c)
                    assert t == t2
                    # eq (2)
                    if 2 * w != t + s3(a + c) - s3(v):
                        okA = False
                    cur.add((v, wa + wc + w))
        S[n] = cur
    ok1 = True
    ok2 = {nm: True for nm in tables}
    cnt = 0
    for n, st in S.items():
        for (v, W) in st:
            cnt += 1
            if v + s3(v) != 2 * n - 2 * W:
                ok1 = False
            for nm, (k, Yn, D, rhoN) in tables.items():
                if D * 2 * W < F_fun(v, k, Yn, D, rhoN):
                    ok2[nm] = False
    note(okA, "equation (2) on every addition inside S(1..%d)" % nmax)
    note(ok1, "equation (1), v+s(v)=2n-2W, on %d (v,W) pairs of S(1..%d)" % (cnt, nmax))
    for nm in tables:
        note(ok2[nm], f"2W >= F(v) for table {nm} on S(1..{nmax})")
    return okA and ok1 and all(ok2.values())


def rand_num(rng):
    mode = rng.randrange(5)
    nd = rng.randrange(1, 70)
    if mode == 0:
        return rng.randrange(1, 3 ** nd)
    if mode == 1:  # long runs of 2
        x = 0
        for _ in range(nd):
            x = x * 3 + (2 if rng.random() < 0.8 else rng.randrange(3))
        return max(x, 1)
    if mode == 2:  # runs of 1 and 2
        x = 0
        for _ in range(nd):
            x = x * 3 + rng.choice([1, 2])
        return x
    if mode == 3:
        return max(3 ** nd - rng.randrange(1, 50), 1)
    return rng.randrange(1, 3 ** rng.randrange(1, 9))


def check_random(tables, N=20000, seed=17):
    rng = random.Random(seed)
    ok = True
    okF = {nm: True for nm in tables}
    for _ in range(N):
        a, c = rand_num(rng), rand_num(rng)
        v, t = oplus(a, c)
        w, _ = waste(a, c)
        if 2 * w != t + s3(a + c) - s3(v):
            ok = False
        if v - L3(v) != a - L3(a) + c - L3(c) - w:  # Lemma 16.1 itself
            ok = False
        for nm, (k, Yn, D, rhoN) in tables.items():
            if F_fun(v, k, Yn, D, rhoN) > F_fun(a, k, Yn, D, rhoN) + F_fun(c, k, Yn, D, rhoN) + D * 2 * w:
                okF[nm] = False
    note(ok, f"(2) and Lemma 16.1 on {N} random large pairs")
    for nm in tables:
        note(okF[nm], f"F(a+c+t) <= F(a)+F(c)+2w on {N} random large pairs, table {nm}")
    return ok and all(okF.values())


# ---------------------------------------------------------------- main
def main():
    Ya, secA = read_table_a()
    cert = read_table_b()
    # sanity of my own carry counter against F3 (base 3 version)
    rng = random.Random(5)
    okc = all(2 * carries3(a, b) == s3(a) + s3(b) - s3(a + b)
              for a, b in ((rng.randrange(10 ** 12), rng.randrange(10 ** 12)) for _ in range(3000)))
    note(okc, "own carry counter agrees with (s(a)+s(b)-s(a+b))/2")

    note(len(Ya) == 81 and Ya[1] == 0, "table (a): 81 numbers parsed from THEOREMS.md, Y(1)=0")
    Da = 1
    rhoNa = 1
    Db = cert["den"]
    num, den = cert["rho"].split("/")
    rho_b = Fr(int(num), int(den))
    rhoNb = int(rho_b * Db)
    assert rho_b * Db == rhoNb
    Yb = cert["Y"]
    note(cert["k"] == 7 and len(Yb) == 2187 and Yb[1] == 0 and min(Yb) == 0 and max(Yb) == 129,
         "table (b): k=7, 2187 entries over 4, Y(1)=0, min 0, max 129/4")

    okA, T0a, bA = check_table("(a)", 4, Ya, Da, rhoNa, 20, Fr(81, 41))
    okB, T0b, bB = check_table("(b)", cert["k"], Yb, Db, rhoNb, 107, Fr(17496, 8863))
    note(T0a == 20 and T0b == 107, f"my tail cut-offs are 20 and 107 exactly (got {T0a}, {T0b})")
    note(bA == Fr(81, 41) and bB == Fr(17496, 8863), "bounds are exactly 81/41 and 17496/8863")
    note(float(Fr(81, 41)) < 1.97561 and float(Fr(17496, 8863)) < 1.97405
         and Fr(118381, 59983) > Fr(197357, 100000), "decimals round in the safe direction")
    note(Fr(17496, 8863) < 2 and Fr(81, 41) > Fr(17496, 8863) > Fr(118381, 59983),
         "ordering lower < upper (b) < upper (a) < 2")

    tables = {"(a)": (4, Ya, Da, rhoNa), "(b)": (cert["k"], Yb, Db, rhoNb)}
    check_small_sets(tables, 13)
    check_random(tables)

    # ---- planted errors: each must make the check fail
    print("planted errors (each must be CAUGHT):")
    caught = {}
    rg = random.Random(99)

    def plant(label, fn):
        r = fn()
        caught[label] = r
        print(("  caught   " if r else "  MISSED   ") + label)

    # a changed table entry (a): +1 on several entries, none may survive that is
    # actually violated; entries raised by 1 are expected to break (*) for tight ones
    def mod_a():
        nb = 0
        tries = 0
        for idx in rg.sample(range(81), 12):
            Y2 = list(Ya)
            Y2[idx] += 1 if idx != 1 else 0
            if idx == 1:
                continue
            tries += 1
            if pair_check(4, Y2, 1, 1, 20) > 0:
                nb += 1
        print(f"     table (a): {nb} of {tries} single +1 entry changes break (*)")
        return nb >= 1
    plant("table (a) entry raised by 1 (12 random entries; at least one caught)", mod_a)

    def mod_a_all():
        # tightness: raising entry i by 1 breaks (*) for how many of the 80 entries?
        n = 0
        for idx in range(81):
            if idx == 1:
                continue
            Y2 = list(Ya)
            Y2[idx] += 1
            if pair_check(4, Y2, 1, 1, 20) > 0:
                n += 1
        print(f"     table (a): raising entry by 1 breaks (*) for {n} of 80 entries")
        return n > 0
    plant("table (a) every single entry raised by 1 (count tight entries)", mod_a_all)

    def mod_b():
        Y2 = list(Yb)
        n = 0
        tries = 0
        for idx in rg.sample(range(2187), 6):
            if idx == 1:
                continue
            Y2 = list(Yb)
            Y2[idx] += 4  # +1 in real units
            tries += 1
            if pair_check(7, Y2, Db, rhoNb, 107) > 0:
                n += 1
        print(f"     table (b): {n} of {tries} entries raised by 1 (4 quarters) break (*)")
        return n >= 1
    plant("table (b) entries raised by 1", mod_b)

    plant("rho too large (a): rho=2", lambda: pair_check(4, Ya, 1, 2, 20) > 0)
    plant("rho too large (b): rho=31 instead of 115/4",
          lambda: pair_check(7, Yb, Db, 31 * Db, 107) > 0)
    plant("tail cut-off 19 instead of 20 for (a)",
          lambda: tail_cutoff(4, Fr(1), Fr(max(Ya)), Fr(min(Ya))) > 19)
    plant("tail cut-off 106 instead of 107 for (b)",
          lambda: tail_cutoff(7, rho_b, Fr(max(Yb), Db), Fr(min(Yb), Db)) > 106)
    plant("tail derivation without the +1 in d <= 1+t/q: cut-off for (a) drops below 20",
          lambda: tail_cutoff(4, Fr(1), Fr(max(Ya)), Fr(min(Ya)), plus=0) < 20)
    # carries off by one: counted too many (skipping the minimal tax) and too few
    plant("carries in last k columns counted one too few (tax lower bound -1): (a) fails",
          lambda: pair_check(4, Ya, 1, 1, 20, cmin_shift=-1) > 0)
    plant("carries counted one too many (+1): fails somewhere? (weaker check)",
          lambda: pair_check(4, Ya, 1, 1, 20, cmin_shift=+1) > 0)
    plant("own carry function with carry-out dropped is detected by the F3 self test",
          lambda: not all(2 * (carries3(a, b) - (1 if (a % 3 + b % 3) >= 3 else 0)) ==
                          s3(a) + s3(b) - s3(a + b) for a, b in
                          ((rng.randrange(10 ** 6), rng.randrange(10 ** 6)) for _ in range(500))))
    # table (a) with wrong lower bound on tax: t starting from 0 for all pairs (more cases)
    # random wrong table in sets: planted wrong Y(0)? check on S(n) test
    def mod_small():
        Y2 = list(Ya)
        Y2[1] = 1  # F(1) = 1 > 2W = 0
        return not check_small_sets({"(a)bad": (4, Y2, 1, 1)}, 3)
    plant("Y(1)=1 detected on S(1)", mod_small)

    missed = [k for k, v in caught.items() if not v]
    # "carries one too many" is a weaker check and legitimately not caught; report only
    real_missed = [k for k in missed if "one too many" not in k]
    print("planted errors not caught:", missed if missed else "none")
    return real_missed


if __name__ == "__main__":
    mark = len(FAILS)
    real_missed = main()
    # failures printed by the planted small-set test are expected; filter them
    hard = [f for f in FAILS if "(a)bad" not in f]
    if hard or real_missed:
        print("FAILED:", hard, real_missed)
        print("VERDICT: FAIL")
        sys.exit(1)
    print("VERDICT: PASS")
