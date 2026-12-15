# Spec

Authoritative definitions, notation and file formats. Proofs live in THEOREMS.md, which restates the definitions it needs so that it can be read alone (D-008). If the two ever disagree, this file is right.

## 1. The operation

For positive integers a and b:

    a ⊕ b = a + b + c(a, b)

where c(a, b) is the number of columns that produce a carry when a and b are added in binary by the usual column method. A column carries when its two digits plus any carry in sum to 2 or more.

Equivalent forms:

- c(a, b) = s(a) + s(b) − s(a + b), where s(x) is the number of 1 bits in x.
- c(a, b) is the exponent of 2 in the binomial coefficient C(a + b, a) (Kummer's theorem).

Zero: c(a, 0) = 0, so a ⊕ 0 = a. Zero is not used as a generator.

Not defined: negative numbers, and numbers whose binary expansion does not terminate (see ROADMAP Phase 4).

## 2. Notation

| Symbol | Meaning |
|---|---|
| ⊕ | taxed addition, base 2 unless a base is given |
| ⊕_p | taxed addition counting carries in base p (`--base p`, F-007) |
| c(a, b) | the tax: number of carries |
| s(x) | number of 1 bits in x |
| τ(x) | number of trailing 1 bits in x |
| S(n) | set of values of all bracketings of n ones; S(1) = {1} |
| M(n) | max S(n), the dearest total |
| W(n) | the window {2n − 1, …, 2n + 5} |
| chain | the left-leaning bracketing: chain(1) = 1, chain(n + 1) = chain(n) ⊕ 1 = chain(n) + 1 + τ(chain(n)) |
| hole | an integer strictly between min S(n) and max S(n) that is not in S(n) |
| reachable | in S(n) for some n |
| taxed complexity of m | the least n with m in S(n) |
| ledger tax | total carries when the tax is not added to the value; equals n − s(n) for n ones, for every bracketing |
| associative spectrum | number of distinct functions given by the bracketings of x1 … xn |

Bracketing strings: `1` is a leaf, `(XY)` is X ⊕ Y. Example: `((11)(11))` is (1 ⊕ 1) ⊕ (1 ⊕ 1) = 8.

## 3. Recursive definition of S(n)

v is in S(n), for n ≥ 2, exactly when v = a ⊕ b for some a in S(i) and b in S(n − i) with 1 ≤ i ≤ n − 1. By commutativity it is enough to take i ≤ n/2.

## 4. File formats

All data files live in `data/`.

`results.csv`, one row per n:

| Column | Meaning |
|---|---|
| n | number of ones |
| size | number of elements of S(n) |
| min, max | least and greatest element |
| chain | chain(n) |
| holes | space-separated holes, empty if none |

`witnesses.csv`, one row per (n, value) with n ≥ 2:

| Column | Meaning |
|---|---|
| n, value | value is in S(n) |
| i | size of the left block |
| a, b | a in S(i), b in S(n − i), a ⊕ b = value |

A full bracketing is recovered by following witnesses recursively; `taxed.py show n value` does this.

## 5. Variants (none implemented)

| Variant | Definition | Status |
|---|---|---|
| Base p | count carries in base p | implemented, F-007; results in C-047 to C-050 |
| Tax rate | carries per binary digit, for real numbers | proposed, D-007 |
| Proportional tax | a carry out of a column costs a fixed fraction of that column's value | proposed, D-007 |
| Negatives | three candidates in ROADMAP Phase 4 | undecided |
