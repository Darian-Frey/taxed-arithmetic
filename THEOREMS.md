# Taxed Arithmetic — THEOREMS

> **Status:** Active
> **Provenance:** Proofs written 2026-12-02; constructions machine-checked by `check_window.py`; revised the same day after an adversarial review
> **Last reviewed:** 2026-12-03
> **Why this status:** Two theorems, two propositions and three corollaries proved, with the base cases 9 ≤ n ≤ 64 and the sets S(1) to S(8) by computation; Theorems 1–2 and Corollaries 3–4 reviewed adversarially on 2026-12-02, Proposition 5 and Corollary 6, and Proposition 7, on 2026-12-03; no outside review

## Definitions

- a ⊕ b = a + b + c(a, b), where c(a, b) is the number of carries when a and b are added in binary.
- S(n) is the set of values obtained by bracketing n ones under ⊕. So S(1) = {1}, and v is in S(n) exactly when v = a ⊕ b with a in S(i), b in S(n − i) for some 1 ≤ i < n.
- An integer is *reachable* if it lies in S(n) for some n, and *unreachable* otherwise.
- W(n) is the window of seven integers 2n − 1, 2n, …, 2n + 5. A number x is in W(m) exactly when x = 2m + d with −1 ≤ d ≤ 5; d is called the offset.

Three facts about carries are used throughout:

- **F1.** If a and b have no 1 bit in the same position, c(a, b) = 0.
- **F2.** If a and b are both odd, c(a, b) ≥ 1, because the units column carries.
- **F3.** c(a, b) = s(a) + s(b) − s(a + b), where s(x) is the number of 1 bits of x. Proof: count 1s column by column. Each column takes in its two digits and any carry in, and puts out a sum digit and any carry out, worth 2 of its own units. Summing over all columns, s(a) + s(b) + C = s(a + b) + 2C, where C is the number of carries, so C = s(a) + s(b) − s(a + b). In particular s(a + b) ≤ s(a) + s(b).

## Theorem 1 (C-004, lower bound)

Every element of S(n) is at least 2n − 1, for every n ≥ 1.

**Proof.** Strong induction on n. S(1) = {1} and 1 = 2·1 − 1. For n ≥ 2 take v = a ⊕ b with a in S(i), b in S(k), i + k = n. By induction a ≥ 2i − 1 and b ≥ 2k − 1, so a + b ≥ 2n − 2.

- If a + b ≥ 2n − 1, then v ≥ a + b ≥ 2n − 1, since c(a, b) ≥ 0.
- If a + b = 2n − 2, then a = 2i − 1 and b = 2k − 1 are both odd, so by F2 c(a, b) ≥ 1 and v ≥ 2n − 1. ∎

## Theorem 2 (C-012, the bottom window)

For every n ≥ 9, S(n) contains all of W(n).

**Proof.** Strong induction on n. The 56 base cases 9 ≤ n ≤ 64 are verified by direct computation of S(n); this part of the proof is by machine. Let n > 64 and assume W(m) ⊆ S(m) for all 9 ≤ m < n. Fix an offset j with −1 ≤ j ≤ 5 and put t = 2n + j. We must write t = a ⊕ b with a in S(i), b in S(k), i + k = n.

Write t = 2^L + e with 0 ≤ e < 2^L. Since t ≥ 129, L ≥ 7. Because 2^L and 2n are even, e and j have the same parity.

In each case below the two block sizes i and k are positive and sum to n, so each is less than n. It remains to check in each case that each block size is 1 or at least 9, so that the piece is in S of its block size, either trivially or by the induction hypothesis.

**Case A: j = −1.** Take a = 1 in S(1) and b = 2n − 2 = 2(n − 1) + 0, which is in W(n − 1), and n − 1 ≥ 64. b is even, so by F1 there is no carry, and 1 ⊕ b = 2n − 1 = t.

**Case B: j ≥ 0 and e = 0, so t = 2^L and j is 0, 2 or 4.** Take a = 2^(L−1) + 3 and b = 2^(L−1) − 5.

- Carries: since L ≥ 7, a has 1 bits exactly in positions L − 1, 1 and 0, and b = (2^(L−1) − 8) + 3 has 1 bits exactly in positions 3 to L − 2, 1 and 0. The units column carries, the twos column carries (1 + 1 + 1), the fours column receives 0 + 0 + 1 and does not carry, and no higher column has two 1s. So c(a, b) = 2 and a ⊕ b = (2^L − 2) + 2 = t.
- Membership: choose offsets (d_a, d_b) = (−1, −1), (−1, 1) or (1, 1) for j = 0, 2 or 4. Then i = (a − d_a)/2 and k = (b − d_b)/2 are integers, because a, b and both offsets are odd, and i + k = (2^L − 2 − (j − 2))/2 = n. Explicitly (i, k) is (2^(L−2) + 2, 2^(L−2) − 2), (2^(L−2) + 2, 2^(L−2) − 3) or (2^(L−2) + 1, 2^(L−2) − 3). Since L ≥ 7, both are at least 29, so a is in W(i) and b is in W(k).

