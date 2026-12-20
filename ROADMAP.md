# Taxed Arithmetic — ROADMAP

> **Status:** Active
> **Provenance:** Shane Hartley with Claude; invented in conversation 2026-11-30; extended 2026-12-02; restructured 2026-12-03 when the claims register moved to CLAIMS.md (D-010)
> **Last reviewed:** 2026-12-20
> **Why this status:** Phase 1 complete and Phase 0 nearly so; Phase 2 has its main result (3.3352798 ≤ λ < 3.33914) and its remaining questions are hard; Phase 3 has its two hardest items proved; Phase 4 is under way with the other bases (D-016); the short note and the calculator of Phase 5 are done

## 1. What it is

Taxed addition on the positive integers:

    a ⊕ b = a + b + (number of carries when adding a and b in binary)

It is commutative but not associative, so "the sum of n ones" is a set S(n) of values, one per bracketing. By Kummer's theorem the tax equals the power of 2 dividing C(a+b, a).

The tax is added to the value, so tax already paid changes later tax. If the tax were kept in a separate ledger, every bracketing of n ones would pay the same total: n minus the number of 1 bits in n. All the interesting behaviour comes from this compounding.

## 2. Where we are

The register of claims, with status, evidence and falsification conditions, is in [CLAIMS.md](CLAIMS.md). It was kept in this section until 2026-12-03 (D-010); the IDs are unchanged. Proofs are in [THEOREMS.md](THEOREMS.md), tool features in [FEATURES.md](FEATURES.md).

In brief, as of 2026-12-16 (55 claims: 36 Supported, 9 Proposed, 10 Refuted):

- **Proved, sums of ones:** the minimum (C-004), the bottom window (C-012), the five unreachables (C-005).
- **Proved, every base b ≥ 3:** the minimum, the unreachable numbers and the first n with two totals (C-047 to C-049, Proposition 15).
- **Proved, the dearest totals in other bases:** the ratio tends to exactly (b − 1)/(b − 2) for b ≥ 4, and no base has the chain always dearest (C-051, C-052, Proposition 16); in base 3 it lies between 1.97357 and 1.97405 (C-055, Proposition 17).
- **Proved, the dearest totals:** the ratio M(n)/n has a limit λ (C-031), with 3.3352798 ≤ λ ≤ 384/115 = 3.33913… (C-036 to C-039); how a dearest tree can avoid the two maxima (Proposition 14).
- **Proved, the chain:** its densities, to more than 100 places and as series (C-024, C-040, C-042), and that they are transcendental (C-043).
- **Proved, structure:** commutativity is the only identity between bracketings (C-025, C-041); in substance a known theorem.
- **Established by computation:** every S(n) to n = 100,000, by two independent programs (F-016, F-028); the 374 dearest-tree exceptions there (C-044).
- **Open conjectures:** holes within a bounded distance of the top (C-027); λ about 3.335 (C-032); size of S(n) about (λ − 2)n (C-033); complexity the inverse of the dearest total (C-034); every exception uses a piece of 1 or 3 (C-045); binary is the richest base (C-010); the chain first fails just after b^b (C-054); primes behave as chance predicts (C-022, C-023).
- **Refuted:** C-006, C-007, C-008, C-013, C-014, C-015, C-026, C-030, C-046, C-050.

| Phase | State | Left to do |
|---|---|---|
| 0 Foundations | Nearly done | Test suite (F-010); reading and OEIS comparisons by hand |
| 1 First theorems | Complete | — |
| 2 The hard sequence | Main result done | Narrowing λ, C-027, C-045, tree shapes, bracketings per value |
| 3 Structure | Hardest items done | Other number sets, more prime tests, π, size of the non-associativity, compounding, other generators |
| 4 Variations | Started | Review of Section 6.2 of the note, then the other variations |
| 5 Uses and write-up | Note and calculator done | A human reader, OEIS submissions, publishing the calculator, hardware and floating-point comparisons |

## 3. Phases

### Phase 0 — Foundations
**Status:** In progress; only F-010 and reading by hand are left
**Features delivered:** F-001, F-002, F-003, F-016, F-021, F-026, F-028; F-010 in progress

