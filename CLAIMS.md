# Claims

Mathematical and empirical assertions made by this project, with falsification conditions.

Status vocabulary: Proposed | Supported | Refuted | Withdrawn.

## Scope

- **Mathematical** claims about the operation ⊕ and the sets S(n). "Supported" means proved, or established by an exhaustive finite computation; the entry says which.
- **Empirical** claims about computed data and about prior art. "Supported" means the stated check was run and passed within the stated range.
- A pattern seen in data and believed to hold in general is **Proposed** until proved, however much data supports it (AV-001).

Notation is defined in SPEC.md. Unless an entry says otherwise, Authors is: Shane Hartley with Claude, and no independent review has been done.

## Claims

### Basic properties

### C-001 Commutative, not associative
**Status:** Supported
**Domain:** Mathematical
**Related:** C-017, C-025

**Statement.** a ⊕ b = b ⊕ a for all a, b, and ⊕ is not associative: (1 ⊕ 2) ⊕ 3 = 8 but 1 ⊕ (2 ⊕ 3) = 7.

**Falsification conditions.** Either computation is wrong.

**Current evidence.** Direct calculation; worked by hand.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-019 Doubling
**Status:** Supported
**Domain:** Mathematical
**Related:** SPEC.md §1

**Statement.** a ⊕ a = 2a + s(a).

**Falsification conditions.** Any a with a ⊕ a ≠ 2a + s(a).

**Current evidence.** c(a, a) = 2s(a) − s(2a) = s(a). Not yet written into THEOREMS.md.

**Reversal conditions.** Refuted if a counterexample is found.

### C-020 Tax-free pairs
**Status:** Supported
**Domain:** Mathematical
**Related:** SPEC.md §1

**Statement.** a ⊕ b = a + b exactly when a and b share no 1 bit, which is exactly when C(a + b, a) is odd. The tax-free pairs form the Sierpinski pattern of Pascal's triangle mod 2.

**Falsification conditions.** A pair where the three conditions disagree.

**Current evidence.** Kummer's theorem with p = 2; standard.

**Reversal conditions.** Refuted if a counterexample is found.

### C-021 Heaviest tax when adding 1
**Status:** Supported
**Domain:** Mathematical

**Statement.** 1 ⊕ (2^k − 1) = 2^k + k, and among numbers below 2^k none pays more tax when 1 is added.

**Falsification conditions.** A k where the identity fails.

**Current evidence.** Every one of the k columns carries.

**Reversal conditions.** Refuted if a counterexample is found.

### Sums of ones: the bottom of S(n)

### C-002 Five unreachable numbers
**Status:** Supported
**Domain:** Mathematical
**Related:** C-005

**Statement.** 2, 4, 5, 10 and 12 are in no S(n).

**Falsification conditions.** A bracketing of ones evaluating to one of them.

**Current evidence.** Exhaustive: by Theorem 1 only n ≤ 8 can produce a value below 17, and S(1) to S(8) are listed in THEOREMS.md. Confirmed by `review/brute.py`.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-003 Everything else up to 599 is reachable
**Status:** Supported
**Domain:** Mathematical
**Related:** C-005, F-003

**Statement.** Every positive integer up to 599 other than 2, 4, 5, 10 and 12 is in S(n) for some n ≤ 300.

**Falsification conditions.** A witness in `witnesses.csv` that does not evaluate to its stated value, leaving a gap.

**Current evidence.** Stored witnesses for every value. Subsumed by C-005. Reviewer confirmed independently up to 458.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-004 The minimum
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley with Claude (Claude subagent review 2026-12-02)
**Related:** C-012, THEOREMS.md Theorem 1 and Corollary 3, BUG-001, BUG-002, AV-003

**Statement.** Every element of S(n) is at least 2n − 1, and min S(n) = 2n − 1 for every n ≥ 1 except n = 3 and n = 7, where it is 2n.

**Falsification conditions.** (a) An n and a bracketing of n ones with value below 2n − 1; (b) an n other than 3 or 7 with 2n − 1 not in S(n); (c) an error in the proof of Theorem 1 or Theorem 2.

**Current evidence.** Proved. Lower bound holds by brute force for n ≤ 300 (author) and n ≤ 230 (reviewer). The statement was first made for n ≥ 4 without exceptions; corrected twice.

**Reversal conditions.** Refuted if any falsification condition fires.

### C-012 The bottom window
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley with Claude (Claude subagent review 2026-12-02)
**Related:** C-004, C-005, THEOREMS.md Theorem 2, F-004, AV-003, AV-004, D-005

**Statement.** For every n ≥ 9, S(n) contains every integer from 2n − 1 to 2n + 5.

