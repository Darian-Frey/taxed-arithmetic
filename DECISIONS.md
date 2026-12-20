# Decisions

Append-only log of significant design decisions.
Each entry: D-NNN, with Decided and Recorded dates (ISO 8601), status, context, alternatives, decision, consequences, and reversal conditions.
Status vocabulary: Proposed | Accepted | Superseded by D-NNN | Deprecated.

Entries D-001 to D-008 are retroactive: decided in conversation between 2026-11-30 and 2026-12-02, recorded when the scaffold documents were written. Unless stated, Authors is Shane Hartley with Claude.

### D-001 Flat tax of 1 per binary carry, added to the value
**Decided:** 2026-11-30
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** C-001, SPEC.md §1, D-007

**Context.** The project began as "ordinary addition with a tax on carries". The form of the tax had to be fixed.

**Options.**
- **A. Tax kept in a separate ledger.** Rejected: by the generalised Kummer rule the total is the same for every bracketing, so nothing interesting happens.
- **B. Tax of 1 per carry added to the value.** Chosen. The tax changes later carries, which makes the operation non-associative.
- **C. Tax proportional to the column's value.** Not considered at the time; now a sibling system (D-007).

**Decision.** Option B, counting carries in base 2.

**Consequences.**
- "The sum of n ones" is a set, S(n).
- The operation does not extend to numbers with non-terminating binary expansions.

**Reversal conditions.** None for the core system: changing the rule defines a different system with its own claims. Revisit only if prior art (C-018) shows a standard variant that should be adopted.

### D-002 Sums of ones as the central object
**Decided:** 2026-11-30
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** C-004, C-005, ROADMAP Phase 3

**Context.** A non-associative operation needs a canonical family of expressions to study.

**Options.**
- **A. Bracketings of n ones.** Chosen: one generator, one parameter, and it is the direct analogue of the integers.
- **B. Bracketings of arbitrary inputs.** Deferred to Phase 3 (associative spectrum, other generators).

**Decision.** Option A.

**Consequences.**
- Results are about S(n); general inputs are covered only by C-017, C-019 to C-021.

**Reversal conditions.** Revisit if S(n) turns out to be fully determined by a short formula, leaving nothing to study.

### D-003 Descriptive project name
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted
**Authors:** Shane Hartley

**Context.** The repository needed a name. The author's other projects use names from classical mythology.

**Options.**
- **A. A mythological name (Obol, Vectigal, Telos, Phoros).** Rejected by the author in favour of something descriptive.
- **B. `taxed-arithmetic`.** Chosen: already used in every document, and wide enough to cover multiplication, other bases and variants.
- **C. `carry-tax-arithmetic` or `carry-tax`.** More precise, but fits less well if proportional tax becomes a main strand.

**Decision.** Option B.

**Consequences.**
- An exception to the author's usual naming convention.

**Reversal conditions.** Rename if prior art (C-018) supplies an established name.

### D-004 Novelty check before proof work
**Decided:** 2026-11-30
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** C-011, C-018, AV-005

**Context.** The operation is simple enough that it might already exist.

**Options.**
- **A. Prove first, check later.** Rejected: risks redoing known work under a private name.
- **B. OEIS and literature check first.** Chosen.

**Decision.** Option B. In practice the OEIS check preceded the proofs and the literature check followed them by a few hours.

**Consequences.**
- Novelty is recorded as claims with their own falsification conditions, not assumed.

**Reversal conditions.** None; superseded only if prior art is found, in which case see C-018.

### D-005 Base cases 9 ≤ n ≤ 64 for Theorem 2
**Decided:** 2026-12-02
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** C-012, IMP-006, AV-003

**Context.** The induction in Theorem 2 needs base cases verified by computation.

**Options.**
- **A. 9 ≤ n ≤ 64.** Chosen: makes every bound in the four cases comfortable (L ≥ 7).
- **B. 9 ≤ n ≤ 27.** The reviewer observed the constructions already work from n = 28. Smaller, but every bound would need re-deriving at its edge.

**Decision.** Option A.

**Consequences.**
- 56 base cases rest on computation; they are confirmed by two independent implementations.

**Reversal conditions.** Revisit if a fully hand-checkable proof is wanted, for example for publication.

### D-006 Variations locked until one theorem is proved
**Decided:** 2026-11-30
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** ROADMAP Phases 1 and 4

**Context.** Other bases, tax rates and taxed multiplication are tempting and multiply faster than results.