Goal: a base that later work can trust.

- **Tool, extension to n = 300 and witnesses: done 2026-12-02.** Three of the five conjectures re-checked were wrong as first stated (C-006, C-007, C-008) and one needed an exception (C-004).
- **Repository and checks: done 2026-12-03.** Code, data and documents are in the repository (MIT for code, CC BY 4.0 for documents and data, D-011), and `tools/run_checks.py` runs every checker with the value each must print (F-021). A formal test suite is still to do (IMP-005).
- **Novelty check, OEIS: done (C-011).** None of the max, chain or size sequences is in the OEIS as of 2026-12-02. The min sequence 2n − 1 is the odd numbers and tells us nothing.
- **Novelty check, literature: done as far as web search allows, 2026-12-02 (C-018).** No source found that defines a + b + carries or studies its bracketings. Not searched: MathSciNet and zbMATH, which need a subscription. What was read:
  - Hein and Huang, "Variations of the Catalan numbers from some nonassociative binary operations" (arXiv 1807.04623). Different operations (linear ones of the form xf + yg), distinct variables, no carries. Not prior art.
  - "A Noncommutative Version of the Natural Numbers" (arXiv 1003.2081). The free structure on one generator under the medial law (w⊕x)⊕(y⊕z) = (w⊕y)⊕(x⊕z), which is not commutative. Taxed addition is commutative and fails the medial law ((1⊕1)⊕(2⊕2) = 11 but (1⊕2)⊕(1⊕2) = 8), so S(n) is not an image of that structure. An earlier note here said it was; that was wrong.
  - Cera, "Integrality of multinomial Catalan numbers" (J. Integer Sequences 26, 2023) and "Multinomial Catalan Numbers and Lucas Analogues" (arXiv 2410.04857). They state a generalised Kummer rule: the total number of carries in a sum of several integers is independent of order and bracketing. This is the published form of the "ledger" fact in section 1.
  - Csákány and Waldhauser, "Associative spectra of binary operations" (arXiv 1102.2124). The standard framework: the associative spectrum of an operation counts the distinct functions given by bracketings of x1 … xn. This is the right vocabulary for a write-up (see C-017).
  - Still to read, same family as our S(n): Etherington's work on commutative non-associative arithmetic, surveyed in "Commutative nonassociative number theory" (Proc. Edinburgh Math. Soc.). S(n) is an image of the free commutative structure on one generator, whose elements of size n are counted by the Wedderburn–Etherington numbers.
  - OEIS A010062 and A233271, and Stolarsky, "The sum of a digitaddition series" (1976): digit-addition sequences in the same family as the chain, which obeys a(n+1) = a(n) + 1 + (trailing 1 bits of a(n)).
  - If this turns out to exist under another name, adopt its name and results and continue from there.

Exit: tool and data in a repository; novelty question answered either way.

### Phase 1 — The first theorems
**Status:** Complete (2026-12-02), C-013 carried into Phase 2
**Features delivered:** F-004, F-006

Goal: turn the easiest conjectures into proofs.

1. **C-012, C-004 and C-005: proved 2026-12-02.** See `THEOREMS.md`. The window induction needed only four cases, organised by how far 2n + j sits above a power of two.
2. **Review: first pass done 2026-12-02.** A separate agent refereed `THEOREMS.md` and re-derived the computations with its own code. No fatal errors; ten issues, all repaired. A pass by a different model or a person is still worth having.
3. **Holes near the top.** C-013 (every hole within 5 of the maximum) was refuted at n = 1,000 and replaced by C-027 (within some fixed distance). Still open, and moved to Phase 2. Idea: look for a local move on bracketings that changes the total by exactly 1.

Exit: at least C-004 proved and written up. Met 2026-12-02.

### Phase 2 — The hard sequence
**Status:** In progress (started 2026-12-03); main result done, the rest left open while Phase 4 starts (D-016)
**Features delivered:** F-008, F-015, F-017, F-018, F-019, F-020, F-027

Goal: understand the dearest bracketing.