**Falsification conditions.** (a) An n ≥ 9 and offset j in −1..5 with 2n + j not in S(n); (b) an error in one of the four cases of the proof; (c) a failed base case in 9 ≤ n ≤ 64.

**Current evidence.** Proved by strong induction with base cases 9 ≤ n ≤ 64 by computation. Brute force confirms n ≤ 160 (reviewer) and n ≤ 300 (author). Constructions checked to n = 300,000 and for random n up to 2^3000. Fails for every n ≤ 8.

**Reversal conditions.** Refuted if any falsification condition fires.

### C-005 The only unreachables
**Status:** Supported
**Domain:** Mathematical
**Authors:** Shane Hartley with Claude (Claude subagent review 2026-12-02)
**Related:** C-002, C-012, THEOREMS.md Corollary 4

**Statement.** The unreachable positive integers are exactly 2, 4, 5, 10 and 12.

**Falsification conditions.** A sixth positive integer in no S(n), or failure of C-012 or C-002.

**Current evidence.** Proved from C-012 and the sets S(1) to S(8).

**Reversal conditions.** Refuted if the falsification condition fires.

### Sums of ones: the top and the shape of S(n)

### C-013 Holes only near the top
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-006, C-015

**Statement.** Every hole of S(n) lies within 5 of max S(n).

**Falsification conditions.** An n with a hole more than 5 below max S(n).

**Current evidence.** True for n ≤ 300. Holes occur at 28 values of n between 43 and 300, and earlier at n = 5, 6, 8, 10, 13, 23. The constant 5 is the largest seen and may grow.

**Reversal conditions.** Refuted by a counterexample. If only the constant fails, restate with a new claim.

### C-014 Growth of the dearest total
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-007, C-016, AV-011

**Statement.** max S(n) / n tends to 10/3.

**Falsification conditions.** Exact values of max S(n) whose ratio to n settles away from 10/3, or a proof of a different limit, or of no limit.

**Current evidence.** Exact ratio 3.29 at n = 300. Iterating M(i) ⊕ M(n − i) beyond 300 gives a lower bound with ratio 3.3339 at n = 10,000 and 3.3344 at n = 20,000. This is lower-bound evidence only, and the last figure is already above 10/3 = 3.3333, so the limit, if it exists, may be slightly larger.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-015 Size of S(n)
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-008, C-013, C-014

**Statement.** The size of S(n) is asymptotic to 4n/3.

**Falsification conditions.** Failure of C-013 or C-014, or sizes that diverge from 4n/3.

**Current evidence.** Size 389 at n = 300. Follows from C-004 if C-013 and C-014 hold.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-016 Dearest trees and the n = 88 exception
**Status:** Supported
**Domain:** Mathematical
**Related:** C-014, IMP-002, AV-002

**Statement.** For every n with 2 ≤ n ≤ 300 except n = 88, M(n) equals the maximum over i of M(i) ⊕ M(n − i). At n = 88 it is strictly larger.

**Falsification conditions.** A recomputation that finds a different set of exceptions in this range.

**Current evidence.** Computed once with the author's code. Not independently checked.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-009 The chain is neither cheapest nor dearest
**Status:** Supported
**Domain:** Mathematical
**Related:** C-024

**Statement.** chain(n) is sometimes min S(n), sometimes max S(n), and usually neither.

**Falsification conditions.** The three examples below being wrong.

**Current evidence.** chain(4) = 7 = min; chain(8) = 20 = max; chain(13) = 31 with min 25 and max 37.

**Reversal conditions.** Refuted if the falsification condition fires.

### Non-associativity

### C-017 Associative spectrum for n ≤ 9
**Status:** Supported
**Domain:** Mathematical
**Related:** C-001, C-025

**Statement.** For each n ≤ 9, the bracketings of x1 ⊕ … ⊕ xn give pairwise different functions, so the associative spectrum equals the Catalan numbers 1, 1, 2, 5, 14, 42, 132, 429, 1430.

**Falsification conditions.** Two bracketings with n ≤ 9 that agree on all inputs.

**Current evidence.** Computed 2026-12-02: all bracketings separated by their values on 300 random inputs. Differing values prove the functions differ. The script was not kept; see IMP-005.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-025 Total non-associativity
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-017

**Statement.** The associative spectrum of ⊕ equals the Catalan numbers for every n.

**Falsification conditions.** Two different bracketings, of any size, that give the same function.

**Current evidence.** C-017 only.

**Reversal conditions.** Refuted if the falsification condition fires.

### Other bases

### C-010 Binary is the richest base
**Status:** Proposed
**Domain:** Empirical
**Related:** F-007, ROADMAP Phase 4

