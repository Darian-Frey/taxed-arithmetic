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

**Current evidence.** Proved; the lower bound (Theorem 1) is also machine-checked in Lean (2026-12-16, F-031). Lower bound holds by brute force for n ≤ 300 (author) and n ≤ 230 (reviewer). The statement was first made for n ≥ 4 without exceptions; corrected twice.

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

### C-027 Holes stay within a bounded distance of the top
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-013, C-015

**Statement.** There is a constant K such that every hole of S(n) lies within K of max S(n), for every n.

**Falsification conditions.** The greatest depth of a hole below the maximum keeps growing in longer runs: a proof that it is unbounded, or data in which it grows steadily (for example like log n).

**Current evidence.** Computed to n = 30,000 with `taxed-rs` (2026-12-03). The record depth of a hole below the maximum rises 5, 6, 7, 8, 10, 12, 15 at n = 159, 313, 621, 1,235, 1,236, 4,921 and 9,834: roughly at doublings of n, about two more per doubling, which is the log-like growth the falsification conditions warn about. But no new record appears between n = 9,835 and 100,000, a factor of ten (extended from 30,000 on 2026-12-15 with `taxed-rs`): the depth 15 is reached again but not passed. All holes to n = 100,000 confirmed by `review/recompute.c` (F-028, 2026-12-15). Evidence still mixed, but now leaning towards the claim. 2,797 values of n up to 30,000 have holes; the most in one S(n) is 10, at n = 19,658, near the next doubling.

**Reversal conditions.** Refuted if a falsification condition fires; if the depth grows but slowly, restate as a new claim with the growth rate.

### C-031 The dearest ratio has a limit above 10/3
**Status:** Supported
**Domain:** Mathematical
**Related:** C-014, C-032, C-033, THEOREMS.md Proposition 5 and Corollary 6, AV-003, AV-004

**Statement.** M(n)/n tends to a limit λ (possibly infinite), λ = sup M(n)/n, and λ > 10/3. More precisely λ ≥ 3.33490.

**Falsification conditions.** An error in Proposition 5 or Corollary 6; a bracketing in `data/certificate_C-014.txt` that does not total 22,667.

**Current evidence.** Proved, except that the value of the certificate bracketing is computed (`lower_bound.py`, column-by-column carries). The figure 3.33490 is L(29519)/29519 = 98,443/29,519, where L is the dearest-halves recursion of `tools/lower_bound.py`, searched for n ≤ 30,000; each L(n) is the value of a real bracketing, so it is a lower bound for λ. 98,443/29,519 = 3.3349029…, so 3.33490 is rounded down. Computed, not written out as a certificate, but reproduced exactly by independent code (`review/check_prop5.py`, 2026-12-03). Proposition 5 and Corollary 6 were refereed on 2026-12-03 (THEOREMS.md, Second review): no fatal or major errors.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-038 λ is at least 3.3352798
**Status:** Supported
**Domain:** Mathematical
**Related:** C-031, C-032, C-037, THEOREMS.md Corollary 9, AV-003

**Statement.** λ ≥ 3.3352798. With C-037, 3.3352798 ≤ λ ≤ 64/19 < 3.36843 (the upper bound since improved to 384/115 < 3.33914 by C-039).

**Falsification conditions.** Any correct evaluation of the bracketing in `data/certificate_lambda_lower.json` giving a total other than 996,166, or a doubled ratio below 3.3352798; an error in Proposition 5.

**Current evidence.** Computed certificate, 2026-12-03 (THEOREMS.md Corollary 9). An explicit bracketing of 298,679 ones totalling 996,166, doubled 100 times, gives 3.33527983…. This improves C-031's 3.33490. Refereed 2026-12-03 (THEOREMS.md, Fifth review): correct, with an independent checker, `review/check_cor9.py`. The exact ratio is 3.33527983465…, so any rounded statement of this bound must round down (AV-012).

**Reversal conditions.** Refuted if a falsification condition fires.

### C-032 The dearest ratio is finite and about 3.335
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-031, C-036, C-037, C-038

**Statement.** λ is finite, and close to 3.335.

**Falsification conditions.** A proof that λ is infinite, or M(n)/n continuing to rise well beyond 3.335 in longer runs.

**Current evidence.** Exact M(n) to n = 30,000 with `taxed-rs`: M(n)/n is 3.3190 at n = 1,000, 3.3328 at 5,000, 3.3339 at 10,000, 3.3344 at 20,000 and 3.33477 at 30,000, still rising slowly. M(n) − 10n/3 is −14.3, 5.7, 21.3 and 43.0 at n = 1,000, 10,000, 20,000 and 30,000. The approach is slow, so 3.335 is a guess at the limit, not an estimate with error bars. The first half of the statement, finiteness, is now proved (C-036: λ ≤ 4, then C-037: λ ≤ 64/19 = 3.36842…, then C-039: λ ≤ 384/115 = 3.33913…); the claim stays Proposed for the value. The dearest-halves recursion to n = 300,000 gives ratios L(n)/n, lower bounds for M(n)/n, of 3.33511, 3.33520 and 3.33523 at n = 100,000, 200,000 and 300,000, and a proved lower bound of 3.3352798 (C-038). So 3.3352798 ≤ λ ≤ 64/19 < 3.36843; since improved to 3.3352798 ≤ λ ≤ 384/115 < 3.33914 (C-039). The data suggest λ is near 3.3353.