- Extract the shapes of the dearest trees and look for a pattern (balanced, Fibonacci-like, or something else).
- ~~Prove or refute the constant 10/3 in C-014~~: refuted 2026-12-03 (THEOREMS.md Corollary 6). New goal: is the limit λ finite, and what is it (C-032)? Finite: λ ≤ 4, proved 2026-12-03 (Proposition 7, C-036). So 3.33490 ≤ λ ≤ 4; then λ ≤ 64/19 = 3.36842… by a computer-assisted potential argument (Proposition 8, C-037). Then λ ≥ 3.3352798 by an explicit bracketing of 298,679 ones, doubled 100 times (Corollary 9, C-038). Then λ ≤ 384/115 = 3.33913… by a sharper potential that also knows whether a number is small (Proposition 10, C-039). Narrowing the remaining gap, now 3.3352798 ≤ λ ≤ 384/115 < 3.33914, is the open problem; the lower bound looks close to the truth, so the upper bound is the loose side. Potentials that see a fixed, finite part of a number's high bits seem to stop at 384/115 (THEOREMS.md Proposition 10, "What did not help"), so the next step needs a new kind of argument. Explain the irregular jumps (for example 64 to 70 at n = 22 to 23).
- Work out what is special about n = 88 in C-016, and whether such exceptions recur beyond n = 300. They do: n = 583 is the only other one up to 1,000, again with excess 1 (C-028), and there are 110 up to 30,000, one with excess 3 (C-035). Explained 2026-12-15 (Proposition 14, C-044): all 374 up to n = 100,000 add 1 or 3 to a number just below a multiple of a large power of 2.
- Count how many bracketings give each value, not only which values occur. The distribution across the Catalan-many trees may be cleaner than the extremes.
- **Status 2026-12-15.** Done: 10/3 refuted; λ bounded to 3.3352798 ≤ λ < 3.33914; the dearest-tree exceptions explained, 374 of them up to n = 100,000. Open: narrowing λ further (needs a new idea); why the small piece in an exception is always 1 or 3 (C-045; the mechanism is explained, Proposition 14); the shapes of the dearest trees beyond "split in half"; the count of bracketings per value; holes near the top (C-027).

Exit: a formula, a recurrence or a clear statement of why there is none.

### Phase 3 — Structure
**Status:** In progress: total non-associativity and the chain constants proved, first looks at primes and complexity done
**Features delivered:** F-005, F-009, F-015, F-022, F-024, F-025; F-011 and F-013 not started

Goal: understand ⊕ as an algebraic object, beyond sums of ones.

- **Taxed complexity.** For each integer m, the fewest 1s needed to build it. This is the analogue of integer complexity and gives a new integer sequence. First look done 2026-12-03 (`complexity.py`, C-029, C-030): it is the inverse of the dearest total M(n), plus 1 when m falls in a hole, so it brings little new beyond Phase 2. Not yet searched in the OEIS.
- **Compounding.** How much more than the ledger tax does compounding force, and for which n is the gap largest?
- **Measuring non-associativity.** How large can (a⊕b)⊕c − a⊕(b⊕c) be, and when is it zero?
- **Total non-associativity.** ~~Prove that the associative spectrum of ⊕ is the Catalan sequence for every n (C-017 covers n ≤ 9).~~ Proved 2026-12-12 (THEOREMS.md Proposition 12, C-025), together with the commutative version: non-equivalent labelled bracketings give different functions (C-041).
- **Primes among the values.** Added 2026-12-02. All testable from `results.csv` and `witnesses.csv`:
  - Are primes cheaper or dearer to build from 1s than their neighbours? Compare the taxed complexity of primes and composites of similar size.
  - Does the chain 1, 3, 6, 7, 11, 14, 15, … hit primes more or less often than a random sequence of the same density would? First look done (C-022): no, once parity is allowed for.
  - Does a ⊕ b land on primes more or less often than a + b does? First look done (C-023): no.
  - **Prime distribution.** Added 2026-12-02. Remaining tests: primes in residue classes mod 3, 4, 8 and 16 along the chain, since tax depends on low binary digits and a bias mod 8 would not show up in a parity check; gaps between consecutive primes on the chain; and the count of primes in S(n), expected to be dull because S(n) is nearly a full interval.
  - Explain the two chain constants in C-024. Done 2026-12-12 (Proposition 11, C-040), but not by a finite cycle on the low bits: the chain is self-similar above each 2^L − 1, which gives an exact recursion for the counts. C-026's exact values were refuted; computed, D = 86/255 + 1/(2^32 − 1) + (about 2⁻¹²⁸). Both questions this left open, whether D is rational and why that pattern appears, were answered 2026-12-15 (Proposition 13, C-042, C-043): the fractions are the first terms of rapidly converging series, and D and D_odd are transcendental.
  - Two of the five unreachables (2 and 5) are prime. Presumed chance; note it and move on unless the base-p versions show a pattern.
