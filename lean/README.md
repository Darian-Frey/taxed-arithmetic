# Lean proofs

Machine-checked versions of some of the proofs in [THEOREMS.md](../THEOREMS.md), in the [Lean](https://lean-lang.org) proof assistant (version 4.37.0, no Mathlib). All of Proposition 15 is here.

| THEOREMS.md | Lean name |
|---|---|
| Lemma 15.1, φ(a ⊕ c) ≥ φ(a) + φ(c) (b ≥ 2) | `Taxed.phi_add_le` |
| Proposition 15(a), every total of n ones is at least n + ⌊(n − 1)/(b − 1)⌋ (b ≥ 2) | `Taxed.lower_bound` |
| Lemma 15.2, every number not divisible by b is tight, unless b² < x < b² + b (b ≥ 3) | `Taxed.tight_of_not_dvd` |
| Proposition 15(b), the minimum (b ≥ 3) | `Taxed.minimum` |
| Proposition 15(c), one total for n < b² − 1, two for n = b² − 1 (b ≥ 3) | `Taxed.one_total`, `Taxed.two_totals` |
| Proposition 15(d), the numbers never reached (b ≥ 3) | `Taxed.unreached` |
| Theorem 1, every total of n ones is at least 2n − 1 in base 2 | `Taxed.lower_bound_two` |

**What this shows.** Lean checks every step, so a reader need not follow the proofs. The reader does have to check that the definitions in [Taxed/Defs.lean](Taxed/Defs.lean) say what SPEC.md says, and that the statements of the theorems in [Taxed/LowerBound.lean](Taxed/LowerBound.lean), [Taxed/Tight.lean](Taxed/Tight.lean) and [Taxed/EveryBase.lean](Taxed/EveryBase.lean) say what the table says. [Taxed/Carries.lean](Taxed/Carries.lean) holds tools only.

**What it does not show.** That anything not in the table is right (Theorem 2, on base 2, for example), or that any of it is new.

To check: install Lean with [elan](https://github.com/leanprover/elan), then run `lake build` here, or `python3 tools/lean_check.py` from the top folder. The second also compares the definition of ⊕ with `tools/taxed.py` and confirms that false versions of the statements are rejected.
