# Taxed Arithmetic — THEOREMS

> **Status:** Active
> **Provenance:** Proofs written 2026-12-02; constructions machine-checked by `check_window.py`; revised the same day after an adversarial review
> **Last reviewed:** 2026-12-16
> **Why this status:** Two theorems, eleven propositions and four corollaries proved (Propositions 8, 10, 11 and 17 and Corollary 9 computer-assisted; Proposition 17, the dearest ratio in base 3, refereed 2026-12-16; Proposition 12 by hand, refereed 2026-12-12, and in substance known: Huang and Lehtonen 2023; Proposition 13 by hand, part (e) using a published theorem, refereed 2026-12-15; Proposition 14 by hand, refereed 2026-12-15; Proposition 15, for every base b ≥ 3, by hand, refereed 2026-12-15; Proposition 16, the dearest totals in every base b ≥ 3, by hand, refereed 2026-12-16), with the base cases 9 ≤ n ≤ 64 and the sets S(1) to S(8) by computation; Theorems 1–2 and Corollaries 3–4 reviewed adversarially on 2026-12-02, Proposition 5 and Corollary 6, Proposition 7, and Proposition 8, and Corollary 9, on 2026-12-03, and Proposition 10, on 2026-12-03, and Proposition 11 on 2026-12-12; Theorem 1 and all of Proposition 15 also checked by the Lean proof assistant, 2026-12-16; no outside review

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

Every element of S(n) is at most 4n − 3. Hence M(n)/n < 4 for every n, and λ ≤ 4. With the computed lower bound of C-031 (since improved to 3.3352798 by Corollary 9), 3.33490 ≤ λ ≤ 4.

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

## Proposition 8 (C-037, λ ≤ 64/19, computer-assisted)

λ ≤ 64/19 = 3.36842…, and in fact M(n) ≤ (64n − 45)/19 for every n ≥ 1. With C-031, 3.33490 ≤ λ < 3.36843; with Corollary 9, 3.3352798 ≤ λ < 3.36843.

The proof has two lemmas, proved by hand, and one finite computation.

**Lemma 8.1 (potentials).** Let Φ be a function on the positive integers that is bounded below, and K a constant, such that for all a, b ≥ 1

    c(a, b) ≤ Φ(a) + Φ(b) − Φ(a ⊕ b) + K.

Then λ ≤ 1 + Φ(1) + K.

*Proof.* Take any bracketing of n ≥ 2 ones, with additions j = 1, …, n − 1 combining a_j and b_j into v_j, and total tax T. Summing the hypothesis over all additions, the Φ terms telescope exactly as in step 2 of Proposition 7: Σ [Φ(a_j) + Φ(b_j) − Φ(v_j)] = nΦ(1) − Φ(v). So T ≤ nΦ(1) − Φ(v) + (n − 1)K, and v = n + T ≤ n(1 + Φ(1) + K) − Φ(v) − K. Since Φ is bounded below, M(n)/n ≤ 1 + Φ(1) + K + O(1/n), and λ ≤ 1 + Φ(1) + K. ∎

Proposition 7 is close to the case Φ = s, but that Φ fails the hypothesis for every K, which is why it needed Jensen's inequality.

**Lemma 8.2 (only the low bits matter).** Fix k ≥ 1 and let a, b ≥ 1. Write al, bl for a mod 2^k and b mod 2^k; cl for the number of carries in columns 0 to k − 1 of al + bl; c = c(a, b) = cl + ch with ch ≥ 0 the carries in higher columns; abl = (a + b) mod 2^k; vl = (abl + c) mod 2^k; ci = ⌊(abl + (c mod 2^k)) / 2^k⌋; and v = a ⊕ b. Then

    s(v) − s(a + b) ≤ s(vl) − s(abl) + s(⌊c/2^k⌋ + ci).

*Proof.* Write a + b = H·2^k + abl and c = C·2^k + (c mod 2^k), with C = ⌊c/2^k⌋. Then abl + (c mod 2^k) = vl + ci·2^k, so v = (H + C + ci)·2^k + vl, and s(v) = s(H + C + ci) + s(vl) ≤ s(H) + s(C + ci) + s(vl) by F3. Also s(a + b) = s(H) + s(abl). Subtract. ∎

Now take Φ(x) = A·s(x) + h(x mod 2^k) with A ≥ 0. By F3, s(a) + s(b) = c + s(a + b), so

    c − [Φ(a) + Φ(b) − Φ(v)] = (1 − A)c + A[s(v) − s(a + b)] + h(vl) − h(al) − h(bl),

and by Lemma 8.2 this is at most

    E(al, bl, ch) = (1 − A)c + A[s(vl) − s(abl) + s(⌊c/2^k⌋ + ci)] + h(vl) − h(al) − h(bl),

which depends only on al, bl and ch. So Lemma 8.1 applies with K = sup E.

**The computation.** `data/certificate_lambda_upper.json` gives k = 7, A = 64/19 and 128 exact fractions h(0), …, h(127), with h(1) = −1. `tools/verify_potential.py` checks, in exact integer arithmetic, that E ≤ 0 for every al, bl < 128 and every ch ≤ 4095 (E is symmetric in al and bl, so the 8,256 pairs with al ≤ bl suffice). Every ch ≥ 2^12 has c ≥ ch ≥ 2^12, and for those the script uses the bound E ≤ (1 − A)c + A(k + bitlen(c)) + max h − 2 min h. This holds because s(vl) − s(abl) ≤ k, and ⌊c/2^k⌋ + ci ≤ c, so its digit sum is at most bitlen(c). On each range 2^j ≤ c < 2^(j+1) the bound is largest at c = 2^j, because 1 − A < 0. Its value at 2^(j+1) minus its value at 2^j is (1 − A)2^j + A, which is negative for every j ≥ 1. And it is negative at j = 12. So K = 0 works, and λ ≤ 1 + A + h(1) + 0 = 1 + 64/19 − 1 = 64/19. ∎

**Remark (an explicit bound).** For this certificate Φ(x) ≥ 45/19 = Φ(1) for every x ≥ 1. So Lemma 8.1's inequality v ≤ n(1 + Φ(1) + K) − Φ(v) − K gives M(n) ≤ 64n/19 − 45/19 = (64n − 45)/19 for every n ≥ 1, with equality at n = 1. This also follows less explicitly from λ = sup M(n)/n (Proposition 5). (Pointed out by the fourth reviewer.)

**Computed parts (AV-003).** The check E ≤ 0 over 8,256 low-bit pairs and 4,096 carry counts, the arithmetic of the tail bound at j = 12, and the fact min Φ = Φ(1) used in the Remark. Lemmas 8.1 and 8.2 are proved by hand. The potential was found by linear programming (`tools/potential_lp.py`, which needs scipy); how it was found does not matter to the proof, only that the certificate passes the check.

As a check against slips, not part of the proof, the inequality c(a, b) ≤ Φ(a) + Φ(b) − Φ(a ⊕ b) was also tested directly on 132,640 real pairs (and by the reviewer on 515,434, including adversarial ones), and the bound holds for every n ≤ 30,000 in `data/results.csv`.

In plain terms: Proposition 7 counted 1 bits. This proof gives each number a score: 64/19 points for each 1 bit, plus a bonus or penalty that depends on its last seven binary digits. The score is chosen so that every single addition pays at most as much tax as the score it loses. The total tax is then at most the total score of the n starting ones, and that caps the dearest ratio at 64/19. A computer found the scores and then checked every case of the last seven digits exactly. Scores of the same kind on the last eight digits, found by the same uncertified floating-point search, did no better. So a better bound probably needs a different kind of score, though nothing proved here rules out more digits helping.

## Corollary 9 (C-038, a better lower bound)

λ ≥ 3.3352798.

**Proof.** The file `data/certificate_lambda_lower.json` describes a bracketing of n = 298,679 ones by giving, for each block size m that occurs, the number of ones in its left part (4,308 block sizes in all). Its total is 996,166. Joining any bracketing of m ones with total v to a copy of itself gives a bracketing of 2m ones with total v ⊕ v = 2v + s(v). The tax is s(v) by F3, since s(2v) = s(v). Doing that 100 times, starting from the certified bracketing, gives an explicit bracketing of 2^100 × 298,679 ones with total V. So V ∈ S(2^100 × 298,679), and M(2^100 × 298,679) ≥ V. The ratio V/(2^100 × 298,679) is 3.33527983465…, which is at least 3.3352798. By Proposition 5, λ ≥ M(m)/m for every m, so λ ≥ 3.3352798. ∎

**Computed parts (AV-003).** The evaluation of the bracketing and of the 100 doublings. It was done twice, by independent code, with column-by-column carries and exact integers: `tools/lambda_lower.py` (0.03 s), by the author, and `review/check_cor9.py`, by the reviewer. How the bracketing was found does not matter to the proof. It was found by running the dearest-halves recursion to n = 300,000 (`tools/lambda_lower.py search`, about 100 s), then doubling the 3,000 best candidates.

In plain terms: any expensive bracketing proves λ is at least its ratio. Joining a bracketing to a copy of itself always raises the ratio a little, by s(v)/2n, because the two equal halves pay tax on every 1 bit. So one good bracketing, doubled repeatedly, gives a slightly better bound than the bracketing alone. For comparison, the dearest-halves ratio L(n)/n, which is a lower bound for M(n)/n, is 3.33511 at n = 100,000, 3.33520 at 200,000 and 3.33523 at 300,000. That slowing growth suggests λ is close to 3.3353, though this is not proved.

## Proposition 10 (C-039, λ ≤ 384/115, computer-assisted)

λ ≤ 384/115 = 3.33913043…, and in fact M(n) ≤ (384n − 269)/115 for every n ≥ 1. With Corollary 9, 3.3352798 ≤ λ < 3.33914.

The proof is Proposition 8's, with one change: the potential is told whether a number is small. Fix k and call x *small* if x < 2^k and *large* otherwise. The potential is

    Φ(x) = A·s(x) + h0(x)              if x is small,
    Φ(x) = A·s(x) + h1(x mod 2^k)      if x is large,

with A ≥ 0 and two tables h0, h1 of 2^k numbers each. Lemma 8.1 applies to any Φ that is bounded below, as this one is. So it is enough to bound E = c − [Φ(a) + Φ(b) − Φ(a ⊕ b)] over all a, b ≥ 1.

**Lemma 10.1 (the cases).** Write al, bl, cl, ch, abl, vl and ci as in Lemma 8.2, and v = a ⊕ b.

1. If a and b are both small, they are known exactly, so E can be computed exactly.
2. Otherwise v > a and v > b, so v is large, and by Lemma 8.2 and F3, as in Proposition 8,

       E ≤ (1 − A)c + A[s(vl) − s(abl) + s(⌊c/2^k⌋ + ci)] + h1(vl) − h(al) − h(bl),

   where h(al) means h0(al) if a is small and h1(al) if a is large, and the same for b.
3. In case 2, if one of a, b is small and al + bl < 2^k, then ch = 0. *Proof.* Say a is small, so a has no 1 bits in columns k and above. No carry enters column k, because al + bl < 2^k. In each column from k upwards the column sum is then at most 1, so nothing carries. ∎

So it suffices that every case of 1, and every case of 2 with every allowed ch ≥ 0 (ch = 0 only, under the condition in 3), has E ≤ K. Then λ ≤ 1 + Φ(1) + K = 1 + A + h0(1) + K.

**The computation.** `data/certificate_lambda_upper_flag.json` gives k = 7, A = 128/115, K = 0, and the 256 values of h0 and h1 as exact fractions with denominator 115 (h0(0) is listed as 0 but never used, since every total is at least 1), with h0(1) = 141/115, so that 1 + A + h0(1) = 384/115. `tools/verify_potential_flag.py` checks, in exact integer arithmetic:

- all 16,129 pairs of small numbers from 1 to 127, exactly (case 1);
- all 48,896 other pairs of states (127 small and 128 large states, so 255² − 127² pairs), each with every ch ≤ 4095 where ch may be positive (cases 2 and 3);
- every larger ch by the same tail bound as Proposition 8, (1 − A)c + A(k + bitlen(c)) + max h − 2 min h, taken over both tables (h0(0) included, which only makes it larger). It is an upper bound for E for the same reasons as in Proposition 8. On each range 2^j ≤ c < 2^(j+1) it is largest at c = 2^j, because 1 − A < 0. Its value at 2^(j+1) minus its value at 2^j is (1 − A)2^j + A = (128 − 13·2^j)/115, which is negative for every j ≥ 4 (not every j ≥ 1 as in Proposition 8, because A is now close to 1). At j = 12 the value is (−53248 + 2560 + 627)/115 < 0, so the bound is negative for every c ≥ 2^12.

The largest E is 0, so K = 0 works, and λ ≤ 384/115. ∎

**Remark (an explicit bound).** For this certificate the least value of Φ is Φ(1) = 269/115. A large x has s(x) ≥ s(x mod 2^k) + 1, and with that every large x has Φ(x) ≥ 151/23 > 269/115; the small x are checked one by one. So Lemma 8.1's inequality gives M(n) ≤ 384n/115 − 269/115 = (384n − 269)/115 for every n ≥ 1, with equality at n = 1. The data agree: no n ≤ 30,000 breaks it.

**Computed parts (AV-003).** The check of all cases above, and the minimum of Φ in the Remark. Lemma 10.1 is proved by hand; Lemmas 8.1 and 8.2 are reused from Proposition 8. The potential was found by linear programming (`tools/potential_cut.py`, which needs scipy and the Rust program `cutgen`); how it was found does not matter to the proof, only that the certificate passes the check. As a check against slips, not part of the proof, the inequality was also tested directly on 132,640 real pairs by the author's script, and on 2.7 million by the reviewer's (`review/check_prop10.py`), including adversarial families: numbers near powers of 2, a small number added to one with long runs of 1s from column 7, and two large numbers with colliding high parts.

