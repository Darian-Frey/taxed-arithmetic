# Changelog

Format follows [Keep a Changelog](https://keepachangelog.com). No versions released yet.

## [Unreleased]

### Added
- 2026-12-20: the note links to the web site: a paragraph "A calculator" at the end of Section 8; not yet refereed in that form. Still 20 pages.
- 2026-12-20: F-012, the calculator: a static web site in `docs/` (D-017), with a front page on what is proved and a calculator for a ⊕ b with the column working, bracketed sums, every total of n ones with a bracketing drawn as a tree, and the fewest ones for a number, in any base 2 to 16. Cassette-futurism theme, no external libraries or tracking. `tools/calculator_check.py` (quick tier) checks it against `taxed.py` and `results.csv`; `tools/calculator_data.py` makes its data file; `tools/check_bounds.py` now reads the pages.
- 2026-12-20: the site is public, on GitHub Pages at https://darian-frey.github.io/taxed-arithmetic/, served from `docs/` on main; linked from the top of the README.
- 2026-12-16: Proposition 17 added to the note as Section 6.2, "Base 3", with the table of 81 numbers; not yet refereed in that form. 20 pages.
- 2026-12-16: eighteenth adversarial review, of Proposition 17 (Claude Sonnet; `review/check_prop17.py`, in `run_checks.py`): correct, minor remarks repaired. The lower bound now rests on a stored bracketing, `data/certificate_base3_lower.txt`.
- 2026-12-16: THEOREMS.md Proposition 17 (computer-assisted, not yet refereed): in base 3 the dearest ratio is below 2, by a table of 81 whole numbers (81/41), and between 1.97357 and 1.97405. C-053 now Supported; C-055. F-033 `tools/base3_bound.py`, `data/certificate_base3.json`.
- 2026-12-16: seventeenth adversarial review, of Section 6.1 of the note (Claude Sonnet): correct with minor gaps; eleven small points repaired. The number of totals is now an open problem of its own.
- 2026-12-16: Proposition 16 added to the note as Section 6.1, not yet refereed in that form; the open problem on other bases now asks about base 3 and the chain's first failure. 19 pages.
- 2026-12-16: sixteenth adversarial review, of Proposition 16 (Claude Sonnet; `review/check_prop16.py`, in `run_checks.py`): correct with gaps. A gap in the proof of part (c) repaired, and the base 3 argument written out.
- 2026-12-16: THEOREMS.md Proposition 16 (by hand, not yet refereed): in base b ≥ 4 the dearest ratio tends to exactly (b − 1)/(b − 2), and the chain fails to be the dearest in every base. C-051 to C-054, F-032 `tools/base_dearest.py`.
- 2026-12-16: the note says which results are checked in Lean (Section 8, with a pointer in Section 6); not yet refereed in that form.
- 2026-12-16: the rest of Proposition 15 proved in Lean for every base b ≥ 3: Lemma 15.2, the minimum, the first n with two totals and the unreachable numbers (F-031). One step is simpler than on paper.
- 2026-12-16: F-031 `lean/`: Lemma 15.1, Proposition 15(a) (every base b ≥ 2) and Theorem 1 proved in the Lean proof assistant; `tools/lean_check.py`, in the full tier of `run_checks.py`.
- 2026-12-15: fifteenth adversarial review, of Section 6 of the note and the new proof in Section 2 (Claude Sonnet): correct; four steps lost in shortening restored, and five wording fixes.
- 2026-12-15: Proposition 15 added to the note as Section 6, "Every other base" (not yet refereed in that form); Lemma 15.1 now proves the note's first theorem, in every base. New open problem on the dearest totals in other bases. 16 pages.
- 2026-12-15: fourteenth adversarial review, of Proposition 15 (Claude Sonnet; `review/check_prop15.py`, in `run_checks.py`): correct; minor and cosmetic remarks only. C-010 made precise.
- 2026-12-15: THEOREMS.md Proposition 15 (by hand): in every base b ≥ 3 the minimum of S(n), the b + 1 unreachable numbers and the first n with two totals. C-047 to C-049 now Supported. Its part (a) also gives a shorter proof of Theorem 1. F-030 `tools/base_proof.py`.
- 2026-12-15: F-007, `--base B` in `taxed.py` and `taxed-rs` (IMP-001), and F-029 `tools/base_rules.py`. First results in other bases: one rule each for the minimum, the unreachable numbers and the first n with two totals, true in every base from 3 to 40 (C-047 to C-049, Proposed). "The chain is the dearest bracketing from base 5 up" refuted at n = 2,352 (C-050). C-010 re-tested.
- 2026-12-15: ROADMAP.md brought up to date (summary, phase table, next actions). D-016: Phase 4 starts with the prime bases while Phase 2 stays open.
- 2026-12-15: F-028 `review/recompute.c` and `review/recompute_compare.py`: every S(n) for n ≤ 100,000 recomputed by a second, independent method; no mismatch with `taxed-rs` (AV-002). In the full tier of `run_checks.py` to n = 30,000.
- 2026-12-15: thirteenth adversarial review, of Section 3.2 of the note and the parts of Proposition 14 added after the twelfth (Claude Sonnet): correct; nine minor or cosmetic issues repaired.
- 2026-12-15: Proposition 14 added to the note (Section 3.2, not yet refereed in that form), with the table of 374 exceptions; its open problem on exceptions now asks what is still unknown (C-045), and the data on holes run to n = 100,000. 13 pages.
- 2026-12-15: twelfth adversarial review, of Proposition 14 (Claude Sonnet; `review/check_prop14.py`, in `run_checks.py`): correct; six minor or cosmetic issues repaired. Part (d), for the piece 3, added and the condition in (c) sharpened, both after the review.
- 2026-12-15: the dearest-tree exceptions explained. THEOREMS.md Proposition 14 (by hand): dropping a piece to just below a multiple of a large power of 2 can gain more in carries than it loses. Exhaustive run to n = 100,000: all 374 exceptions are 1 or 3 added to such a number (C-044, `data/exceptions.csv`); conjectured for all n (C-045). A two-value recursion for M(n), exact to 30,000, refuted at n = 39,314 (C-046). F-027 `tools/dearest.py` and `topk`. IMP-009 applied. C-027: no new hole-depth record to n = 100,000.
- 2026-12-15: F-026 `tools/check_bounds.py`, a mechanical check that quoted bounds are rounded safely (IMP-011, AV-012), in `run_checks.py`. It found one unsafe printout (BUG-010, fixed).
- 2026-12-15: eleventh adversarial review, of Section 4 of the note (Claude Sonnet): correct; nine issues repaired, chiefly steps lost in shortening the proofs and the conditions of the cited transcendence criterion. The note is now 12 pages. BUG-009 fixed.
- 2026-12-15: THEOREMS.md Proposition 13, from the brief `brief_chain_near_miss.md`: the chain densities as rapidly converging series, D = 1/3 + 1/255 + 1/(2^32 − 1) + …, which explains the near misses to 86/255 and 7/30 (C-042); D, D_odd and D_odd/D are transcendental (C-043). The apparent period 8 in e(i) fails at i = 31. F-025 `tools/chain_series.py`; tenth adversarial review (`review/check_prop13.py`); both in `run_checks.py`. Added to the note, now 11 pages.
- 2026-12-12: ninth adversarial review, of Proposition 12 (Claude Sonnet; `review/check_prop12.py`, in `run_checks.py`). Correct; but parts (a) and (b) are in substance Theorem 4.3.1 of Huang and Lehtonen (Discrete Math. 2023), now credited in THEOREMS.md, CLAIMS.md, the note and README; the "exactly 1" claim needed the triple in index order; (a) limited to full linear terms. AV-005 history updated.
- 2026-12-12: THEOREMS.md Proposition 12 (by hand): non-equivalent bracketings of x1 ⊕ … ⊕ xn give different functions, so the associative spectrum of ⊕ is the Catalan sequence (C-025, now Supported) and commutativity is the only identity (C-041, (2n − 3)!! functions). F-024 `tools/spectrum.py` rebuilds the lost C-017 check (IMP-005), in `run_checks.py`.
- 2026-12-12: eighth adversarial review, of the short note, by a different model (Claude Sonnet); `review/check_note.py`. Eleven minor issues repaired in the note, and in THEOREMS.md Proposition 11 where they applied (two unsafe roundings, the 124-digit pattern, the justification of step(x), a missing constant in the step to all x; ε′ > 0 needs L < 1200).
- 2026-12-12: F-023 `note/taxed.tex` and `note/taxed.pdf`, an 8-page note with every proved result, the open problems and a table of the computed steps. ROADMAP Phase 5 started.
- 2026-12-12: THEOREMS.md Proposition 11: the chain is self-similar above each 2^L − 1, giving its exact densities, D = 0.33725490219361… and D_odd = 0.23333333333333333338754…; C-026 (86/255 and 7/30) refuted. Claim C-040; C-024 now Supported. F-022: `tools/chain_density.py` (in `run_checks.py`) and `taxed-rs/src/bin/chaincount.rs`. AV-001 history updated.
- 2026-11-30: definition of taxed addition and first brute force to n = 40 (C-001 to C-010).
- 2026-12-02: F-001, F-002, F-003 `taxed.py` with witnesses, `results.csv` and `witnesses.csv` to n = 300.
- 2026-12-02: THEOREMS.md with Theorem 1, Theorem 2 and Corollaries 3 and 4 (C-004, C-005, C-012).
- 2026-12-02: F-004 `check_window.py`.
- 2026-12-02: F-006 independent review code in `review/`.
- 2026-12-02: F-005 `primes_test.py` (C-022, C-023, C-024).
- 2026-12-02: claims C-011 to C-024.
- 2026-12-03: scaffold documents: README, CLAIMS, FEATURES, SPEC, DECISIONS, ATTACK_VECTORS, BUGS, IMPROVEMENTS, CLAUDE, CHANGELOG, LICENSE. C-025 added.

- 2026-12-03: F-008 `taxed.py exceptions` (IMP-002) and F-009 `chain.py` (IMP-003). `taxed.py` reports progress and an estimated time left on stderr.

- 2026-12-03: `results.csv` and `witnesses.csv` extended to n = 1,000. Claims C-026, C-027, C-028.

- 2026-12-03: F-015 `complexity.py` and `complexity.csv` to m = 1,999. Claims C-029, C-030.

- 2026-12-03: F-016 `taxed-rs`, a Rust core with brute-force and value-by-value algorithms (IMP-007, D-013).

- 2026-12-03: `results.csv` to n = 30,000 with `taxed-rs`. THEOREMS.md Proposition 5 and Corollary 6. F-017 `lower_bound.py` and `certificate_C-014.txt`. Claims C-031 to C-035. D-014.

- 2026-12-03: THEOREMS.md Proposition 7: every total of n ones is at most 4n − 3, so λ is finite and at most 4. Claim C-036.

- 2026-12-03: THEOREMS.md Proposition 8 (computer-assisted): λ ≤ 64/19 = 3.36842…. F-018 `tools/potential_lp.py`, `tools/verify_potential.py`, `data/certificate_lambda_upper.json`. Claim C-037.

- 2026-12-03: THEOREMS.md Corollary 9: λ ≥ 3.3352798, from an explicit bracketing of 298,679 ones doubled 100 times. F-019 `tools/lambda_lower.py`, `data/certificate_lambda_lower.json`. Claim C-038.
- 2026-12-03: THEOREMS.md Proposition 10: λ ≤ 384/115 = 3.33913…, from a potential that also knows whether x < 2^k. F-020: `tools/potential_cut.py` (constraint-generation search, 16 s at k = 7 against about 3 minutes for a full LP), the Rust oracle `taxed-rs/src/bin/cutgen.rs`, `tools/potential_lp_flag.py` (full LP), `tools/verify_potential_flag.py` (exact check), `data/certificate_lambda_upper_flag.json`. Claim C-039. IMP-010.
- 2026-12-03: `tools/experiments/` (`lp_len.py`, `hybrid.py`, `tcount.py`): three further kinds of potential, none below 384/115 at k = 7; recorded in THEOREMS.md Proposition 10, "What did not help".
- 2026-12-03: F-021 `tools/run_checks.py`: runs the checks in parallel in two tiers, quick (about 16 s) and full (about 3.5 minutes, against 7 minutes one after another).

### Changed
- 2026-12-12: Proposition 11 revised after a seventh adversarial review (correct with gaps; one major issue, nine minor): wrong "Fermat series stopped early" explanation replaced by the computed D = 86/255 + 1/(2^32 − 1) + ε; the step to all x written out; intervals tightened to below 6.3 × 10⁻¹¹⁸; D_odd/D ≠ 119/172 now checked; script asserts and rounded printing replaced; C-024 aside flagged. `review/check_prop11.py` added to the quick tier. D-015.
- 2026-12-03: ROADMAP.md brought up to date: status line, Phase 0 repository item, C-013 replaced by C-027, Phase 2 status, and new next three actions (prove C-026; write the note and get an outside review; Etherington and OEIS by hand).
- 2026-12-03: Proposition 10 revised after a sixth adversarial review (correct; one major rounding issue, eight minor): plain-terms caps no longer rounded down, pair count 48,896, tail argument rewritten, uncertified observations labelled, README bound updated. `review/check_prop10.py` added. IMP-011 proposed.
- 2026-12-03: Corollary 9 revised after a fifth adversarial review: lower bound no longer rounded up anywhere (3.33528 → 3.3352798; printout truncated), figures labelled as lower bounds, implicit step written out. AV-012 added. `review/check_cor9.py` added.
- 2026-12-03: THEOREMS.md Proposition 8 revised after a fourth adversarial review (seven minor issues): rounding of 64/19 corrected, explicit bound M(n) ≤ (64n − 45)/19 added, claims about more bits softened; `review/check_prop8.py` added; `tools/verify_potential.py` test pairs no longer all odd.
- 2026-12-03: THEOREMS.md Proposition 7 revised after a third adversarial review (seven minor issues); fact F3 and a Remark (every total at most 4n − 4 for n ≥ 2) added; `review/check_prop7.py` added.
- 2026-12-03: THEOREMS.md Proposition 5 and Corollary 6 revised after a second adversarial review (eight minor issues); `review/check_prop5.py` added.
- 2026-12-03: IMP-008 repository layout: scripts to `tools/`, data to `data/`; `taxed-rs` writes to `data/` by default and gains `--witnesses-to M`.
- 2026-12-03: C-014 refuted by proof (λ > 10/3); C-015 and C-030 refuted as a consequence. Phase 2 goal changed (D-014).
- 2026-12-03: D-012 `witnesses.csv` no longer committed; regenerate with `taxed.py`.
- 2026-12-03: C-013 refuted at n = 313; replaced by C-027. Evidence for C-014, C-015, C-016 and C-024 updated to n = 1,000 and the chain to 10^9.
- 2026-12-03: D-011 accepted: MIT for code, CC BY 4.0 for documents and data. `LICENSE-DOCS.md` added; README licence section updated.
- 2026-12-02: C-006, C-007 and C-008 refuted by the n = 300 run; replaced by C-013, C-014 and C-015.
- 2026-12-02: THEOREMS.md revised after adversarial review (ten issues, none fatal).
- 2026-12-03: D-010 claims register moved from ROADMAP.md to CLAIMS.md, IDs unchanged.
- 2026-12-03: D-003 project named `taxed-arithmetic`.
- 2026-12-03: reviewer scripts moved into `review/` as the documents describe; stale copy `docs/ROADMAP.md` removed. `taxed.py` restored; `results.csv` and `witnesses.csv` regenerated to n = 300.

### Fixed
- BUG-001, BUG-002: C-004 exceptions at n = 7 and n = 3.
- BUG-003: wrong description of arXiv 1003.2081.
- BUG-004: false "separate code" claim in THEOREMS.md.
- BUG-005: witness count in ROADMAP.md.
- BUG-006: range in `check_window.py` final check.
