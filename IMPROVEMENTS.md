# Improvements

Catalogue of code-quality improvements, refactors, and architectural
changes proposed during development. Per Maintenance Rule 8, improvements
are logged here when noticed, not silently applied. The author decides
whether to apply, defer, or decline.

This is the dual of BUGS.md: bugs are broken; improvements work but
could be better.

Status vocabulary: suggested | applied | declined | deferred.
Effort vocabulary: trivial | small | medium | large.

## Suggested

### IMP-010: Warm-started LP rounds in `potential_cut.py`
**Status:** suggested
**Found:** 2026-12-03 (k = 8 search for Proposition 10)
**Location:** tools/potential_cut.py `solve`
**Effort:** small
**Description.** Each round re-solves the whole linear program from scratch with scipy, about 65 s at k = 8 even when the round added a single case, so k = 8 took 12 minutes and k = 9 would take hours.
**Proposal.** Use HiGHS's own Python interface (`highspy`): add the new rows to the existing model and re-solve with dual simplex from the previous basis, which typically takes seconds. Also start round 1 from the k − 1 solution rather than from zero.
**Trade-offs.** One more optional dependency besides scipy. Only worth doing if a new kind of potential needs large k; this kind seems to stop at k = 7.
**Notes.** F-020.

### IMP-004: Lighter witness storage
**Status:** suggested
**Found:** 2026-12-02
**Location:** taxed.py `compute`
**Effort:** small
**Description.** Witnesses are held in Python dictionaries of tuples, which will dominate memory beyond about n = 1,000.
**Proposal.** Keep witnesses in numpy arrays aligned with S(n), and add an option to skip them.
**Trade-offs.** More index bookkeeping in `bracket`. Skipping witnesses removes the ability to print bracketings for that run.

### IMP-005: A real test suite
**Status:** suggested
**Found:** 2026-12-02 (adversarial review; C-017 script not kept)
**Location:** cross-cutting
**Effort:** small
**Description.** Several results rest on checks that were run once in throwaway scripts: the associative-spectrum check (C-017), the n = 88 exception (C-016), the medial-law counterexample.
**Proposal.** Collect them as tests runnable with one command, with `results.csv` regenerated and compared.
**Trade-offs.** A test dependency if pytest is used; plain assert scripts avoid that but report less.
**Notes.** Delivers F-010. Addresses AV-007. Partly done: `tools/run_checks.py` (F-021) runs every proof checker with one command, and the C-017 check is rebuilt as `tools/spectrum.py` (2026-12-12). Still throwaway: the n = 88 exception check (C-016, now `taxed.py exceptions`) and the medial-law counterexample.

### IMP-006: Smaller base range for Theorem 2
**Status:** suggested
**Found:** 2026-12-02 (adversarial review, issue 8)
**Location:** THEOREMS.md, Theorem 2
**Effort:** small
**Description.** The reviewer found the constructions already work from n = 28, so base cases 9 to 27 would probably suffice instead of 9 to 64.
**Proposal.** Re-derive each bound for L ≥ 5 and shrink the base range.
**Trade-offs.** No gain in rigour, and every bound would sit at its edge, making the proof easier to get wrong. Only worth it for a hand-checkable version.
**Notes.** D-005.

## Applied

### IMP-001: Base as an option in `taxed.py`
**Status:** applied (2026-12-15)
**Found:** 2026-12-02 (other-bases discussion)
**Location:** taxed.py `carries`, `compute`
**Effort:** small
**Description.** The tool uses the digit-sum identity with a base-2 popcount table, so it cannot run in base 3, 8, 10, 12 or 27.
**Proposal.** Replace the popcount table with a digit-sum table for the chosen base and divide by (base − 1): carries = (s(a) + s(b) − s(a + b)) / (base − 1). Default base 2.
**Trade-offs.** One more parameter threaded through every function and into the output file names. Table sizes need rechecking, because other bases may have different growth of the maximum.
**Notes.** Delivers F-007. Needed for C-010 and ROADMAP Phase 4.
**Outcome.** `--base B` in `taxed.py` (digit sums) and in `taxed-rs` (column addition), with the base in the file names. Base 2 output unchanged.

### IMP-009: Vectorise `taxed.py exceptions`
**Status:** applied (2026-12-15)
**Found:** 2026-12-03
**Location:** taxed.py `exceptions`
**Effort:** trivial
**Description.** The check calls `tadd` in pure Python for every split of every n, so its time grows as n^2: minutes for the n = 30,000 `results.csv`.
**Proposal.** Compute each row with numpy and a popcount table, as the throwaway check for C-035 did (about a second for n = 30,000), or move the check into `taxed-rs`.
**Trade-offs.** None worth noting.
**Outcome.** `tools/dearest.py` (F-027) does the check with numpy in about 3 s. `taxed.py exceptions` is left as the slow reference.