**Reversal conditions.** Refuted if a falsification condition fires; restate the value as data improve.

### C-036 Every total is at most 4n − 3, so λ is finite
**Status:** Supported
**Domain:** Mathematical
**Related:** C-031, C-032, C-034, THEOREMS.md Proposition 7

**Statement.** Every element of S(n) is at most 4n − 3, for every n ≥ 1. Hence the limit λ of M(n)/n is finite, and 3.33490 ≤ λ ≤ 4.

**Falsification conditions.** An error in the proof of Proposition 7; any n with M(n) > 4n − 3.

**Current evidence.** The upper bound is proved, with no computed step (THEOREMS.md Proposition 7); the lower bound 3.33490 is computed (C-031), and has since been improved to 3.3352798 (C-038). The Remark after Proposition 7 sharpens the bound to 4n − 4 for n ≥ 2, so equality holds only at n = 1. Consistent with the data: M(n)/(4n − 3) never exceeds 0.834 for n ≥ 100, n ≤ 30,000. Refereed 2026-12-03 (THEOREMS.md, Third review): correct, with independent checks in `review/check_prop7.py`.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-037 λ is at most 64/19
**Status:** Supported
**Domain:** Mathematical
**Related:** C-031, C-032, C-036, THEOREMS.md Proposition 8, AV-003

**Statement.** λ ≤ 64/19 = 3.36842…, so 3.33490 ≤ λ < 3.36843.

**Falsification conditions.** An error in Lemma 8.1 or 8.2; `tools/verify_potential.py` or `review/check_prop8.py` failing on `data/certificate_lambda_upper.json`; any n with M(n) > (64n − 45)/19.

**Note.** The lower bound in the statement has since been improved to 3.3352798 (C-038), and the upper bound to 384/115 = 3.33913… (C-039).

**Current evidence.** Proved 2026-12-03 with a computer-assisted step (THEOREMS.md Proposition 8): a potential using s(x) and the last 7 bits, checked exactly over all cases in 1.8 s. The lower bound is computed (C-031). The Remark after Proposition 8 gives M(n) ≤ (64n − 45)/19 for every n. Potentials of the same form with the last 4, 6 and 8 bits gave 32/9, 256/75 and 64/19 in an uncertified floating-point search, which suggests but does not show that this form stops at 64/19. Refereed 2026-12-03 (THEOREMS.md, Fourth review): correct, with an independent exact checker, `review/check_prop8.py`.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-039 λ is at most 384/115
**Status:** Supported
**Domain:** Mathematical
**Related:** C-032, C-037, C-038, THEOREMS.md Proposition 10, AV-003

**Statement.** λ ≤ 384/115 = 3.33913…, and M(n) ≤ (384n − 269)/115 for every n ≥ 1. With C-038, 3.3352798 ≤ λ < 3.33914.

**Falsification conditions.** An error in Lemma 8.1, 8.2 or 10.1; `tools/verify_potential_flag.py` or `review/check_prop10.py` failing on `data/certificate_lambda_upper_flag.json`, or any other correct check of that certificate finding a case with E > 0; any n with M(n) > (384n − 269)/115.

**Current evidence.** Proved 2026-12-03 with a computer-assisted step (THEOREMS.md Proposition 10): a potential using s(x), the last 7 bits, and whether x < 128, checked exactly over all cases in 4 s. Improves C-037's 64/19. No n ≤ 30,000 breaks the explicit bound. The same kind of potential with the last 8 bits gave 384/115 again in an uncertified floating-point search, as did three other kinds of potential (THEOREMS.md Proposition 10, "What did not help"). Refereed 2026-12-03 (THEOREMS.md, Sixth review): correct, with an independent exact checker, `review/check_prop10.py`, which also tested 2.7 million real pairs.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-040 The chain densities
**Status:** Supported
**Domain:** Mathematical
**Related:** C-024, C-026, C-042, C-043, THEOREMS.md Proposition 11, AV-003

**Statement.** The chain contains 2^L − 1 for every L ≥ 1. The number of chain terms ≤ x is D·x + O((log x)²) and the number of odd ones is D_odd·x + O((log x)²), where D = 0.33725490219361495743356993362… and D_odd = 0.23333333333333333338754344195…, each known to more than 100 decimal places. In particular D ≠ 86/255, D_odd ≠ 7/30 and D_odd/D ≠ 119/172.

**Falsification conditions.** An error in Lemma 11.1, Lemma 11.2 or the recursion; `tools/chain_density.py` failing; a direct count of the chain disagreeing with the recursion.

**Current evidence.** Proved 2026-12-12 with a finite exact computation (THEOREMS.md Proposition 11). The recursion agrees with a direct run of the chain for L ≤ 23 in the script, and with a separate direct count in Rust (`taxed-rs/src/bin/chaincount.rs`) for L ≤ 40. A closed form, D = 1 − Σ Δ(i)/(2^(2^i) + 1) over the Fermat numbers, agrees with the interval; its proof was only sketched then. Computed then, not proved: D = 86/255 + 1/(2^32 − 1) + ε with ε about 2⁻¹²⁸, and D_odd = 7/30 + 1/(2^64 − 1) + a much smaller ε′. All of this was proved and explained on 2026-12-15, and D, D_odd and D_odd/D shown to be transcendental (C-042, C-043, Proposition 13). Refereed 2026-12-12 (THEOREMS.md, Seventh review): correct after repairs, with an independent exact checker, `review/check_prop11.py`.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-042 The series for the chain densities
**Status:** Supported
**Domain:** Mathematical
**Related:** C-024, C-026, C-040, C-043, THEOREMS.md Proposition 13, F-025

