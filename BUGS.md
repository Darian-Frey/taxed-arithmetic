# Bugs

Catalogue of bugs discovered during development. Per Maintenance Rule 8,
bugs are logged here when found, not silently fixed. The author decides
whether to fix immediately, defer, or leave alone.

In this project "bug" includes wrong statements in the documents as well as defects in code.
BUG-001 to BUG-006 were fixed before this file existed and are recorded retroactively.

Status vocabulary: open | fixed | wontfix | deferred.
Severity vocabulary: low | medium | high.

## Open

### BUG-007: Loose block-size bound in Theorem 2, Case B
**Status:** open
**Found:** 2026-12-02 (adversarial review, issue 4)
**Location:** THEOREMS.md, Theorem 2, Case B, membership
**Severity:** low
**Description.** The text says both block sizes are at least 29 "since L ≥ 7". The bound is valid, but L = 7 cannot occur in Case B: t = 128 would need n ≤ 64. The true minimum is 61, at L = 8. The proof is unaffected.
**Reproduction.** Read Case B; compute the block sizes for t = 256.
**Notes.** Fix by replacing 29 with 61 and noting L ≥ 8 in this case. Related: D-005.

### BUG-008: `review/brute.py` fails for N below 40
**Status:** open
**Found:** 2026-12-03
**Location:** review/brute.py, the "sizes" line
**Severity:** low
**Description.** The summary prints the sizes of S(10), S(20) and S(40), so any N below 40 raises a KeyError after the main checks have already printed. The default N = 70 is unaffected.
**Reproduction.** `python3 review/brute.py 20`
**Notes.** `review/` is the reviewer's independent code (F-006); a fix should touch only that line.

## Fixed

### BUG-010: `verify_potential.py` printed its upper bound rounded down
**Status:** fixed (2026-12-15)
**Found:** 2026-12-15 (first run of `tools/check_bounds.py`)
**Location:** tools/verify_potential.py, step 1 output
**Severity:** low
**Description.** It printed "64/19 = 3.368421", which is below 64/19 = 3.3684210…, so as a bound for λ the decimal was rounded the unsafe way (AV-012). The exact fraction beside it, and the check itself, were right.
**Reproduction.** Run the version at commit 038abc7.
**Notes.** Now truncated and marked "...". `tools/chain_density.py` printed unmarked truncations of 86/255, 7/30 and 119/172, also marked now.

### BUG-009: Agreement with 86/255 overstated by one decimal place
**Status:** fixed (2026-12-15)
**Found:** 2026-12-15 (eleventh review, issue 6)
**Location:** THEOREMS.md (Proposition 11, plain terms), CLAIMS.md (C-026), ATTACK_VECTORS.md (AV-001), note/taxed.tex, DECISIONS.md (D-015)
**Severity:** low
**Description.** The chain count to 10^9 was said to match 86/255 "to nine decimal places". It is 337,254,909, so the ratio is 0.337254909 against 0.337254901…, which agree to eight places. No proof or bound is affected.
**Reproduction.** `python3 tools/chain.py 1e9`
**Notes.** Corrected everywhere except D-015, which is append-only and still says nine.

### BUG-001: Minimum stated without the n = 7 exception
**Status:** fixed (2026-12-02)
**Found:** 2026-12-02 (n = 300 run)
**Location:** C-004, first statement in ROADMAP.md
**Severity:** medium
**Description.** "min S(n) = 2n − 1 for all n ≥ 4" was stated from the n ≤ 40 table, in which the n = 7 row already showed 14. The rule was read off without checking every row.
**Reproduction.** `python3 taxed.py 7`; the minimum is 14.
**Notes.** AV-001.

### BUG-002: Minimum stated without the n = 3 exception
**Status:** fixed (2026-12-02)
**Found:** 2026-12-02 (writing Corollary 3)
**Location:** C-004
**Severity:** low
**Description.** Starting the statement at n = 4 hid the fact that n = 3 is also an exception (min 6, not 5).
**Reproduction.** S(3) = {6}.
**Notes.** Fixed by stating the result for all n ≥ 1 with both exceptions.

### BUG-003: Wrong description of arXiv 1003.2081
**Status:** fixed (2026-12-02)
**Found:** 2026-12-02 (literature check)
**Location:** ROADMAP.md literature notes
**Severity:** medium
**Description.** The paper was described as the free commutative structure on one generator, with S(n) as an image of it. Its defining law is the medial law and its operation is not commutative; ⊕ fails that law.
**Reproduction.** (1 ⊕ 1) ⊕ (2 ⊕ 2) = 11 but (1 ⊕ 2) ⊕ (1 ⊕ 2) = 8.
**Notes.** The description came from a search snippet before the paper was read. AV-005.

### BUG-004: False claim of an independent cross-check
**Status:** fixed (2026-12-02)
**Found:** 2026-12-02 (adversarial review, issue 7)
**Location:** THEOREMS.md, "Not yet done"
**Severity:** medium
**Description.** The document said the base cases had been cross-checked "with separate code". The cross-check used `taxed.evaluate`, which calls the same carry routine.
**Reproduction.** Read `taxed.py`: `evaluate` calls `tadd`.
**Notes.** The independent check is now `review/`. AV-002, AV-003.

### BUG-005: Witness count misquoted
**Status:** fixed (2026-12-02)
**Found:** 2026-12-02
**Location:** ROADMAP.md, tool and data notes
**Severity:** low
**Description.** "56,000 or so values" was written before counting; the file has 57,561.
**Reproduction.** `wc -l witnesses.csv` gives 57,562 including the header.

### BUG-006: Wrong range in a final check
**Status:** fixed (2026-12-02)
**Found:** 2026-12-02 (adversarial review, issue 10)
**Location:** check_window.py, last lines
**Severity:** low
**Description.** The "unreachable below 17" check united S(1) to S(9) where the proof uses S(1) to S(8). Harmless, since S(9) has no value below 17.
**Reproduction.** Read the last lines of the script as first delivered.

## Won't Fix

None.

## Deferred

None.