**Options.**
- **A. Explore variations freely.** Rejected: nothing to compare them against.
- **B. Phase 4 waits for the Phase 1 exit.** Chosen.

**Decision.** Option B. The Phase 1 exit was met on 2026-12-02, so Phase 4 is now permitted; Phase 2 still has priority.

**Consequences.**
- Variations are compared against C-004, C-005 and C-012.

**Reversal conditions.** Already satisfied; kept for the record.

### D-007 Real numbers handled by sibling systems
**Decided:** 2026-12-02
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** D-001, F-013, F-014, AV-009, SPEC.md §5

**Context.** The author asked whether the system could handle all fractions and irrational numbers.

**Options.**
- **A. Extend the flat tax.** Impossible in a natural way: 1/3 ⊕ 1/3 carries in infinitely many columns.
- **B. Leave them out.** Rejected: there are two honest ways in.
- **C. Treat tax rate and proportional tax as separate systems alongside the integer one.** Chosen.

**Decision.** Option C. Neither is an upgrade of the core; proportional tax differs from the flat tax even on integers.

**Consequences.**
- No theorem carries over to either sibling.
- A convention is needed for numbers with two binary expansions.

**Reversal conditions.** Revisit if a natural finite value for the flat tax on non-terminating expansions is found.

### D-008 THEOREMS.md as a project-specific document
**Decided:** 2026-12-02
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** SPEC.md, CLAIMS.md

**Context.** The documentation standard has no document type for proofs.

**Options.**
- **A. Put proofs inside CLAIMS.md entries.** Rejected: entries would become unreadably long.
- **B. Put proofs in SPEC.md.** Rejected: SPEC is for definitions and formats.
- **C. A separate THEOREMS.md, cited from CLAIMS.md.** Chosen. The name does not collide with a reserved name.

**Decision.** Option C. THEOREMS.md restates the definitions it needs so it can be read alone; SPEC.md is authoritative if they differ.

**Consequences.**
- A small, deliberate duplication of definitions.

**Reversal conditions.** Revisit if the duplication drifts, or if proofs move to a typeset paper.

### D-009 Documents not created
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted

**Context.** The standard asks that omissions be deliberate.

**Options.**
- **A. Create every Tier 2 and Tier 3 document.** Rejected: maintenance cost without present friction.
- **B. Create those with current content; record the rest here.** Chosen.

**Decision.** Not created, with reasons:
- `BUILD.md`: nothing to build; the two requirements are in README.md.
- `ARCHITECTURE.md`: three independent scripts and a review directory; README.md's structure section covers it.
- `TESTING.md`, `BENCHMARKS.md`, `VOCABULARY.md`, `SECURITY.md`, `CONTRIBUTING.md`: no trigger yet.
- `CITATION.cff`: add when there is something citable, such as a preprint or an OEIS entry.

No Tier 1 document is exempted.

**Consequences.**
- README.md carries the build and structure information.

**Reversal conditions.** Add `ARCHITECTURE.md` when F-007 or a compiled core adds real structure; `TESTING.md` when F-010 lands; `CITATION.cff` on first publication.

### D-010 Claims register moved from ROADMAP.md to CLAIMS.md
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** CLAIMS.md, ROADMAP.md

**Context.** Claims C-001 to C-024 were first kept as tables inside ROADMAP.md. The standard gives claims their own document, with falsification conditions.

**Options.**
- **A. Keep both.** Rejected: two sources of truth.
- **B. Move to CLAIMS.md, keep the IDs, leave a pointer in ROADMAP.md.** Chosen.

**Decision.** Option B. The earlier labels "Active" and "Superseded" map to Proposed and Refuted. Claims that were proved or exhaustively computed are Supported.

**Consequences.**
- C-017 was split: the n ≤ 9 result stays as C-017 and the general conjecture is new claim C-025.

**Reversal conditions.** None expected.

### D-011 Licence
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted
**Authors:** Claude (proposal); Shane Hartley (decision)

**Context.** The standard asks for a licence before the first public commit. The repository holds code, mathematical text and data.

**Options.**
- **A. MIT for code, CC BY 4.0 for documents and data.** Proposed: permissive, and attribution is what matters for mathematics.
- **B. One licence for everything (MIT, or CC BY 4.0).** Simpler, but each fits one kind of content badly.
- **C. GPL for code.** Keeps derivatives open; more restrictive than the project seems to need.
- **D. No licence yet.** Others then have no right to reuse anything.

**Decision.** Option A, accepted by the author on 2026-12-03. The MIT licence was already in the first public commit (d15ff37) as a placeholder; this confirms it.