**Statement.** Let Δ(i) be the number of chain terms in (2^i − 1, 2^(i+1) − 1] and P(x) the sum of Δ(i) over the positions i of the 1 bits of x. Then D = Σ_{i≥0} e(i)/(2^(2^(i+1)) − 1) with e(i) = 1 − P(τ(i)), and D_odd = −1/6 + Σ_{i≥0} e_odd(i)/(2^(2^(i+1)) − 1), where e_odd(0) = 1, e_odd(L) = 0 for even L ≥ 2, and e_odd(L) = 1 + [t odd] − P_odd(t) for odd L, with t = τ(L) and P_odd defined like P but counting only odd chain terms. Equivalently D = 1 − Σ Δ(i)/(2^(2^i) + 1) and D_odd = 5/6 − Σ Δ_odd(i)/(2^(2^i) + 1). The near misses 86/255 = 1/3 + 1/255 and 7/30 = −1/6 + 1/3 + 1/15 are the first terms of these series.

**Falsification conditions.** An error in the proof of Proposition 13(a)–(c), or `tools/chain_series.py` failing.

**Current evidence.** Proved by hand 2026-12-15 (THEOREMS.md Proposition 13(a)–(c)); refereed the same day (tenth review, `review/check_prop13.py`). Checked against slips for L < 1,200 by `tools/chain_series.py`. e(i) looks periodic with period 8 up to i = 30, and is not: e(31) = −2.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-043 The chain densities are transcendental
**Status:** Supported
**Domain:** Mathematical
**Related:** C-040, C-042, THEOREMS.md Proposition 13

**Statement.** D, D_odd and D_odd/D are irrational, and in fact transcendental; more generally αD + βD_odd is transcendental for all algebraic α, β not both 0.

**Falsification conditions.** An error in the proof of Proposition 13(d) or (e), or a hypothesis of the cited theorem that is not met.

**Current evidence.** Proved 2026-12-15 (THEOREMS.md Proposition 13(d), (e)); refereed the same day (tenth review). Irrationality is proved by hand. Transcendence also uses the Transcendence Criterion of Duverney and Nishioka, Acta Arith. 110 (2003) 305–330.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-041 Commutativity is the only identity between bracketings
**Status:** Supported
**Domain:** Mathematical
**Related:** C-017, C-025, THEOREMS.md Proposition 12

**Statement.** For every n, labelled bracketings of x1, …, xn (variables in any order, each used once) that are not equivalent under swapping the two sides of a ⊕ give different functions on the positive integers. So there are exactly (2n − 3)!! different functions, one for each rooted binary tree with n labelled leaves: the associative-commutative spectrum of ⊕ is (2n − 3)!!.

**Falsification conditions.** Two non-equivalent labelled bracketings that agree on every input.

**Current evidence.** Proved 2026-12-12 by hand (THEOREMS.md Proposition 12(a)); the three bracketings of 1, 2, 3 total 8, 10 and 7. Checked against slips by `tools/spectrum.py`: the proof's inputs separate every pair for n ≤ 6 (451,608 pairs), and random inputs separate all (2n − 3)!! classes for n ≤ 8 (135,135 at n = 8). Refereed 2026-12-12 (ninth review). In substance Theorem 4.3.1 of Huang and Lehtonen (Discrete Math. 2023); see C-025.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-033 Size of S(n) follows the dearest ratio
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-015, C-027, C-031

**Statement.** The size of S(n) divided by n tends to λ − 2.

**Falsification conditions.** The number of holes of S(n) growing in proportion to n.

**Current evidence.** For n ≥ 9, S(n) lies between 2n − 1 and M(n), so size ≤ M(n) − 2n + 2, and size/n can tend to nothing above λ − 2 (proved). Equality holds exactly when the number of holes is small compared with n. Up to n = 30,000 no S(n) has more than 10 holes. size/n is 1.33483 at n = 30,000, against M(30000)/30000 − 2 = 1.33477.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-016 Dearest trees and the n = 88 exception
**Status:** Supported
**Domain:** Mathematical
**Related:** C-014, C-028, IMP-002, AV-002

**Statement.** For every n with 2 ≤ n ≤ 300 except n = 88, M(n) equals the maximum over i of M(i) ⊕ M(n − i). At n = 88 it is strictly larger.

**Falsification conditions.** A recomputation that finds a different set of exceptions in this range.

**Current evidence.** Computed with the author's code, first by a throwaway script and again on 2026-12-03 with `taxed.py exceptions` (F-008). Not independently checked. Extended to n = 1,000 in C-028.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-028 Dearest-tree exceptions recur
**Status:** Supported
**Domain:** Mathematical
**Related:** C-016, C-014, AV-011, F-008

