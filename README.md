> **Status:** Active
> **Provenance:** Shane Hartley (direction, review, repository); Claude (definitions, proofs, code and documents, from 2026-11-30); Claude subagent (adversarial review of THEOREMS.md, 2026-12-02)
> **Last reviewed:** 2026-12-20
> **Why this status:** Definition fixed, main theorems proved and refereed by AI reviewers only (Theorem 1 and Proposition 15 also checked in Lean), every S(n) computed to n = 100,000 by two programs. Phase 2 (the dearest totals) has its main result; Phase 4 (other bases) is under way.

# Taxed Arithmetic

**[Try the calculator](https://darian-frey.github.io/taxed-arithmetic/calculator.html)** · [the web site](https://darian-frey.github.io/taxed-arithmetic/), with what is proved in plain terms · [the note](note/taxed.pdf) (PDF)

A non-associative arithmetic in which every binary carry adds 1 to the sum:

    a ⊕ b = a + b + (number of carries when adding a and b in binary)

The operation is commutative but not associative, so adding up n ones gives a set of possible totals S(n), one for each way of bracketing the sum. This repository holds the definitions, the proved results, the open conjectures, the data and the tools. It is aimed at anyone curious about experimental mathematics; nothing beyond school arithmetic and binary is needed to follow the definitions.

This is a hobby project: a mathematical toy explored for fun by a self-taught author working with an AI assistant (Claude). The proofs have been checked by computer and by one AI review, but not by a mathematician, so treat the results as interesting rather than authoritative. Corrections and comments are welcome.

Headline results so far (see [CLAIMS.md](CLAIMS.md) and [THEOREMS.md](THEOREMS.md)):

- Every total from n ones is at least 2n − 1, and this is attained for every n except 3 and 7.
- Exactly five positive integers cannot be built from 1s: 2, 4, 5, 10 and 12.
- Different bracketings of x1 ⊕ … ⊕ xn always give different functions, for every n, so ⊕ is as non-associative as an operation can be; the only identity between bracketings is commutativity. This is in substance a known theorem (Huang and Lehtonen 2023) about commutative operations with a neutral element, adapted to the positive integers.
- The dearest total of n ones, divided by n, tends to a limit λ with 3.33527 < λ < 3.33914 (λ ≤ 384/115). It was conjectured to be exactly 10/3, which is now ruled out. Every total of n ones is at most 4n − 3.
- The chain 1, 1 ⊕ 1, (1 ⊕ 1) ⊕ 1, … hits a proportion D = 1/3 + 1/255 + 1/(2^32 − 1) + … of the integers. It looks like 86/255, which is the sum of the first terms of that series, but D is transcendental.
- None of the associated integer sequences was in the OEIS on 2026-12-02.

A self-contained 20-page write-up of every proved result is in [note/taxed.pdf](note/taxed.pdf) (source `note/taxed.tex`).

## Quick start

Build the fast core once (see below), then from the repository root:

```bash
taxed-rs/target/release/taxed-rs 30000 --witnesses-to 1000   # data/results.csv to n = 30,000 and
                                                             # data/witnesses.csv to n = 1,000, in about 40 s
python3 tools/run_checks.py         # run every proof checker in parallel, about 35 s (add "full" for all, ~6 min, needs gcc and Lean)
python3 tools/taxed.py show 9 17    # print a bracketing of 9 ones that totals 17
python3 tools/check_window.py       # machine-check the induction in THEOREMS.md
python3 tools/lower_bound.py        # rebuild and check the certificate behind Corollary 6
python3 tools/verify_potential.py   # exact check of lambda <= 64/19 (Proposition 8)
python3 tools/verify_potential_flag.py  # exact check of lambda <= 384/115 (Proposition 10)
python3 tools/base3_bound.py        # exact check of the base 3 bounds (Proposition 17)
python3 tools/lambda_lower.py       # exact check of lambda >= 3.3352798 (Corollary 9)
python3 tools/primes_test.py        # first prime-distribution tests
python3 tools/chain.py 1e9          # chain density and odd fraction up to 10^9
python3 tools/complexity.py         # fewest 1s for each number; needs data/witnesses.csv
python3 review/brute.py             # the reviewer's independent brute force
(cd docs && python3 -m http.server 8000)   # the calculator and front page, at http://localhost:8000
```

`python3 tools/taxed.py N` is the original, slower Python version of the core: same output, 11 minutes for N = 1,000. Any run of either core with a smaller N than before shortens `data/results.csv`.

## Build requirements

Python 3.10 or later and numpy for the scripts; scipy only for `tools/potential_lp.py`. For the fast core, Rust (`cargo`), built once with:

```bash
cd taxed-rs && cargo build --release
```

Running time for `tools/taxed.py N` grows roughly with N to the fourth power: about 6 seconds for N = 300 and 11 minutes for N = 1,000. `taxed-rs` gives the same output and grows roughly with N squared: 0.2 seconds for N = 1,000, about 30 seconds for N = 8,000.

## Project structure

```
*.md               documents: claims, proofs, decisions, roadmap and the rest (see below)
tools/             Python scripts
  taxed.py           original core: S(n), witnesses, bracketing printer, exceptions check
  check_window.py    machine check of Theorem 2
  lower_bound.py     builds and checks the bracketing that refutes C-014
  verify_potential.py  exact check of the upper bound lambda <= 64/19 (Proposition 8)
  potential_lp.py    searches for such bounds by linear programming (needs scipy)
  verify_potential_flag.py  exact check of the sharper bound lambda <= 384/115 (Proposition 10)
  potential_cut.py   searches for it by constraint generation (needs scipy and taxed-rs's cutgen)
  potential_lp_flag.py  the same search as one full linear program, slower
  lambda_lower.py    checks (or with "search N", finds) the lower bound lambda >= 3.3352798
  run_checks.py      runs the checks in parallel, quick or full tier, and reports pass/fail
  experiments/       uncertified searches that did not improve the bound on lambda (kept so they are not repeated)
  chain.py           chain constants to a chosen limit, in constant memory
  chain_density.py   the exact chain densities (Proposition 11), which refute 86/255
  complexity.py      taxed complexity: fewest 1s for each m
  primes_test.py     chain and pair tests against the primes
  calculator_data.py writes docs/sets-base2.txt from data/results.csv, for the calculator
  calculator_check.py  checks the calculator's arithmetic (docs/core.js, under Node) against taxed.py
taxed-rs/          fast core in Rust: same output as tools/taxed.py, two algorithms; also cutgen, the case checker for potential_cut.py
docs/              the web site (F-012), live at https://darian-frey.github.io/taxed-arithmetic/: index.html (front page), calculator.html; all in the browser, no libraries
lean/              machine-checked proofs of Theorem 1 and Proposition 15, in the Lean proof assistant; see lean/README.md
review/            independent code written by the reviewer; shares nothing with the other code
data/
  results.csv        n, size, min, max, chain, holes for n <= 30000
  complexity.csv     m, complexity for m <= 1999
  certificate_C-014.txt   6,800 ones bracketed to total 22,667 > 10n/3 (Corollary 6)
  certificate_lambda_upper.json   the potential behind lambda <= 64/19 (Proposition 8)
  certificate_lambda_upper_flag.json   the potential behind lambda <= 384/115 (Proposition 10)
  certificate_lambda_lower.json   the bracketing behind lambda >= 3.3352798 (Corollary 9)
  witnesses.csv      one decomposition value = a (+) b per value; not committed, regenerate it (D-012)
```

## Documentation

- [Web site and calculator](https://darian-frey.github.io/taxed-arithmetic/): the results in plain terms, and a calculator that runs in the browser
- [Claims](CLAIMS.md): every assertion, with status and falsification conditions
- [Theorems](THEOREMS.md): the proofs
- [Roadmap](ROADMAP.md): phased plan
- [Features](FEATURES.md): what the tools do and will do
- [Spec](SPEC.md): definitions, notation and file formats
- [Decisions](DECISIONS.md): why things are the way they are
- [Attack vectors](ATTACK_VECTORS.md): how this project can be wrong
- [Bugs](BUGS.md) and [Improvements](IMPROVEMENTS.md)
- [Changelog](CHANGELOG.md)
- [CLAUDE.md](CLAUDE.md): handoff for AI-assisted sessions

## License

- Code (`tools/`, `review/`, `taxed-rs/`, `lean/`): MIT, see [LICENSE](LICENSE).
- Documents (`*.md`) and data (`data/`): CC BY 4.0, see [LICENSE-DOCS.md](LICENSE-DOCS.md).

See D-011 in [DECISIONS.md](DECISIONS.md).
