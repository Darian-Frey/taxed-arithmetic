#!/usr/bin/env python3
"""Independent referee check of Proposition 14 and claims C-044 to C-046.

Shares no code with tools/ or taxed-rs/.  Written from the definitions in
SPEC.md and THEOREMS.md.  Carries are counted column by column in the pure
Python helper carries(); the numpy parts use c = s(a) + s(b) - s(a + b) (F3),
which part 1 checks against the column count.

Usage:  python3 review/check_prop14.py [results.csv]

With no argument the committed data/results.csv (n <= 30,000) is used.  With a
path argument the data-dependent parts (4 to 7) run on that file instead, for
example the 100,000-row exhaustive output of a longer run.

Parts, and what each rests on
  1  Parts (a), (b) of the proposition: pure arithmetic, nothing from data.
  2  S(n) computed here from the definition for n <= NS (default 200),
     compared with the data rows; part (c) and the n = 88 example tested
     against these sets.  Rests on nothing but the definition.
  3  Superadditivity and consistency of the data file.
  4  RESTS ON results.csv.  S(n) is taken to be every integer from min to max
     except the listed holes.  Exceptions (P(n) < M(n)) recomputed.
  5  RESTS ON results.csv.  Every way of reaching M(n) at every exception,
     with the small-piece structure claimed by C-044.
  6  RESTS ON results.csv.  The C-046 recursion (remember M and whether M - 1
     is a total) and its top-three variant.
  7  Prints the Proposition 14(c) test on the data.
"""
import csv
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
FAILS = []


def check(ok, msg):
    if not ok:
        FAILS.append(msg)
        print("FAIL:", msg)
    return ok


# ---------------------------------------------------------------- basics
def carries(a, b):
    """Number of carries adding a and b in binary, column by column."""
    c = 0
    cin = 0
    while a or b or cin:
        t = (a & 1) + (b & 1) + cin
        cin = 1 if t >= 2 else 0
        c += cin
        a >>= 1
        b >>= 1
    return c


def tax(a, b):
    return a + b + carries(a, b)


def v2(x):
    return (x & -x).bit_length() - 1


def popcount_table(bits):
    pc = np.zeros(1 << bits, dtype=np.int16)
    for k in range(bits):
        pc[1 << k:1 << (k + 1)] = pc[:1 << k] + 1
    return pc


# ------------------------------------------------------------ part 1: (a), (b)
def part1():
    import random
    rng = random.Random(14)
    # F3 against the column count
    for _ in range(20000):
        a, b = rng.getrandbits(40) + 1, rng.getrandbits(40) + 1
        if carries(a, b) != bin(a).count("1") + bin(b).count("1") - bin(a + b).count("1"):
            check(False, "F3 fails at %d %d" % (a, b))
            break
    bad = 0
    for w in range(1, 1 << 15):
        if tax(1, w) != w + 1 + v2(w + 1):
            bad += 1
        if w % 4 == 3 and tax(3, w) != w + 3 + v2(w + 1):
            bad += 1
    for _ in range(20000):
        w = rng.getrandbits(rng.choice([20, 64, 200])) + 1
        if rng.random() < 0.5:
            w = (w << rng.randint(1, 30)) - 1 or 1   # long runs of 1s
            if w < 1:
                w = 1
        if tax(1, w) != w + 1 + v2(w + 1):
            bad += 1
        if w % 4 == 3 and tax(3, w) != w + 3 + v2(w + 1):
            bad += 1
    check(bad == 0, "(a) failed %d times" % bad)
    # (a) at the smallest w
    check(tax(1, 1) == 3 and tax(1, 3) == 6 and tax(3, 3) == 8, "(a) small values")

    bad = 0
    nraise = 0
    cases = [(x, y) for x in range(2, 400) for y in range(1, 400)]
    for _ in range(20000):
        k = rng.choice([8, 30, 100])
        x = rng.getrandbits(k) + 2
        y = rng.getrandbits(k) + 1
        if rng.random() < 0.5:
            x = (rng.getrandbits(k) + 1) << rng.randint(0, 20)
            x = max(x, 2)
        if rng.random() < 0.3:
            y = (rng.getrandbits(k) + 1) << rng.randint(0, 20)
        cases.append((x, y))
    for x, y in cases:
        lhs = tax(x - 1, y)
        rhs = tax(x, y) + v2(x) - v2(x + y) - 1
        if lhs != rhs:
            bad += 1
        raised = lhs > tax(x, y)
        cond = v2(x) >= v2(x + y) + 2
        if raised != cond:
            bad += 1
        if raised:
            nraise += 1
            if v2(y) != v2(x + y):
                bad += 1
    check(bad == 0, "(b) failed %d times" % bad)
    check(nraise > 100, "(b) raise case barely exercised")
    print("part 1: (a) for w < 32768 and 20,000 random w; (b) for all 2 <= x, y < 400 and "
          "20,000 random pairs (%d with a rise): %s" % (nraise, "ok" if not FAILS else "FAIL"))