**Case C: j ≥ 0 and 1 ≤ e ≤ 22.** Take a = 2^(L−1) and b = 2^(L−1) + e − 1.

- Carries: e − 1 ≤ 21 < 64 ≤ 2^(L−1), so both numbers have a 1 in position L − 1 and nowhere else in common. That column carries once into an empty column. So c(a, b) = 1 and a ⊕ b = 2^L + e − 1 + 1 = t.
- Membership: a = 2·2^(L−2) + 0 is in W(2^(L−2)), and 2^(L−2) ≥ 32. b = 2k + (j − 1) with k = (2^(L−1) + e − j)/2, an integer of size at least 30, and the offset j − 1 lies between −1 and 4. Also 2^(L−2) + k = (t − j)/2 = n.

**Case D: j ≥ 0 and e ≥ 23.** Take a = 2^L and b = e.

- Carries: e < 2^L, so by F1 there are none and a ⊕ b = 2^L + e = t.
- Membership: a = 2·2^(L−1) + 0 is in W(2^(L−1)), and 2^(L−1) ≥ 64. b = 2k + j with k = (e − j)/2, an integer of size at least (23 − 5)/2 = 9, so b is in W(k). Also 2^(L−1) + k = (t − j)/2 = n.

The cases are exhaustive: j = −1 is Case A, and for j ≥ 0 the values e = 0, 1 ≤ e ≤ 22 and e ≥ 23 are Cases B, C and D. ∎

## Corollary 3 (C-004)

min S(n) = 2n − 1 for every n ≥ 1 except n = 3 and n = 7, where the minimum is 2n.

**Proof.** For n ≥ 9, Theorem 1 gives min S(n) ≥ 2n − 1 and Theorem 2 gives 2n − 1 in S(n). For n ≤ 8 the minima are read off the complete sets listed below. ∎

## Corollary 4 (C-005)

The unreachable positive integers are exactly 2, 4, 5, 10 and 12.

**Proof.** W(n) ends at 2n + 5 and W(n + 1) starts at 2n + 1, so by Theorem 2 the union of S(n) over n ≥ 9 contains every integer from 17 upwards. By Theorem 1 an integer below 17 can only lie in S(n) for n ≤ 8. In the complete sets S(1) to S(8) listed below, the values below 17 that occur are 1, 3, 6, 7, 8, 9, 11, 13, 14, 15 and 16, which leaves 2, 4, 5, 10 and 12. ∎

## Proposition 5 (C-031, the dearest ratio has a limit)

Write M(n) for max S(n). For all i, k ≥ 1, M(i + k) ≥ M(i) + M(k). Consequently M(n)/n tends to a limit λ, possibly infinite, and λ = sup over n of M(n)/n. In particular λ ≥ M(n)/n for every single n.

**Proof.** First, M(n) is a well-defined positive integer: by induction on n, S(n) is finite and non-empty, since S(1) = {1} and S(n) is built from finitely many pairs drawn from the finite, non-empty sets S(i) and S(n − i).

Take a bracketing of i ones with value M(i) and one of k ones with value M(k), and join them: the result is a bracketing of i + k ones with value M(i) ⊕ M(k) = M(i) + M(k) + c(M(i), M(k)) ≥ M(i) + M(k), so this value lies in S(i + k). Hence M(i + k) ≥ M(i) + M(k): the sequence is superadditive.

Fekete's lemma, in the form used here: if a real sequence a(n), n ≥ 1, satisfies a(i + k) ≥ a(i) + a(k) for all i, k ≥ 1, then a(n)/n tends to sup over n of a(n)/n, a value in (−∞, +∞]. Applied to a(n) = M(n), this gives the result. ∎

In plain terms: joining the two dearest bracketings never loses value, so the best ratio seen at any n can be copied and combined forever. The ratio can therefore never settle below the best value it has ever reached. It might also grow without limit (λ infinite); nothing proved so far rules that out.

## Corollary 6 (C-014 refuted)

λ > 10/3.

**Proof.** The file `data/certificate_C-014.txt` holds a bracketing of 6,800 ones whose value is 22,667, and 3 × 22,667 = 68,001 > 68,000 = 3 × (10 × 6,800 / 3). The value 22,667 lies in S(6800), so M(6800) ≥ 22,667 and M(6800)/6800 > 10/3, and λ ≥ M(6800)/6800 by Proposition 5. ∎

