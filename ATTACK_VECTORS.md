# Attack Vectors

Project-specific failure modes the project must be resilient against.
Grouped by category. Each vector lists detection method and severity.
Severity: Critical (must hold) | Major (regression on release blocks) | Minor (track only).

## Inference from data

### AV-001 Extrapolating from small n
**Severity:** Critical
**Description.** A pattern that holds for every n computed so far is stated as true for all n. This has already produced three false claims and two missed exceptions.
**Detection.** Manual review: any claim not proved or exhaustively computed must have Status Proposed in CLAIMS.md and state its tested range. Before a write-up, rerun every Proposed claim at the largest n available.
**Related decisions.** D-010.
**Related claims.** C-006, C-007, C-008, C-013, C-014, C-026 (refuted); C-004; C-015, C-024, C-025, C-027.
**History.** C-006 to C-008 were stated from n ≤ 40 and refuted at n ≤ 300 on 2026-12-02. See BUG-001, BUG-002. C-013 (constant 5) stated from n ≤ 300 and refuted at n = 313 on 2026-12-03. C-026 (chain density exactly 86/255, odd terms 7x/30) matched the data to 10^9 to eight decimal places, with the error staying near 10 up to 2^32, and was still false: the true values differ by about 2⁻³² and 2⁻⁶⁴, and the error grows in proportion to x from about 2^34 on (refuted by proof 2026-12-12, Proposition 11). Agreement to many digits is not evidence of exactness when the structure is self-similar. C-046 (a two-value recursion for M(n)) was exact for all n ≤ 30,000 and failed at n = 39,314 (2026-12-15); it was caught the same day because the prediction was tested on a longer run before being recorded.

### AV-011 A lower bound read as an exact value
**Severity:** Major
**Description.** Evidence for the dearest totals beyond n = 30,000 comes from iterating M(i) ⊕ M(n − i), which is only a lower bound on M(n) because of the n = 88 exception (C-016). Quoting those figures as values of M(n) would be wrong.
**Detection.** Manual review of any text citing M(n) for n > 30,000.
**Related claims.** C-014, C-016.
**History.** Identified 2026-12-02 when the exception was found. A second exception, n = 583, found 2026-12-03 (C-028). The reverse mistake also happened: a lower bound above 10/3 was on record from 2026-12-02 and already refuted C-014, because lower bounds come from real bracketings and M is superadditive; it went unnoticed until 2026-12-03. A lower bound cannot show where M(n) is, but it can rule values out.

### AV-006 Multiple comparisons
**Severity:** Major
**Description.** The number-set and prime tests in Phase 3 apply several tests to many sets. Some will look significant by chance.
**Detection.** Not implemented (would require fixing the tests and thresholds before running, and replicating any effect at a larger n).
**Related claims.** C-022, C-023.
**History.** Noted when the tests were added to the roadmap, 2026-12-02.

### AV-008 Residue confounds in prime tests
**Severity:** Major
**Description.** Tax depends on low binary digits, so a sequence built with ⊕ can be biased in parity or mod 8 without any real relation to primes. The chain is 69.2% odd, which alone raises its prime count by 38%.
**Detection.** `primes_test.py` adjusts for parity and for residues mod 6. Residues mod 4, 8 and 16: not implemented.
**Related claims.** C-022, C-024.
**History.** Found in the first prime test, 2026-12-02.

## Correctness of proofs