# --------------------------------------------------- part 2: S(n) from definition
def build_S(N, pc):
    S = [None, np.array([1], dtype=np.int64)]
    for n in range(2, N + 1):
        parts = []
        for i in range(1, n // 2 + 1):
            A, B = S[i], S[n - i]
            s = A[:, None] + B[None, :]
            c = pc[A][:, None] + pc[B][None, :] - pc[s]
            parts.append((s + c).ravel())
        S.append(np.unique(np.concatenate(parts)))
    return S


def read_results(path):
    rows = {}
    with open(path) as f:
        for r in csv.DictReader(f):
            n = int(r["n"])
            h = [int(x) for x in r["holes"].split()] if r["holes"].strip() else []
            rows[n] = (int(r["size"]), int(r["min"]), int(r["max"]), h)
    return rows


def part2(rows, NS):
    pc = popcount_table(16)
    S = build_S(NS, pc)
    M = [0] + [int(S[n].max()) for n in range(1, NS + 1)]
    bad = 0
    nholes = 0
    for n in range(1, NS + 1):
        s = S[n]
        mn, mx = int(s.min()), int(s.max())
        holes = sorted(set(range(mn, mx + 1)) - set(s.tolist()))
        nholes += len(holes)
        if n in rows:
            sz, rmn, rmx, rh = rows[n]
            if (sz, rmn, rmx, rh) != (len(s), mn, mx, holes):
                bad += 1
                print("  data row differs at n =", n)
    check(bad == 0, "own S(n) disagrees with data rows")
    print("part 2: S(n) computed from the definition for n <= %d (%d holes in total); "
          "agree with data rows: %s" % (NS, nholes, "yes" if not bad else "NO"))

    # P(n), exceptions, from own sets
    P = [0, 0]
    for n in range(2, NS + 1):
        P.append(max(tax(M[i], M[n - i]) for i in range(1, n // 2 + 1)))
    exc = [n for n in range(2, NS + 1) if P[n] < M[n]]
    check(all(P[n] <= M[n] for n in range(2, NS + 1)), "P(n) > M(n)")

    # Part (c), tested against the sets
    nonvac = 0
    n_bound_exceeds = 0
    tot = 0
    sets = [None] + [set(s.tolist()) for s in S[1:]]
    badc = 0
    for n in range(2, NS + 1):
        for d in range(1, M[n - 1]):
            w = M[n - 1] - d
            if w not in sets[n - 1]:
                continue
            tot += 1
            val = tax(1, w)
            rhs = M[n - 1] + 1 - d + v2(w + 1)
            if val != rhs or val not in sets[n] or M[n] < rhs:
                badc += 1
            if rhs > P[n]:
                n_bound_exceeds += 1
                if not (P[n] < M[n] and v2(w + 1) >= d + 1 and (M[n - 1] - (d - 1)) % (1 << (d + 1)) == 0):
                    badc += 1
            # the (a) second formula for the piece 3 route
            if n >= 3 and n - 2 >= 1 and n == n:
                pass
    # piece 3 version of the same statement (not in the proposition): test it
    bad3 = 0
    tot3 = 0
    for n in range(3, NS + 1):
        for w in sets[n - 2]:
            if w % 4 == 3:
                tot3 += 1
                if tax(3, w) != w + 3 + v2(w + 1) or tax(3, w) not in sets[n]:
                    bad3 += 1
    check(badc == 0, "(c) failed %d times" % badc)
    check(bad3 == 0, "(a) second formula / membership failed")
    print("part 2: (c) tested for %d pairs (n, d) with M(n-1) - d in S(n-1); the bound beats P(n) "
          "in %d of them, and then n was an exception with v >= d + 1 and M(n-1) = d - 1 mod 2^(d+1) each time: %s"
          % (tot, n_bound_exceeds, "ok" if not badc else "FAIL"))
    print("part 2: (a), second formula, and membership of 3 + w in S(n) for %d w = 3 mod 4: %s"
          % (tot3, "ok" if not bad3 else "FAIL"))
    # n = 88
    ok88 = (88 in exc and M[87] == 280 and 279 in sets[87] and tax(1, 280) == 281
            and tax(1, 279) == 283 and P[88] == 282 and M[88] == 283 and bin(279)[2:] == "100010111"
            and bin(280)[2:] == "100011000")
    check(ok88, "n = 88 example in the prose")
    print("part 2: n = 88: M(87) = %d, 279 in S(87), 1+280 = %d, 1+279 = %d, best of two maxima P(88) = %d, "
          "M(88) = %d: %s" % (M[87], tax(1, 280), tax(1, 279), P[88], M[88], "ok" if ok88 else "FAIL"))
    # ways at every exception <= NS, using own sets
    for n in exc:
        for i in range(1, n // 2 + 1):
            for a in sets[i]:
                if a < M[i] - 20:
                    continue
                for b in sets[n - i]:
                    if b < M[n - i] - 20:
                        continue
                    if tax(a, b) == M[n]:
                        if not (((a == 1 and b == M[n - 1] - 1) or (b == 1 and a == M[n - 1] - 1)) or
                                ((a == 3 and b == M[n - 2] - 1) or (b == 3 and a == M[n - 2] - 1))):
                            check(False, "unexpected way to M(%d): %d + %d" % (n, a, b))
    print("part 2: exceptions n <= %d from own sets: %s ; ways to M(n) among the top 20 values of each "
          "piece all have the claimed shape" % (NS, exc))
    return exc


# -------------------------------------------------------------- data parts
class Data:
    pass


def load(path):
    rows = read_results(path)
    N = max(rows)
    d = Data()
    d.N = N
    d.mn = np.zeros(N + 1, dtype=np.int64)
    d.M = np.zeros(N + 1, dtype=np.int64)
    d.holes = [None] * (N + 1)
    d.size = np.zeros(N + 1, dtype=np.int64)
    for n in range(1, N + 1):
        sz, mn, mx, h = rows[n]
        d.mn[n], d.M[n], d.size[n] = mn, mx, sz
        d.holes[n] = h
    TOP = 20
    d.TOP = TOP
    # avail[a, n] = M(n) - a is in S(n)
    d.avail = np.zeros((TOP, N + 1), dtype=bool)
    for n in range(1, N + 1):
        hs = set(d.holes[n])
        for a in range(TOP):
            x = int(d.M[n]) - a
            d.avail[a, n] = (x >= d.mn[n]) and x not in hs and x >= 1
    return d


_G = {}


def _init(d, pc):
    _G["d"] = d
    _G["pc"] = pc
    _G["s"] = pc[np.arange(len(pc))] if False else None


def _work(args):
    """For a block of n: P(n), best of recursion with drops <= 1 and <= 2."""
    lo, hi = args
    d, pc = _G["d"], _G["pc"]
    M = d.M
    out = []
    sM = pc[M]
    for n in range(lo, hi):
        i = np.arange(1, n // 2 + 1)
        j = n - i
        best = [0, 0, 0]
        for lim_idx, lim in enumerate((0, 1, 2)):
            b = 0
            for al in range(lim + 1):
                ai = d.avail[al][i]
                for be in range(lim + 1):
                    bj = d.avail[be][j]
                    m = ai & bj
                    if not m.any():
                        continue
                    a = M[i][m] - al
                    bb = M[j][m] - be
                    s = a + bb
                    val = s + pc[a] + pc[bb] - pc[s]
                    b = max(b, int(val.max()))
            best[lim_idx] = b
        out.append((n, best[0], best[1], best[2]))
    return out


def compute_P(d, pc, nproc):
    N = d.N
    blocks = []
    # more blocks at the high end are costlier; use small blocks
    step = max(50, N // 400)
    lo = 2
    while lo <= N:
        hi = min(N + 1, lo + step)
        blocks.append((lo, hi))
        lo = hi
    blocks.reverse()
    res = {}
    with Pool(nproc, initializer=_init, initargs=(d, pc)) as pool:
        for chunk in pool.imap_unordered(_work, blocks):
            for n, p0, p1, p2 in chunk:
                res[n] = (p0, p1, p2)
    return res


def _ways(args):
    n, = args
    d, pc = _G["d"], _G["pc"]
    return n, ways_at(d, pc, n)


def ways_at(d, pc, n):
    """All (i, a, b) with i <= n - i, a in S(i), b in S(n - i), a + b + c = M(n).
    Window: a = M(i) - al, b = M(n-i) - be with al + be = c - g <= bitlen(M(n)) - 1 - g."""
    M = d.M
    Mn = int(M[n])
    cmax = Mn.bit_length() - 1
    i = np.arange(1, n // 2 + 1)
    j = n - i
    g = Mn - M[i] - M[j]
    out = []
    for al in range(cmax + 1):
        if al >= d.TOP:
            raise RuntimeError("window deeper than the avail table")
        for be in range(cmax + 1 - al):
            m = (g <= cmax - al - be) & d.avail[al][i] & d.avail[be][j]
            if not m.any():
                continue
            ii = i[m]
            a = M[ii] - al
            b = M[n - ii] - be
            s = a + b
            val = s + pc[a] + pc[b] - pc[s]
            for k in np.nonzero(val == Mn)[0]:
                out.append((int(ii[k]), int(a[k]), int(b[k])))
    return sorted(out)


def verify_ways_exhaustive_small(d, pc, n):
    """Brute force over every element of both pieces (not just the window), for sanity."""
    M = d.M
    got = []
    for i in range(1, n // 2 + 1):
        j = n - i
        hi, hj = set(d.holes[i]), set(d.holes[j])
        A = np.array([x for x in range(int(d.mn[i]), int(M[i]) + 1) if x not in hi], dtype=np.int64)
        B = np.array([x for x in range(int(d.mn[j]), int(M[j]) + 1) if x not in hj], dtype=np.int64)
        s = A[:, None] + B[None, :]
        val = s + pc[A][:, None] + pc[B][None, :] - pc[s]
        for p, q in zip(*np.nonzero(val == M[n])):
            got.append((i, int(A[p]), int(B[q])))
    return sorted(got)


def data_parts(d, path, nproc):
    N = d.N
    M = d.M
    pcb = max(16, int(M.max()).bit_length() + 1)
    pc = popcount_table(pcb)
    # ---- part 3: file consistency
    bad = 0
    for n in range(1, N + 1):
        h = d.holes[n]
        if h != sorted(set(h)) or any(not (d.mn[n] < x < M[n]) for x in h):
            bad += 1
        if d.size[n] != M[n] - d.mn[n] + 1 - len(h):
            bad += 1
    check(bad == 0, "data rows internally inconsistent")
    print("part 3: %d rows: size = max - min + 1 - holes, holes strictly inside, in order: %s" %
          (N, "ok" if not bad else "FAIL"))
    # ---- P(n), recursion
    res = compute_P(d, pc, nproc)
    check(len(res) == N - 1, "P missing rows")
    P = {n: res[n][0] for n in res}
    R1 = {n: res[n][1] for n in res}
    R2 = {n: res[n][2] for n in res}
    check(all(P[n] <= M[n] for n in P), "P(n) > M(n) somewhere")
    sup = all(M[i + k] >= M[i] + M[k] for i in range(1, 60) for k in range(1, 60) if i + k <= N)
    check(sup, "superadditivity")
    exc = [n for n in range(2, N + 1) if P[n] < M[n]]
    excess = {n: int(M[n] - P[n]) for n in exc}
    cnt = {}
    for e in excess.values():
        cnt[e] = cnt.get(e, 0) + 1
    print("part 4 [rests on %s]: %d exceptions (n <= %d); excess counts %s; excess > 1 at n = %s" %
          (os.path.basename(path), len(exc), N, dict(sorted(cnt.items())),
           [n for n in exc if excess[n] > 1]))
    # compare with committed exceptions.csv
    ex_path = os.path.join(DATA, "exceptions.csv")
    if os.path.exists(ex_path):
        with open(ex_path) as f:
            ref = {int(r["n"]): r for r in csv.DictReader(f)}
        mine = {n for n in exc}
        theirs = {n for n in ref if n <= N}
        ok = mine == theirs
        for n in mine & theirs:
            r = ref[n]
            if int(r["max"]) != M[n] or int(r["best_from_maxima"]) != P[n]:
                ok = False
        check(ok, "exceptions differ from data/exceptions.csv")
        extra = sorted(theirs - mine)[:5], sorted(mine - theirs)[:5]
        print("part 4: exceptions, max and best-from-maxima agree with data/exceptions.csv "
              "for n <= %d: %s" % (N, "yes" if ok else "NO %s" % (extra,)))
    # ---- part 5: ways
    with Pool(nproc, initializer=_init, initargs=(d, pc)) as pool:
        wl = dict(pool.map(_ways, [(n,) for n in exc]))
    kinds = {}
    badshape = []
    drop_hist = {}
    for n in exc:
        ws = wl[n]
        tags = set()
        if not ws:
            badshape.append((n, "no way found"))
        for (i, a, b) in ws:
            j = n - i
            # which side is the small piece
            ok = False
            for (sp, spn, other, on) in ((a, i, b, j), (b, j, a, i)):
                if sp == 1 and spn == 1 and other == M[on] - 1:
                    tags.add("1:1"); ok = True
                if sp == 1 and spn == 1 and other == M[on] - 2:
                    tags.add("1:2"); ok = True
                if sp == 3 and spn == 2 and other == M[on] - 1:
                    tags.add("3:1"); ok = True
            if not ok:
                badshape.append((n, (i, a, b)))
        key = " ".join(sorted(tags))
        kinds[key] = kinds.get(key, 0) + 1
    check(not badshape, "ways with unexpected shape: %s" % badshape[:5])
    only2 = [n for n in exc if all(t == "1:2" for t in
             {("1:2" if (a == 1 and b == M[n - 1] - 2) or (b == 1 and a == M[n - 1] - 2) else "x")
              for (i, a, b) in wl[n]})]
    print("part 5 [rests on %s]: every way to M(n) at each of the %d exceptions enumerated "
          "(window argument: both pieces within bitlen(M(n)) - 1 of their maxima, so all ways are found); "
          "types of exception %s; every way has a piece 1 (=M(1)) or 3 (=M(2)) and the other piece "
          "M - 1 except n = %s, where the only way is 1 + (M(n-1) - 2): %s"
          % (os.path.basename(path), len(exc), dict(sorted(kinds.items())), only2,
             "ok" if not badshape else "FAIL"))
    # brute check of the window argument on the first few exceptions
    ex_small = [n for n in exc if n <= 700][:6]
    okw = True
    for n in ex_small:
        if verify_ways_exhaustive_small(d, pc, n) != wl[n]:
            okw = False
    check(okw, "window enumeration disagrees with full enumeration")
    print("part 5: window enumeration equals full enumeration over all elements for exceptions %s: %s"
          % (ex_small, "yes" if okw else "NO"))
    # ---- part 6: C-046
    fail1 = [n for n in range(2, N + 1) if R1[n] != M[n]]
    fail2 = [n for n in range(2, N + 1) if R2[n] != M[n]]
    over = [n for n in range(2, N + 1) if R1[n] > M[n] or R2[n] > M[n]]
    check(not over, "recursion exceeds M(n): data inconsistent")
    print("part 6 [rests on %s]: recursion keeping M and M - 1 (when in S) misses M(n) at n = %s "
          "(predicted below M by %s); keeping M, M - 1, M - 2 misses at n = %s"
          % (os.path.basename(path), fail1, [int(M[n] - R1[n]) for n in fail1], fail2))
    # ---- part 7: (c) on the data, for the exceptions
    bad = 0
    nbeat = 0
    nd = 0
    for n in range(2, N + 1):
        for dd in range(1, d.TOP):
            if d.avail[dd][n - 1]:
                nd += 1
                w = int(M[n - 1]) - dd
                rhs = int(M[n - 1]) + 1 - dd + v2(w + 1)
                if rhs > M[n] or rhs != tax(1, w):
                    bad += 1
                if rhs > P[n]:
                    nbeat += 1
                    if not (P[n] < M[n] and v2(w + 1) >= dd + 1 and (int(M[n - 1]) - dd + 1) % (1 << (dd + 1)) == 0):
                        bad += 1
    print("part 7 [rests on %s]: (c) on all %d pairs (n, d < %d) with M(n-1) - d in S(n-1): bound never above M(n); "
          "it beats P(n) %d times, each time with v >= d + 1: %s"
          % (os.path.basename(path), nd, d.TOP, nbeat, "ok" if not bad else "FAIL"))
    for n in exc:
        # which d in the proposition explains it, if the piece is 1
        found = False
        for dd in range(1, d.TOP):
            if d.avail[dd][n - 1]:
                w = int(M[n - 1]) - dd
                val = w + 1 + v2(w + 1)
                if val == M[n] and val > P[n]:
                    found = True
                    if v2(w + 1) < dd + 1:
                        bad += 1
        # piece 3 route: 3 + (M(n-2) - dd)
        found3 = False
        if n >= 3:
            for dd in range(1, d.TOP):
                if d.avail[dd][n - 2]:
                    w = int(M[n - 2]) - dd
                    if w % 4 == 3 and w + 3 + v2(w + 1) == M[n]:
                        found3 = True
        if not (found or found3):
            bad += 1
    check(bad == 0, "an exception is not explained by the piece-1 or piece-3 formulas")
    n1 = sum(1 for n in exc if any(
        d.avail[dd][n - 1] and (int(M[n - 1]) - dd + 1 + v2(int(M[n - 1]) - dd + 1)) == M[n] for dd in range(1, d.TOP)))
    print("part 7 [rests on %s]: every exception equals 1 + w (w = M(n-1) - d in S(n-1), formula of (a)) or "
          "3 + w (w = M(n-2) - d, w = 3 mod 4): %s; %d of %d via the piece 1"
          % (os.path.basename(path), "ok" if not bad else "FAIL", n1, len(exc)))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(DATA, "results.csv")
    NS = 200
    part1()
    rows = read_results(os.path.join(DATA, "results.csv"))
    part2(rows, NS)
    d = load(path)
    nproc = max(1, min(16, os.cpu_count() or 1))
    data_parts(d, path, nproc)
    print("elapsed %.1f s" % (time.time() - T0))
    if FAILS:
        print("VERDICT: FAIL (%d)" % len(FAILS))
        sys.exit(1)
    print("VERDICT: PASS")


if __name__ == "__main__":
    main()
