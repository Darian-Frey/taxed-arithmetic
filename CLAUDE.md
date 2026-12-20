# CLAUDE.md

## Project

Taxed arithmetic: the operation a ⊕ b = a + b + (binary carries), and the sets S(n) of totals obtained by bracketing n ones. A mathematics research project with supporting Python tools. Started 2026-11-30; first theorems proved 2026-12-02.

## Current state

- `THEOREMS.md`: Theorems 1 and 2, Corollaries 3 and 4 (refereed once by an AI reviewer); Proposition 5 and Corollary 6, added 2026-12-03, refereed once by an AI reviewer the same day (`review/check_prop5.py`); Proposition 7 (λ ≤ 4), added and refereed 2026-12-03 (`review/check_prop7.py`); Proposition 8 (λ ≤ 64/19, computer-assisted), added and refereed 2026-12-03 (`review/check_prop8.py`); Proposition 10 (λ ≤ 384/115, computer-assisted), added and refereed 2026-12-03 (`review/check_prop10.py`); Proposition 11 (the chain densities, refuting C-026), added and refereed 2026-12-12 (`review/check_prop11.py`). Proposition 12 (total non-associativity, C-025 and C-041), added and refereed 2026-12-12 (`review/check_prop12.py`), proved by hand; in substance Theorem 4.3.1 of Huang and Lehtonen (Discrete Math. 2023), adapted to the positive integers. The short note `note/taxed.tex` (F-023) was refereed 2026-12-12 by Claude Sonnet (`review/check_note.py`); Proposition 12 was added to it afterwards (Section 5) and refereed with the proposition. Proposition 13 (C-042, C-043: series for the chain densities, which are transcendental; uses a theorem of Duverney and Nishioka, Acta Arith. 2003), added and refereed 2026-12-15 (`review/check_prop13.py`, `tools/chain_series.py`); its version in the note (Section 4) was refereed the same day (eleventh review). Proposition 14 (the mechanism behind the dearest-tree exceptions), added and refereed 2026-12-15 (`review/check_prop14.py`; part (d) and the sharper (c) were added after it); its version in the note (Section 3.2) and those two additions were refereed the same day (thirteenth review). One open cosmetic bug (BUG-007).
- `CLAIMS.md`: 55 claims: 36 Supported, 9 Proposed, 10 Refuted.
- Layout: Python scripts in `tools/`, data in `data/`, Rust core in `taxed-rs/`, documents at the top level. Scripts find `data/` from their own location.
- `tools/taxed.py`: works; `--base B` for other bases (F-007), also in `taxed-rs`. `data/results.csv` covers n ≤ 30,000 (from `taxed-rs`, 39 s) and is committed. `witnesses.csv` is not committed (D-012): regenerate it with the `taxed-rs` line below.
- `taxed-rs/`: Rust core, byte-identical output to `taxed.py`, n = 1,000 in 0.2 s (F-016, D-013). Use it for anything beyond n = 300; `taxed.py` stays as the reference and for `show`.
- `tools/check_window.py`, `primes_test.py`, `chain.py`, `complexity.py`, `lower_bound.py`: work. `tools/taxed.py exceptions` lists dearest-tree exceptions (F-008) but is slow on 30,000 rows; `tools/dearest.py` (F-027) does it in 3 s and lists every way of reaching each one. `data/exceptions.csv` holds the 374 exceptions to n = 100,000; the full results beyond 30,000 are not committed (regenerate: `taxed-rs 100000 --out DIR`, 8 min).
- `tools/experiments/`: uncertified searches that did not improve a bound, kept so they are not repeated. Not part of any proof, not in `run_checks.py`.
- `docs/`: the web site (F-012, D-017): `index.html` front page, `calculator.html`, arithmetic in `core.js`. Static, no libraries. Public on GitHub Pages since 2026-12-20 (https://darian-frey.github.io/taxed-arithmetic/): every push to `docs/` on main goes live, so run the quick tier first. Rerun `tools/calculator_data.py` if `results.csv` changes; `tools/calculator_check.py` (needs Node) checks it. Keep the front page's statements in step with THEOREMS.md.
- `lean/`: Lean 4.37.0 proofs, no Mathlib; `Taxed/Defs.lean` holds the definitions. `tools/lean_check.py` builds and tests them (15 s). Lean is in `~/.elan/bin`, which is not on PATH.
- `review/`: independent code from the reviewers, and `recompute.c` (F-028, by the author's Claude, sharing no code). Works. Do not couple it to `taxed.py`.
- Not kept: the scripts behind C-016 (n = 88) and C-017 (associative spectrum). See IMP-002, IMP-005.
- Licence: MIT for code, CC BY 4.0 for documents and data (D-011, accepted 2026-12-03).

## Active task

ROADMAP Phase 4, prime bases (D-016, agreed 2026-12-15): first a tool for any base (F-007) that reproduces base 2 exactly, then p = 3, 5, 7, then the minimum and the unreachables as statements in p. Done 2026-12-15: the tool, and the patterns C-047 to C-049 (they hold in every base 3 to 40, prime or not; `tools/base_rules.py`), now proved by hand for every b ≥ 3 (Proposition 15, refereed 2026-12-15; `tools/base_proof.py`, `review/check_prop15.py`); in the note as Section 6, with Lemma 15.1 in Section 2 (added and refereed the same day, fifteenth review). All of Proposition 15 and Theorem 1 machine-checked in Lean, 2026-12-16 (`lean/`, F-031). Proposition 16 (2026-12-16, by hand, refereed the same day; `tools/base_dearest.py`, `review/check_prop16.py`): for b ≥ 4 max S(n)/n tends to exactly (b − 1)/(b − 2), and the chain fails to be the dearest in every base. Next (ROADMAP §5): review Section 6.2 of the note (Proposition 17, base 3: 1.97357 < λ_3 < 1.97405, computer-assisted, `tools/base3_bound.py`); Proposition 16 is Section 6.1; more in Lean if wanted. Phase 2 stays open; its record follows.

### Previous task: Phase 2, the dearest totals

The author intends to run the heavy computation on his own machine and bring back `results.csv`.

1. Extend to n ≥ 1,000 and re-test C-013, C-014, C-015.
2. Find whether exceptions like n = 88 recur (C-016; needs F-008).
3. Pin down the chain constants (C-024; needs F-009).

Acceptance: each of those claims has its Current evidence updated with the new range, and any that fail are moved to Refuted with a replacement claim.

Done 2026-12-03: all three steps. Computed to n = 1,000; C-013 refuted and replaced by C-027; second exception n = 583 (C-028); chain to 10^9 gives exact-looking constants (C-026). Then to n = 30,000 with `taxed-rs`: C-014 (10/3) refuted by proof (Proposition 5, Corollary 6), taking C-015 and C-030 with it; replacements C-031 to C-034; 110 exceptions (C-035).

λ proved finite, λ ≤ 4 (Proposition 7, C-036; refereed).

Then λ ≤ 64/19 = 3.36842… (Proposition 8, C-037) by a potential found with linear programming and checked exactly by `tools/verify_potential.py`.

Then λ ≥ 3.3352798 (Corollary 9, C-038), so 3.3352798 ≤ λ ≤ 64/19 < 3.36843; the lower bound looks near the truth (about 3.3353). Refereed.

Then λ ≤ 384/115 = 3.33913… (Proposition 10, C-039; refereed): the same kind of potential, also told whether x < 2^k, so small + small additions are exact. Found by constraint generation (`tools/potential_cut.py` with the Rust oracle `cutgen`), checked exactly by `tools/verify_potential_flag.py`. So 3.3352798 ≤ λ ≤ 384/115 < 3.33914.

Open next: narrow 3.3352798 ≤ λ ≤ 384/115. Tried and failed to beat 384/115 (2026-12-03, floating point): k = 8, a bit-length term, exact prices below 2^15 from the data, a trailing-ones counter on the high part (`tools/experiments/`). The LP dual cheats on the timing of carries in the high part, which behaves as a counter; a further gain needs a new kind of argument (THEOREMS.md Proposition 10, "What did not help"). C-026 (chain density 86/255) refuted 2026-12-12 by Proposition 11 (C-040): the chain is self-similar above each 2^L − 1, the densities are Fermat-number series, and they differ from 86/255 and 7/30 by about 2⁻³² and 2⁻⁶⁴ (`tools/chain_density.py`, `taxed-rs/src/bin/chaincount.rs`; refereed). Why they come so close, and whether D is rational, settled 2026-12-15 by Proposition 13. The exceptions are explained by Proposition 14 and C-044 (2026-12-15); a two-value recursion for M(n) that was exact to 30,000 failed at 39,314 (C-046). Open: why the small piece is always 1 or 3 (C-045); hole depths (C-027; no new record to n = 100,000). The data were checked independently to n = 100,000 on 2026-12-15 (`review/recompute.c`, F-028; no mismatch, AV-002).

## Invariants

- IDs are append-only: C-, D-, F-, AV-, BUG-, IMP-. Never renumber or delete. Refuted claims stay, with status.
- A claim is Supported only if proved or exhaustively computed. A pattern in data is Proposed, however strong (AV-001).
- Say which parts of a proof are computed (AV-003).
- `review/` shares no code with `taxed.py` (AV-002).
- SPEC.md is the authority for definitions.
- Status changes on claims get a DECISIONS.md entry when they change the project's direction; routine evidence updates do not.

## Build & test

```bash
(cd taxed-rs && cargo build --release)
taxed-rs/target/release/taxed-rs 30000 --witnesses-to 1000   # data/results.csv (n ≤ 30,000) and data/witnesses.csv (n ≤ 1,000), ~40 s; --brute for all-pairs
python3 tools/run_checks.py       # all proof checkers and smoke tests in parallel, ~35 s; must print ALL PASS
python3 tools/run_checks.py full  # adds review/compare.py 300, review/check_prop8.py, review/recompute_compare.py (needs gcc), tools/lean_check.py (needs Lean), chain.py 1e9; ~6 min
python3 tools/chain.py 1e9        # chain constants (a calculation; also in the full tier)
python3 tools/complexity.py       # taxed complexity, needs data/witnesses.csv
python3 tools/taxed.py show 9 17  # print a bracketing (Python core)
```

Python 3.10 or later, numpy. `run_checks.py` lists every check, the text each must print, and its tier; add new checkers there. Run the quick tier after any edit to a proof, tool or certificate, and the full tier before a review or after changing `taxed-rs` or `results.csv`.

## Conventions

- British English. ISO 8601 dates.
- Four-field status header on README.md, ROADMAP.md and THEOREMS.md; refresh Last reviewed on material edits.
- Fixed status vocabularies as given at the top of each document.
- Log bugs and improvement ideas in BUGS.md and IMPROVEMENTS.md when found; do not fix silently (Maintenance Rule 8).
- Cross-reference both ways. There is no tool enforcing this, so references may be stale.
- Explain results in plain terms as well as formally; the author is self-taught and wants to follow every step.

## Pitfalls

- See ATTACK_VECTORS.md for the canonical list.
- Round lower bounds down and upper bounds up, in every document and printout, and mark truncated decimals with "…" (AV-012). `tools/check_bounds.py` enforces this in the quick tier; text that cites a past mistake goes in double quotes or in its ALLOWED list.
- Figures for M(n) beyond n = 30,000 are lower bounds, not values (AV-011). Lower bounds still prove things: any real bracketing bounds λ from below (Proposition 5).
- The OEIS blocks automated searches; sequence lookups have to be done by hand by the author.
- `taxed.py` time grows as n^4 (n = 1,000: 11 minutes). `taxed-rs` grows as about n^1.8 (n = 8,000: 30 s), but `witnesses.csv` grows as n^2: 0.9 GB at n = 8,000.

## Out of scope

- Do not change the definition of ⊕ or the meaning of any existing ID.
- Do not edit `review/` except to add new independent checks.
- Phase 4: only the prime bases are agreed (D-016). Do not start another variation without asking.
- Do not change the licence (D-011).