### AV-004 Proofs without independent human review
**Severity:** Critical
**Description.** The proofs in THEOREMS.md were written by an AI model and reviewed once by another instance of the same kind of model. Shared blind spots are possible.
**Detection.** One adversarial review, 2026-12-02 (no fatal errors). Review by a different model or a mathematician: not implemented. Second adversarial review, 2026-12-03, of Proposition 5 and Corollary 6: no fatal or major errors, eight minor issues repaired. Third adversarial review, 2026-12-03, of Proposition 7: correct, seven minor issues repaired. Fourth, of the computer-assisted Proposition 8, with an independently written exact checker: correct, seven minor issues repaired. Fifth, of Corollary 9: correct, one major rounding issue (AV-012) and four minor issues repaired. Sixth, of the computer-assisted Proposition 10, with an independent exact checker: correct, one major rounding issue (AV-012) and eight minor issues repaired. Seventh, of Proposition 11 (the chain densities): correct with gaps, one major issue (a wrong explanation in a Remark) and nine minor issues repaired. Eighth, 2026-12-12, of the short note `note/taxed.tex`, by a different model (Claude Sonnet; all earlier reviewers were Claude Opus, like the author): every result correct, eleven minor or cosmetic issues repaired. A different model is a partial answer to this attack vector, not an outside check. Ninth, 2026-12-12, of Proposition 12, also by Claude Sonnet: correct, one major issue (the result is known, Huang and Lehtonen 2023) and six minor or cosmetic issues repaired. Tenth, 2026-12-15, of Proposition 13, also by Claude Sonnet: correct, eight minor or cosmetic issues repaired. Eleventh, 2026-12-15, of Section 4 of the note, by Claude Sonnet: correct, one major issue of presentation (a cited theorem's conditions not shown to hold) and eight minor or cosmetic issues repaired. Twelfth, 2026-12-15, of Proposition 14, by Claude Sonnet: correct, six minor or cosmetic issues repaired. Thirteenth, 2026-12-15, of Section 3.2 of the note, by Claude Sonnet: correct, nine minor or cosmetic issues repaired. Fourteenth, 2026-12-15, of Proposition 15, by Claude Sonnet: correct, nine minor or cosmetic remarks, eight of them acted on. Fifteenth, 2026-12-15, of Section 6 of the note, by Claude Sonnet: correct, twelve minor or cosmetic remarks, nine acted on. Sixteenth, 2026-12-16, of Proposition 16, by Claude Sonnet: correct with gaps, one major gap (in part (c)) and two minor ones repaired. Seventeenth, 2026-12-16, of Section 6.1 of the note, by Claude Sonnet: correct with minor gaps, eleven minor or cosmetic remarks, all acted on. Eighteenth, 2026-12-16, of Proposition 17, by Claude Sonnet: correct, minor or cosmetic remarks, repaired. Since 2026-12-16 Theorem 1 and all of Proposition 15 are also checked by the Lean proof assistant (`lean/`, F-031, `tools/lean_check.py`), which does not depend on the judgement of any AI model beyond the definitions and statements, and those can be read by eye. Every other proof still rests on the reviews.
**Related claims.** C-004, C-005, C-012, C-031, C-036, C-037, C-038, C-039, C-040.
**History.** The first review found ten issues, all repaired. The second found eight, the third seven, the fourth seven, the fifth five, the sixth nine and the seventh ten, the eighth eleven, the ninth seven, the tenth eight, the eleventh nine, the twelfth six and the thirteenth nine, all repaired; the fourteenth made nine remarks, eight acted on, the fifteenth twelve, nine acted on, the sixteenth one gap and three small points, the seventeenth eleven small points, and the eighteenth a few more, all dealt with.

### AV-003 Proved and computed results conflated
**Severity:** Major
**Description.** A statement is described as proved when part of it rests on computation, or "direct computation" is cited without saying what was computed and whether it was exhaustive.
**Detection.** Manual review: THEOREMS.md must name every computed step; CLAIMS.md evidence must say "proved", "exhaustive computation" or "computed to n = …".
**Related decisions.** D-005.
**Related claims.** C-004, C-005, C-012.
**History.** Raised by the 2026-12-02 review (issues 5 and 6). See BUG-004.

### AV-012 Bounds rounded in the wrong direction
**Severity:** Major
**Description.** A proved bound is quoted as a rounded decimal and rounded the unsafe way, so the text claims more than is proved. A lower bound rounded up, or an upper bound rounded down, is false, even when the error is in the sixth decimal place.
**Detection.** `tools/check_bounds.py` (F-026, in `run_checks.py`) checks every quoted decimal of the proved constants in the documents, the note and four scripts' output. It cannot see bounds stated only in words or as powers of 2, so also by hand: round lower bounds down and upper bounds up, write exact fractions where possible, and mark truncated decimals with "…". Scripts that print bounds must truncate in the safe direction rather than use ordinary formatting (`tools/lambda_lower.py` does). Reviewers are asked to search every document for each bound.
**Related claims.** C-037, C-038, C-039, C-032.
**History.** Happened six times (2026-12-03 to 2026-12-15): 64/19 = 3.368421… quoted as "λ ≤ 3.36842" (fourth review); 3.33527983… quoted as "λ in [3.33528, …]" and printed as 3.335279835 (fifth review); the caps 64/19 and 384/115 quoted as "3.3684" and "3.3391" in plain-terms prose (sixth review); and the gap D − 86/255 = 2.328… × 10⁻¹⁰ quoted as "2.33 × 10⁻¹⁰", with the script printing rounded floats (seventh review); and, in the note and Proposition 11, the interval width 6.21… × 10⁻¹¹⁸ quoted as "6.2 × 10⁻¹¹⁸" and a half-width of 2⁻¹¹⁸⁸·⁷⁷ quoted as "within 2⁻¹¹⁸⁹" (eighth review); and 64/19 printed as "3.368421" by `tools/verify_potential.py` from the start, found by the first run of the mechanical check (BUG-010). All fixed. Plain-terms paragraphs are where it slips through, so they need the same care as statements. A mechanical check was proposed as IMP-011 and applied on 2026-12-15.

## Correctness of code

### AV-002 Everything depends on one carry routine
**Severity:** Major
**Description.** All of the author's code computes carries with the digit-sum identity in `taxed.tadd`. A bug there would pass every self-check.
**Detection.** `review/brute.py` counts carries column by column and `review/compare.py` compares against `results.csv`: n ≤ 150 on 2026-12-02, n ≤ 300 on 2026-12-03, no mismatches. For 300 < n ≤ 1,000 and for `witnesses.csv`: not implemented (pure Python would take about six hours to n = 1,000; IMP-007). `taxed-rs` (F-016) counts carries by a third formula and agrees byte for byte with `taxed.py` for n ≤ 1,000; it is a separate program but by the same author, so it guards against coding slips, not shared misunderstandings. 2026-12-15: `review/recompute.c` (F-028) recomputed every S(n) for n ≤ 100,000 without reading any data, with carries from a table built by column addition and a different search, and agrees with `taxed-rs` in every minimum, maximum, size and hole. It was written by the author's Claude, not by a reviewing agent, so it too guards mainly against slips; the reviewers' own brute force (n ≤ 700) covers the definition. `witnesses.csv` is still checked only to n = 300.
**Related claims.** C-003, C-012, C-016.
**History.** Raised by the review (issue 7). The independence of `review/` must be preserved (F-006).

### AV-007 Data files out of step with the tool
**Severity:** Minor
**Description.** `results.csv` is a committed output, and `witnesses.csv` a regenerated one (D-012). A change to `taxed.py` could leave them stale, and running `taxed.py` with a smaller N silently shortens `results.csv`.
**Detection.** Manual: regenerate and diff after any change to `taxed.py`. Automated check: not implemented (see IMP-005).
**History.** None yet.

### AV-010 Interpreter and library versions
**Severity:** Minor
**Description.** `int.bit_count` needs Python 3.10. Older interpreters fail.
**Detection.** Fails loudly with an AttributeError at start-up.
**History.** None yet.

## Novelty

### AV-005 Prior art
**Severity:** Major
**Description.** The operation or its sequences may already exist under another name.
**Detection.** OEIS search of three sequences and web search of the literature, 2026-12-02. MathSciNet, zbMATH and Etherington's papers: not implemented.
**Related decisions.** D-003, D-004.
**Related claims.** C-011, C-018.
**History.** One paper was misdescribed during the check; see BUG-003. On 2026-12-12 Proposition 12 (total non-associativity) was first written up as possibly new; the ninth review found it, in substance, as Theorem 4.3.1 of Huang and Lehtonen (Discrete Math. 2023), which a targeted search a few hours earlier had missed. Lesson: before calling a general result about ⊕ new, search for it as a statement about all operations of the same kind, not only about ⊕.

## Definitions

### AV-009 Two binary expansions
**Severity:** Minor
**Description.** In the real-number variants, numbers such as 1/2 have two binary expansions (0.1 and 0.0111…) that can give different carries.
**Detection.** Not implemented (the variants are not yet defined; a convention must be fixed in SPEC.md §5 before F-013 or F-014).
**Related decisions.** D-007.
**History.** Noted 2026-12-02.
