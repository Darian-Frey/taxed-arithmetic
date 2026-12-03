#!/usr/bin/env python3
"""First look at taxed arithmetic against the distribution of primes."""
import math, random
from taxed import tadd
LIM = 6_000_000
sieve = bytearray([1]) * (LIM + 1); sieve[0] = sieve[1] = 0
for p in range(2, int(LIM ** 0.5) + 1):
    if sieve[p]: sieve[p*p::p] = bytearray(len(sieve[p*p::p]))
# 1. the chain: x -> x (+) 1
x, chain = 1, []
while x <= LIM:
    chain.append(x); x = tadd(x, 1)
for cut in (10**4, 10**5, 10**6, LIM):
    c = [v for v in chain if 2 < v <= cut]
    hits = sum(sieve[v] for v in c)
    naive = sum(1 / math.log(v) for v in c)
    odd = sum(2 / math.log(v) for v in c if v % 2)
    # adjust for residues mod 2 and 3: chance of prime is (3/ln v) if coprime to 6
    cop6 = sum(3 / math.log(v) for v in c if v % 2 and v % 3)
    print(f"chain <= {cut}: terms {len(c)}, odd {sum(v%2 for v in c)/len(c):.3f}, primes {hits}, "
          f"expected naive {naive:.0f}, parity-adjusted {odd:.0f}, mod-6-adjusted {cop6:.0f}")
# 2. a (+) b versus a + b for random pairs
random.seed(7)
for N in (10**3, 10**5, 10**6):
    T = 400000; pt = pp = ot = op_ = 0
    for _ in range(T):
        a, b = random.randint(1, N), random.randint(1, N)
        pp += sieve[a + b]; op_ += (a + b) & 1
        v = tadd(a, b); pt += sieve[v]; ot += v & 1
    print(f"pairs up to {N}: a+b prime {pp/T:.4f} (odd {op_/T:.3f}),  a(+)b prime {pt/T:.4f} (odd {ot/T:.3f})")