- **Other number sets.** Added 2026-12-02. Run the same three tests as for primes (cost to build from 1s, hit rate of the chain, hit rate of a ⊕ b against a + b) on each of these, and report them side by side with the primes so that anything unusual stands out against a baseline:
  - Squares and cubes, and perfect powers generally.
  - Triangular numbers. These are sums 1 + 2 + … + k, so also compute the taxed version 1 ⊕ 2 ⊕ … ⊕ k over all bracketings and compare.
  - Fibonacci numbers. Also the taxed Fibonacci sequence F(n) = F(n − 1) ⊕ F(n − 2), which is well defined because each step is a single ⊕.
  - Powers of 2 and their neighbours 2^k ± 1. Expected to be special, since the proofs in `THEOREMS.md` already treat them as separate cases.
  - Factorials, as a fast-growing control.
  - Numbers defined by their binary digits: binary palindromes, numbers with exactly two 1 bits, and numbers with an even number of 1 bits. Tax depends only on binary digits, so these are the sets most likely to show real structure.
  - Closure questions: is the taxed sum of two squares ever a square, and how often compared with ordinary addition? Same for cubes and triangular numbers.
  - Caution: with this many sets and tests, some will look significant by chance. Treat any apparent effect as a lead to be re-tested on larger n, not as a finding.
- **Pi and other real constants.** Added 2026-12-02. Taxed addition is defined on whole numbers, so the first job is deciding what the question means. Adding two numbers with endless binary expansions usually produces endlessly many carries, so the total tax is infinite and the useful quantity is the tax rate: carries per binary digit, taken over the first N digits as N grows.
  - Tax rate of π ⊕ π. By the doubling rule (C-019) the carries are exactly the 1 bits of π, so the rate is the proportion of 1s in binary π. It is conjectured to be 1/2 but this is unproved; it is part of the open question of whether π is normal. So this test can only illustrate, not settle.
  - Tax rate of π ⊕ e, π ⊕ √2 and similar pairs. For two unrelated random digit streams the carry rate is 1/2. A different rate would mean the digits of the two constants are related.
  - Tax rate for rational numbers such as 1/3 ⊕ 1/7, whose binary digits repeat, as a control where the answer can be worked out exactly.
  - Integer versions: the chain or the sets S(n) started from the first N binary digits of π read as a whole number, and the taxed sum of the terms of a series for π scaled to integers.
  - Expectation: π will behave like random digits, as it does in every other digit test. The value of the exercise is the definition of tax rate for real numbers, which extends the system beyond integers.
- **Other generators.** Start from a set other than {1}, or ask which sets generate all sufficiently large integers.

### Phase 4 — Variations
**Status:** In progress (started 2026-12-15, D-016)
**Features delivered:** F-007, F-029; F-014 not started

Each of these changes one rule. They waited for Phase 1, so that there is something to compare against. The prime family comes first.