**Why the flag helps (an observation from uncertified floating-point LP solutions, not saved in the repository; the dual values come from scipy's `res.ineqlin.marginals` for `tools/potential_lp.py` and `tools/potential_lp_flag.py`).** The linear program behind Proposition 8 has a dual, which can be read as a "pretend bracketing" that only knows each number's last k digits. At k = 7 it reaches 64/19 = 128/38 with a cycle that adds 38 ones and gains exactly 128. One of its steps is 1 + 3 → 7, which needs a carry in columns 7 and above. Real 1 and 3 have no bits there, but Proposition 8's potential cannot tell them from large numbers ending in …0000001 and …0000011. Item 3 of Lemma 10.1 rules such steps out. The new bound is still not the truth: in its own dual, many of the additions of two large numbers have ch = 0, which the relaxation allows (Lemma 10.1 says nothing about ch when both numbers are large) but which real numbers whose high parts keep growing cannot always manage.

**What did not help (floating-point searches, not proofs).** The same potential with k = 8 gives 384/115 again. Knowing the high part ⌊x/2^k⌋ exactly whenever it is below R, for k = 5 and 6 and R up to 8, gives nothing better than 64/19; this variant was not tried at k = 7. This suggests, but does not show, that the width of the window on large numbers matters more than how far exact arithmetic reaches, and that this form stops at k = 7. (Proposition 8's form also tied at k = 7 and 8.)

Later attempts to go below 384/115 (2026-12-03; floating-point searches, not proofs; scripts in `tools/experiments/`):

- *A bit-length term* B·len(x), with B ≥ 0 so that Lemma 8.1 still applies. The best B is 0 at k = 4, 5 and 6, so it adds nothing. This was to be expected: len telescopes exactly, so it can only help where the relaxation underestimates it, and the LP's large numbers are all just above 2^k, where it does not (`lp_len.py`).
- *Exact prices for small numbers.* Φ(x) = λ′·cx(x) − x for x < X₀, where cx(x) is the taxed complexity (fewest 1s totalling x, read from `data/results.csv`), and Proposition 10's form above X₀. Small + small additions then hold automatically, because cx(a ⊕ b) ≤ cx(a) + cx(b). For k = 7 and X₀ = 2^10, 2^13 and 2^15 the bound is 384/115 every time (`hybrid.py`). So whatever holds the bound at 384/115 lies wholly in how large numbers behave.
- *A counter on the high part.* For large x, the potential also sees how many trailing 1s ⌊x/2^k⌋ has, up to T. Then the carries made when 1 is carried into the high part are forced, rather than chosen by the LP. At k = 6 this improves 64/19 to 3.3432836; at k = 7, with T = 2 and 3, it gives 384/115 again (`tcount.py`).

What the LP duals show (an observation from uncertified solutions): at k = 7 the extremal pretend bracketing is a large number that repeatedly absorbs small numbers and freshly made large ones. Every time round, a carry enters its high part H, so H behaves as a counter. The pretend bracketing makes the counter's carries happen when they suit it, for example treating H = 3 as ending in a single 1. Each refinement above pins down a little more of H, but the relaxation still forgets the bits just past what it sees, and the pretend bracketing moves its choice there, without losing any value. So a potential that sees a fixed, finite part of a number's high bits seems unlikely to go below 384/115 at k = 7. A further gain probably needs a different kind of argument: one that follows how the high parts of large numbers actually evolve, or an induction that uses the exact M(n) for n ≤ 30,000. Meanwhile 384n/115 − M(n) grows roughly linearly, like 0.0039n + 15 (about 46, 77 and 131 at n = 8,000, 16,000 and 30,000), so λ is below 384/115, and the data still point to about 3.3353.

In plain terms: Proposition 8 gave every number a score from its 1 bits and its last seven binary digits. This proof also lets the score depend on whether the number is below 128, and for those numbers the computer works out every addition exactly instead of allowing for unknown higher digits. That removes a loophole that let the old score be beaten on paper by impossible additions, and the cap on the dearest ratio drops from 64/19 = 3.3684… to 384/115 = 3.3391…. The true value, from the lower bound, is at least 3.33527, so the remaining gap is about 0.0039, down from 0.033.

## Proposition 11 (C-040, the chain densities; C-026 refuted)

Write τ(x) for the number of trailing 1 bits of x, and step(x) = x ⊕ 1 = x + 1 + τ(x) (adding 1 to x, the carry runs through the τ(x) trailing 1 bits and stops at the first 0, so there are exactly τ(x) carries). The *chain from s* is s, step(s), step(step(s)), …; the chain of SPEC.md is the chain from 1. Let N(x) be the number of chain terms ≤ x, and N_odd(x) the number of odd ones. Then:

(a) the chain contains 2^L − 1 for every L ≥ 1;

(b) N(x)/x and N_odd(x)/x tend to limits D and D_odd, with

    D     = 0.33725490219361495743356993362…,
    D_odd = 0.23333333333333333338754344195…,

each known to more than 100 decimal places by a finite exact computation;

(c) in particular D ≠ 86/255 (D is larger by 2.328… × 10⁻¹⁰, about 2⁻³²) and D_odd ≠ 7/30 (larger by 5.42 × 10⁻²⁰, about 2⁻⁶⁴), so C-026 is false in both parts. The share of odd terms, D_odd/D = 0.6918604646…, is not 119/172 = 0.6918604651… either.

**Lemma 11.1 (no skipping).** If L ≥ 1 and 0 ≤ y < 2^L − 1, then step(y) ≤ 2^L − 1. Hence every chain from s ≤ 2^L − 1 contains 2^L − 1.

*Proof.* Let t = τ(y). Then y + 1 is a multiple of 2^t, and y + 1 < 2^L, so y + 1 ≤ 2^L − 2^t. So step(y) = y + 1 + t ≤ 2^L − 2^t + t ≤ 2^L − 1, because 2^t ≥ t + 1. The chain increases by at least 1 at each step and cannot pass 2^L − 1 without landing on it. ∎

Taking s = 1 gives (a). Since step is a function, two chains that share one term share every later term; so the chain from any s joins the chain from 1 at its first term m(s) that lies on it, and by Lemma 11.1 m(s) ≤ 2^b − 1 ≤ 2s − 1, where b is the bit length of s.

**Lemma 11.2 (self-similarity).** Let L ≥ 1. The chain terms in (2^L − 1, 2^(L+1) − 1] are exactly 2^L + y, for y running along the chain from L up to and including 2^L − 1.

*Proof.* step(2^L − 1) = 2^L − 1 + 1 + L = 2^L + L. If 0 ≤ y < 2^L − 1, then the low L bits of 2^L + y are not all 1, so τ(2^L + y) = τ(y), and step(2^L + y) = 2^L + step(y), with step(y) ≤ 2^L − 1 by Lemma 11.1. So from 2^L + L the chain is 2^L plus the chain from L, until that reaches 2^L − 1, which it does by Lemma 11.1 since L ≤ 2^L − 1; at that point the term is 2^(L+1) − 1. ∎

**The recursion.** Let w be 1 on every number (for N) or 1 on odd numbers (for N_odd); in both cases w(2^L + y) = w(y) for L ≥ 1. Let W(L) be the sum of w over chain terms ≤ 2^L − 1. By Lemma 11.2, W(L + 1) − W(L) is the w-sum of the chain from L up to 2^L − 1. That chain consists of its own terms below m = m(L), then the chain from 1 from m up to 2^L − 1. So

    W(L + 1) = 2 W(L) + c(L),   c(L) = (w-sum of the chain from L below m(L)) − (w-sum of the chain from 1 below m(L)).

Both sums have at most m(L) ≤ 2L − 1 terms, each 0 or 1, so |c(L)| ≤ 2L. Dividing by 2^(L+1) and summing,

    W(L)/2^L → W(1)/2 + Σ_{L≥1} c(L)/2^(L+1),

and the tail from L = L₀ on is at most Σ_{L≥L₀} L/2^L = (L₀ + 1)/2^(L₀ − 1) in absolute value. Call the limit D_w (D for w = 1, D_odd for odd w). Taking L₀ = L, |W(L) − D_w·2^L| ≤ 2^L(L + 1)/2^(L−1) = 2(L + 1).

*All x.* Let W(x) now also mean the w-sum over chain terms ≤ x. Take L ≥ 1 and 2^L − 1 ≤ x < 2^(L+1) − 1, and write x = 2^L + u with −1 ≤ u < 2^L − 1. By Lemma 11.2, W(x) = W(2^L − 1) + (w-sum of the terms ≤ u of the chain from L). That chain has at most m(L) ≤ 2L − 1 terms of its own below m(L), and from m(L) on it is the chain from 1; so its w-sum up to u differs from W(u) by at most 2L (including when u < m(L), since then W(u) ≤ u < 2L). Since D_w·x = D_w·(2^L − 1) + D_w·(u + 1), with the bound above (which gives |W(2^L − 1) − D_w·(2^L − 1)| ≤ 2(L + 1) + D_w) and D_w ≤ 1, |W(x) − D_w·x| ≤ |W(u) − D_w·u| + 2L + 2(L + 1) + 2, where W(−1) = 0. Repeating with u in place of x, once for each binary digit of x, gives |W(x) − D_w·x| ≤ Σ_{L ≤ log₂ x + 1} (4L + 2) + O(1) = O((log x)²). So W(x)/x → D_w for all x, not only along x = 2^L − 1.

**The computation.** `tools/chain_density.py` computes c(L) exactly for every L < 400, with exact fractions, and so places D and D_odd in intervals of width below 6.3 × 10⁻¹¹⁸. These lie strictly above 86/255 and 7/30, and the interval they give for D_odd/D lies strictly below 119/172. This proves (b) and (c). ∎

**Remark (a closed form; sketched here, proved as Proposition 13(c)).** Let T(L) = N(2^L − 1), the position of 2^L − 1 in the chain, with T(0) = 0, and Δ(i) = T(i + 1) − T(i) (so Δ = 1, 1, 2, 3, 6, 11, 22, 43, …). A refinement of Lemma 11.2 shows that the position at which the chain from x joins, counted back, is additive over the binary digits of x, and summing the recursion then gives

    D = 1 − Σ_{i≥0} Δ(i)/(2^(2^i) + 1) = 1 − 1/3 − 1/5 − 2/17 − 3/257 − 6/65537 − 11/4294967297 − …,

a series over the Fermat numbers 3, 5, 17, 257, 65537, … . The script checks that the closed form agrees with the interval; the proof of (b) and (c) does not use it. Its partial sums are 2/3, 7/15, 89/255, 22108/65535, …, so it does not by itself explain why 86/255 came so close. (An earlier version of this Remark said it did; that was wrong, as the seventh review pointed out.)

**Remark (the near miss; computed, not proved).** Running `tools/chain_density.py 1200` (c(L) for L < 1200) places D and D_odd within 2⁻¹¹⁸⁸ and gives D = 86/255 + 1/(2^32 − 1) + ε with ε = 2⁻¹²⁸(1 + δ), |δ| < 10⁻³. (An earlier version said "to within 2⁻¹¹⁸⁹", which rounded the wrong way, and credited `review/check_prop11.py`, which stops at L < 400; eighth review.) In binary 86/255 = 0.01010110 01010110 … repeats the 8 digits 01010110, while D = 0.01010110 01010110 01010110 01010111 …: the same pattern, with one extra 1 in every block of 32 digits, for the first 124 digits, after which ε shows. So the chain follows 86/255 extremely closely, and the extra 1/(2^32 − 1) per unit of x is what separates the counts, by about x/2^32. Likewise D_odd = 7/30 + 1/(2^64 − 1) + ε′ with ε′ = 2⁻¹⁰²⁴(1 + δ′), |δ′| < 10⁻³; this needs the computation to L < 1200, since at L < 400 the sign of ε′ is not settled. Proposition 13 proves these patterns, explains them as the first terms of rapidly converging series, and shows that D and D_odd are transcendental.

**Computed parts (AV-003).** The values c(L) for L < 400 and the resulting intervals. Lemmas 11.1 and 11.2 and the recursion are proved by hand. As checks against slips, not part of the proof: the recursion's values T(L) agree with a direct run of the chain for L ≤ 23 (in the script), and with a separate direct count in Rust for L ≤ 40, which also shows N(2^L − 1) − 86(2^L − 1)/255 growing from about 12 at L = 32 to 270 at L = 40, as the recursion predicts.

In plain terms: the chain looked as if it hit exactly 86 numbers in every 255, and to 10^9 the count matched that to eight decimal places. But the chain has a self-similar structure: past each number of the form 2^L − 1 it repeats itself, shifted up by 2^L. That structure gives an exact recursion for the counts, and the density it gives differs from 86/255 in the tenth decimal place, by about 1 part in 2^32: written in binary, the true density is the repeating pattern of 86/255 with one extra 1 every 32 digits. At x = 10^9 that difference is worth about a quarter of a term, far smaller than the count's natural wobble of about 10, so no count alone could show it; it becomes clear only from about 2^36 ≈ 69 billion on. The odd terms do the same thing at 1 part in 2^64.

## Proposition 12 (C-025, C-041, total non-associativity)

A *bracketing* of x1, …, xn is a way of inserting brackets into x1 ⊕ x2 ⊕ … ⊕ xn with the variables kept in this order; there are C(n − 1) of them, the Catalan numbers 1, 1, 2, 5, 14, 42, …. Each gives a function of n positive integers. More generally, a *labelled bracketing* allows the variables in any order; two of them are *equivalent* if one becomes the other by swapping the two sides of some ⊕, which never changes the function because ⊕ is commutative. Equivalence classes of labelled bracketings are the rooted binary trees with leaves labelled 1, …, n, and there are (2n − 3)!! = 1 · 3 · 5 ⋯ (2n − 3) of them.

(a) For every n ≥ 1, labelled bracketings that are not equivalent give different functions on the positive integers. So the commutative law is the only identity between full linear terms (each variable used exactly once on each side) that ⊕ satisfies; identities with repeated or missing variables are not covered.

(b) In particular, the C(n − 1) bracketings of x1, …, xn in order give pairwise different functions: the associative spectrum of ⊕ is the Catalan sequence (C-025; C-017 had this for n ≤ 9 by computation).

(c) Two non-equivalent labelled bracketings are told apart by an input in which three variables are 1, 2 and 3 and the others are distinct powers of 2 from 2⁴ up; their values there differ by 1, 2 or 3. For two bracketings in order, giving the three variables 1, 2, 3 in the order of their indices makes the values differ by exactly 1.

Write T|S for the bracketing that T induces on a set S of its variables: delete the other variables, and whenever a ⊕ loses one of its two sides, replace it by the side that remains.

**Lemma 12.1 (markers).** Let T be a labelled bracketing of x1, …, xn and S a non-empty set of its variables. Give the variables in S positive values whose total under T|S is below 2^K, and give each variable outside S a value 2^e, using a different e ≥ K for each. Then the total under T is the total under T|S plus the sum of those powers of 2.

*Proof.* Since a ⊕ b > a and a ⊕ b > b, every part of T|S totals at most the whole, so below 2^K; in particular r < 2^K below, since P|S is a part of T|S. Show by induction over the parts P of T that P totals r + H, where r is the total of P|S (r = 0 if P has no variable in S) and H is the sum of the powers of 2 given to the variables of P outside S. For a single variable this is clear. For P = Q ⊕ R, with Q = r₁ + H₁ and R = r₂ + H₂: r₁ + r₂ ≤ r (if both are positive, r = r₁ ⊕ r₂ ≥ r₁ + r₂; otherwise r is the other one), so r₁ + r₂ < 2^K. So the columns below K carry exactly as in r₁ + r₂, and nothing carries into column K. H₁ and H₂ are sums of different powers of 2, all at least 2^K, so they have no 1 bit in the same position, and no column from K up carries (F1). Hence c(Q, R) = c(r₁, r₂), and Q ⊕ R = (r₁ ⊕ r₂) + H₁ + H₂ = r + H, using r ⊕ 0 = r when one side has no variable in S. ∎

**Lemma 12.2 (triples).** If T and T′ are non-equivalent labelled bracketings of x1, …, xn, there are three variables x_i, x_j, x_k with T|{i, j, k} and T′|{i, j, k} non-equivalent.

*Proof.* Induction on n; for n ≤ 2 every two labelled bracketings are equivalent. Write T = P ⊕ Q and T′ = P′ ⊕ Q′, so that T splits the variables into two non-empty sets A, B (those of P and of Q), and T′ into A′, B′. If {A, B} = {A′, B′}, then after swapping sides in T′ if needed, P and P′ (or Q and Q′) are non-equivalent bracketings of fewer variables, and the induction hypothesis gives three of them whose induced bracketings differ in P and P′, hence in T and T′. Otherwise there are two variables x_i, x_j on the same side of T but on different sides of T′. (If every two variables on the same side of T were on the same side of T′, then A and B would each lie inside A′ or B′, and not both inside the same one since A′ and B′ are both non-empty, so {A, B} = {A′, B′}.) Say x_i, x_j ∈ A, x_i ∈ A′ and x_j ∈ B′, and take any x_k ∈ B. Then T|{i, j, k} = (x_i ⊕ x_j) ⊕ x_k, up to equivalence, while T′|{i, j, k} is (x_i ⊕ x_k) ⊕ x_j if x_k ∈ A′ and x_i ⊕ (x_j ⊕ x_k) if x_k ∈ B′. In both cases they are not equivalent. ∎

*Proof of the Proposition.* (a) and (c): given non-equivalent T and T′, take i, j, k from Lemma 12.2 and put x_i = 1, x_j = 2, x_k = 3, and distinct powers 2⁴, 2⁵, … on the other variables. Up to equivalence, the three bracketings of x_i, x_j, x_k total

    (1 ⊕ 2) ⊕ 3 = 3 ⊕ 3 = 8,   (1 ⊕ 3) ⊕ 2 = 6 ⊕ 2 = 10,   (2 ⊕ 3) ⊕ 1 = 6 ⊕ 1 = 7,

all below 2⁴ and all different. By Lemma 12.1 the totals of T and T′ are two of 8 + H, 10 + H and 7 + H for the same H, so they differ, by 1, 2 or 3. (b): two different bracketings of x1, …, xn in order are not equivalent. In such a bracketing the variables of every part are consecutive, and the left side of every ⊕ holds the lower ones; so the bracketing can be recovered from its equivalence class by putting the side with the lower variables on the left at every ⊕. When T and T′ are both in order, rename the three variables of Lemma 12.2 so that i < j < k (the roles in the lemma's proof need not be in index order). Bracketings in order induce bracketings in order, so the two induced bracketings are (x_i ⊕ x_j) ⊕ x_k and x_i ⊕ (x_j ⊕ x_k); with x_i, x_j, x_k = 1, 2, 3 they total 8 and 7, a difference of exactly 1. (With the lemma's roles taken literally the difference can be 2 or 3; the ninth review found this gap.) ∎

**Computed parts (AV-003).** None: the only arithmetic is the three totals above, done by hand. As checks against slips, not part of the proof, `tools/spectrum.py` (about 20 s) confirms: the totals 8, 10 and 7; that the inputs built in the proof separate every pair of bracketings in order for n ≤ 8 (101,415 pairs, each by exactly 1, with Lemma 12.1 holding on every one), and every pair of labelled bracketings up to equivalence for n ≤ 6 (451,608 pairs); and that random inputs separate all C(n − 1) bracketings in order for n ≤ 11 and all (2n − 3)!! classes for n ≤ 8. This is the check behind C-017, whose original script was not kept (IMP-005), rebuilt and extended.

**Relation to known results.** Parts (a) and (b) are, in substance, Theorem 4.3.1 of Huang and Lehtonen, "The associative-commutative spectrum of a binary operation", Discrete Math. 346(10) (2023) 113535 (arXiv 2202.11826): a commutative groupoid with a neutral element is either associative or has associative spectrum C(n − 1) and associative-commutative spectrum D(n − 1) = (2n − 3)!!, the largest possible for a commutative operation (their Lemma 4.2.1 shows that the second implies the first). Their proof is the one above: put the neutral element on all but three variables, and induct on the split at the root. On the non-negative integers 0 is a neutral element of ⊕, so their theorem applies there directly. What this document adds is Lemma 12.1, which lets distinct large powers of 2 stand in for the neutral element on the positive integers (SPEC.md does not allow 0 as an input), and the explicit separating inputs of (c). An earlier version of this section said the result "may well be known, but we have not found it stated"; the ninth review found it. The same argument shows that every non-associative operation with a neutral element, commutative or not, has the Catalan associative spectrum (use Lemma 12.2 in the ordered form and a triple a, b, c with (ab)c ≠ a(bc)); Huang and Lehtonen state this for commutative operations, and we have not found the general statement. Other sources: Csákány and Waldhauser, "Associative spectra of binary operations", Mult.-Valued Log. 5 (2000) 175–200, define the spectrum and prove operations Catalan one by one; Huang and Lehtonen, "Associative-commutative spectra for some varieties of groupoids", Enumer. Combin. Appl. 4(4) (2024) S2R29 (arXiv 2401.15786), Theorem 7.1, use the same substitution for the order of the variables. That a rooted binary tree with labelled leaves is determined by its rooted triples is standard in phylogenetics (Aho, Sagiv, Szymanski and Ullman, SIAM J. Comput. 10 (1981) 405–421; not checked against the paper itself).

In plain terms: there are many ways to bracket a long taxed sum, and the question is whether any two of them always give the same answer whatever numbers are put in. They never do, unless one is just the other with the two sides of some ⊕ swapped. The trick is to switch off all but three of the variables, by setting them to huge, different powers of 2, which pass through the sum without causing any carries. Three variables can be bracketed in only three ways, and with 1, 2 and 3 these give 8, 10 and 7. Any two different bracketings of the long sum disagree on how they group some three variables, and so they give different totals.

## Proposition 13 (C-042, C-043, the series for the chain densities; D is transcendental)

This explains the near misses of Proposition 11 and settles whether D is rational. Notation is that of Proposition 11: the weight w is 1 on every number (which gives D) or 1 on odd numbers and 0 on even ones (which gives D_odd), and w-sum means the sum of w over the terms named. Let T(L) be the w-sum over chain terms ≤ 2^L − 1 (called W(L) there), with T(0) = 0, and Δ(i) = T(i + 1) − T(i). Put a(0) = 1 and a(L) = w(L) for L ≥ 1. Define

    P(x) = the sum of Δ(i) over the positions i of the 1 bits of x,   P(0) = 0.

(a) For every L ≥ 0, Δ(L) = a(L) + T(L) − P(L). This gives every Δ from the earlier ones, with no need to run the chain.

(b) Let e(L) = 2Δ(L) − Δ(L + 1) and let t = τ(L) be the number of trailing 1 bits of L. Then e(L) = a(L) − a(L + 1) + a(t) − P(t). So for w = 1

    e(L) = 1 − P(τ(L)),

and for odd w: e_odd(0) = 1; e_odd(L) = 0 for even L ≥ 2; and e_odd(L) = 1 + [t odd] − P_odd(t) for odd L, where [t odd] is 1 if t is odd and 0 if not.

(c) The densities are

    D     = 1 − Σ_{i≥0} Δ(i)/(2^(2^i) + 1)          =        Σ_{i≥0} e(i)/(2^(2^(i+1)) − 1),
    D_odd = 5/6 − Σ_{i≥0} Δ_odd(i)/(2^(2^i) + 1)    = −1/6 + Σ_{i≥0} e_odd(i)/(2^(2^(i+1)) − 1).

(d) If α and β are rational and not both 0, then αD + βD_odd is irrational. In particular D, D_odd and D_odd/D are irrational.

(e) If α and β are algebraic and not both 0, then αD + βD_odd is transcendental. In particular D, D_odd and D_odd/D are transcendental. (This part uses a published theorem of Duverney and Nishioka, quoted below.)

**The near misses explained.** The numbers e(i) are 1, 0, 1, 0, 1, 0, 1, −1, 1, 0, 1, 0, 1, 0, 1, −1, … and e_odd(i) are 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, … . So

    D     = 1/3 + 1/255 + 1/(2^32 − 1) + 1/(2^128 − 1) − 1/(2^256 − 1) + 1/(2^512 − 1) + …,
    D_odd = −1/6 + 1/3 + 1/15 + 1/(2^64 − 1) + 1/(2^1024 − 1) + … .

The first two terms of D are 1/3 + 1/255 = 86/255, and the start of D_odd is 1/6 + 1/15 = 7/30. Those fractions are the beginnings of series whose next terms are about 2⁻³² and 2⁻⁶⁴. In binary, 1/(2^m − 1) is a single 1 at the end of every block of m digits, which is the pattern of digits noted in Proposition 11.

**Lemma 13.1 (positions add over binary digits).** For x ≥ 0 and any b with x ≤ 2^b − 1, let R_b(x) be the w-sum of the terms strictly after x, up to and including 2^b − 1, on the chain from x. Then P(x) = T(b) − R_b(x).

*Proof.* The chain from x reaches 2^b − 1 by Lemma 11.1 (which allows x = 0), so R_b(x) makes sense. Write P*(x) = T(b) − R_b(x). It does not depend on b: from 2^b − 1 the chain from x and the chain from 1 agree (for b = 0, where 2^b − 1 = 0, both go to 1), so raising b by 1 adds Δ(b) to both T(b) and R_b(x). For x = 0, take b = 0: P*(0) = 0. For x = 1, take b = 1: P*(1) = T(1) = Δ(0). Now let x = 2^i + y with i ≥ 1 and 0 ≤ y < 2^i. By the proof of Lemma 11.2, step(2^i + z) = 2^i + step(z) for z < 2^i − 1, so the terms after x up to 2^(i+1) − 1 are 2^i plus the terms after y up to 2^i − 1. Since i ≥ 1, adding 2^i does not change w, so R_(i+1)(x) = R_i(y). Hence P*(x) = T(i + 1) − R_i(y) = Δ(i) + T(i) − R_i(y) = Δ(i) + P*(y). Removing the 1 bits of x one at a time gives P* = P. ∎

If x is on the chain, P(x) is the w-sum of chain terms ≤ x: for w = 1, its position. For other x, P(x) is the position x would have, counted back from where its chain joins the main one.

*Proof of (a).* For L = 0, Δ(0) = 1. For L ≥ 1, Lemma 11.2 says that the terms counted by Δ(L) are 2^L + y, for y on the chain from L up to 2^L − 1. Their w-sum is w(L) + R_L(L), which is a(L) + T(L) − P(L) by Lemma 13.1. ∎

*Proof of (b).* By (a) for L + 1, and T(L + 1) = T(L) + Δ(L), Δ(L + 1) = a(L + 1) + T(L) + Δ(L) − P(L + 1). So e(L) = Δ(L) − T(L) − a(L + 1) + P(L + 1) = a(L) − a(L + 1) + P(L + 1) − P(L), by (a) again. Adding 1 to L turns its t trailing 1s into 0s and the 0 at position t into a 1. So P(L + 1) − P(L) = Δ(t) − (Δ(0) + … + Δ(t − 1)) = Δ(t) − T(t) = a(t) − P(t), by (a). For w = 1 every a is 1. For odd w: a(0) − a(1) + a(0) − P(0) = 1 at L = 0; for even L ≥ 2, 0 − 1 + a(0) − P(0) = 0; for odd L, t ≥ 1, so 1 − 0 + [t odd] − P_odd(t). ∎

*Bounds.* Δ(i) is at most 2^i, the number of integers in (2^i − 1, 2^(i+1) − 1], so 0 ≤ P(x) ≤ x. By (b), |e(L)| ≤ t + 2 ≤ L + 2 for both weights; for w = 1 the sharper 1 − t ≤ e(L) ≤ 1 holds.

*Proof of (c).* By (a), T(L + 1) = 2T(L) + a(L) − P(L). Dividing by 2^(L+1) and summing from T(0) = 0, D_w = Σ_{L≥0} (a(L) − P(L))/2^(L+1). The sum Σ a(L)/2^(L+1) is 1 for w = 1, and 1/2 + (1/4 + 1/16 + …) = 1/2 + 1/3 = 5/6 for odd w. Next, Σ_L P(L)/2^(L+1) = Σ_i Δ(i)·S_i, where S_i is the sum of 1/2^(L+1) over the L whose bit i is 1 (the terms are all ≥ 0, so the order of summation may be changed). Put X = 2^(2^i). Adding 2^i pairs each L whose bit i is 0 with one whose bit i is 1, and divides the term by X. So S_i is 1/X times the rest of the sum, 1 − S_i, which gives S_i = 1/(X + 1). That is the first form. For the second, write X_i = 2^(2^i), so X_(i+1) = X_i², and use 1/(X + 1) = 1/(X − 1) − 2/(X² − 1):

    Δ(i)/(X_i + 1) = Δ(i)/(X_i − 1) − Δ(i + 1)/(X_(i+1) − 1) − e(i)/(X_(i+1) − 1).

Summing, the first two terms on the right telescope to Δ(0)/(X_0 − 1) = 1, because Δ(i)/(X_i − 1) ≤ 2^i/(2^(2^i) − 1) → 0. So Σ Δ(i)/(X_i + 1) = 1 − Σ e(i)/(X_(i+1) − 1), and the last series converges absolutely, since |e(i)| ≤ i + 2. Hence D = 1 − 1 + Σ e(i)/(X_(i+1) − 1) and D_odd = 5/6 − 1 + Σ e_odd(i)/(X_(i+1) − 1). ∎

*Proof of (d).* Let f(i) = αe(i) + βe_odd(i). It is non-zero for infinitely many i: if α ≠ 0, at every even i ≥ 2, where f(i) = α; if α = 0, at every i ≡ 1 (mod 4), where t = 1 and e_odd(i) = 1 + 1 − Δ_odd(0) = 1, so f(i) = β. Suppose αD + βD_odd is rational; then so is Z = Σ f(i)/(X_(i+1) − 1). Choose a positive integer q such that qZ and all the qf(i) are integers (the f(i) have bounded denominators). For I ≥ 1 let Q = 2^(2^I) − 1 = X_I − 1. For i < I, 2^(i+1) divides 2^I, so X_(i+1) − 1 divides Q. Hence qQ·Z_I is an integer, where Z_I is the sum of the terms with i < I, and so is the number qQ(Z − Z_I). Now take I with f(I) ≠ 0. The remainder Z − Z_I is f(I)/(X_I² − 1) plus terms with i > I, whose sum is at most a constant times I/X_I⁴ in size, because |f(i)| is at most a constant times i + 2. As |f(I)| ≥ 1/q, the first term is larger than the rest for large I, so qQ(Z − Z_I) ≠ 0; but its size is at most a constant times I/X_I, which tends to 0. A non-zero integer cannot be smaller than 1 in size, so this is a contradiction. For the ratio: if D_odd/D = γ were rational, γD − D_odd = 0 would be rational. ∎

*Proof of (e).* The theorem used is the Transcendence Criterion of D. Duverney and K. Nishioka, "An inductive method for proving the transcendence of certain series", Acta Arith. 110 (2003) 305–330. It allows series Σ E_i(x^(r^i))/F_i(x^(r^i)) with polynomials of degree at most some fixed L; the case needed is r = 2 and L = 2. Let K be a number field, E_i(x) = f_i·x² with f_i in K (f_i = 0 is allowed, with ‖0‖ = 1) and F_i(x) = 1 − x², where the logarithm of the size ‖f_i‖ is o(2^i); here ‖f‖ is the larger of the greatest absolute value of a conjugate of f and the least positive integer that makes f an algebraic integer. Let Φ(x) = Σ_{i≥0} E_i(x^(2^i))/F_i(x^(2^i)), a power series with coefficients in K. Then, for α₀ in K with 0 < |α₀| < 1 and F_i(α₀^(2^i)) ≠ 0 for all i, Φ(α₀) is algebraic if and only if Φ(x) is a rational function, that is, a quotient of two polynomials with coefficients in K.

Take K = Q(α, β), f_i = f(i) as in (d), and α₀ = 1/2. Each f(i) is αe(i) + βe_odd(i) with integers of size at most i + 2, so ‖f(i)‖ is at most a constant times i + 2, and its logarithm is o(2^i). Then Φ(1/2) = Σ f(i)/(2^(2^(i+1)) − 1) = Z, which is αD + βD_odd plus β/6. It remains to show that Φ is not a rational function. Expanding, x^m/(1 − x^m) = x^m + x^(2m) + …, so the coefficient of x^n in Φ is g(v), where v is the exponent of 2 in n and g(v) = f(0) + … + f(v − 1). If Φ were rational, its coefficients would satisfy, from some point on, a linear recurrence of some order r with constant coefficients, so any r consecutive coefficients would fix all later ones. For large k, the exponent of 2 in 2^k + j is that in j for 1 ≤ j < 2^k. So the r coefficients just after n = 2^k are the same as the r just after n = 2^(k+1), and then all later ones agree as well: the coefficients at 2^k + j and 2^(k+1) + j are equal for every j ≥ 1. At j = 2^k these are the coefficients at 2^(k+1) and 3·2^k, which are g(k + 1) and g(k). So f(k) = g(k + 1) − g(k) = 0 for every large k. But f(k) ≠ 0 for infinitely many k: at every even k ≥ 2 if α ≠ 0, and at every k ≡ 1 (mod 4) if α = 0, as shown at the start of the proof of (d), which did not use that α and β are rational. This is a contradiction, so Φ is not a rational function. Hence Z, and so αD + βD_odd, is transcendental. If D_odd/D = γ were algebraic, γD − D_odd = 0 would be transcendental, which is absurd. ∎

**Remark (the pattern in e(i) is not periodic).** Up to i = 30 the values for D look periodic with period 8: 1, 0, 1, 0, 1, 0, 1, −1. They are not: e(31) = −2, because τ(31) = 5 and P(5) = Δ(2) + Δ(0) = 3. The value depends only on the number of trailing 1 bits of i, and at i = 2^t − 1 it is 1 − P(t) = 1, 0, 0, −1, −1, −2, −2, −3, −2, −3, −3 for t = 0 to 10. It is unbounded below: e(2^t − 1) = 1 − P(t), and P(2^k) = Δ(k) tends to infinity, because e ≤ 1 gives Δ(k + 1) = 2Δ(k) − e(k) ≥ 2Δ(k) − 1, and Δ(2) = 2. But it grows at most like log i, since |e(i)| ≤ τ(i) + 2. (The brief that led to this proposition suggested the period from the values to i = 22, and warned against assuming it; AV-001.)

**Computed parts (AV-003).** None. Parts (a) to (d) are proved by hand from Lemmas 11.1 and 11.2; part (e) also uses the theorem of Duverney and Nishioka, read in the paper. As checks against slips, `tools/chain_series.py` confirms in exact arithmetic, for both weights: Δ(i) on a direct run of the chain for i < 22; Lemma 13.1 from its definition for every x < 4,096; Δ(L) from the merge points and the formula for e(L) for every L < 1,200; and that the series lies within the interval for each density given by L = 1,200, where changing the sign of the term at i = 7 would take D outside it.

In plain terms: the chain repeats itself, so every number x can be given a "position" on the chain even when it is not a term of it. That position turns out to be very simple: each binary digit of x contributes a fixed amount, whatever the other digits are. Going from L to L + 1 changes only the digits at the end of L, so the correction e(L) depends only on how many 1s L ends with. Putting this together gives the density as a sum of simple fractions 1/3 + 1/255 + 1/(2^32 − 1) + …, with denominators that grow at enormous speed. The fraction 86/255 was never a coincidence: it is the first two terms, and the third is about 2.3 × 10⁻¹⁰. Many of the e(L) are 0, but infinitely many are not, and that is why D is not a fraction. Suppose it were. Stop the sum after some terms: what has been added so far is a fraction whose denominator divides Q = 2^(2^I) − 1. So multiplying everything by Q, and by the denominator of D, would turn the part left over into a whole number. But the part left over is so small, about 1/Q², that after multiplying it is still nearly 0, and it is not exactly 0. A whole number cannot be nearly 0 without being 0. A deeper published theorem says more: D is not the solution of any polynomial equation with whole-number coefficients, so, like π, it is transcendental.

## Proposition 14 (C-044, why a dearest tree can avoid the two maxima)

Write M(n) = max S(n), P(n) for the maximum over i of M(i) ⊕ M(n − i), and v(x) for the number of zeros at the end of x in binary (so 2^v(x) is the largest power of 2 dividing x). Always P(n) ≤ M(n); n is an *exception* if P(n) < M(n).

(a) For w ≥ 1, 1 ⊕ w = w + 1 + v(w + 1). If also w ≡ 3 (mod 4), then 3 ⊕ w = w + 3 + v(w + 1).

(b) For x ≥ 2 and y ≥ 1, (x − 1) ⊕ y = (x ⊕ y) + v(x) − v(x + y) − 1. So lowering one piece by 1 raises the total exactly when v(x) ≥ v(x + y) + 2, and then v(y) = v(x + y): the lowered piece must end in at least two more zeros than the other.

(c) Let n ≥ 2 and d ≥ 1, and suppose M(n − 1) − d is in S(n − 1). Then M(n) ≥ M(n − 1) + 1 − d + v(M(n − 1) − d + 1). If the right-hand side exceeds P(n), then n is an exception, and v(M(n − 1) − d + 1) ≥ d + 1 + v(d); that is, M(n − 1) is exactly d − 1 above a multiple of 2^(d + 1 + v(d)): of 4 for d = 1, of 16 for d = 2.

(d) The same for the piece 3. Let n ≥ 3 and d ≥ 1, and suppose w = M(n − 2) − d is in S(n − 2) and w ≡ 3 (mod 4). Then M(n) ≥ M(n − 2) + 3 − d + v(w + 1). If the right-hand side exceeds P(n), then n is an exception, and v(w + 1) ≥ d + 1. (For d = 1 this condition says nothing new, since w ≡ 3 (mod 4) already gives v(w + 1) ≥ 2. Other w are not covered; none wins for n ≤ 100,000.)

**Proof.** Adding 1 to w turns its v(w + 1) trailing 1s into 0s and the 0 above them into a 1, so

    s(w + 1) = s(w) + 1 − v(w + 1).   (*)

(a) By F3 the carries in 1 + w number 1 + s(w) − s(w + 1) = v(w + 1). If w ≡ 3 (mod 4), then w + 1 ends in 00, so s(w + 3) = s(w + 1) + 1 = s(w) + 2 − v(w + 1), and the carries in 3 + w number 2 + s(w) − s(w + 3) = v(w + 1).

(b) By (*), s(x − 1) = s(x) − 1 + v(x) and s(x + y − 1) = s(x + y) − 1 + v(x + y). Put these in F3: going from x to x − 1 changes the carries by v(x) − v(x + y), and the plain sum by −1. The change is positive exactly when v(x) ≥ v(x + y) + 2. In that case y = (x + y) − x, where x is divisible by a higher power of 2 than x + y, so v(y) = v(x + y).

(c) Write M for M(n − 1) and w = M − d. The total 1 ⊕ w is in S(n), and by (a) it equals the right-hand side; this is the bound. If it exceeds P(n), then M(n) > P(n). Also P(n) ≥ 1 ⊕ M = M + 1 + v(M + 1), so v(w + 1) − d > v(M + 1), that is, v(w + 1) ≥ d + 1 + v(M + 1). In particular 2^(d + 1) divides w + 1 = (M + 1) − d. Since 0 < d < 2^(d + 1), M + 1 and d end in the same number of zeros, so v(M + 1) = v(d), and v(w + 1) ≥ d + 1 + v(d).

(d) The total 3 ⊕ w is in S(n), since 3 = M(2), and by (a) it equals the right-hand side. If it exceeds P(n), then M(n) > P(n). Also P(n) ≥ 3 ⊕ M(n − 2) ≥ M(n − 2) + 3, so v(w + 1) − d > 0. ∎

Part (b) is not used in (c) and (d). It is the general rule for a drop of 1 in either piece of any split, and says when the drop raises that split's own total: when the lowered piece ends in at least two more zeros than the other. That happens for about one pair in six; what is rare is beating P(n), the best of all the splits.

**What is proved and what is computed (AV-003).** The proposition is proved by hand. Parts (c) and (d) give the exact total the move reaches, and a condition that must hold if it beats the maxima; the condition is necessary, not sufficient, because whether the move wins also depends on P(n), which is computed. That *every* exception up to n = 100,000 comes from this move, with small piece 1 or 3, is computed (C-044, `tools/dearest.py`); that it is always so is only conjectured (C-045). Not explained: why the small piece is never larger than 3, and whether there are infinitely many exceptions.

In plain terms: you would expect the dearest total for n ones to come from joining two dearest pieces. Usually it does. But the tax pays for long runs of carries, and a number just *below* a round binary number, such as 279 = 100010111, ends in a run of 1s, so adding 1 to it sets off a chain of carries. For n = 88: M(87) = 280 = 100011000 is the dearest total for 87 ones, and 1 ⊕ 280 = 281. Take the slightly cheaper 279 instead: you lose 1 at the start, but adding 1 now carries three times, giving 283. The best you can do with two maxima is 282. Giving up more than 1 is worth it only if it reaches a much rounder number, which is why it is so rare: a drop of 2 happens only twice in the first 100,000.

## Proposition 15 (C-047, C-048, C-049, sums of ones in any base b ≥ 3)

In this section b ≥ 2 is a fixed base, carries are counted in base b, a ⊕ c = a + c + (number of carries), and S(n) is the set of totals of n ones under this ⊕. Digits are base-b digits. Write φ(v) = v − ⌊v/b⌋, the number of integers from 1 to v that are not divisible by b, and g(n) = n + ⌊(n − 1)/(b − 1)⌋, the n-th positive integer not divisible by b. So φ(g(n)) = n, and φ(v) ≥ n exactly when v ≥ g(n).

(a) For every b ≥ 2, every element of S(n) is at least g(n).

Now let b ≥ 3.

(b) min S(n) = g(n), except that min S(n) = g(n) + 1 for b² − b + 1 ≤ n ≤ b² − 1.

(c) S(n) has exactly one element for n < b² − 1, and S(b² − 1) = {b² + b, b² + b + 1}.

(d) The positive integers in no S(n) are exactly b, 2b, …, b² and b² + 1.

**Lemma 15.1 (one unit carry pays for itself).** For every b ≥ 2 and a, c ≥ 1, φ(a ⊕ c) ≥ φ(a) + φ(c). More exactly, let k be the number of carries. If the units column does not carry, φ(a + c) = φ(a) + φ(c). If it does, φ(a + c + 1) = φ(a) + φ(c), and a + c + 1 is not divisible by b.

*Proof.* Let r and s be the units digits of a and c. If r + s < b, then ⌊(a + c)/b⌋ = ⌊a/b⌋ + ⌊c/b⌋, so φ(a + c) = φ(a) + φ(c). If r + s ≥ b, then ⌊(a + c)/b⌋ is 1 larger, so φ(a + c) = φ(a) + φ(c) − 1. Since b < r + s + 1 ≤ 2b − 1, a + c + 1 is not divisible by b, so φ(a + c + 1) = φ(a + c) + 1 = φ(a) + φ(c). Now φ never decreases, and in the second case k ≥ 1. ∎

**Proof of (a).** φ(1) = 1. By Lemma 15.1 and induction, every v in S(n) has φ(v) ≥ n, so v ≥ g(n). ∎ (For b = 2, g(n) = 2n − 1, and this is another proof of Theorem 1.)

**Checked in Lean (2026-12-16).** The whole of Proposition 15 is also proved in the Lean proof assistant: Lemma 15.1 in its first form and part (a) for every b ≥ 2, with Theorem 1 as the case b = 2, and Lemma 15.2 and parts (b), (c) and (d) for every b ≥ 3 (`lean/`, F-031). Lean checks each step, so what is left to check by eye is the definitions, in `lean/Taxed/Defs.lean`, and the statements; `lean/README.md` lists them. The Lean proof follows the one below, with one simplification: in the last case of Lemma 15.2, when m is not a power of b, it splits m into any two parts that add without a carry, and neither has to be a power of b.

From here on b ≥ 3.

**Proof of (c).** We show three things by strong induction on n: S(n) = {g(n)} for n ≤ b² − b, where g(n) < b² (*); S(n) = {g(n) + 1} = {b² + s + 1} for n = b² − b + s with 1 ≤ s ≤ b − 2; and S(b² − 1) is as stated. S(1) = {1}. Let v = a ⊕ c with a in S(i), c in S(j), i + j = n ≥ 2.

(*) Indeed g(b² − b) = b² − b + (b − 1) = b² − 1, and g(b² − b + s) = b² + s for 1 ≤ s ≤ b − 1.

*Both i, j ≤ b² − b.* Then a = g(i) and c = g(j) are not divisible by b, and φ(a) + φ(c) = n. If the units do not carry, put u = a + c: its units digit is r + s ≥ 2, so it is not 0. If they do, put u = a + c + 1. Either way Lemma 15.1 gives φ(u) = n with u not divisible by b, so u = g(n).

- If n ≤ b² − b, then a + c ≤ u < b², so the b column does not carry. The tax is exactly the units carry, if any, and v = u = g(n).
- If n = b² − b + s with 1 ≤ s ≤ b − 1, then u = b² + s and a + c ≥ b² while a, c < b². So the b column carries, once, and nothing carries above it. So v = u + 1 = b² + s + 1.

*One of them, say i, above b² − b.* Not both can be, since 2(b² − b + 1) > b² − 1. Then i = b² − b + s′ and n = b² − b + s with 1 ≤ s′ < s ≤ b − 1, so j = s − s′ ≤ b − 2 and c = j, while a = b² + s′ + 1 by induction (s′ ≤ b − 2). Here a + c = b² + s + 1. If s ≤ b − 2 nothing carries and v = b² + s + 1. If s = b − 1 the units carry once and v = b² + b + 1.

The first case always occurs (take j = 1 if s = 1, or any split of n with both parts at most b² − b; for example i = b² − b and j = s). The second occurs with s = b − 1 because b ≥ 3: take s′ = 1. So S(b² − 1) = {b² + b, b² + b + 1}. ∎

**Tight numbers.** Call x *tight* if x is in S(φ(x)). By Lemma 15.1, if a and c are tight and x = a ⊕ c has φ(x) = φ(a) + φ(c), then x is tight. This holds in each of these situations:

- (T0) nothing carries;
- (T1) the units carry and nothing else does: x = a + c + 1;
- (T2) the units and exactly one other column carry, and x = a + c + 2 is divisible by b, so that φ(x) = φ(x − 1);
- (T3) exactly one column carries, not the units, and x = a + c + 1 is divisible by b.

If x is tight and not divisible by b, then x = g(φ(x)), so S(φ(x)) contains the bound in (a).

**Lemma 15.2.** Every x ≥ 1 that is not divisible by b is tight, unless b² < x < b² + b.

*Proof.* Write x = Hb² + L with 0 ≤ L < b², and L = tb + r with 1 ≤ r ≤ b − 1.

*H = 0.* The digits 1, …, b − 1 are sums of ones with no carry, so they are tight (T0). For t ≥ 1 use induction on t: x = ((t − 1)b + b − 1) ⊕ r, where b − 1 + r ≥ b, so the units carry, and the b column then holds t ≤ b − 1 and does not (T1).

*b² + b is tight.* It is (b² − 1) ⊕ (b − 1). The units hold 2b − 2 ≥ b and carry, the b column holds b − 1 + 1 and carries, and the total is b² + b − 2 + 2 (T2).

*H = 1 and t ≥ 1.* x = (b² + b) ⊕ ((t − 1)b + r), with no carry (T0).

For H ≥ 2 use strong induction on H, over all L not divisible by b. For each H, some multiples of b (Hb², or y below) are shown tight first; that uses only numbers with a smaller H, and the result for that H and every L follows from them, so nothing is circular.

*H ≥ 2 and H not ≡ 1 (mod b).* First, Hb² is tight: it is ((H − 1)b² − 1) ⊕ (b² − 1). To see this, (H − 1)b² − 1 = (H − 2)b² + (b² − 1). It is tight by induction, or by the cases H = 0 and H = 1 (b² − 1 has b digit b − 1 ≥ 1). The units hold 2b − 2 and carry; the b column holds 2(b − 1) + 1 and carries; the b² column holds the last digit of H − 2 plus 1, which is below b because H ≢ 1. So there are two carries, and the total is Hb² − 2 + 2 (T2). Then x = Hb² ⊕ L with no carry (T0).

*H = bm + 1, m ≥ 1, t ≥ 1.* x = (b² + b) ⊕ (mb³ + (t − 1)b + r) with no carry (T0). The second number has bm in place of H, and bm ≥ 2 is smaller.

*H = bm + 1, m ≥ 1, t = 0, so x = mb³ + b² + r.*

- If m is a power of b, put y = b^e + b² with e ≥ 3, so that x = y ⊕ r with no carry. Then y is tight: it is a ⊕ c with a = (b − 1)b^(e−1) + (b − 2)b + (b − 2) and c = b^(e−1) + b + 1. The units and the b column each hold b − 1 and do not carry. Column e − 1 holds b and carries into the empty column e. Any columns between are empty. The total is b^e + (b² − 1) + 1 = y (T3). Neither a nor c is divisible by b, since 1 ≤ b − 2. For a, the number in place of H is (b − 1)b^(e−3) ≥ 2; for c it is b^(e−3), which is 1 with t = 1 if e = 3, and at least 2 otherwise. Both are smaller than H = b^(e−2) + 1, so a and c are tight by induction or by the case H = 1.
- Otherwise the digits of m sum to at least 2. Split m = m₁ + m₂ with m₁ a power of b, m₂ ≥ 1 and no carry. Then x = (m₁b³ + b² + r) ⊕ m₂b³ with no carry (T0). The first number is tight by induction. The second is bm₂ · b², and bm₂ ≥ 2 is not ≡ 1 (mod b), so it is tight by the first case for H ≥ 2 (bm₂ < H). ∎

**Proof of (b).** Let x = g(n), so φ(x) = n and b does not divide x. If n is not in the range b² − b + 1 to b² − 1, then x is not between b² and b² + b, by (*) and because g increases. So x is tight and in S(n), and by (a) it is the minimum. In the exceptional range, (c) gives min S(n) = g(n) + 1. ∎

**Proof of (d).** *Not reached.* By (c), for n ≤ b² − 1 the elements of S(n) are numbers below b² not divisible by b, or numbers from b² + 2 to b² + b + 1. By (a), for n ≥ b² they are at least g(b²) = b² + b + 1. So b, 2b, …, b² and b² + 1 are never reached.

*Reached: x not divisible by b, x ≠ b² + 1.* By Lemma 15.2, or, for x = b² + r with 2 ≤ r ≤ b − 1, by (c).

*Reached: x = Kb with K ≥ b + 1.* Put q = K − 1 ≥ b. Let p ≥ 1 be the lowest position, other than the units, where q has a non-zero digit, let j = p − 1, and let q₀ be the units digit of q. We write x = (Ab + u) ⊕ (Cb + w) with u, w digits from 1 to b − 1. Neither number is then divisible by b, so both are reached as long as neither is b² + 1. Columns below are those of A, C and q; in the two numbers themselves each is one place further left, after the units digit.

- *j = 0 or q₀ ≥ 1.* Take u = w = b − 1. The units carry, and we need A + C + 1 = q with exactly one carry when the 1 is fed into the last column of A and C; then the total is qb + (b − 2) + 2 = x. If j = 0, the last digits of A and C are b − 1 and q₀, which with the 1 hold b + q₀ and carry once. If j ≥ 1, the last digits are q₀ − 1 and 0, which absorb the 1, and the digits in column j are 1 and b − 1, which carry once. In both cases digit p of q is at least 1, so give A that digit less 1 and all the higher digits of q; with the carry they come to q, and nothing else carries. Neither number is b² + 1, as b − 1 ≠ 1.
- *j ≥ 1 and q₀ = 0.* Take u = b − 2 and w = 1, so the units hold b − 1 and do not carry. We need A + C = q with exactly one carry; then the total is qb + (b − 1) + 1 = x. Let the digits in column j be 1 for A and b − 1 for C, and give A the higher digits as before. C = (b − 1)b^j ≠ b, so the second number is not b² + 1. The first is b² + 1 only if b = 3 and A = 3, that is j = 1 and q = 9, so x = 30; and in base 3, 30 = 12 ⊕ 16 (110 + 121 = 1001, with two carries), where 12 = b² + b and 16 = b² + 2b + 1 are reached. ∎

**Computed parts (AV-003).** None: the proof is by hand. As checks against slips, `tools/base_proof.py` builds every pair used above and verifies it with a column-by-column carry count, for 592,817 numbers in bases 3 to 20, and `tools/base_rules.py` compares (b), (d), the first split and S(b² − 1) with the sets S(n) themselves: in bases 3 to 12 for n ≤ b² + 60 in the quick checks, and in a separate run on files from `taxed-rs --base` in every base from 3 to 40 for n ≤ b² + 2,000. They agree. `review/check_prop15.py` is the reviewer's independent checker (fourteenth review).

**Remark (why base 2 is different).** The proof uses b ≥ 3 in four places: b − 2 is a non-zero digit (Lemma 15.2 and (d)); (b − 1)b^(e−3) ≥ 2 when e = 3 (Lemma 15.2, the number a); 1 and b − 1 are different digits (d); and s′ = 1 ≤ b − 2 (c). In base 2, part (a) still holds, but 10 and 12 are unreachable as well, and n = 7 is an extra exception to the minimum (Corollaries 3 and 4).

In plain terms, in base 10: up to 98 ones, every bracketing gives the same total, and the totals run 1, 2, …, 9, 11, 12, …, skipping every multiple of 10. A sum that would land on a multiple of 10 has a carry out of the units, and the tax pushes it one further. The lemma says this is the best possible: each carry out of the units adds 1 to the total and skips one multiple of 10, and the two cancel exactly. The only trouble is at 100, where a carry runs through two columns and pushes the total two further, so 100 and 101 are both jumped over. Above 101 every number can be reached by some bracketing, multiples of 10 included, though finding one takes most of the work in the proof. Whether the base is prime makes no difference.

## Proposition 16 (C-051, C-052, the dearest totals in any base b ≥ 3)

Notation as in Proposition 15, with M_b(n) = max S(n) in base b, and s(v) the sum of the base-b digits of v. Write L(v) = ⌊v/b⌋ + ⌊v/b²⌋ + …, and ψ(v) = v − L(v). As in Proposition 5, M_b(i + k) ≥ M_b(i) + M_b(k), so M_b(n)/n tends to a limit λ_b, which is also its supremum.

(a) For every b ≥ 2, every v in S(n) has ψ(v) ≤ n. For b ≥ 3 this says v ≤ ((b − 1)n − s(v))/(b − 2). So M_b(n) < (b − 1)n/(b − 2) and λ_b ≤ (b − 1)/(b − 2).

(b) For every b ≥ 4, λ_b = (b − 1)/(b − 2) exactly. The bound in (a) is reached for infinitely many n: whenever n = ψ(b^m − 1), m ≥ 1, the number b^m − 1 is in S(n).

(c) For every b ≥ 2 the chain is not always the dearest bracketing: some n has M_b(n) > chain(n).

**Two facts.** Counting carries in base b as in F3, each carry replaces b units of one column by 1 of the next, so (number of carries in x + y) = (s(x) + s(y) − s(x + y))/(b − 1). Writing v by its digits gives L(v) = (v − s(v))/(b − 1) (Legendre). So L(x + y) = L(x) + L(y) + (number of carries in x + y), and ψ(v) = ((b − 2)v + s(v))/(b − 1).

**Lemma 16.1 (waste).** Let a, c ≥ 1 with tax t. Then ψ(a ⊕ c) = ψ(a) + ψ(c) − w, where w = L(t) + (number of carries when t is added to a + c) ≥ 0. Call w the *waste*. It is 0 exactly when t < b and the last digit of a + c plus t is less than b.

*Proof.* L(a ⊕ c) = L(a + c) + L(t) + (carries in (a + c) + t) = L(a) + L(c) + t + w. Subtract from a ⊕ c = a + c + t. And L(t) = 0 exactly when t < b. ∎

**Proof of (a).** ψ(1) = 1, so by the lemma and induction ψ(v) ≤ n for v in S(n). For b ≥ 3 put in the formula for ψ, and s(v) ≥ 1. ∎

Call v *lossless* if it is in S(ψ(v)). So 1 is lossless, and if a and c are lossless and a ⊕ c has no waste, a ⊕ c is lossless.

**The numbers used in (b).** Let b ≥ 4. For j ≥ 1 define the *landing* ℓ(j): ℓ(j) = j for j < b, and for j ≥ b, ℓ(j) is the number with the j − b + 3 digits 1 2 … 2 3 3 (so 133, 1233, 12233, …). For j ≥ b:

- (L1) ℓ(j) has at most j − 1 digits, because b ≥ 4, and its first digit is 1.
- (L2) its last two digits are 33, and 33 in base b is 3b + 3, with b ≤ 3b + 3 < b².

For a positive multiple M of b let ν(M) be the number of zeros at the end of M. Call M a *base point* of x if M ≤ x < M + b^ν(M). Call x ≥ 1 *good* if x − M ≥ ℓ(ν(M)) for every base point M of x. In words: just above a multiple of b^j there is a gap, of length ℓ(j), with no good numbers. Taking M to be x with its last digit replaced by 0 shows that a good number never ends in 0.

- (G) A number with no digit 0 is good. Its base points are found by replacing its last i digits by zeros, with ν(M) = i, and what is removed has i non-zero digits. That is at least 1 for i = 1, at least b + 1 > i for 2 ≤ i < b, and more than ℓ(i) for i ≥ b by (L1).

**Lemma 16.2.** For b ≥ 4 every good number is lossless.

*Proof.* Strong induction on x. The numbers 1, …, b − 1 are sums of ones with no carry. Let x > b be good. In each case we give good a, c < x with a ⊕ c = x and no waste. Note first that if K and M are both multiples of b^i, K < M and K + b^i > M − 1, then K = M − b^i.

*Case A: x = M + ℓ(j) for some base point M with j = ν(M) ≥ 2.* Choose such an M with j as large as possible. If K < M is a base point of x with i = ν(K) > j, then x − K > ℓ(i), because equality would contradict the choice of j. (*)

*A1: j < b.* Take a = M − 1, c = 1. The last j digits of a are b − 1 and the next is not, so there are j carries, and x = M + j with no waste. Is M − 1 good? Let K be a base point of M − 1, and i = ν(K).

- If i ≤ j, then K = M − b^i, and M − 1 − K = b^i − 1 ≥ i = ℓ(i).
- If i > j, then M < K + b^i (both are multiples of b^j, and M = K + b^i would make M a multiple of b^i), so x < K + b^i too, K is a base point of x, and M − K + j > ℓ(i) by (*). If i < b, then M − K − 1 ≥ b² − 1 ≥ i. If i ≥ b, write ℓ(i) = Qb² + 3b + 3. Since M − K is a multiple of b² and j < 3b + 3, M − K > Qb², so M − K − 1 ≥ Qb² + b² − 1 ≥ ℓ(i).

*A2: j ≥ b.* Take a = (M − b^(j−1)) + a′ and c = b^(j−1) + c′, where a′ and c′ have j − b + 2 digits:

    a′ = 3 1 … 1 2,   c′ = (b − 1) 1 … 1 (b − 2)     (for j = b: 32 and (b − 1)(b − 2)).

The carries in a + c: the units hold b and carry. If j > b, the next column holds 1 + 1 + 1 = 3 and the other middle columns 2, and the first column of a′ and c′ holds b + 2 and carries, leaving 2 and putting 1 in the next column. If j = b, that first column holds b + 2 and the carry, leaves 3, and again puts 1 in the next column. That next column is column j − b + 2 ≤ j − 2, as b ≥ 4, so it holds only this 1 and nothing carries there. Column j − 1 holds (b − 1) + 1 and carries. Column j holds the last non-zero digit d of M, as (d − 1) + 1, and does not carry. So t = 3, and a + c = M + (1 2 … 2 3 0). Adding 3 gives M + ℓ(j) = x with no carry. No waste.

*c is good.* A base point K > b^(j−1) comes from replacing the last digits of c′, which has no digit 0, so (G) applies. For K = b^(j−1), c′ ≥ ℓ(j − 1): if j = b, c′ has two digits and is more than b − 1; if j > b, c′ and ℓ(j − 1) have the same number of digits and the first digits are b − 1 and 1. A multiple K < b^(j−1) has K + b^ν(K) ≤ b^(j−1) and is not a base point.

*a is good.* For K ≥ M − b^(j−1) the argument is the same, with a′, whose first digit is 3. Let K < M − b^(j−1) be a base point of a, and i = ν(K). If i ≤ j − 1, then K + b^i ≤ M − b^(j−1), so K is not a base point. So i ≥ j, and M − K is a positive multiple of b^j. If i = j, then a − K > b^j − b^(j−1) > ℓ(j) by (L1). If i > j, then as in A1 K is a base point of x, and M − K + ℓ(j) > ℓ(i) by (*). Write ℓ(i) = Qb^j + ρ with 0 ≤ ρ < b^j. The digit of ρ in column j − 1 ≥ 3 is 0, 1 or 2, so ρ < 3b^(j−1) ≤ (b − 1)b^(j−1). Also ρ > ℓ(j): if ℓ(i) has at most j digits, then Q = 0 and ρ = ℓ(i) > ℓ(j); otherwise ρ is the last j digits of ℓ(i), all of them 2 or 3, and ℓ(j) has fewer digits by (L1). So M − K > Qb^j, hence M − K ≥ (Q + 1)b^j, and a − K > (Q + 1)b^j − b^(j−1) = Qb^j + (b − 1)b^(j−1) > ℓ(i).

*Case B: no such base point.* So x − K > ℓ(i) for every base point K of x with i = ν(K) ≥ 2.

- *Last digit at least 2.* Take a = x − 1, c = 1: no carry, no tax. Base points of x − 1 are base points of x, and x − 1 − K ≥ ℓ(i) if i ≥ 2. If i = 1, then x − 1 − K is the last digit of x − 1, which is at least 1.
- *Last digit 1.* Then x − 1 is a base point with x − (x − 1) = 1, so ℓ(ν(x − 1)) = 1 and ν(x − 1) = 1: the second digit of x is not 0. Take a = x − 2, c = 1. The last digit of x − 2 is b − 1, so the units carry, and the next column does not since x − 1 is not a multiple of b². So t = 1, x = (x − 1) + 1, and there is no waste. Let K be a base point of x − 2, i = ν(K). If i = 1, x − 2 − K = b − 1 ≥ 1. If i ≥ 2, K is a base point of x, because neither x − 1 nor x is a multiple of b². So x − K ≥ ℓ(i) + 1, and we need x − K ≠ ℓ(i) + 1. The last digit of x − K is 1. If i ≥ b, the last digit of ℓ(i) is 3, not 0. If i < b, ℓ(i) = i is not a multiple of b. ∎

**Proof of (b).** All digits of v = b^m − 1 are b − 1, so v is good by (G), and lossless: v is in S(n) with n = ψ(v) = ((b − 2)v + s(v))/(b − 1), where s(v) = m(b − 1). So M_b(n)/n ≥ v/n = (b − 1)v/((b − 2)v + m(b − 1)), which tends to (b − 1)/(b − 2) as m grows. With (a), λ_b = (b − 1)/(b − 2). ∎

**Proof of (c).** In base 2, M(4) = 8 and chain(4) = 7. In base 3, M(19) = 33 and chain(19) = 32 (computed; see below). Let b ≥ 4. The chain goes from x to x + 1 + τ, where τ is the number of digits b − 1 at the end of x. We show that a step from x wastes at least k, where k is the number of multiples of b^b in the range x + 1 to x + 1 + τ.

- If τ = 0, then x + 1 does not end in 0, so k = 0.
- If 1 ≤ τ < b, then x + 1 is a multiple of b^τ but not of b^(τ+1), so it is not a multiple of b^b. The next multiple of b^τ after it is x + 1 + b^τ > x + 1 + τ. So k = 0.
- If τ ≥ b, then x + 1 is a multiple of b^b, so k = 1 + ⌊τ/b^b⌋. The waste is at least L(τ) ≥ ⌊τ/b⌋ ≥ 1. That is enough if τ < b^b. If τ ≥ b^b, then ⌊τ/b⌋ ≥ 2⌊τ/b^b⌋ ≥ 1 + ⌊τ/b^b⌋.

The steps from 1 up to chain(n) cover every integer from 2 to chain(n) once, so the total waste is at least ⌊chain(n)/b^b⌋ > chain(n)/b^b − 1 ≥ n/b^b − 1. By Lemma 16.1, ψ(chain(n)) < n(1 − b^(−b)) + 1. Hence chain(n)/n is at most (b − 1)/(b − 2) · (1 − b^(−b)) + O(1/n), and for large n it is below λ_b by a fixed amount, while M_b(n)/n tends to λ_b. ∎

**Base 3 is different.** In base 3 exactly 40 numbers are lossless, and the largest is 134 (computed). The search covers every number up to 1,000, and that is enough. Let v > 1 be lossless, so v = a ⊕ c with a in S(i), c in S(k) and i + k = ψ(v). Since ψ(v) = ψ(a) + ψ(c) − w, ψ(a) ≤ i and ψ(c) ≤ k, all three are equalities with w = 0: a and c are lossless and the tax is at most 2. If v were the least lossless number above 1,000, then a and c would be at most 134, and v at most 134 + 134 + 2 = 270, a contradiction. So the proof of (b) has no counterpart. In fact λ_3 < 2: Proposition 17 shows 1.97357 < λ_3 < 1.97405.

**Computed parts (AV-003).** (a) and (b), and (c) for b ≥ 4, are proved by hand; (c) for b = 2 and b = 3 uses one small computed value each, and the remarks on base 3 are computed. `tools/base_dearest.py` checks Lemma 16.1 on random numbers, (a) on S(n) in bases 3 to 7, the pairs of Lemma 16.2 for about 149,000 good numbers in bases 4 to 12, some with over 100 digits, and the base 3 count. `review/check_prop16.py` is the reviewer's independent checker (sixteenth review).

In plain terms: every carry costs 1, but the tax itself adds to the total, and in base b each unit of tax can feed later carries. Add up what one 1 can ever give: 1, then 1/(b − 1) of a carry from it, then the same share of that tax, and so on. The sum is (b − 1)/(b − 2): 9/8 in base 10, so a million ones total at most 1,125,000. In base 2 the shares do not shrink and this argument gives no bound, which is why λ is so much harder there. Nothing is lost as long as each tax is a single digit and is added without a new carry. The chain manages this until it meets a multiple of b^b, where the tax first reaches b. From base 4 up there is always a detour round such points. In base 3 there is no room for one.

## Proposition 17 (C-053, C-055, the dearest ratio in base 3, computer-assisted)

Carries are counted in base 3, s is the sum of the base-3 digits, and ψ, *waste* and λ_3 are as in Proposition 16.

(a) λ_3 ≤ 81/41 < 1.97561. So λ_3 < 2, and the formula (b − 1)/(b − 2) of Proposition 16(b) fails for b = 3.

(b) λ_3 ≤ 17496/8863 < 1.97405.

(c) λ_3 ≥ 118381/59983 > 1.97357.

**Waste and totals.** Let W be the total waste of a bracketing of n ones with value v, that is the sum of the wastes of its additions. Lemma 16.1 gives ψ(v) = n − W, and ψ(v) = (v + s(v))/2 in base 3. So

    v + s(v) = 2n − 2W.     (1)

To bound v we must show that W grows in proportion to v. For one addition with tax t, the waste is w = L(t) + (carries when t is added to a + c) = (t − s(t))/2 + (s(a + c) + s(t) − s(a ⊕ c))/2, so

    2w = t + s(a + c) − s(a ⊕ c).     (2)

**Lemma 17.1.** Let q = 3^k and ρ ≥ 0, and let Y be a table of q numbers Y(0), …, Y(q − 1) with Y(1) = 0. Suppose that for all residues i, j and all integers t ≥ (number of carries in the last k columns of i + j),

    Y(l) + ρ(ε + d) ≤ Y(i) + Y(j) + t + s(m) − s(l) − s(d),     (∗)

where i + j = εq + m and m + t = dq + l with 0 ≤ m, l < q. Then every bracketing of value v has 2W ≥ ρ⌊v/q⌋ + Y(v mod q), and λ_3 ≤ 2q/(q + ρ).

*Proof.* Put F(v) = ρ⌊v/q⌋ + Y(v mod q). We show F(a ⊕ c) ≤ F(a) + F(c) + 2w for every addition. Write a = Aq + i, c = Cq + j, where A or C may be 0, and let t be the tax. Then a + c = Pq + m with P = A + C + ε, and a ⊕ c = (P + d)q + l, so F(a ⊕ c) − F(a) − F(c) = ρ(ε + d) + Y(l) − Y(i) − Y(j). By (2), 2w = t + s(P) + s(m) − s(P + d) − s(l) ≥ t + s(m) − s(l) − s(d), since s(P + d) ≤ s(P) + s(d). The tax t is at least the number of carries in the last k columns, so (∗) applies and gives the claim. Since F(1) = Y(1) = 0 (for k ≥ 1), induction over the bracketing gives 2W ≥ F(v).

Now by (1), v ≤ 2n − 2W ≤ 2n − ρ⌊v/q⌋ − min Y < 2n − ρv/q + ρ − min Y. So v(1 + ρ/q) ≤ 2n + a constant. Divide by n and let n grow. ∎

**The unbounded tax.** (∗) has to hold for every large t. Here Y(i) + Y(j) ≥ 2 min Y, Y(l) ≤ max Y, s(m) ≥ 0, ε ≤ 1, s(l) ≤ 2k, s(d) ≤ d, and d ≤ 1 + t/q because m < q. So (∗) follows from t ≥ 2k + (1 + ρ)(1 + t/q) + ρ + max Y − 2 min Y, that is

    t(1 − (1 + ρ)/q) ≥ 2k + 1 + 2ρ + max Y − 2 min Y,     (3)

and only the finitely many smaller t need checking, one by one.

**Proof of (a).** Take k = 4, so q = 81, and ρ = 1, with this table of Y (each row gives nine residues in order):

     0–8     6   0   0   2   0   0   2   0   0
     9–17    3   3   0   2   0   0   2   0   0
    18–26    3   2   0   2   0   0   1   0  −1
    27–35    5   4   3   1   1   1   1   1   0
    36–44    3   3   0   2   0   0   1   0   0
    45–53    3   2   0   2   0   0   1   0  −1
    54–62    5   4   2   1   1   1   1   1   0
    63–71    3   2   0   2   0   0   1   0   0
    72–80    3   2   0   2   0   0   1   0   0

Here max Y = 6 and min Y = −1, so by (3), (∗) holds for t ≥ 20. For t < 20 it is checked for all 3,321 pairs i ≤ j by `tools/base3_bound.py`, in whole numbers. So 2W ≥ ⌊v/81⌋ + Y(v mod 81), and λ_3 ≤ 162/82 = 81/41. ∎

**Proof of (b).** The same with k = 7, so q = 2,187, and ρ = 115/4. The 2,187 entries of Y, multiples of 1/4 between 0 and 129/4, are in `data/certificate_base3.json`. By (3), (∗) holds for t ≥ 107. For t < 107 the same program checks it for all 2,392,578 pairs. So λ_3 ≤ 4374/(2187 + 115/4) = 17496/8863. ∎

**Proof of (c).** λ_3 is the supremum of M_3(n)/n, so any one bracketing gives a lower bound. `data/certificate_base3_lower.txt` gives a bracketing of 59,983 ones with total 118,381, in 329 steps, and `tools/base3_bound.py` rebuilds it. ∎ (By the exact run of `taxed-rs` to n = 60,000, 118,381 is also the largest total of 59,983 ones. The bound does not need that.)

**How the tables were found.** For a given k and ρ, start from Y(1) = 0 with every other entry infinite, and lower Y(l) whenever (∗) fails. If this settles, the result is a table that satisfies (∗). Its entries are the largest possible for that k and ρ: a table that satisfies (∗) with Y(1) = 0 starts below the one being lowered, and stays below it at every step, because each new value is the right side of (∗), which only grows when the entries do. `tools/base3_bound.py --find 4 1 1` does it in under a second. If ρ is too large it never settles. The correctness of the bounds does not depend on this search.

**Computed parts (AV-003).** (a) and (b): the inequality (∗) for the finitely many cases named above, in exact integers. (c): the 329 additions of one bracketing, which the reviewer's program found. The rest is by hand. `review/check_prop17.py` is the reviewer's independent checker of (a) and (b) (eighteenth review). An unchecked search with k = 8 suggests that the method gives about 1.97376 there, so the truth is probably between 1.97357 and 1.97376. The exact value is not known.

In plain terms: in base 3, waste cannot be avoided for long. Every time a total climbs past another multiple of 81, the bracketing must have wasted at least half a unit on average. One table of 81 small numbers keeps the account: it says how far ahead or behind a number can be, according to its last four base-3 digits. Since each wasted unit costs 2 in the final total, the totals fall behind 2n by a fixed share.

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

The certificates of Propositions 8 and 10 are checked exactly by `tools/verify_potential.py` and `tools/verify_potential_flag.py`, and Corollary 9's by `tools/lambda_lower.py`. For Propositions 8 and 10 these checks are part of the proof (AV-003), as is `tools/chain_density.py` for Proposition 11. `tools/spectrum.py` and `tools/chain_series.py` check Propositions 12 and 13 against slips; those proofs do not depend on them.

The checks above for Theorem 2 and Corollary 6 guard against slips in the algebra; those proofs do not depend on them, except for the base cases 9 ≤ n ≤ 64 of Theorem 2, which are computed. The computer-assisted results (Propositions 8, 10 and 11, Corollary 9) do depend on their scripts, as each one's "Computed parts" says.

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

### Fourth review, 2026-12-03

A separate agent, given this document, SPEC.md, C-037 and the certificate, refereed Proposition 8. It wrote its own exact checker from the text before reading `tools/verify_potential.py`. Its code is `review/check_prop8.py`; it shares nothing with `tools/` or `taxed-rs/`.

- Verdicts: Lemma 8.1 correct; Lemma 8.2 correct; the reduction to finitely many cases correct (every real pair is covered); the computation correct; Proposition 8 and C-037 correct with gaps. No fatal or major errors.
- The issues were: the bound rounded down to 3.36842 in several places, slightly overclaiming; the explicit bound M(n) ≤ (64n − 45)/19 left unstated (now the Remark); an unjustified "so" about more digits not helping; loose wording where the exhaustive range meets the tail; the symmetry used to halve the pairs not stated; and the project's direct test sampling only odd random pairs. Seven issues in all, all minor or cosmetic, all repaired in this revision.
- Independent confirmations: E ≤ 0 exactly over all ordered low-bit pairs and ch ≤ 8,191, with maximum 0 attained 1,745 times; its own tail argument, with the crude bound negative from j = 5; the inequality on 515,434 real pairs with maximum slack 0 at (1, 1); all 30,000 rows of `data/results.csv` consistent; its own brute force agrees with M(n) for n ≤ 40.

### Fifth review, 2026-12-03

A separate agent, given this document, SPEC.md, C-038 and the certificate, refereed Corollary 9. It wrote its own checker before reading `tools/lambda_lower.py`. Its code is `review/check_cor9.py`; it shares nothing with `tools/` or `taxed-rs/`.

- Verdicts: Corollary 9 correct; C-038 correct with gaps. No fatal errors.
- One major issue: the lower bound was rounded up to 3.33528 in C-032, ROADMAP.md and CLAUDE.md, and printed as 3.335279835 by `tools/lambda_lower.py` and FEATURES.md. Both are above the proved value 3.33527983465…, so both overclaimed. Fixed, and the failure mode is now AV-012.
- Minor issues: the 3.33511 / 3.33520 / 3.33523 figures not labelled as dearest-halves lower bounds; the step V ∈ S(2^100 × 298,679) left implicit; C-038's falsification condition tied to one script; older statements quoting the superseded 3.33490 without a cross-reference. All repaired in this revision.
- Independent confirmations: the certificate's 4,308 splits form a valid bracketing of exactly 298,679 ones with total 996,166; 100 doublings, each checked to equal 2v + s(v), give V = 1262805697608710559946003977320175232 and the ratio 3.33527983465…, which is at least 3.3352798 and below 3.33528; its own dearest-halves recursion to 100,000 agrees with all 1,231 certificate block sizes in that range.

### Sixth review, 2026-12-03

A separate agent, given this document, SPEC.md, C-039 and the certificate, refereed Proposition 10. It wrote its own exact checker before reading `tools/verify_potential_flag.py`. Its code is `review/check_prop10.py`; it shares nothing with `tools/` or `taxed-rs/`.

- Verdicts: Proposition 10 correct; C-039 correct. No fatal errors; nothing touches the proof.
- One major issue: the plain-terms paragraph said the cap "drops from 3.3684 to 3.3391", rounding both upper bounds down (AV-012, third occurrence). Fixed.
- Minor issues: README still quoted λ < 3.36843; the count of non-small pairs was 49,152 instead of 48,896; the tail sentence called the bound decreasing in c, when what decreases is its maximum on each range, and only from j = 4; h0(0) not marked as unused; the slip check had no adversarial pairs; "Why the flag helps" rested on an unsaved floating-point dual and was imprecise; "What did not help" overstated what the searches show. All repaired in this revision.
- Independent confirmations: every case of Lemma 10.1 in exact arithmetic, with ch up to 8,191 and its own tail from 2^13, maximum E = 0; Φ(1) = 269/115, so λ ≤ 384/115; least Φ over large x is 151/23, at x = 128; 2.7 million real pairs, including adversarial families, satisfy the inequality; no n ≤ 30,000 breaks M(n) ≤ (384n − 269)/115. Its case handling is equivalent to the author's.

### Seventh review, 2026-12-12

A separate agent, given this document, SPEC.md, C-024, C-026 and C-040, refereed Proposition 11. It wrote its own exact checker before reading `tools/chain_density.py` or the Rust counter. Its code is `review/check_prop11.py`; it shares nothing with `tools/` or `taxed-rs/`.

- Verdicts: Proposition 11 correct with gaps; the refutation of C-026 correct (it needs only the limit along x = 2^L − 1); C-040 correct with gaps; C-024's move to Supported justified.
- One major issue: the Remark explained the near miss by "stopping the Fermat series early", which is false (the partial sums are 2/3, 7/15, 89/255, …, and the first neglected term is 2.56 × 10⁻⁹, not 2.3 × 10⁻¹⁰). Replaced by the computed description D = 86/255 + 1/(2^32 − 1) + ε, also in CLAIMS.md and ROADMAP.md.
- Minor issues: interval width misstated (now below 6.3 × 10⁻¹¹⁸ with L < 400); the step to all x only sketched (now written out); the gap 2.328… × 10⁻¹⁰ rounded up to 2.33 (AV-012); Machine checks did not list the script; the script did not check D_odd/D ≠ 119/172, used skippable asserts and rounded printing, and had an off-by-one in its docstring; C-024's false aside not flagged; two wordings overstated. All repaired in this revision.
- Independent confirmations: Lemma 11.1 for all y < 2^20; m(s) ≤ 2s − 1 for all s < 2^16; Lemma 11.2 for L ≤ 20 by direct comparison; its own recursion against a direct run of the chain for L ≤ 26, and T(40) = 370,815,686,500, equal to the Rust count; D and D_odd to 70 places, equal to the author's; 86/255, 7/30 and 119/172 all excluded; max |c(L)|/L = 0.43 for L < 400.

### Eighth review, 2026-12-12

A separate agent running a different model (Claude Sonnet; all earlier reviewers were Claude Opus, like the author), given `note/taxed.tex`, refereed the short note, judging it on its own before comparing it with this document. Its code is `review/check_note.py`; it shares nothing with `tools/` or `taxed-rs/` and counts carries column by column.

- Verdicts: every result in the note correct; the step to all x in the chain section correct with gaps. No fatal or major issues.
- Issues, all minor or cosmetic (eleven): two unsafe roundings (width 6.2 × 10⁻¹¹⁸, "within 2⁻¹¹⁸⁹"), also in Proposition 11 here; the near-miss pattern holds for 124 binary digits, not 128, also here; step(x) wrongly justified by F1, also here; |c(L)| ≤ 2L unproved and the step to all x sketched in the note; the 10/3 conjecture misattributed to the data to 30,000; "proportional" for growth that is linear with an offset; the unreproducible C-017 check not flagged; notation clashes; an unclear case list for Proposition 10; computed parts and certificate formats not fully listed; table spacing. All repaired in the note, and here where they applied. While fixing them, the author found that ε′ > 0 needs L < 1200, which the Remark of Proposition 11 now says, and a missing constant in the step to all x, now added.
- Independent confirmations: Table 1, the window from n = 9 and the five unreachables, by brute force to n = 100; Theorem 2's four cases for every n from 65 to 19,999; Table 2, the hole records and the 110 dearest-tree exceptions from `results.csv`; both bracketing certificates, including the 100 doublings (ratio 3.3352798346…); both potential certificates re-verified exactly; the chain's terms, recursion, densities and exclusions.

### Ninth review, 2026-12-12

A separate agent running Claude Sonnet, given Proposition 12, the definitions, C-017, C-025, C-041 and the note's version, refereed Proposition 12 before reading `tools/spectrum.py`. Its code is `review/check_prop12.py`; it shares nothing with `tools/` or `taxed-rs/` and counts carries column by column.

- Verdicts: Lemma 12.1 correct; Lemma 12.2 correct; Proposition 12 correct, with a gap in the "differ by exactly 1" claim.
- One major issue, of scholarship not correctness: parts (a) and (b) are, for commutative operations with a neutral element, Theorem 4.3.1 of Huang and Lehtonen (Discrete Math. 2023), with the same proof, where this document had said the result was not found stated. Checked by the author in the paper's text. "Relation to known results" rewritten, in the note too, with the citation; the new part is Lemma 12.1.
- Minor issues: the "exactly 1" claim needs the triple renamed into index order (with the lemma's roles taken literally the difference can be 2 or 3); (a) overclaimed "the only identity" (only full linear terms are covered); the general neutral-element claim is stated in print only for commutative operations; two citations not checked against the papers (the 2024 journal reference was later confirmed from the arXiv abstract page; Aho et al. was not). All repaired.
- Independent confirmations: the values 8, 10 and 7 by hand; Lemma 12.1 on 6,000 random trials including K just large enough, and shown to fail in 720 of 2,000 trials with K one too small (so the test can detect errors); every pair of bracketings in order separated, by exactly 1, for n ≤ 7 (9,609 pairs); every labelled pair for n ≤ 5, random pairs for n ≤ 8, and all 945 classes at n = 6; the counts (2n − 3)!! and C(n − 1).

### Tenth review, 2026-12-15

A separate agent running Claude Sonnet refereed Proposition 13 and C-042 and C-043, with the text of Duverney and Nishioka's paper to hand. Its code is `review/check_prop13.py`; it shares nothing with `tools/` or `taxed-rs/`, and was written without reading `tools/chain_series.py`.

- Verdicts: Lemma 13.1 and parts (a) to (d) correct; (e) correct with gaps in the exposition. Every hypothesis of the cited criterion (Theorem 6 in the paper) checked and met. No fatal or major issues.
- Eight minor or cosmetic issues: the quoted theorem left r = 2, L = 2 and the case f_i = 0 implicit; the contradiction in (e) did not repeat why f(k) ≠ 0 infinitely often; "unbounded below" was not justified; the plain-terms account of irrationality was unclear; C-042 did not give e_odd explicitly; and three points of wording. All repaired.
- Independent confirmations, in exact arithmetic for both weights: Lemma 13.1 from its definition for every x < 4,096; (a) against a direct run of the chain for L ≤ 20; (b) for L < 1,500; finite forms of each step of (c); and the coefficient argument of (e) by brute force.
- The reviewer recognised no part as already known, beyond the standard use of the cited criterion. That is not a literature search (AV-005).

### Eleventh review, 2026-12-15

A separate agent running Claude Sonnet refereed Section 4 of the short note (the chain, with the note's version of Proposition 13), first from the note alone. It added no code to `review/`; its recomputations were throwaway scripts.

- Verdicts: every result correct; the new subsection correct with gaps left by shortening the proofs. Nothing fatal.
- One major issue, of presentation: the conditions of Duverney and Nishioka's criterion were not stated or visibly checked. Now stated in full, with the data that meet them.
- Other issues, minor or cosmetic, all repaired in the note: the irrationality paragraph, the values of η_odd, the bound Δ(i) ≤ 2^i and the chain from 0 spelt out; "nine decimal places" corrected to eight, here too (BUG-009); the list of hand-proved lemmas completed and the direct count's program named; symbols that clashed with other sections renamed; the date updated.
- Literature: web searches for the chain, its step rule, its density and the series found no earlier source. A failed search does not show that the result is new (AV-005). The OEIS entries A010062 and A233271 are still to be compared by hand.

### Twelfth review, 2026-12-15

A separate agent running Claude Sonnet refereed Proposition 14 and claims C-044 to C-046. Its code is `review/check_prop14.py`.

- Verdict: correct with repairs of scope and wording; no error in any step.
- Six issues, five minor and one cosmetic, all repaired. Only the piece 1 was treated, although 31 exceptions use only the piece 3: part (d) added. The condition in (c) was described as saying when the move works; it is only necessary. C-046 credited (c) with "a multiple of 16", which it did not then give: (c) is now sharpened to 2^(d + 1 + v(d)), which does. C-046's "Equivalently" was not justified. An assertion in `tools/dearest.py` could not see extra exceptions in a longer run. One ambiguous "it".
- Part (d) and the sharper form of (c) were written in answer to the review, so this reviewer did not see them; the thirteenth review covered both. Both agree with all the data to n = 100,000 (343 wins by the piece 1 and 111 by the piece 3, no violations).
- Confirmed without the author's data: (a) and (b) over wide ranges; S(n) from the definition for n ≤ 700, which covers n = 88 and 583; the bound in (c) for n ≤ 200. Confirmed from the data of `taxed-rs`: the 374 exceptions, their excesses and every way of reaching them, and the two failures of C-046, with the reviewer's own recursion.
- Not checked: the maxima for n > 700 by anything that does not start from `taxed-rs` output (AV-002). The reviewer's recursion gives the same maxima to n = 100,000, but it yields only lower bounds.
- Literature: two web searches found no earlier source for the mechanism. A failed search does not show that the result is new (AV-005).

### Thirteenth review, 2026-12-15

A separate agent running Claude Sonnet refereed Section 3.2 of the note, first from the note alone, together with Proposition 14(c) and (d) as they stand here. It added no code to `review/`; its recomputations were throwaway scripts.

- Verdict: correct, including the two pieces written after the twelfth review. No mathematical error.
- Nine issues, all minor or cosmetic and all repaired: the last step of (c) written out; the condition in (d) noted as empty for d = 1; the uncovered case w ≢ 3 (mod 4) stated; the remark here that (b) shows a drop "rarely helps" corrected; in the note, the table's introduction, two clashing symbols, a row in the table of checks, the acknowledgements, and which independent checks the repository can repeat.
- Confirmed from the definition, without the project's data: S(n) for n ≤ 700, and (c) on all 318,606 pairs (n, d) there. From the `taxed-rs` data: every number in the section, and (c) and (d) for n ≤ 100,000 and d ≤ 3,000, with no violations.
- Not checked: any S(n) beyond n = 700 independently (AV-002). The first exception to use the piece 3 is n = 2,467, so (d) has been tested at a win only on `taxed-rs` data; its proof does not depend on them. (Closed later the same day: `review/recompute.c` recomputed every S(n) to n = 100,000 independently, with no mismatch; F-028.)

### Fourteenth review, 2026-12-15

A separate agent running Claude Sonnet refereed Proposition 15 and claims C-047 to C-050 and C-010, by hand first. Its code is `review/check_prop15.py`.

- Verdict: every part correct, with no mathematical error.
- Nine remarks, all minor or cosmetic. Repaired: a fourth place where b ≥ 3 is used; the order of the induction in Lemma 15.2; two clarifications in (c) and (d); what the quick checks do and do not cover; loose phrases in the plain-terms paragraph; C-010's wording. One, on a terse line in Lemma 15.1, needed no change.
- Confirmed independently: Lemma 15.1 in bases 2 to 16; (a) to (d) against S(n) computed from the definition in bases 2 to 8, 10, 11 and 13; every construction, with the exact columns that carry, on ranges and on numbers of up to 60 digits. Ten planted errors were all caught.
- Not checked: the evidence behind C-050, and the `taxed-rs` files.
- Literature: web searches found no earlier source, but the reviewer read only search summaries. The author's Claude then searched again and looked through the texts of the nearest papers the same day. None adds the carries back into the sum, or has the minimum, the unreachable numbers or Lemma 15.1:
  - Cera Da Conceição (J. Integer Sequences 26, 2023, 23.9.7; arXiv 2410.04857): carries in bracketed sums in prime bases, kept as a separate count, which is then the same for every bracketing.
  - Alekseyev and Sloane, "On Kaprekar's Junction Numbers" (arXiv 2112.14365): v + (digit sum of v) in base b. The nearest in spirit, since it also asks which numbers are never reached (self numbers), but it is a map of one number and not a sum of two.
  - Alon (arXiv 1209.1131): choosing digits so that carries are rare. Hellekalek (arXiv 1209.3585): which additions of digit vectors form groups. Hein and Huang (arXiv 1807.04623): other non-associative operations, with no carries.
  - "Digit Sums and Generating Functions" (arXiv 1807.06710): the total carried when numbers, n ones among them, are added in base B in the ordinary way, with no tax.
  - Not obtained: Stolarsky's digitaddition paper (1976). Not searched: MathSciNet, zbMATH and the OEIS. A failed search does not show that the result is new (AV-005).

### Fifteenth review, 2026-12-15

A separate agent running Claude Sonnet refereed Section 6 of the note (Proposition 15) and the new proof of its first theorem in Section 2, first from the note alone. It added no code to `review/`; its recomputations were throwaway programs.

- Verdict: correct; no false statement and no wrong case.
- Twelve remarks, all minor or cosmetic. Nine repaired in the note: four steps lost in shortening the proof (why u is not divisible by b, a split that gives the first case, what the induction in the lemma covers, which columns are meant) and five of wording. Three needed no change.
- Confirmed with its own code, without `taxed-rs`: C-050's figures, that max S(n) first exceeds the chain at n = 4, 19, 177 and 2,352 in bases 2 to 5 (3,134 against 3,133 in base 5), and not up to n = 20,000 in bases 7 and 11; and the three rules in 16 bases from 3 to 40.
- Not checked: the S(n) of the other bases up to 40.

### Sixteenth review, 2026-12-16

A separate agent running Claude Sonnet refereed Proposition 16 and claims C-050 to C-054, by hand first. Its code is `review/check_prop16.py`.

- Verdict: correct with gaps; no false result.
- One major gap, in the proof of (c): the argument that the chain passes a multiple of b^b only from the number just below it failed when the tax is more than b. Replaced by a count of the waste in each step, which covers every tax. The conclusion is unchanged.
- Minor, repaired: what "passing" a multiple means (the new count does not need it); the base 3 argument now says why a and c are lossless, and why the search is long enough. One cosmetic remark needed no change; the figures in C-010 are now exact fractions.
- Confirmed independently: Lemma 16.1 on 13,500 pairs; (a) against S(n) from the definition in bases 2 to 7; the pairs of Lemma 16.2 for 80,156 good numbers in bases 4 to 13; the 40 lossless numbers of base 3; the first failures of the chain in bases 2 to 5. Ten planted errors were all caught. The author's Claude removed one thing from the checker, a 30-second time limit that counted as a failure.
- Not checked: the first failure in base 6, M_3(20,000), and the evidence for C-053.
- Literature: the reviewer ran two web searches and the author's Claude three more, the same day, all read in summary only. They found the standard facts on carries and digit sums (Kummer, Legendre), and nothing on this operation or its largest totals. That does not show that the result is new (AV-005).

### Seventeenth review, 2026-12-16

A separate agent running Claude Sonnet refereed Section 6.1 of the note (Proposition 16), first from the note alone. It added no code to `review/`; its programs were throwaway.

- Verdict: correct with minor gaps; nothing false and no missing case.
- Eleven remarks, seven minor and four cosmetic, all acted on in the note: six reasons restored or added (one had been lost in shortening), the open problem now says how far its figures were computed, the question on the number of totals is a problem of its own, and wording.
- The reviewer gave the waste in base 3 as 1.30% to 1.34% of n for 1,000 ≤ n ≤ 20,000. That is wrong: it is between 1.1% and 1.8%, and about 1.3% for the larger n. The note gives the corrected figures.
- Confirmed with its own code: the pairs of Lemma 16.2 for every good number up to 1.5 million in base 4 and to smaller limits in bases 5 to 10, and for random numbers of up to 30 digits; the first failures of the chain in bases 2 to 6, including n = 37,334 in base 6.
- Not checked: the literature, and the rest of the note.

### Eighteenth review, 2026-12-16

A separate agent running Claude Sonnet refereed Proposition 17 and claims C-053 and C-055, by hand first. Its code is `review/check_prop17.py`.

- Verdict: correct; minor and cosmetic remarks only.
- Acted on: (c) now rests on a stored bracketing, which the reviewer's own search found, and no longer on the author's program; a reason for "the largest possible"; the terms of the tail bound spelled out; two clarifications of wording.
- Confirmed independently: (∗) for every pair and every tax below the cut-offs, for both tables; the cut-offs 20 and 107 from its own derivation; (1), (2) and Lemma 17.1 on S(n) to n = 13 and on 20,000 random large pairs.
- Planted errors: 11 kinds of 12 caught. A carry counted too many in the last columns is not caught by the test of (∗), since it only drops cases; the carry counter is tested separately against the digit-sum formula.
- Not checked: the k = 8 estimate.
- Literature: two web searches, read in summary, found no outside source (AV-005).

## Not yet done

- The value of λ. Proposition 10 shows λ ≤ 384/115 = 3.33913…, against the computed lower bound 3.3352798 (Corollary 9). Potentials of the same kind using the last 8 bits gave no improvement in an uncertified floating-point search, and the same held for Proposition 8's kind, which stopped at 64/19 = 3.36842…. Before that, Proposition 7 gave λ ≤ 4: M(n)/n is 3.33477 at n = 30,000 and rising only slowly (C-032). The best ratio of the dearest-halves recursion for n ≤ 30,000 is 98,443/29,519 = 3.33490…, at n = 29,519 (C-031).

- No review by a person or by an outside mathematician. The first seven reviewers above are the same model as the author; the eighth to eleventh are a different Claude model, which is still not an outside check.
- An earlier version of this document said the base cases had been cross-checked "with separate code". That was wrong: the cross-check reused the same carry routine. The independent check is the one in `review/`.
- `results.csv` for n > 300 and `witnesses.csv` have not been independently checked. Neither is used by the proofs.
