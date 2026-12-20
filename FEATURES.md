# Features

What the tools in this repository do. What the mathematics asserts is in CLAIMS.md.

## Target users

The author and any AI partner working on the project; later, anyone who wants to reproduce the results or experiment with the operation.

## Out of scope

- A general computer-algebra system or arbitrary-precision library.
- Performance work beyond what is needed to reach the n the claims require.
- Any hosted service. The calculator (F-012) is a static site in `docs/` (D-017).

## Features

### Core computation

### F-001 Compute S(n) with witnesses
**Priority:** Must
**Acceptance:**
- `python3 tools/taxed.py N` computes S(n) for all n ≤ N in base 2
- For N = 8 the sets equal those listed in THEOREMS.md
- Every stored witness (i, a, b) satisfies a ⊕ b = value with a in S(i) and b in S(n − i)
**Status:** Complete (2026-12-02)
**Notes:** Running time grows roughly as N^4. See IMP-004 for memory.

### F-002 Print a bracketing
**Priority:** Must
**Acceptance:**
- `python3 tools/taxed.py show n value` prints a bracketing string that evaluates to value, or reports that value is not in S(n)
- `python3 tools/taxed.py show 9 17` prints a string evaluating to 17
**Status:** Complete (2026-12-02)

### F-003 Results and witness files
**Priority:** Must
**Acceptance:**
- `results.csv` and `witnesses.csv` are written in the formats given in SPEC.md §4
**Status:** Complete (2026-12-02)

### F-007 Choice of base
**Priority:** Should
**Acceptance:**
- `taxed.py` accepts a base and reproduces the base-2 results exactly when the base is 2
- Bases 3, 8, 10, 12 and 27 run to at least n = 200
**Status:** Complete (2026-12-15)
**Notes:** IMP-001, D-016. Also `taxed-rs N --base B`, which counts carries by columns where `taxed.py` uses digit sums. The two write identical files for n <= 200 in bases 3, 5, 7, 8, 10, 12 and 27, and base 2 is byte-identical to the committed `results.csv` to n = 30,000. Other bases write `results_baseB.csv`, which is not committed.

### F-029 Rules for other bases
**Priority:** Should
**Acceptance:**
- `python3 tools/base_rules.py` tests C-047, C-048 and C-049 in bases 3 to 12 for n <= b^2 + 60, in about 1 s
- With files from `taxed-rs N --base B --out DIR` it tests longer runs
**Status:** Complete (2026-12-15)
**Notes:** C-047, C-048, C-049. In the quick tier of `run_checks.py`. The proof is Proposition 15.

### F-030 Check of the constructions in Proposition 15
**Priority:** Should
**Acceptance:**
- `python3 tools/base_proof.py` builds the pair the proof gives for each reachable number, in bases 3 to 20, and checks it with column-by-column carries, in about 2 s
**Status:** Complete (2026-12-15)
**Notes:** C-047, C-048, C-049. In the quick tier of `run_checks.py`. Guards against slips; the proof does not depend on it.

### F-031 Lean proofs
**Priority:** Should
**Acceptance:**
- `lean/` builds with `lake build` and proves Lemma 15.1 and Proposition 15(a) for every base b ≥ 2, Theorem 1, and Lemma 15.2 and Proposition 15(b) to (d) for every base b ≥ 3, with no gaps and only Lean's standard axioms
- `python3 tools/lean_check.py` checks that, compares Lean's taxed addition with `taxed.py`, and confirms that eight false statements are rejected, in about 15 s
**Status:** Complete (2026-12-16)
**Notes:** C-004, C-047, C-048, C-049, AV-004. Lean 4.37.0, no Mathlib. In the full tier of `run_checks.py`, because it needs Lean.

### F-032 Check of Proposition 16
**Priority:** Should
**Acceptance:**
- `python3 tools/base_dearest.py` checks the cap on totals in bases 3 to 7, the lossless pairs of Lemma 16.2 in bases 4 to 12, and the 40 lossless numbers of base 3, in about 15 s
**Status:** Complete (2026-12-16)
**Notes:** C-051 to C-054. In the quick tier of `run_checks.py`. Only the base 3 count is needed by a statement; the rest guards against slips.