- **The prime family.** Added 2026-12-02. For each prime p define a ⊕_p b = a + b + (carries in base p), so the tax is the power of p dividing C(a+b, a). Run the whole programme for p = 3, 5, 7: minimum, unreachables, bottom window, dearest growth. Look for statements that hold for every prime with p as a parameter, for example a minimum of the form (constant depending on p) × n.
- **Other bases.** Extended 2026-12-02. Everything proved so far is for base 2; bases 3 and 10 were only glanced at for n ≤ 30 (C-010). Run the programme in three kinds of base and compare:
  - Prime powers: 4, 8, 9, 27. A carry in base 8 is exactly a binary carry out of every third column, so the base-8 tax counts a subset of the base-2 carries and can never exceed the base-2 tax. The same holds for 27 against 3. Question: is base 8 just a thinned-out base 2, or does it behave differently?
  - Composite bases with two different prime factors: 6, 10, 12. Here the Kummer link to binomial coefficients fails, so these test whether the interesting behaviour needs it.
  - Large prime bases such as 11 and 13, as the control for the question below.
  - Question: base 10 looked tame. Is that because it is composite, or just because it is large, so that carries are rare when adding small numbers? Comparing 10 and 12 against 11 and 13 separates the two explanations.
  - For each base record: the minimum, the unreachables, whether a bottom window exists, the spread, and the growth of the dearest total.
- Other tax rates: k per carry, or tax equal to the longest carry chain, which is closer to real adder delay.
- Taxed multiplication, built from ⊕ or from carries in long multiplication.
- **Taxed primes.** Added 2026-12-02. Once a taxed multiplication exists: which numbers cannot be written as a taxed product of smaller ones? Are there infinitely many, how dense are they, and do they overlap the ordinary primes? Multiplication will probably be set-valued, like sums of 1s, so the definition needs care.
- Borrow tax on subtraction, and whether ⊕ then has anything like an inverse.
- **Negative numbers.** Added 2026-12-02. No definition chosen yet. Candidates to compare:
  - Borrow tax: treat a ⊕ (−b) as the subtraction a − b and charge for each borrow. Simple, and matches pencil-and-paper subtraction.
  - Two's complement: store negatives the way computers do and count carries in a fixed width. The tax then depends on the width chosen, which is a drawback.
  - Sign and size: apply the existing rule to the sizes and attach the sign afterwards. Easy, but ignores cancellation.
  - Tests for any candidate: does a ⊕ (−a) give 0, is 0 still an identity, does commutativity survive, and does it agree with the existing rule on positive numbers?
- **All fractions and irrational numbers.** Added 2026-12-02. The flat tax of 1 per carry cannot be extended naturally: 1/3 ⊕ 1/3 carries in infinitely many columns, so any finite answer would be an arbitrary choice. Two honest routes, to be treated as new systems alongside the integer one:
  - Tax rate: carries per binary digit. Gives every pair of real numbers a rate between 0 and 1, but a rate is not a sum. See the pi item in Phase 3.
  - Proportional tax: a carry out of a column costs a fixed fraction of that column's value, so carries far to the right of the binary point cost almost nothing and the total always converges. This gives a true taxed sum for every pair of positive real numbers, and doubling both inputs doubles the answer. It is a different operation from the flat tax even on whole numbers, so the whole programme (minimum, unreachables, spread) would need rerunning for it.
  - Known wrinkle for both: numbers like 1/2 have two binary forms, 0.1 and 0.0111…, which can give different carries. A convention is needed.

### Phase 5 — Uses and write-up
**Status:** In progress
**Features delivered:** F-023 (the short note); F-012 (the calculator, 2026-12-20)

- Test the cost-model reading: does the cheapest bracketing say anything true about the cheapest order in which to add numbers in hardware?
- Compare with floating-point summation order as another commutative, non-associative system.
- ~~**Calculator.**~~ Done 2026-12-20: a static site in `docs/`, a front page and the calculator (F-012, D-017). Public since 2026-12-20 at https://darian-frey.github.io/taxed-arithmetic/. Open: whether the note links to it. As planned: Added 2026-12-02. An interactive tool for trying the system by hand. It does not depend on any open question, so it can be built at any time.
  - Core: enter a and b, get a ⊕ b, with the binary column working shown and each carry marked, as in the worked examples.
  - Expressions with brackets, such as (1 ⊕ 2) ⊕ 3 against 1 ⊕ (2 ⊕ 3), evaluated step by step.
  - Sums of n ones: list every reachable total for a chosen n, and show a bracketing that produces a chosen total.
  - Reverse lookup: for a target number, the fewest 1s that build it, or a message that it is one of the five unreachables.
  - Later, as the variations land: a base selector, the proportional-tax mode, negatives, and the tax rate for fractions.
  - Platform undecided. A single web page would make it easy to share alongside the write-up.