**Statement.** For sums of n ones the spread of S(n) is widest in base 2: base 3 has a narrow spread and base 10 has none up to n = 30.

**Falsification conditions.** A base with wider spread than base 2 at comparable n, or base 10 showing spread at larger n (which would not refute the comparison but would change its reading).

**Current evidence.** One run to n = 30 on 2026-11-30, not repeated.

**Reversal conditions.** Refuted if the falsification condition fires.

### The chain and the primes

### C-024 Chain constants
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-009, C-022, IMP-003

**Statement.** The chain has a density, about 0.3373 (so chain(n) grows like 2.965n), and the proportion of odd terms tends to a limit, about 0.692. The second may be 9/13.

**Falsification conditions.** Longer runs in which either quantity fails to settle, or settles away from the stated value. For 9/13: more digits that disagree with 0.692307….

**Current evidence.** Chain run to 6,000,000 (about 2,020,000 terms).

**Reversal conditions.** Refuted if a falsification condition fires.

### C-022 The chain is blind to primes apart from parity
**Status:** Proposed
**Domain:** Empirical
**Related:** C-024, F-005, AV-006, AV-008

**Statement.** The number of primes on the chain up to x matches the count expected from the sizes and parities of its terms.

**Falsification conditions.** A deviation beyond chance at larger x, or a bias in residues mod 3, 4, 8 or 16 that the parity adjustment hides.

**Current evidence.** Up to 6,000,000: 192,897 primes found, 192,770 expected after parity adjustment, 139,313 expected without it.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-023 Taxed sums are prime as often as ordinary sums
**Status:** Proposed
**Domain:** Empirical
**Related:** F-005, AV-006

**Statement.** For random pairs a, b up to N, a ⊕ b is prime with the same frequency as a + b.

**Falsification conditions.** A difference beyond sampling error at some N.

**Current evidence.** 400,000 random pairs at N = 10^3, 10^5 and 10^6; at 10^6 the rates were 7.30% and 7.31%.

**Reversal conditions.** Refuted if the falsification condition fires.

### Novelty

### C-011 Sequences absent from the OEIS
**Status:** Supported
**Domain:** Empirical
**Authors:** Shane Hartley (searches run by hand)
**Related:** C-018, AV-005

**Statement.** On 2026-12-02 the OEIS did not contain the max sequence (3, 6, 8, 11, 14, 16, 20, …), the chain (1, 3, 6, 7, 11, 14, 15, …) or the size sequence (1, 1, 1, 2, 2, 3, 3, 4, 7, 8, …).

**Falsification conditions.** An OEIS entry matching any of the three and dated before 2026-12-02.

**Current evidence.** Three searches, each returning no match.

**Reversal conditions.** Withdrawn if such an entry is found; the project then adopts its name and references.

### C-018 No prior definition found
**Status:** Supported
**Domain:** Empirical
**Related:** C-011, AV-005, D-004

**Statement.** No source found by web search on 2026-12-02 defines a + b + (carries) or studies its bracketings.

**Falsification conditions.** Any earlier publication doing so.

**Current evidence.** Web searches; arXiv 1807.04623 and 1003.2081 read and excluded. MathSciNet and zbMATH not searched. Etherington's work not yet read.

**Reversal conditions.** Withdrawn if prior art is found.

## Withdrawn / refuted claims

### C-006 S(n) is a full interval for n ≥ 24
**Status:** Refuted (2026-12-02)
**Domain:** Mathematical
**Related:** C-013, AV-001

**Statement.** For every n ≥ 24, S(n) contains every integer between its minimum and maximum.

**Falsification conditions.** An n ≥ 24 with a hole.

**Current evidence.** Refuted: n = 43 has a hole at 133, and 27 further values of n up to 300 have holes. The claim was made from data for n ≤ 40. Replaced by C-013.

### C-007 max S(n) grows like 3n
**Status:** Refuted (2026-12-02)
**Domain:** Mathematical
**Related:** C-014, AV-001

**Statement.** max S(n) / n tends to 3.

**Falsification conditions.** Ratios settling above 3.

**Current evidence.** Refuted: the ratio is 3.29 at n = 300 and lower bounds exceed 3.33 beyond. Replaced by C-014.

### C-008 The size of S(n) is about n + 5
**Status:** Refuted (2026-12-02)
**Domain:** Mathematical
**Related:** C-015, AV-001

**Statement.** The size of S(n) is roughly n + 5.

**Falsification conditions.** Sizes diverging from n + 5.

**Current evidence.** Refuted: the size is 389 at n = 300. Replaced by C-015.
