# CLAUDE.md

## Project

Taxed arithmetic: the operation a ⊕ b = a + b + (binary carries), and the sets S(n) of totals obtained by bracketing n ones. A mathematics research project with supporting Python tools. Started 2026-11-30; first theorems proved 2026-12-02.

## Current state

- `THEOREMS.md`: Theorem 1, Theorem 2, Corollaries 3 and 4. Proved, refereed once by an AI reviewer. One open cosmetic bug (BUG-007).
- `CLAIMS.md`: 30 claims: 16 Supported, 10 Proposed, 4 Refuted.
- `taxed.py`: works, base 2 only. `results.csv` covers n ≤ 1,000 and is committed. `witnesses.csv` is not committed (D-012): regenerate it with `python3 taxed.py 1000` (11 minutes) when needed.
- `taxed-rs/`: Rust core, byte-identical output to `taxed.py`, n = 1,000 in 0.2 s (F-016, D-013). Use it for anything beyond n = 300; `taxed.py` stays as the reference and for `show`.
- `check_window.py`, `primes_test.py`, `chain.py`: work. `taxed.py exceptions` lists dearest-tree exceptions (F-008).
- `review/`: independent code from the reviewer. Works. Do not couple it to `taxed.py`.
- Not kept: the scripts behind C-016 (n = 88) and C-017 (associative spectrum). See IMP-002, IMP-005.
- Licence: MIT for code, CC BY 4.0 for documents and data (D-011, accepted 2026-12-03).

## Active task

ROADMAP Phase 2, the dearest totals. The author intends to run the heavy computation on his own machine and bring back `results.csv`.

1. Extend to n ≥ 1,000 and re-test C-013, C-014, C-015.
2. Find whether exceptions like n = 88 recur (C-016; needs F-008).
3. Pin down the chain constants (C-024; needs F-009).

Acceptance: each of those claims has its Current evidence updated with the new range, and any that fail are moved to Refuted with a replacement claim.

Done 2026-12-03: all three steps. Computed to n = 1,000; C-013 refuted and replaced by C-027; second exception n = 583 (C-028); chain to 10^9 gives exact-looking constants (C-026). Open next: prove C-026 from the low 8 bits of the chain; find what n = 88 and 583 have in common; independent check of the data beyond n = 150 (AV-002).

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
taxed-rs/target/release/taxed-rs 1000 --witnesses   # results.csv and witnesses.csv in 0.2 s; --brute for all-pairs
python3 taxed.py 1000       # regenerates results.csv and witnesses.csv (11 min); a smaller N overwrites results.csv with fewer rows
python3 check_window.py     # must finish with no assertion error
python3 review/brute.py     # independent brute force
python3 primes_test.py
python3 taxed.py exceptions # dearest-tree exceptions in results.csv
python3 chain.py 1e9        # chain constants
python3 complexity.py       # taxed complexity, needs witnesses.csv
```

Python 3.10 or later, numpy.

## Conventions

- British English. ISO 8601 dates.
- Four-field status header on README.md, ROADMAP.md and THEOREMS.md; refresh Last reviewed on material edits.
- Fixed status vocabularies as given at the top of each document.
- Log bugs and improvement ideas in BUGS.md and IMPROVEMENTS.md when found; do not fix silently (Maintenance Rule 8).
- Cross-reference both ways. There is no tool enforcing this, so references may be stale.
- Explain results in plain terms as well as formally; the author is self-taught and wants to follow every step.

## Pitfalls

- See ATTACK_VECTORS.md for the canonical list.
- Figures for M(n) beyond n = 1,000 are lower bounds, not values (AV-011).
- The OEIS blocks automated searches; sequence lookups have to be done by hand by the author.
- `taxed.py` time grows as n^4 (n = 1,000: 11 minutes). `taxed-rs` grows as about n^1.8 (n = 8,000: 30 s), but `witnesses.csv` grows as n^2: 0.9 GB at n = 8,000.

## Out of scope

- Do not change the definition of ⊕ or the meaning of any existing ID.
- Do not edit `review/` except to add new independent checks.
- Do not start ROADMAP Phase 4 variations ahead of Phase 2 without asking.
- Do not change the licence (D-011).