### IMP-011: Mechanical check of quoted bounds
**Status:** applied (2026-12-15)
**Found:** 2026-12-03 (sixth review, third AV-012 occurrence)
**Location:** new script, e.g. tools/check_bounds.py
**Effort:** small
**Description.** Rounded decimals of proved bounds have been quoted in the unsafe direction three times, each caught only by a reviewer (AV-012).
**Proposal.** A script that knows each proved bound as an exact fraction with its direction (λ ≥ 3.33527983…, λ ≤ 384/115, and so on), finds every decimal quoted next to it in the Markdown documents and in the output of the verifier scripts, and fails if any lower bound is rounded up or upper bound rounded down.
**Trade-offs.** Matching numbers to the bound they describe in prose is heuristic; it will need a list of patterns and may give false alarms on historical text.
**Notes.** AV-012. Applied as `tools/check_bounds.py` (F-026), in the quick tier of `run_checks.py`. Run on the past versions of the documents, it finds the roundings that the fourth to eighth reviews found, except "within 2⁻¹¹⁸⁹": it does not read powers of 2. On its first run it found one more, BUG-010.

### IMP-008: Repository layout
**Status:** applied (2026-12-03)
**Found:** 2026-12-03
**Location:** cross-cutting
**Effort:** trivial
**Description.** Scripts, data and documents share the top level.
**Proposal.** Move scripts to `tools/` and data to `data/`.
**Trade-offs.** Every path in README.md, SPEC.md, CLAUDE.md and the scripts' output locations changes. Not worth doing until there are more files.
**Outcome.** Python scripts in `tools/`, data in `data/`, documents left at the top level; `taxed-rs/` and `review/` unchanged. Scripts locate `data/` from their own path and `taxed-rs` writes there by default, so commands work from any folder. Moved with `git mv`. `taxed-rs --witnesses-to M` added so that one command refreshes both data files without shortening `results.csv`.

### IMP-007: Compiled core
**Status:** applied (2026-12-03)
**Found:** 2026-12-02
**Location:** cross-cutting
**Effort:** large
**Description.** Running time grows as n^4, so Python with numpy tops out around n = 2,000.
**Proposal.** A C++ or Rust implementation of `compute` and the chain loop.
**Trade-offs.** A second implementation to maintain. Against that, if written independently it would also serve as the check AV-002 lacks for n > 150.
**Outcome.** `taxed-rs/`, in Rust, with two algorithms: brute force (all pairs, multi-threaded) and a value-by-value search that tries only pairs which could give each value. Both reproduce `results.csv` and `witnesses.csv` byte for byte for n ≤ 1,000. n = 1,000 takes 8.7 s by brute force and 0.2 s by the search, against 11.4 minutes in Python. The chain loop was not ported: `chain.py` reaches 10^9 in a minute. F-016, D-013.

### IMP-002: Report dearest-tree exceptions
**Status:** applied (2026-12-03)
**Found:** 2026-12-02 (n = 88 found by a throwaway script)
**Location:** taxed.py
**Effort:** trivial
**Description.** The n = 88 exception (C-016) was found by a script that was not kept. The check is a few lines.
**Proposal.** Add a flag that lists every n where M(n) exceeds the maximum of M(i) ⊕ M(n − i), and a column in `results.csv`.
**Trade-offs.** A change to the `results.csv` format, which SPEC.md and `review/compare.py` would need to follow.
**Notes.** Delivers F-008.
**Outcome.** Applied as a subcommand, `taxed.py exceptions`, that reads `results.csv` instead of a new column, so SPEC.md §4 and `review/compare.py` need no change.

### IMP-003: Separate script for the chain constants
**Status:** applied (2026-12-03)
**Found:** 2026-12-02
**Location:** primes_test.py
**Effort:** trivial
**Description.** The chain loop lives inside the prime test, whose sieve uses memory in proportion to the limit. Long chain runs do not need the sieve.
**Proposal.** A standalone script that keeps only running counts.
**Trade-offs.** One more script; the chain loop would exist in two places.
**Notes.** Delivers F-009, for C-024. Pure Python manages roughly a few million steps per second, so runs to 10^9 are slow; see IMP-007.
**Outcome.** `chain.py`. About 4 million steps per second, so 10^9 takes a few minutes.


## Declined

None.

## Deferred

None.