**Statement.** For 2 ≤ n ≤ 1,000 the n where M(n) exceeds the maximum over i of M(i) ⊕ M(n − i) are exactly n = 88 and n = 583. In both cases the excess is exactly 1: M(88) = 283 against 282, and M(583) = 1931 against 1930.

**Falsification conditions.** A recomputation that finds a different set of exceptions, or different excesses, in this range.

**Current evidence.** Exhaustive computation to n = 1,000 with `taxed.py` and `taxed.py exceptions`, 2026-12-03. Author's code only (AV-002). The exceptions are rare and small so far, but they do recur, so the iterated lower bound behind C-014 is not exact (AV-011).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-035 Dearest-tree exceptions to n = 30,000
**Status:** Supported
**Domain:** Mathematical
**Related:** C-016, C-028, C-044, AV-002, F-016

**Statement.** For 2 ≤ n ≤ 30,000 there are 110 values of n where M(n) exceeds the maximum over i of M(i) ⊕ M(n − i). In 109 of them the excess is 1; at n = 19,664 it is 3 (M = 65,573 against 65,570).

**Falsification conditions.** A recomputation giving a different list or different excesses.

**Current evidence.** Exhaustive computation with `taxed-rs` (value-by-value algorithm), 2026-12-03, checked against brute force to n = 2,000, and against `review/recompute.c` (F-028, 2026-12-15) over the whole range, with no mismatch. The exceptions are spread evenly, 15 to 28 per 5,000 values of n. The list was produced by a throwaway check; `taxed.py exceptions` gives the same list but is slow at this size; `tools/dearest.py` takes 3 s (IMP-009). Extended to n = 100,000 and explained in C-044.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-044 How the dearest-tree exceptions arise
**Status:** Supported
**Domain:** Mathematical
**Related:** C-016, C-028, C-035, C-045, C-046, THEOREMS.md Proposition 14, AV-002, F-027

**Statement.** For 2 ≤ n ≤ 100,000 there are exactly 374 values of n where M(n) exceeds the maximum over i of M(i) ⊕ M(n − i). The excess is 1 in 370 of them, 2 at n = 98,262, and 3 at n = 19,664, 58,963 and 78,622. In every one, every way of writing M(n) = a ⊕ b with a in S(i), b in S(n − i) has one piece equal to 1 = M(1) or 3 = M(2), and the other equal to the maximum for the remaining ones less 1; except at n = 39,314 and n = 98,257, where the only way is 1 ⊕ (M(n − 1) − 2).

**Falsification conditions.** A recomputation that finds a different list, or another way of reaching M(n) at one of these n.

**Current evidence.** Exhaustive computation of S(n) to n = 100,000 with `taxed-rs`, 2026-12-15 (7.6 min; its first 30,000 rows are identical to `results.csv`), then all ways listed by `tools/dearest.py`; the list is `data/exceptions.csv`. Of the 374, 261 use only the piece 1 and a drop of 1, 31 only the piece 3, and 80 either. The total each move reaches, and a necessary condition for it to win, are proved for both pieces (Proposition 14(c), (d)). Refereed 2026-12-15 (twelfth review): list, excesses and ways confirmed with independent code (`review/check_prop14.py`), but starting from the `taxed-rs` output. The sets S(n) themselves were then recomputed for every n ≤ 100,000 by `review/recompute.c` (F-028, 2026-12-15), with a different method and carry count, with no mismatch (AV-002). The results for 30,000 < n ≤ 100,000 are not in the repository and take about 8 min to regenerate. Extends C-035.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-045 Every exception comes from a piece of 1 or 3
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-044, C-046, THEOREMS.md Proposition 14, AV-001

**Statement.** Whenever M(n) exceeds the maximum over i of M(i) ⊕ M(n − i), M(n) = 1 ⊕ w with w in S(n − 1), or M(n) = 3 ⊕ w with w in S(n − 2).

**Falsification conditions.** An exception whose small pieces are all larger than M(2) = 3.

**Current evidence.** True for all 374 exceptions up to n = 100,000 (C-044). No proof. The drop below the maximum is deliberately left out of the statement: it was always 1 up to n = 30,000, and then 2 at n = 39,314 (C-046).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-009 The chain is neither cheapest nor dearest
**Status:** Supported
**Domain:** Mathematical
**Related:** C-024

**Statement.** chain(n) is sometimes min S(n), sometimes max S(n), and usually neither.

**Falsification conditions.** The three examples below being wrong.

**Current evidence.** chain(4) = 7 = min; chain(8) = 20 = max; chain(13) = 31 with min 25 and max 37.

**Reversal conditions.** Refuted if the falsification condition fires.

### Taxed complexity

### C-029 Complexity is the inverse of the dearest total, give or take 1
**Status:** Supported
**Domain:** Mathematical
**Related:** C-030, C-014, C-027, F-015

**Statement.** Let cx(m) be the fewest 1s whose bracketing totals m (the taxed complexity), and inv_M(m) the least n with M(n) ≥ m. For every reachable m ≤ 1,999, cx(m) is inv_M(m) or inv_M(m) + 1. It is inv_M(m) + 1 for exactly 96 of those m, and these are the m that are holes of S(inv_M(m)).

**Falsification conditions.** A recomputation that gives a different count, or any m ≤ 1,999 needing inv_M(m) + 2 or more.

