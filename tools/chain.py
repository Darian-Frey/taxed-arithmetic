#!/usr/bin/env python3
"""Chain constants (F-009, C-024).

The chain is 1, 3, 6, 7, 11, ...: chain(n + 1) = chain(n) (+) 1
                                              = chain(n) + 1 + (trailing 1 bits of chain(n)).
For each checkpoint x = 10^k up to LIMIT, prints:
  terms    number of chain terms <= x
  density  terms / x           (C-024 suggests about 0.3373)
  odd      fraction of odd terms (C-024 suggests about 0.692, possibly 9/13 = 0.692308)
Memory does not depend on LIMIT. Progress goes to stderr.

Usage: chain.py [LIMIT]   (default 10^9)
"""
import sys, time

LIMIT = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**9
checkpoints = [10**k for k in range(2, 20) if 10**k <= LIMIT]
if not checkpoints or checkpoints[-1] != LIMIT:
    checkpoints.append(LIMIT)

print(f"{'x':>16} {'terms':>14} {'density':>12} {'odd':>12}")
t0 = time.time()
x, terms, odd = 1, 0, 0
for cut in checkpoints:
    report = cut // 10                     # progress roughly ten times per decade
    while x <= cut:
        terms += 1
        odd += x & 1
        x += (~x & (x + 1)).bit_length()   # = 1 + trailing 1 bits of x
        if x > report:
            el = time.time() - t0
            print(f"  at {x:.3e} of {LIMIT:.0e}, elapsed {el/60:.1f} min, "
                  f"about {el * (LIMIT / x - 1) / 60:.1f} min left",
                  file=sys.stderr, flush=True)
            report += cut // 10
    print(f"{cut:>16,} {terms:>14,} {terms / cut:>12.7f} {odd / terms:>12.7f}", flush=True)
print(f"9/13 = {9/13:.7f}; done in {(time.time() - t0)/60:.1f} min")
