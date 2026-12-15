# Brief for Claude Code: why the chain density nearly equals 86/255

Written 2026-12-15 from the repository at commit 2dabea6. Read CLAUDE.md first and follow its conventions; this brief adds a task, it does not override them.

## The question

THEOREMS.md Proposition 11 (C-040) proves that the chain 1, 3, 6, 7, 11, … has a density

    D     = 0.33725490219361495743356993362…
    D_odd = 0.23333333333333333338754344195…   (odd terms only)

and that D ≠ 86/255 and D_odd ≠ 7/30, although each agrees with its fraction to about 2⁻³² and 2⁻⁶⁴. The second Remark of Proposition 11 records, as computed and not proved:

    D     = 86/255 + 1/(2^32 − 1) + ε,    ε  ≈ 2⁻¹²⁸
    D_odd = 7/30   + 1/(2^64 − 1) + ε′,   ε′ ≈ 2⁻¹⁰²⁴

and says "Why these patterns appear is not explained, and whether D is rational is not known."

**Task: explain the patterns, and settle whether D is rational.**

## Where to look first

- THEOREMS.md, Proposition 11: Lemmas 11.1 and 11.2, the recursion W(L + 1) = 2W(L) + c(L), and both Remarks.
- CLAIMS.md: C-040 (Supported), C-026 (Refuted), C-024.
- `tools/chain_density.py`: exact c(L), intervals for D and D_odd, and the closed form as a cross-check.
- `review/check_prop11.py`: the independent checker.
- DECISIONS.md D-015.

## A lead, found while writing this brief (not proved, lightly checked)

The first Remark gives a closed form whose proof is only sketched:

    D = 1 − Σ_{i≥0} Δ(i) / (2^(2^i) + 1),    Δ = 1, 1, 2, 3, 6, 11, 22, 43, 87, 173, …

where Δ(i) is the number of chain terms in (2^i − 1, 2^(i+1) − 1].

Put X_i = 2^(2^i), so X_(i+1) = X_i², and use

    a/(X + 1) = a/(X − 1) − 2a/(X² − 1).

Define e(i) = 2Δ(i) − Δ(i + 1). Then the sum telescopes:

    Δ(i)/(X_i + 1) = Δ(i)/(X_i − 1) − Δ(i + 1)/(X_(i+1) − 1) − e(i)/(X_(i+1) − 1),

and since Δ(0)/(X_0 − 1) = 1 and Δ(i)/(X_i − 1) → 0,

    D = Σ_{i≥0} e(i) / (2^(2^(i+1)) − 1).                                  (★)

A direct run of the chain gives, for i = 0, …, 22,

    e(i) = 1, 0, 1, 0, 1, 0, 1, −1, 1, 0, 1, 0, 1, 0, 1, −1, 1, 0, 1, 0, 1, 0, 1.

So, if (★) is right,

    D = 1/3 + 1/255 + 1/(2^32 − 1) + 1/(2^128 − 1) − 1/(2^256 − 1) + 1/(2^512 − 1) + …

- 1/3 + 1/255 = 86/255. That is the "near miss": 86/255 is the first two terms of a rapidly converging series.
- The next term is 1/(2^32 − 1), and the one after is about 2⁻¹²⁸. Both match the Remark.
- Each term 1/(2^m − 1) is, in binary, a single 1 in every block of m digits, which matches the Remark's description of the digits of D.

What has been checked: the simplified series with e = 1, 0, 1, 0, … agrees with the script's value of D to the 30 digits it prints, and the analogous guess D_odd = 1/6 + 1/15 + 1/(2^64 − 1) + 1/(2^1024 − 1) + … agrees to 30 digits too. Thirty digits cannot see the −1/(2^256 − 1) term, so the signs beyond i = 6 are untested against D itself. Treat all of this as a lead to verify, not as a result.

In the repository's own notation the lead reads: Δ(L) = W(L) + c(L), so e(L) = c(L) − c(L + 1). So e is the first difference of the merge correction c(L), and explaining e means explaining how the chain from L joins the main chain. Check the index conventions (T(0) = 0, where W starts) before relying on this.

## Work, in order

1. **Verify (★) numerically to full precision.** Compute e(i) from the script's exact c(L) for every i it can reach (L < 1200 is feasible) and confirm that the partial sums of (★) lie inside the script's exact interval for D, including the sign at i = 7. Stop and report if they do not.
2. **Find the pattern in e(i).** The data to i = 22 suggest period 8 with a −1 at i ≡ 7 (mod 8). Compute much further. Look for a deeper hierarchy, for example something different at i = 63, and do not assume the period is exact (AV-001).
3. **Prove the closed form of the first Remark,** which is at present only sketched. (★) is an algebraic consequence of it, so nothing here is proved until it is.
4. **Explain e(i) from the structure of the chain.** Using Lemmas 11.1 and 11.2, describe the chain from L up to its merge point m(L) well enough to derive c(L), and hence e(L), as a formula or a provable recursion.
5. **Do the same for D_odd.** Derive the analogue of (★) with the odd weight, and explain 7/30 = 1/6 + 1/15 and the exponents 64 and 1024.
6. **Rationality.** If e(i) is non-zero infinitely often and bounded, show that the binary expansion of D is not eventually periodic, so D is irrational. Record transcendence as an open question unless a short argument turns up; series of this lacunary kind are classically treated by Mahler's method, so check the literature before attempting it.

## Rules for this task

- A pattern in computed values of e(i) is Proposed, never Supported, until proved (AV-001). State the tested range.
- Say which parts of any proof are computed (AV-003). Round bounds in the safe direction (AV-012).
- New results get new claim IDs, appended after the last one in CLAIMS.md. Do not edit the Statement of C-040 or C-026; add to their evidence and cross-reference both ways.
- Record the choice of approach in DECISIONS.md if it changes the direction of Phase 3.
- Log bugs and improvement ideas when found; do not fix silently (Maintenance Rule 8).
- Keep `review/` independent: if you add a checker there it must share no code with `tools/`.
- Every new proposition needs an "In plain terms" paragraph, as the existing ones have. The author is self-taught and wants to follow each step.
- Have each new proof refereed by a fresh reviewer before its claim is marked Supported, as for the earlier propositions.
- Add any new script to `tools/run_checks.py`, and update CHANGELOG.md, ROADMAP.md and the note in `note/` if a result is proved.

## Done when

- (★) is either proved, with e(i) explained, or shown to be wrong with the reason recorded.
- The near misses to 86/255 and 7/30 are explained in THEOREMS.md, replacing the sentence "Why these patterns appear is not explained".
- The rationality of D is either settled or recorded as a new Proposed claim with a clear statement of what is missing.
- CLAIMS.md, CHANGELOG.md and CLAUDE.md reflect the new state, and `python3 tools/run_checks.py` passes.

## Out of scope

- The value of λ and anything else in Phase 2.
- Other bases, other starting points for the chain, and prime tests. Note any idea that comes up in IMPROVEMENTS.md or ROADMAP.md and move on.