### F-033 Bounds in base 3
**Priority:** Should
**Acceptance:**
- `python3 tools/base3_bound.py` checks the tables behind λ_3 ≤ 81/41 and λ_3 ≤ 17496/8863 (`data/certificate_base3.json`) in exact integers, and rebuilds the bracketing behind λ_3 ≥ 118381/59983 (`data/certificate_base3_lower.txt`), in about 6 s, and fails if any entry of the first but Y(1) is raised
- `--find K NUM DEN` finds such a table, or reports that there is none
**Status:** Complete (2026-12-16)
**Notes:** Proposition 17, C-053, C-055. Needs only numpy. In the quick tier of `run_checks.py`.

### F-008 Dearest-tree exception check
**Priority:** Should
**Acceptance:**
- Reports every n ≤ N where M(n) exceeds the maximum of M(i) ⊕ M(n − i)
- Reports exactly n = 88 for N = 300
**Status:** Complete (2026-12-03)
**Notes:** IMP-002, C-016. Run `python3 tools/taxed.py exceptions` after a core run; it reads `data/results.csv`, so the file format is unchanged.

### F-016 Fast core in Rust
**Priority:** Should
**Acceptance:**
- `taxed-rs N` writes `data/results.csv`, and with `--witnesses` (or `--witnesses-to M`, for n ≤ M only) also `data/witnesses.csv`, in the formats of SPEC.md §4
- The output is byte-identical to `taxed.py` for N = 1,000, in both the default algorithm and `--brute`
- The two algorithms give byte-identical output for N = 2,000
- Progress and an estimate of the time left go to stderr; output files are written under temporary names and renamed at the end
**Status:** Complete (2026-12-03)
**Notes:** IMP-007, D-013. Counts carries as the 1 bits of (a + b) XOR a XOR b, unlike `taxed.py`. Build with `cargo build --release` in `taxed-rs/`.

### F-015 Taxed complexity
**Priority:** Could
**Acceptance:**
- `python3 tools/complexity.py` reads `data/witnesses.csv` and writes `data/complexity.csv` (m, fewest 1s) for every m ≤ 2N − 1
- Leaves the entry empty for 2, 4, 5, 10 and 12, and compares each value with the least n whose maximum reaches m
**Status:** Complete (2026-12-03)
**Notes:** C-029, C-030. ROADMAP Phase 3.

### F-017 Certificate for C-014
**Priority:** Should
**Acceptance:**
- `python3 tools/lower_bound.py` finds the least n whose dearest-halves bracketing exceeds 10n/3, writes it to `data/certificate_C-014.txt` and re-evaluates it with a column-by-column carry counter
- Reports n = 6,800 and total 22,667
**Status:** Complete (2026-12-03)
**Notes:** THEOREMS.md Corollary 6, C-031.

### F-018 Potential bounds on λ
**Priority:** Should
**Acceptance:**
- `python3 tools/potential_lp.py 7` finds a potential on the last 7 bits giving λ ≤ 64/19 (needs scipy)
- `python3 tools/verify_potential.py` checks `data/certificate_lambda_upper.json` in exact arithmetic, in seconds, with numpy only, and prints 64/19
**Status:** Complete (2026-12-03)
**Notes:** THEOREMS.md Proposition 8, C-037.

### F-019 Lower bound on λ
**Priority:** Should
**Acceptance:**
- `python3 tools/lambda_lower.py` rebuilds the bracketing in `data/certificate_lambda_lower.json`, evaluates it with column-by-column carries, doubles it 100 times and prints λ ≥ 3.335279834 (truncated, AV-012)
- `python3 tools/lambda_lower.py search N` reruns the search (about 100 s for N = 300,000) and rewrites the certificate
**Status:** Complete (2026-12-03)
**Notes:** THEOREMS.md Corollary 9, C-038.