**Current evidence.** Exhaustive computation from `witnesses.csv` for n ≤ 1,000 with `complexity.py`, 2026-12-03. By Theorem 1 that data decides every m ≤ 1,999. inv_M(m) is always a lower bound, since n ones cannot total more than M(n).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-034 Complexity is the inverse of the dearest total
**Status:** Proposed
**Domain:** Mathematical
**Related:** C-029, C-030, C-031

**Statement.** cx(m) is inv_M(m) or inv_M(m) + 1 for every reachable m, and cx(m)/m tends to 1/λ.

**Falsification conditions.** An m needing inv_M(m) + 2 or more ones.

**Current evidence.** C-029 for m ≤ 1,999. The limit follows from the first part and Propositions 5 and 7 (λ is finite, C-036); 1/4 ≤ 1/λ ≤ 1/3.33490 = 0.29986.

**Reversal conditions.** Refuted if the falsification condition fires.

### Non-associativity

### C-017 Associative spectrum for n ≤ 9
**Status:** Supported
**Domain:** Mathematical
**Related:** C-001, C-025

**Statement.** For each n ≤ 9, the bracketings of x1 ⊕ … ⊕ xn give pairwise different functions, so the associative spectrum equals the Catalan numbers 1, 1, 2, 5, 14, 42, 132, 429, 1430.

**Falsification conditions.** Two bracketings with n ≤ 9 that agree on all inputs.

**Current evidence.** Computed 2026-12-02: all bracketings separated by their values on 300 random inputs. Differing values prove the functions differ. The script was not kept; see IMP-005. Rebuilt 2026-12-12 as `tools/spectrum.py`, which separates all bracketings for n ≤ 11, and superseded by a proof for every n (C-025, THEOREMS.md Proposition 12).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-025 Total non-associativity
**Status:** Supported
**Domain:** Mathematical
**Related:** C-017, C-041, THEOREMS.md Proposition 12

**Statement.** The associative spectrum of ⊕ equals the Catalan numbers for every n.

**Falsification conditions.** Two different bracketings, of any size, that give the same function.

**Current evidence.** Proved 2026-12-12 by hand (THEOREMS.md Proposition 12(b)), with no computed step: two different bracketings are separated by putting 1, 2, 3 on three variables, in the order of their indices, and distinct powers of 2 from 2⁴ up on the rest, and their values differ by exactly 1. Checked against slips by `tools/spectrum.py`: the proof's inputs separate every pair for n ≤ 8, and random inputs separate all bracketings for n ≤ 11. Refereed 2026-12-12 (ninth review, `review/check_prop12.py`). Not new in substance: for commutative operations with a neutral element this is Theorem 4.3.1 of Huang and Lehtonen, Discrete Math. 346 (2023) 113535, which applies directly to ⊕ on the non-negative integers; the project's part is the stand-in for 0 on the positive integers (Lemma 12.1).

**Reversal conditions.** Refuted if the falsification condition fires.

### Other bases

### C-010 Binary is the richest base
**Status:** Proposed
**Domain:** Empirical
**Related:** F-007, ROADMAP Phase 4

**Statement.** For sums of n ones the spread of S(n) is widest in base 2: base 3 has a narrow spread and base 10 has none up to n = 30. Made precise 2026-12-15: for every n ≥ 4, S(n) has more elements in base 2 than in any other base.

**Falsification conditions.** A base with wider spread than base 2 at comparable n, or base 10 showing spread at larger n (which would not refute the comparison but would change its reading).

**Current evidence.** Runs to n = 2,000 in bases 2 to 13 (2026-12-15, F-007). The number of totals divided by n, at n = 2,000, falls steadily: 1.328, 0.470, 0.164, 0.083 and 0.050 in bases 2 to 6, and 0.014 in base 10. Base 2 also has the most at every n from 4 to 20,000 against bases 3 to 6 (2026-12-16). Base 10 does have a spread, from n = 99 on (C-049); the first run, to n = 30 on 2026-11-30, was too short to show it. Since 2026-12-16 the figures for b ≥ 3 are explained: by Propositions 15 and 16 all totals lie between n + (n − 1)/(b − 1) − 1 and (b − 1)n/(b − 2), so at most about n/((b − 1)(b − 2)) values are possible, that is n/2, n/6, n/12 and n/20 in bases 3 to 6. What is missing for a proof is a lower bound on the number of totals in base 2.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-051 The dearest ratio in every base from 4 up
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 16, C-010, C-031, C-052, C-053, AV-004, F-032

**Statement.** In base b ≥ 3 every total of n ones is less than (b − 1)n/(b − 2). For b ≥ 4 this is the best possible: max S(n)/n tends to exactly (b − 1)/(b − 2).

**Falsification conditions.** A base b ≥ 3 and a total at or above the bound; an error in the proof.

**Current evidence.** Proved by hand 2026-12-16 (THEOREMS.md Proposition 16(a), (b)), refereed the same day (sixteenth review). The constructions are checked by `tools/base_dearest.py` in bases 4 to 12.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-052 In no base is the chain always the dearest
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 16, C-009, C-050, C-051, C-054

**Statement.** In every base b ≥ 2 there is an n with max S(n) > chain(n).

**Falsification conditions.** A base in which the chain is the dearest for every n; an error in the proof.