**Consequences.**
- `LICENSE` holds the MIT text, unchanged so that GitHub recognises it. It covers the code, including `review/`.
- `LICENSE-DOCS.md` states CC BY 4.0 for the Markdown documents and the data files, with a link to the full legal text.
- README.md gives the split.
- New code files fall under MIT and new documents or data under CC BY 4.0 unless a later decision says otherwise.

**Reversal conditions.** A publisher or the OEIS requires different terms. Material already released stays available under the licences it was released with.

### D-012 Witness file regenerated, not committed
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted
**Authors:** Shane Hartley
**Related:** F-003, AV-007, IMP-004, C-003

**Context.** Extending the data to n = 1,000 grew `witnesses.csv` from about 1 MB to 12 MB (657,033 rows). Every regeneration would add another full copy to the git history.

**Options.**
- **A. Commit it.** Rejected: the history grows by megabytes with each run, and the file is a deterministic output of `taxed.py`.
- **B. Ignore it in git and regenerate it when needed.** Chosen. `python3 taxed.py 1000` recreates it in about 11 minutes.

**Decision.** Option B. `witnesses.csv` is listed in `.gitignore` and was removed from tracking; `results.csv` stays committed.

**Consequences.**
- The first commit (d15ff37) still holds the n ≤ 300 version of `witnesses.csv` in history.
- Anyone checking C-003 or printing bracketings must run `taxed.py` first.

**Reversal conditions.** Revisit if witnesses are needed by someone who cannot run the code, for example alongside a publication; a compressed copy attached to a release would then do.

### D-013 Fast core in Rust, with a value-by-value search
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted
**Authors:** Shane Hartley (choice of route); Claude (proposal and code)
**Related:** IMP-007, F-016, AV-002

**Context.** `taxed.py` took 11.4 minutes for n = 1,000 and grows as n^4, which blocks Phase 2 beyond about n = 2,000. The machine has an 8-core Intel i7-11850H, an NVIDIA T1200 with 4 GB, gcc and Rust.

**Options.**
- **A. numba.** Keeps Python; perhaps 20 times faster; the algorithm unchanged.
- **B. GPU (CUDA).** Suits all-pairs brute force, but needs the CUDA toolkit installed, and the chain cannot use it because each step depends on the last.
- **C. Rust, with a better algorithm.** Chosen.

**Decision.** Option C. All pairs are not needed: a value in the bulk of S(n) needs only one witness, and because the tax on a ⊕ b is at most the bit length of the larger number, each candidate b lies in a window of that width. The search is exhaustive for every value it rejects, so the result is exact with no assumption about the shape of S(n). Brute force is kept as `--brute` to check it.

**Consequences.**
- n = 1,000 in 0.2 s and n = 8,000 in about 30 s; the GPU is not needed for now.
- A second implementation to maintain, checked byte for byte against `taxed.py`.

**Reversal conditions.** Revisit the GPU if a question needs brute force at a scale the CPU cannot reach.

### D-014 Phase 2 goal: the value of λ, not the proof of 10/3
**Decided:** 2026-12-03
**Recorded:** 2026-12-03
**Status:** Accepted
**Related:** C-014, C-031, C-032, ROADMAP Phase 2

**Context.** Phase 2 aimed to prove that M(n)/n tends to 10/3 (C-014). The n = 30,000 run and Proposition 5 showed the limit exists and is above 10/3.

**Options.**
- **A. Keep 10/3 as the target, as a close approximation.** Rejected: it is false, and Proposition 5 makes every better bracketing found a permanent improvement on the bound.
- **B. Make the value of λ the target.** Chosen: prove λ finite, then bound it from above and below.

**Decision.** Option B. C-014 refuted; C-031 and C-032 replace it. C-015 and C-030, which depended on it, refuted and replaced by C-033 and C-034.

**Consequences.**
- Lower bounds on λ are now cheap and rigorous: any explicit bracketing gives one. Upper bounds are the open side.
- The "dearest trees" question becomes: which bracketing shapes have the best ratio?

**Reversal conditions.** None; the refutation is a proof.

### D-015 C-026 refuted; the chain constants are exact but not 86/255
**Decided:** 2026-12-12
**Recorded:** 2026-12-12
**Status:** Accepted
**Related:** C-024, C-026, C-040, ROADMAP Phase 3, AV-001