### F-020 Sharper potential bound on λ
**Priority:** Should
**Acceptance:**
- `python3 tools/verify_potential_flag.py` checks `data/certificate_lambda_upper_flag.json` in exact arithmetic, with numpy only, in about 4 s, and prints 384/115
- `python3 tools/potential_cut.py 7 --cert` finds the potential by constraint generation in about 16 s and writes the certificate (needs scipy and `cargo build --release` in `taxed-rs/`, which builds `cutgen`)
- `python3 tools/potential_lp_flag.py 7` solves the same linear program in one piece, about 3 minutes, as a cross-check of the search
**Status:** Complete (2026-12-03)
**Notes:** THEOREMS.md Proposition 10, C-039. `cutgen` uses every core. k = 8 takes 12 minutes with `potential_cut.py`, almost all in repeated LP solves (IMP-010).

### Verification

### F-022 Exact chain densities
**Priority:** Should
**Acceptance:**
- `python3 tools/chain_density.py` computes the chain densities D and D_odd, and D_odd/D, as exact intervals of width about 6 × 10^-118, in about 1 s, checks its recursion against a direct run of the chain for L <= 23, and prints "C-026 refuted"
- `taxed-rs/target/release/chaincount 38` counts the chain directly (positions of 2^j - 1), independent of the recursion, in about 2 minutes
**Status:** Complete (2026-12-12)
**Notes:** THEOREMS.md Proposition 11, C-040; in the quick tier of `run_checks.py`.

### F-026 Check of quoted bounds
**Priority:** Should
**Acceptance:**
- `python3 tools/check_bounds.py` recomputes the proved constants exactly and fails if any decimal of them quoted in the Markdown documents, the note or the output of four scripts is rounded the unsafe way, is not a truncation, or makes a false inequality; it also checks listed key figures against `data/` and CLAIMS.md; in about 7 s
- It first plants 26 errors of the kinds made in the past and fails if any is missed
**Status:** Complete (2026-12-15)
**Notes:** IMP-011, AV-012. Deliberate exceptions, mostly history, are listed in the script with reasons. When a listed figure's wording changes, its pattern must be updated; the script says so.

### F-027 Dearest-tree exceptions explained
**Priority:** Should
**Acceptance:**
- `python3 tools/dearest.py` lists every way of reaching M(n) at each exception in `results.csv`, checks the form stated in C-044 and the identities of Proposition 14, and compares with `data/exceptions.csv`, in about 3 s
- `python3 tools/dearest.py FILE --write` does the same for a longer `results.csv` and rewrites `data/exceptions.csv` (to n = 100,000: about 35 s, after `taxed-rs 100000 --out DIR`, about 8 min)
- `taxed-rs/target/release/topk N K` runs the recursion of C-046, keeping the values within K of each maximum
**Status:** Complete (2026-12-15)
**Notes:** C-044, C-045, C-046, THEOREMS.md Proposition 14; `dearest.py` is in the quick tier of `run_checks.py`. The results for n > 30,000 are not committed, only the list of exceptions.

### F-028 Independent recomputation of S(n)
**Priority:** Should
**Acceptance:**
- `review/recompute.c` computes the minimum, maximum, size and holes of every S(n), n <= N, from the definition, reading no data and sharing no code with `tools/` or `taxed-rs/`; about 12 minutes for N = 100,000 on 16 cores
- `python3 review/recompute_compare.py --run N [RESULTS.csv]` builds it with gcc, runs it and compares row by row with `data/results.csv`, or with a longer file
**Status:** Complete (2026-12-15)
**Notes:** AV-002, C-027, C-035, C-044. No mismatch for n <= 100,000. Its fast method agrees with its own brute force for n <= 900, and two planted errors were caught. It uses Theorem 1 (nothing below 2n - 1), which is proved by hand. In the full tier of `run_checks.py` with N = 30,000; needs gcc with OpenMP.