The evaluation of the 20,398-character bracketing is by machine. It was done twice, by independent code: `tools/lower_bound.py`, by the author, and `review/check_prop5.py`, by the reviewer. Both add every pair column by column, and both get 22,667. It can be repeated with any implementation of ⊕.

## Proposition 7 (C-036, λ is finite)

Every element of S(n) is at most 4n − 3. Hence M(n)/n < 4 for every n, and λ ≤ 4. With the computed lower bound of C-031, 3.33490 ≤ λ ≤ 4.

**Proof.** S(1) = {1} = {4 · 1 − 3}. Fix n ≥ 2 and any bracketing of n ones. It performs n − 1 additions; number them j = 1, …, n − 1, and let addition j combine a_j and b_j with tax c_j = c(a_j, b_j), giving v_j = a_j + b_j + c_j. Each addition contributes its two inputs plus its tax, so by induction over the bracketing its final value is v = n + T, where T = c_1 + … + c_(n−1) is the total tax. Write s(x) for the number of 1 bits of x.

1. By F3, c_j = s(a_j) + s(b_j) − s(a_j + b_j). Split this as c_j = [s(a_j) + s(b_j) − s(v_j)] + [s(v_j) − s(a_j + b_j)].
2. Summed over all additions, the first brackets telescope. Every v_j except the final value v is an input of exactly one other addition, and the n leaves each have s(1) = 1. So the sum is n − s(v) ≤ n − 1.
3. For all x, y ≥ 0, s(x + y) ≤ s(x) + s(y), by F3. With x = a_j + b_j and y = c_j, each second bracket is at most s(c_j).
4. A number with k one-bits is at least 2^k − 1, so s(c) ≤ log₂(c + 1) for every c ≥ 0.

Hence T ≤ (n − 1) + Σ log₂(c_j + 1). Since log₂(x + 1) is concave, Jensen's inequality gives Σ log₂(c_j + 1) ≤ (n − 1) log₂(T/(n − 1) + 1). Putting t = T/(n − 1), the average tax per addition:

    t ≤ 1 + log₂(t + 1).

The function g(t) = 1 + log₂(t + 1) − t has g(3) = 0 and derivative 1/((t + 1) ln 2) − 1, which is negative for t > 1/ln 2 − 1 ≈ 0.44; so g(t) < 0 for every t > 3, and therefore t ≤ 3. So T ≤ 3(n − 1) and v = n + T ≤ 4n − 3. Since this holds for every bracketing, M(n) ≤ 4n − 3 < 4n, and λ = sup M(n)/n ≤ 4. ∎

No step of the proof of the upper bound is computed; the lower bound 3.33490 quoted in the statement is computed (C-031). As a check against slips, the bound and every numbered step were confirmed on 3,000 random bracketings of up to 400 ones, on all 82,500 bracketings with n ≤ 12, and on dearest-halves bracketings to n = 4,000 (`review/check_prop7.py`), and M(n) ≤ 4n − 3 holds for all n ≤ 30,000 in `data/results.csv`.

**Remark (equality only at n = 1).** For n ≥ 2, every total is at most 4n − 4. Every bracketing of n ≥ 2 ones contains an addition 1 ⊕ 1, namely one whose two inputs are both leaves (any deepest addition), and it pays tax 1. If all the c_j are equal they are therefore all 1, and t = 1 < 3. Otherwise Jensen's inequality is strict, because log₂(x + 1) is strictly concave, so t < 1 + log₂(t + 1), that is g(t) > 0, and again t < 3. So T < 3(n − 1), and since both are integers T ≤ 3n − 4 and v ≤ 4n − 4. (Pointed out by the second reviewer of this proposition.)

In plain terms: the final total is n plus all the tax paid along the way, so the question is whether the average tax per addition stays bounded. Each carry destroys one 1 bit. The only sources of 1 bits are the n starting ones and the tax added back to the total, and a tax of c adds back at most log₂(c + 1) bits. A large average tax would therefore need more 1 bits than the bracketing can supply. The balance point is an average tax of 3 per addition, which caps every total at 4n − 3. In the data up to n = 30,000 the dearest bracketings pay about 2.335 per addition, and in the limit they pay λ − 1 ≥ 2.33490 (C-031, computed). The data suggest that the bound 4 is far from the truth, but that is not proved: nothing so far rules out λ = 4.

## The sets S(1) to S(8)

Corollaries 3 and 4 need these sets to be complete, not just each listed value to be attainable. They are small enough to enumerate by hand from the definition.

| n | S(n) |
|---|---|
| 1 | {1} |
| 2 | {3} |
| 3 | {6} |
| 4 | {7, 8} |
| 5 | {9, 11} |
| 6 | {11, 13, 14} |
| 7 | {14, 15, 16} |
| 8 | {15, 16, 17, 20} |

## Machine checks