**Current evidence.** Proved 2026-12-16 (THEOREMS.md Proposition 16(c)): by hand for b ≥ 4, and by the computed examples n = 4 and n = 19 in bases 2 and 3. Refereed the same day (sixteenth review), which found a gap in the proof for b ≥ 4, since repaired.

**Reversal conditions.** Refuted if a falsification condition fires.

### C-053 In base 3 the dearest ratio is below 2
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Propositions 16 and 17, C-051, C-055

**Statement.** In base 3 the limit of max S(n)/n is strictly less than 2, the value the formula of C-051 would give.

**Falsification conditions.** Totals in base 3 with v/n tending to 2.

**Current evidence.** Proved 2026-12-16, computer-assisted (THEOREMS.md Proposition 17(a)): the limit is at most 81/41 < 1.97561. The computed part is one inequality for 3,321 pairs of residues mod 81, in whole numbers (`tools/base3_bound.py`). Refereed the same day (eighteenth review). First proposed the same day from totals to n = 20,000, whose waste was between 1.2% and 1.4% of n at the six values looked at.

**Reversal conditions.** Refuted if the falsification condition fires.

### C-055 Bounds on the dearest ratio in base 3
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 17, C-051, C-053, AV-003, AV-012, F-033

**Statement.** In base 3, 1.97357 < lim max S(n)/n < 1.97405.

**Falsification conditions.** A total v of n ones in base 3 with v/n > 17496/8863; an error in either certificate.

**Current evidence.** Upper bound 17496/8863 proved 2026-12-16 with a certificate of 2,187 numbers, checked exactly (Proposition 17(b)). Lower bound 118381/59983 from a stored bracketing (`data/certificate_base3_lower.txt`), found by the reviewer's own search; 118,381 is also the exact maximum for 59,983 ones in the author's run to n = 60,000. Both are checked by `tools/base3_bound.py`. Refereed the same day (eighteenth review).

**Reversal conditions.** Refuted if a falsification condition fires.

### C-054 The chain first fails just after b^b
**Status:** Proposed
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 16, C-050, C-052, AV-001

**Statement.** In base b the chain is the dearest bracketing until it has passed b^b, and first fails at most b ones later: if N is the number of ones at which the chain stands at b^b − 1, the first n with max S(n) > chain(n) satisfies N < n ≤ N + b.

**Falsification conditions.** A base in which the first failure is outside this range.

**Current evidence.** First failures at n = 4, 19, 177, 2,352 and 37,334 in bases 2 to 6, where N = 2, 16, 174, 2,348 and 37,330. The base 6 value was found after the rule was suggested by the others: the prediction was 37,335 and the first failure 37,334 (exhaustive run to n = 37,500, 2026-12-16). In base 7 it would be near n = 686,000. Five bases are little evidence (AV-001).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-047 The minimum in any base
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 15, C-004, C-010, C-048, C-049, AV-001, F-007, F-029

**Statement.** Count the carries in base b ≥ 3 instead of base 2. Then min S(n) = n + ⌊(n − 1)/(b − 1)⌋, which is the n-th positive integer not divisible by b, except for b² − b + 1 ≤ n ≤ b² − 1, where it is 1 more. For b = 2 the formula gives 2n − 1, which is C-004, whose exceptions are n = 3 and n = 7.

**Falsification conditions.** A base b ≥ 3 and an n where the minimum is anything else.

**Current evidence.** Found 2026-12-15 from bases 3, 5, 7, 8, 10, 12 and 27 (n ≤ 2,000), then tested unchanged on bases not used to find it, 4, 6, 9, 11, 13, 17 and 25 (n ≤ 3,000), and then on every base from 3 to 40 (n ≤ b² + 2,000; n ≤ 20,000 for 3, 5, 7 and 11). No failure. Then proved by hand for every b ≥ 3, the same day (THEOREMS.md Proposition 15(a), (b)), refereed the same day (fourteenth review). Also machine-checked in Lean for every b ≥ 3 (2026-12-16, F-031).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-048 The unreachable numbers in any base
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 15, C-005, C-047, AV-001, F-007, F-029

**Statement.** In base b ≥ 3 the positive integers that no bracketing of ones can reach are exactly b, 2b, 3b, …, b² and b² + 1: b + 1 numbers. Base 2 is different: its five are 2, 4, 5, 10 and 12 (C-005), where the pattern would give only 2, 4 and 5.

**Falsification conditions.** A base b ≥ 3 in which one of these is reached, or another number is not.

**Current evidence.** The same runs as C-047, over every number up to the largest n of each run. No failure. Then proved by hand for every b ≥ 3, the same day (THEOREMS.md Proposition 15(d)), refereed the same day (fourteenth review). Whether b is prime makes no difference. Also machine-checked in Lean for every b ≥ 3 (2026-12-16, F-031).

**Reversal conditions.** Refuted if the falsification condition fires.

### C-049 Bracketing first matters at b² − 1 ones
**Status:** Supported
**Domain:** Mathematical
**Related:** THEOREMS.md Proposition 15, C-047, C-048, AV-001, F-007, F-029

**Statement.** In base b ≥ 3, every bracketing of n ones gives the same total when n < b² − 1, and n = b² − 1 is the first n with more than one total. In base 2 the first is n = 4.

**Falsification conditions.** A base b ≥ 3 where the first n with two totals is not b² − 1.

