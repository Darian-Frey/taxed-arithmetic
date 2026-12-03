"""Independent check of Corollary 6 certificate and the C-031 bound.
Shares no code with tools/ or taxed-rs/. Carries counted column by column.
Usage: python3 review/check_prop5.py [NMAX]   (default 30000)"""
import sys
from fractions import Fraction

def carries(a, b):
    c = 0; cin = 0
    while a or b or cin:
        s = (a & 1) + (b & 1) + cin
        cin = 1 if s >= 2 else 0
        c += cin
        a >>= 1; b >>= 1
    return c

def tax_add(a, b):
    return a + b + carries(a, b)

def parse(s):
    # iterative: returns (value, ones); strict grammar T ::= '1' | '(' T T ')'
    stack = []  # frames: list of completed children (value, ones)
    pos = 0; result = None
    for ch in s:
        if ch == '1':
            node = (1, 1)
        elif ch == '(':
            stack.append([]); continue
        elif ch == ')':
            fr = stack.pop()
            assert len(fr) == 2, "node without exactly two children"
            (a, na), (b, nb) = fr
            node = (tax_add(a, b), na + nb)
        else:
            raise ValueError("bad char %r" % ch)
        if stack:
            assert len(stack[-1]) < 2, "more than two children"
            stack[-1].append(node)
        else:
            assert result is None, "trailing material"
            result = node
    assert not stack and result is not None, "unbalanced"
    return result

def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
    # sanity of carry counter vs SPEC example and small facts
    assert tax_add(1, 1) == 3 and tax_add(3, 3) == 8 and parse("((11)(11))") == (8, 4)
    assert carries(7, 1) == 3 and carries(5, 2) == 0
    lines = open("data/certificate_C-014.txt").read().split("\n")
    body = "".join(l.strip() for l in lines[1:])
    print("certificate chars:", len(body), "ones:", body.count("1"))
    v, n = parse(body)
    print("certificate: n =", n, "value =", v, "3v > 10n:", 3 * v > 10 * n)
    # dearest-halves recursion
    # numpy used only to vectorise over i; carries still column by column
    import numpy as np
    L = np.zeros(nmax + 1, dtype=np.int64); L[1] = 1
    best = (Fraction(1), 1)
    for m in range(2, nmax + 1):
        h = m // 2
        a = L[1:h + 1].copy(); b = L[m - h:m][::-1].copy()   # b[j] = L[m-1-j]
        tot = a + b
        cin = np.zeros_like(a); cnt = np.zeros_like(a)
        while a.any() or b.any() or cin.any():
            s = (a & 1) + (b & 1) + cin
            cin = (s >= 2).astype(np.int64); cnt += cin
            a >>= 1; b >>= 1
        mv = int((tot + cnt).max())
        L[m] = mv
        if m <= 200:  # cross-check vector code against scalar code
            assert mv == max(tax_add(int(L[i]), int(L[m - i])) for i in range(1, h + 1))
        r = Fraction(mv, m)
        if r > best[0]: best = (r, m)
        if m == 6800: print("L(6800) =", mv)
    r, m = best
    print("max L(n)/n for n <=", nmax, ": n =", m, "L =", int(L[m]), "ratio =", "%.8f" % float(r))
    print("L(29519) =", int(L[29519]) if nmax >= 29519 else None)
    print("3.33490 <= best:", Fraction(333490, 100000) <= r)

main()