**Context.** ROADMAP's first next action was to prove C-026 (chain density exactly 86/255, odd terms 7x/30), expected to follow from a cycle in the last 8 binary digits. The chain turned out to be self-similar instead, and its exact densities differ from both values (Proposition 11, refereed in the seventh review).

**Options.**
- **A. Keep 86/255 as "the" constant, as an approximation.** Rejected: it is false, and the error grows in proportion to x.
- **B. Refute C-026 and state the true constants.** Chosen.

**Decision.** Option B. C-026 refuted; C-040 states the densities to more than 100 places; C-024 (the limits exist) becomes Supported. "Explain the chain constants" in ROADMAP Phase 3 is done, with a new open question: is D rational, and why is D = 86/255 + 1/(2^32 − 1) + (about 2⁻¹²⁸)?

**Consequences.**
- AV-001 gains its strongest example: nine matching decimal places were not evidence of exactness.
- Exact-looking constants from data elsewhere in the project (for example λ ≈ 3.3353) should be treated with the same caution.

**Reversal conditions.** None; the refutation is a proof.

### D-016 Start Phase 4 before Phase 2 is finished, prime bases first
**Decided:** 2026-12-15
**Recorded:** 2026-12-15
**Status:** Accepted
**Related:** ROADMAP Phases 2 and 4, F-007, IMP-001, C-010

**Context.** Phase 2's main question is answered as far as current methods reach (3.3352798 ≤ λ < 3.33914). Its other questions are open and hard, and narrowing λ needs a new idea. CLAUDE.md required asking before starting Phase 4 ahead of Phase 2; the author agreed on 2026-12-15.

**Options.**
- **A. Finish Phase 2 first.** Rejected: there is no known route to the remaining questions, so this could stall the project.
- **B. Finish the rest of Phase 3 first.** Not chosen: much of it is quick to compute but may show little.
- **C. Start Phase 4 with the tax in prime bases 3, 5 and 7.** Chosen: every base-2 result gives a question to ask, and the link to Kummer's theorem survives in prime bases.

**Decision.** Option C. Phase 2 stays open, not abandoned.

**Consequences.**
- ⊕ without a subscript still means base 2 everywhere; other bases are written ⊕_p. The definition in SPEC.md is unchanged.
- Other Phase 4 variations still need asking about first.

**Reversal conditions.** A new idea for λ or C-045, or base-p results that turn out to repeat base 2 with nothing new.

### D-017 The calculator is a static web site in `docs/`, for readers of the note
**Decided:** 2026-12-20
**Recorded:** 2026-12-20
**Status:** Accepted
**Related:** F-012, F-023, ROADMAP Phase 5, AV-002, AV-012

**Context.** ROADMAP Phase 5 has listed a calculator since 2026-12-02, with the platform undecided. The author chose its readers (readers of the note) and its form (a GitHub page) on 2026-12-20, and then asked for a front page in the layout of an example page, with a cassette-futurism theme.

**Options.**
- **A. A command-line tool.** Rejected: readers of the note would have to install Python.
- **B. A desktop or phone app.** Rejected: hard to share, and more to maintain.
- **C. A static site served by GitHub Pages from `docs/` on main.** Chosen: one link, nothing to install, no server.

**Decision.** Option C. A front page (`docs/index.html`: what the operation is, what is proved, questions) and the calculator (`docs/calculator.html`). Rules:
- No external libraries, fonts or tracking, and no build step. Everything is calculated in the browser, by `docs/core.js`.
- S(n) is built live up to n = 150 in base 2, 300 in base 3 and 400 in higher bases. In base 2, up to n = 30,000, the page reads `docs/sets-base2.txt`, made from `data/results.csv` by `tools/calculator_data.py`, and shows no bracketing there.
- The unreachable numbers are shown as the theorems they are, not as search results.
- `tools/calculator_check.py`, in the quick tier, runs `core.js` under Node against `taxed.py` and `results.csv`, including the same bracketing as `taxed.py show`. The pages are in `tools/check_bounds.py` (AV-012).

**Consequences.**
- The front page states results, so it must be kept in step with THEOREMS.md and the note, as the README is.
- If `results.csv` changes, rerun `tools/calculator_data.py`; the checker fails until then.
- Switching on GitHub Pages makes the site public and was a separate step, approved by the author; done 2026-12-20, at https://darian-frey.github.io/taxed-arithmetic/. Linking it from the note was another, done the same day (end of Section 8).

**Reversal conditions.** GitHub Pages becoming unsuitable (the files work from any static host), or the live computation proving too slow on readers' machines (lower the limits).