**Current evidence.** The same runs as C-047. No failure. Then proved by hand for every b ≥ 3, the same day (THEOREMS.md Proposition 15(c)), refereed the same day (fourteenth review). Also machine-checked in Lean for every b ≥ 3 (2026-12-16, F-031).

**Reversal conditions.** Refuted if the falsification condition fires.

### The chain and the primes

### C-024 Chain constants
**Status:** Supported
**Domain:** Mathematical
**Related:** C-009, C-022, C-026, C-040, IMP-003, F-009

**Statement.** The chain has a density, about 0.3373 (so chain(n) grows like 2.965n), and the proportion of odd terms tends to a limit, about 0.692. The second may be 9/13.

**Falsification conditions.** Longer runs in which either quantity fails to settle, or settles away from the stated value. For 9/13: more digits that disagree with 0.692307….

**Current evidence.** `chain.py` to 10^9 (337,254,909 terms), 2026-12-03: density 0.3372549, odd fraction 0.6918605, both unchanged in the 7th digit from 10^7 to 10^9. The two approximate values stand. The 9/13 guess is ruled out: 9/13 = 0.692307… disagrees in the 4th digit. The exact values conjectured in C-026 (86/255 and 119/172) were refuted on 2026-12-12; the true values are given to more than 100 places in C-040, and both limits exist (proved there). Supported from 2026-12-12 for the two limits only: the aside "The second may be 9/13" in the Statement is refuted (the odd share is 0.6918604646…, not 9/13 = 0.6923076…), and is kept only because statements are not edited.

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

**Current evidence.** Web searches; arXiv 1807.04623 and 1003.2081 read and excluded. MathSciNet and zbMATH not searched. Etherington's work not yet read. The operation itself is still not found; but one result proved here about it, total non-associativity (Proposition 12), is a known general theorem about commutative operations with a neutral element (Huang and Lehtonen, Discrete Math. 2023; found by the ninth review, 2026-12-12). Searched again on 2026-12-15 for the operation in any base and for the results of Proposition 15: five more papers looked through, nothing found (THEOREMS.md, fourteenth review).

**Reversal conditions.** Withdrawn if prior art is found.

## Withdrawn / refuted claims

### C-050 In base 5 and above the chain is the dearest bracketing
**Status:** Refuted (2026-12-15)
**Domain:** Mathematical
**Related:** C-009, C-047, AV-001, F-007

**Statement.** In every base b ≥ 5, always adding one more 1 on the right gives the largest total: max S(n) = chain(n) for every n.

**Falsification conditions.** A base b ≥ 5 and an n with max S(n) > chain(n).

**Current evidence.** True for n ≤ 2,000 in bases 5, 7, 8, 10, 12 and 27, the first data seen.