- Submit any new sequences to the OEIS.
- ~~Write a short note: definition, the theorems from Phase 1, the open problems from Phases 2 and 3.~~ Done 2026-12-12: `note/taxed.pdf` (F-023), covering everything proved.

## 4. Risks

The canonical list of failure modes is [ATTACK_VECTORS.md](ATTACK_VECTORS.md). The table below is the planning view.

| Risk | Response |
|---|---|
| Already known under another name | OEIS and web literature checks are clean (C-011, C-018). Residual risk: subscription databases and unindexed older papers |
| Patterns for n ≤ 300 fail later | This already happened once at n ≤ 40. Treat every unproved claim as provisional |
| The max sequence has no closed form | Accept bounds and an asymptotic constant |
| Variations multiply faster than results | Phase 1 has exited. Take Phase 4 one variation at a time, prime bases first (D-016) |

## 5. Next three actions

Updated 2026-12-16.

1. **More proofs in Lean, if wanted.** All of Proposition 15 is done (F-031). Candidates: Theorem 2 with Corollaries 3 and 4, the base 2 counterpart, whose base cases are computed; Proposition 14; λ ≤ 4 (Proposition 7). Left out for now: the computer-assisted bounds on λ, and the transcendence result (Proposition 13(e)), which rests on a published theorem.
2. **Review Section 6.2 of the note** (Proposition 17).
3. **By hand, by the author.** Decide whether the note links to the site (a change to the note, so a review after it); put `note/taxed.pdf` in front of a person for review (AV-004; all eighteen reviews so far are by Claude models); read Etherington on commutative non-associative arithmetic; compare OEIS A010062 and A233271 with the chain; submit the max, chain and size sequences to the OEIS (automated searches and submissions are blocked).

After these: other Phase 4 variations, or the rest of Phase 3; ask first (D-016).

Left open in Phase 2: narrowing λ, which needs a new kind of argument (THEOREMS.md Proposition 10, "What did not help"); a proof of C-045; holes near the top (C-027); the shapes of the dearest trees; the count of bracketings per value.

Finished actions, newest first:

- 2026-12-20: the calculator, a static web site in `docs/` with a front page (F-012, D-017); checked against `taxed.py` by `tools/calculator_check.py`; public at https://darian-frey.github.io/taxed-arithmetic/.

- 2026-12-16: base 3: the limit is below 2, between 1.97357 and 1.97405 (Proposition 17, C-053, C-055; eighteenth review).
- 2026-12-16: the dearest totals in other bases: the limit is exactly (b − 1)/(b − 2) for b ≥ 4, and the chain fails in every base (Proposition 16, C-051, C-052; sixteenth review), and in the note as Section 6.1 (seventeenth review).
- 2026-12-16: the rest of Proposition 15 machine-checked in Lean (F-031).
- 2026-12-16: Lean trial: Lemma 15.1, Proposition 15(a) and Theorem 1 machine-checked (F-031).
- 2026-12-15: Proposition 15 added to the note as Section 6 and refereed (fifteenth review).
- 2026-12-15: the minimum, the unreachables and the first split proved for every base b ≥ 3 (Proposition 15; fourteenth review).
- 2026-12-15: a tool for any base (F-007), and rules for the minimum, the unreachables and the first split that hold in every base from 3 to 40 (C-047 to C-049, F-029).
- 2026-12-15: every S(n) to n = 100,000 recomputed independently, no mismatch (F-028, AV-002).
- 2026-12-15: why the dearest-tree exceptions occur (Proposition 14, C-044; twelfth and thirteenth reviews).
- 2026-12-15: a mechanical check of quoted bounds (F-026, IMP-011).
- 2026-12-15: the chain's near misses explained, and D shown to be transcendental (Proposition 13, C-042, C-043; tenth review).
- 2026-12-12: total non-associativity (Proposition 12, C-025, C-041); the ninth review found it is in substance known (Huang and Lehtonen 2023, Theorem 4.3.1).
- 2026-12-12: the short note written (F-023) and refereed (eighth review).
- 2026-12-12: the chain constants of C-026 refuted (Proposition 11, C-040; seventh review).
