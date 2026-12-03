#!/usr/bin/env python3
"""Certificate against C-014: an explicit bracketing of n ones whose total exceeds 10n/3.

L(1) = 1 and L(n) = max over i of L(i) (+) L(n - i). Each L(n) is the total of an
actual bracketing (the dearest halves joined), so L(n) <= M(n). This script finds the
least n with 3 L(n) > 10 n, writes that bracketing out in full to data/certificate_C-014.txt, and re-evaluates the
string with a carry counter that adds column by column, sharing no code with
taxed.py or taxed-rs.

Why one example settles the limit (THEOREMS.md, Proposition 5): M is superadditive,
M(i + k) >= M(i) + M(k), so by Fekete's lemma M(n)/n tends to sup M(n)/n, which is at
least L(n)/n for every n.

Usage: lower_bound.py [LIMIT]   (default 20000)
"""
import sys
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data"   # repository data folder

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 20000


def carries_columns(a, b):
    """Carries in binary a + b, counted column by column."""
    c = carry = 0
    while a or b or carry:
        s = (a & 1) + (b & 1) + carry
        carry = 1 if s >= 2 else 0
        c += carry
        a >>= 1; b >>= 1
    return c


# L(n) with numpy, using the digit-sum identity for speed
L = np.zeros(LIMIT + 1, dtype=np.int64); L[1] = 1
arg = np.zeros(LIMIT + 1, dtype=np.int64)
pc = np.array([bin(x).count("1") for x in range(1 << 18)], dtype=np.int64)
first = None
for n in range(2, LIMIT + 1):
    a = L[1:n // 2 + 1]; b = L[n - 1:n - n // 2 - 1:-1]
    v = a + b + pc[a] + pc[b] - pc[a + b]
    k = int(v.argmax()); L[n] = v[k]; arg[n] = k + 1
    if first is None and 3 * L[n] > 10 * n:
        first = n
        break
if first is None:
    sys.exit(f"no n <= {LIMIT} with L(n) > 10n/3")
n = first
print(f"least n with L(n) > 10n/3: n = {n}, L(n) = {L[n]}, 10n/3 = {10 * n / 3:.2f}, "
      f"ratio {L[n] / n:.6f}")


# write the bracketing out as a string, then evaluate the string independently
def tree(m):
    if m == 1:
        return "1"
    i = int(arg[m])
    return "(" + tree(i) + tree(m - i) + ")"


sys.setrecursionlimit(100000)
s = tree(n)
stack = []
for ch in s:
    if ch == "1":
        stack.append(1)
    elif ch == ")":
        y = stack.pop(); x = stack.pop()
        stack.append(x + y + carries_columns(x, y))
assert len(stack) == 1 and s.count("1") == n
total = stack[0]
assert total == L[n], (total, L[n])
assert 3 * total > 10 * n
print(f"bracketing string: {len(s)} characters, {s.count('1')} ones; "
      f"re-evaluated column by column: total {total} > 10n/3. Certificate holds.")
with open(DATA / "certificate_C-014.txt", "w") as f:
    f.write(f"# n = {n} ones, total {total} > 10n/3 = {10 * n / 3:.2f}. Bracketing: 1 is a leaf, (XY) is X (+) Y.\n")
    f.write(s + "\n")
print("written to data/certificate_C-014.txt")