**Refutation.** The same day, by a longer run: in base 5 it fails first at n = 2,352. The first failure moves out quickly with the base: n = 4, 19, 177 and 2,352 in bases 2, 3, 4 and 5 (confirmed by the fifteenth review's own code). None was found in base 7 or 11 up to n = 20,000, nor in the other bases from 6 to 40 in shorter runs, which after base 5 says little. Whether it fails in every base was open until 2026-12-16: it does (C-052).

### C-046 Two values of each S(n) determine the dearest totals
**Status:** Refuted (2026-12-15)
**Domain:** Mathematical
**Related:** C-044, C-045, THEOREMS.md Proposition 14, AV-001, F-027

**Statement.** M(n) can be computed exactly by a recursion that remembers, for each smaller size, only the maximum M and whether M − 1 is also a total (as found by the same recursion).

**Falsification conditions.** An n where this recursion gives less than M(n).

**Current evidence.** Exact for every n ≤ 30,000. Suggested by that data on 2026-12-15 and then tested on an exhaustive run to n = 100,000, with the prediction made before the run finished.

**Refutation.** The same day: it fails at n = 39,314 (M = 131,109, predicted 131,108) and at n = 98,257, and is right for every other n ≤ 100,000. In both cases the maximum for n − 1 is 1 above a multiple of 16, as Proposition 14(c) requires for a drop of 2, and the best move drops by 2. Using the true answer to "is M − 1 a total?" instead of the recursion's own fails at the same two n (twelfth review). Remembering the values down to M − 2 reproduces every M(n) to 100,000 (`topk`), but Proposition 14(c) allows any drop in principle, so this is not claimed for all n.

### C-026 Exact chain constants
**Status:** Refuted (2026-12-12)
**Domain:** Mathematical
**Related:** C-024, C-040, C-042, F-009, AV-001

**Statement.** The number of chain terms up to x is 86x/255 + O(log x), and the number of odd chain terms up to x is 7x/30 + O(log x). So the chain has density exactly 86/255 = 0.337254…, chain(n) grows like (255/86)n = 2.9651…n, and the proportion of odd terms tends to exactly 119/172 = 0.691860….

**Falsification conditions.** The differences (terms − 86x/255) or (odd terms − 7x/30) growing faster than a constant times log x in a longer run, or a proof of different limits.

**Current evidence.** `chain.py` to 10^9, 2026-12-03, and a check of the differences at checkpoints up to 10^8: both stay below 10 throughout, while x grows by a factor of 10^5. The denominator 255 = 2^8 − 1 suggests a cycle in the low 8 binary digits, which would give a proof (ROADMAP Phase 3, "Explain the two chain constants"). Pattern only, so Proposed (AV-001).

**Refutation.** Proved false, 2026-12-12 (THEOREMS.md Proposition 11): the chain repeats itself, shifted by 2^L, above each 2^L − 1, which gives an exact recursion for the counts. The density is D = 0.33725490219361…, larger than 86/255 by 2.328… × 10⁻¹⁰ (about 2⁻³²), and the odd density is larger than 7/30 by 5.42… × 10⁻²⁰ (about 2⁻⁶⁴); so terms − 86x/255 grows in proportion to x. It stays near 10 up to x = 2^32 and becomes clear only from about 2^36, which is why the runs to 10^9 matched to eight decimal places; a direct count shows it reaching 270 at x = 2^40. Why it came so close (computed, not proved): D = 86/255 + 1/(2^32 − 1) + ε with ε about 2⁻¹²⁸, so in binary D is the 8-digit repeating pattern of 86/255 with one extra 1 in every 32 digits; and D_odd = 7/30 + 1/(2^64 − 1) + ε′ with ε′ much smaller. Proved and explained 2026-12-15 (C-042, Proposition 13): 86/255 and 7/30 are the sums of the first terms of rapidly converging series. Replaced by C-040.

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

### C-013 Holes only near the top
**Status:** Refuted (2026-12-03)
**Domain:** Mathematical
**Related:** C-006, C-015, C-027

**Statement.** Every hole of S(n) lies within 5 of max S(n).

**Falsification conditions.** An n with a hole more than 5 below max S(n).

**Current evidence.** Refuted by the n = 1,000 run, 2026-12-03: S(313) has max 1034 and a hole at 1028, 6 below the maximum; S(621) has a hole 7 below. True for n ≤ 300. Only the constant failed, so as the reversal conditions say, the claim is restated without it as C-027.

### C-014 Growth of the dearest total
**Status:** Refuted (2026-12-03)
**Domain:** Mathematical
**Related:** C-007, C-016, C-031, AV-011

**Statement.** max S(n) / n tends to 10/3.

**Falsification conditions.** Exact values of max S(n) whose ratio to n settles away from 10/3, or a proof of a different limit, or of no limit.

**Current evidence.** Exact values to n = 1,000 (2026-12-03): the ratio rises slowly, 3.29 at n = 300, 3.306 at 500, 3.316 at 700, 3.319 at 1,000, and lies between 3.315 and 3.322 for 901 ≤ n ≤ 1,000. Consistent with 10/3 = 3.3333… but not yet close. Iterating M(i) ⊕ M(n − i) beyond the computed range gives a lower bound with ratio 3.3339 at n = 10,000 and 3.3344 at n = 20,000. This is lower-bound evidence only, and the last figure is already above 10/3 = 3.3333…, so the limit, if it exists, may be slightly larger.

**Refutation.** Proved false, 2026-12-03 (THEOREMS.md Proposition 5 and Corollary 6): M is superadditive, so the limit is the supremum of M(n)/n, and an explicit bracketing of 6,800 ones totals 22,667 > 10 × 6,800 / 3. The lower bound quoted above (3.3339 at n = 10,000) already implied this, because lower bounds come from real bracketings; the connection was not seen until the n = 30,000 run. Replaced by C-031 and C-032.

### C-015 Size of S(n)
**Status:** Refuted (2026-12-03)
**Domain:** Mathematical
**Related:** C-008, C-013, C-014, C-027, C-033

**Statement.** The size of S(n) is asymptotic to 4n/3.

**Falsification conditions.** Failure of C-013 or C-014, or sizes that diverge from 4n/3.

**Current evidence.** Size divided by n: 1.297 at n = 300, 1.310 at 500, 1.319 at 700, 1.321 at 1,000, against 4/3 = 1.3333…; rising slowly, like C-014. C-013 has failed, but only in its constant. The argument needs only that the number of holes stays small compared with n, and no S(n) with n ≤ 1,000 has more than 5. So C-027 can replace C-013 in the derivation, and this claim stands.

**Refutation.** 2026-12-03: one of its falsification conditions, failure of C-014, has fired. The data agree: size/n is 1.33320 at n = 5,000 and 1.33483 at n = 30,000, above 4/3 and rising. Replaced by C-033.

### C-030 Complexity grows like 3m/10
**Status:** Refuted (2026-12-03)
**Domain:** Mathematical
**Related:** C-029, C-014, C-034

**Statement.** cx(m) is inv_M(m) or inv_M(m) + 1 for every reachable m, and cx(m)/m tends to 3/10.

**Falsification conditions.** An m needing inv_M(m) + 2 or more ones; or failure of C-014, of which the limit 3/10 is the reciprocal.

**Current evidence.** C-029 for m ≤ 1,999. cx(m)/m is 0.330 at m = 100, 0.304 at 1,000 and 0.3026 at 1,900. The first part would follow if every hole of S(n) lies in S(n + 1). Not the same sequence as integer complexity, and the sequence was not checked against the OEIS (searches by hand only).

**Refutation.** 2026-12-03: its falsification condition "failure of C-014" has fired, so the limit cannot be 3/10. The first half of the statement is untouched and carried into C-034.