### F-025 Series for the chain densities
**Priority:** Should
**Acceptance:**
- `python3 tools/chain_series.py` checks the formulas of Proposition 13 in exact arithmetic, for all terms and for odd terms: Δ against a direct run of the chain, the digit rule for P(x) for x < 4,096, Δ(L) and e(L) for L < 1,200, and the series against the interval for each density, including the sign at i = 7; in about 2 s
**Status:** Complete (2026-12-15)
**Notes:** THEOREMS.md Proposition 13, C-042. In the quick tier of `run_checks.py`.

### F-024 Associative spectrum check
**Priority:** Should
**Acceptance:**
- `python3 tools/spectrum.py` checks the witness (1 ⊕ 2) ⊕ 3 = 8 ≠ 7 = 1 ⊕ (2 ⊕ 3); that the inputs built in the proof of Proposition 12 separate every pair of bracketings for n ≤ 8 and every pair of labelled bracketings up to commutativity for n ≤ 6; and that random inputs separate all C(n − 1) bracketings for n ≤ 11 and all (2n − 3)!! classes for n ≤ 8; in about 20 s
**Status:** Complete (2026-12-12)
**Notes:** THEOREMS.md Proposition 12, C-017, C-025, C-041. Rebuilds the lost C-017 script (IMP-005). In the quick tier of `run_checks.py`. One random input is not enough to separate bracketings, since their values differ only through the carries; it uses vectors of values.

### F-023 Short note
**Priority:** Should
**Acceptance:**
- `note/taxed.tex` states and proves everything in THEOREMS.md (Theorems 1–2, Corollaries, Propositions 5–8 and 10–17, and Corollary 9) for a reader outside the project, lists the open problems, and says which steps are computed and which script checks each
- `pdflatex taxed.tex`, run twice in `note/`, builds `note/taxed.pdf` (20 pages since Proposition 17 was added) without warnings
**Status:** Complete (2026-12-12)
**Notes:** ROADMAP Phase 5. Byline "Shane Hartley, with Claude". Its numbering differs from THEOREMS.md. Not yet reviewed outside the project (AV-004).

### F-021 Parallel check runner
**Priority:** Should
**Acceptance:**
- `python3 tools/run_checks.py` runs every proof checker (the author's and the reviewers') and the smoke tests in parallel, in about 16 s, and prints one line per check and ALL PASS
- `python3 tools/run_checks.py full` adds `review/compare.py 300`, `review/check_prop8.py` and `tools/chain.py 1e9`, in about 3.5 minutes (set by `compare.py`)
- A check passes only if it exits with 0 and prints the value it must (64/19, 384/115, n = 6,800, …); a failure shows its last lines, and the exit status is 1
- Checks that write files run first, one at a time
**Status:** Complete (2026-12-03)
**Notes:** Run one after another the full set took about 7 minutes. The two slow review scripts are not sped up, because `review/` is the reviewers' code (AV-002); they are only moved to the full tier.

### F-004 Machine check of Theorem 2
**Priority:** Must
**Acceptance:**
- `python3 tools/check_window.py` confirms the base cases 9 ≤ n ≤ 64 and the four constructions for every n up to 200,000 and for random n up to 2^201
- Exits with an assertion error on any failure
**Status:** Complete (2026-12-02)
**Notes:** C-012, AV-003.

