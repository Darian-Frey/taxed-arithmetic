# Lean proofs

Machine-checked versions of some of the proofs in [THEOREMS.md](../THEOREMS.md), in the [Lean](https://lean-lang.org) proof assistant (version 4.37.0, no Mathlib). They hold for every base b ≥ 2.

| THEOREMS.md | Lean name |
|---|---|
| Lemma 15.1, φ(a ⊕ c) ≥ φ(a) + φ(c) | `Taxed.phi_add_le` |
| Proposition 15(a), every total of n ones is at least n + ⌊(n − 1)/(b − 1)⌋ | `Taxed.lower_bound` |
| Theorem 1, every total of n ones is at least 2n − 1 in base 2 | `Taxed.lower_bound_two` |

**What this shows.** Lean checks every step, so a reader need not follow the proofs. The reader does have to check that the definitions in [Taxed/Defs.lean](Taxed/Defs.lean) say what SPEC.md says, and that the statements of the theorems in [Taxed/LowerBound.lean](Taxed/LowerBound.lean) say what the table says.

**What it does not show.** That the bounds are reached (the rest of Proposition 15, and Theorem 2), that anything not in the table is right, or that any of it is new.

To check: install Lean with [elan](https://github.com/leanprover/elan), then run `lake build` here, or `python3 tools/lean_check.py` from the top folder. The second also compares the definition of ⊕ with `tools/taxed.py` and confirms that three false statements are rejected.