`tools/check_window.py` implements the four cases as a function and follows the recursion down to the computed base cases, confirming a ⊕ b = t and the membership conditions at every step:

- every n from 65 to 200,000, all seven offsets;
- 20,000 random n up to 2^201, weighted towards powers of two and their neighbours, where Case B and Case C apply.

`tools/lower_bound.py` builds the bracketing behind Corollary 6 and evaluates it with a column-by-column carry counter shared with no other script. `review/check_prop5.py` checks the same bracketing, and the bound in C-031, with the reviewer's own code.

These checks guard against slips in the algebra. The proof does not depend on them, except for the base cases 9 ≤ n ≤ 64, which are computed.

## Review

One adversarial review was run on 2026-12-02 by a separate agent given only this document. Its code is in `review/` and shares nothing with `taxed.py`; in particular it counts carries column by column, where `taxed.py` uses the digit-sum identity.

- Verdicts: Theorem 1 correct; Theorem 2 correct with gaps; Corollaries 3 and 4 correct. No fatal errors.
- The gaps were unstated bounds and justifications in Theorem 2, an incomplete basis for "direct computation" in the corollaries, and overclaiming in the header. All are repaired in this revision.
- Independent confirmations: W(n) ⊆ S(n) for every 9 ≤ n ≤ 160 by brute force, and it fails for every n ≤ 8, so 9 is sharp; the four constructions hold for every n from 65 to 300,000, near powers of two up to 2^600 and for 15,000 random n up to 2^3000; no element below 2n − 1 for any n ≤ 230; no unreachable integer below 459 other than the five.
- The reviewer's results agree with `results.csv` for all n ≤ 150; extended to n ≤ 300 with the same code on 2026-12-03.
- Observation, not used: the constructions already work from n = 28, so base cases 9 to 27 would probably suffice.

### Second review, 2026-12-03

A separate agent, given only this document, SPEC.md, C-031 and the certificate, refereed Proposition 5, Corollary 6 and C-031. Its code is `review/check_prop5.py`; it shares nothing with `tools/` or `taxed-rs/` and counts carries column by column.

- Verdicts: Proposition 5 correct with gaps; Corollary 6 correct; C-031 correct with gaps. No fatal or major errors.
- The gaps were: M(n) not shown to be finite and Fekete's lemma not stated; the step M(6800) ≥ 22,667 not written; inconsistent paths; an unsupported reason for expecting λ finite; the range of the 3.33490 search not stated; a header implying the new results had been reviewed; and the plain summary omitting λ = ∞. Eight issues in all, all minor or cosmetic. All are repaired in this revision.
- Independent confirmations: the certificate is a well-formed bracketing of exactly 6,800 ones with value 22,667; the dearest-halves recursion to n = 30,000 gives its best ratio at n = 29,519, value 98,443, ratio 3.33490294, matching C-031.

### Third review, 2026-12-03

A separate agent, given only this document, SPEC.md and C-036, refereed Proposition 7. Its code is `review/check_prop7.py`; it shares nothing with `tools/` or `taxed-rs/` and counts carries column by column.

- Verdicts: Proposition 7 correct; C-036 correct with gaps. No fatal or major errors, and no gap in the argument.
- The issues were: the computed lower bound 3.33490 presented beside "no computed step"; "the bound is not tight" stated as fact although it rests on data; equality only at n = 1 stated as data although it has a short proof (now the Remark); the digit-sum identity used but not stated in this document (now F3); an unneeded "later" in step 2; and loose wording in the plain summary. Seven issues in all, all minor or cosmetic, all repaired in this revision.
- Independent confirmations: every step holds on all 82,500 bracketings with n ≤ 12, with equality only at n = 1; exact M(n) < 4n − 3 for 2 ≤ n ≤ 70; on dearest-halves bracketings to n = 4,000 the largest average tax per addition is 2.33282, at n = 3,883.
- Where the proof loses ground: at n = 4,000 the 1 bits actually added back average 1.3348 per addition, against the 1.6401 allowed by step 4 and Jensen, while the telescoping is nearly exact. A better upper bound on λ would need a sharper bound on the 1 bits a tax adds back.

## Not yet done

- The value of λ. Proposition 7 shows λ ≤ 4, but the bound is loose: M(n)/n is 3.33477 at n = 30,000 and rising only slowly (C-032). The best ratio of the dearest-halves recursion for n ≤ 30,000 is 98,443/29,519 = 3.33490…, at n = 29,519 (C-031).

- No review by a person or by an outside mathematician. All three reviewers above are the same kind of model as the author.
- An earlier version of this document said the base cases had been cross-checked "with separate code". That was wrong: the cross-check reused the same carry routine. The independent check is the one in `review/`.
- `results.csv` for n > 300 and `witnesses.csv` have not been independently checked. Neither is used by the proofs.