### F-006 Independent review code
**Priority:** Must
**Acceptance:**
- `review/` contains code that imports nothing from `taxed.py` and counts carries column by column
- It reproduces the base cases, the minima for n ≤ 8 and the unreachables
**Status:** Complete (2026-12-02)
**Notes:** Written by the reviewing agents. AV-002. Do not refactor it to share code with `taxed.py`. `check_prop5.py` (2026-12-03) checks Corollary 6 and C-031: `python3 review/check_prop5.py`, about 14 s. `check_prop7.py` (2026-12-03) checks Proposition 7: `python3 review/check_prop7.py`, about 9 s. `check_prop8.py` (2026-12-03) re-checks the certificate of Proposition 8 independently: `python3 review/check_prop8.py`, about 90 s. `check_cor9.py` (2026-12-03) re-checks Corollary 9: `python3 review/check_cor9.py`, about 8 s. `check_prop10.py` (2026-12-03) re-checks Proposition 10 and tests real pairs: `python3 review/check_prop10.py [CHMAX] [EXHAUSTIVE] [RANDOM]`, about 3 s by default. `check_prop11.py` (2026-12-12) re-derives the chain densities and brute-forces Lemmas 11.1 and 11.2: `python3 review/check_prop11.py`, about 9 s. All are in the quick tier of `run_checks.py` except `check_prop8.py` (full tier).

### F-010 Test suite
**Priority:** Should
**Acceptance:**
- One command runs every check that currently lives in ad hoc scripts, including the associative-spectrum check behind C-017
**Status:** In progress: `tools/run_checks.py` (F-021) and `tools/spectrum.py` (F-024) cover the proof checkers and C-017
**Notes:** IMP-005.

### Experiments

### F-005 Prime tests
**Priority:** Could
**Acceptance:**
- `python3 tools/primes_test.py` prints prime counts on the chain against naive, parity-adjusted and mod-6-adjusted expectations, and prime rates of a ⊕ b against a + b
**Status:** Complete (2026-12-02)
**Notes:** C-022, C-023, AV-008.

### F-009 Chain constants script
**Priority:** Should
**Acceptance:**
- Computes the chain's density and odd fraction to a chosen limit without a prime sieve, in memory independent of the limit
**Status:** Complete (2026-12-03)
**Notes:** IMP-003, C-024. `python3 tools/chain.py LIMIT`.

### F-011 Number-set test battery
**Priority:** Could
**Acceptance:**
- Runs the three prime tests on squares, cubes, triangular numbers, Fibonacci numbers, powers of 2, factorials and the binary-digit sets, reporting them side by side
**Status:** Not started
**Notes:** ROADMAP Phase 3, AV-006.

### Later

### F-012 Calculator
**Priority:** Could
**Acceptance:**
- Evaluates a ⊕ b showing the binary column working with carries marked
- Evaluates bracketed expressions step by step
- Lists S(n) and a bracketing for a chosen total; reverse lookup for a target number
- A base selector for every part; no external libraries or tracking; everything calculated in the browser
- `python3 tools/calculator_check.py` runs `docs/core.js` under Node and agrees with `taxed.py` and `data/results.csv`: additions to 10^60 in bases 2 to 16, bracketed sums, S(n) to n = 150, every bracketing for n ≤ 36 in bases 2 to 6, the fewest ones to 3,000 and the unreachable numbers; in about 3 s
**Status:** Complete (2026-12-20)
**Notes:** D-017. `docs/index.html` (front page) and `docs/calculator.html`, with `core.js` (the arithmetic), `app.js` (the drawing) and `style.css`. Live to n = 150 in base 2, 300 in base 3, 400 above; in base 2 to n = 30,000 from `docs/sets-base2.txt` (`tools/calculator_data.py`), without bracketings. In the quick tier of `run_checks.py`; without Node it reports a skip. Public on GitHub Pages since 2026-12-20: https://darian-frey.github.io/taxed-arithmetic/

### F-013 Tax rate for real numbers
**Priority:** Could
**Acceptance:**
- Computes carries per binary digit for pairs of constants to a chosen number of digits, with rational controls whose rate is known exactly
**Status:** Not started
**Notes:** D-007, ROADMAP Phase 3.

### F-014 Proportional-tax mode
**Priority:** Could
**Acceptance:**
- Implements the proportional tax defined in SPEC.md §5 and reruns F-001 for it
**Status:** Not started
**Notes:** D-007.

## Candidate features (uncommitted)

- A compiled core for n beyond about 2,000 (IMP-007).
- Taxed multiplication and "taxed primes", once defined.
- Negative numbers, once a definition is chosen.
