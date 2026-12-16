/-
The definitions of taxed arithmetic, in any base b (SPEC.md sections 1 to 3).

Lean checks proofs, not definitions: this file is the part a reader has to check by eye.
-/
namespace Taxed

/-- The number of columns that carry when `a` and `c` are added in base `b` by the usual
column method, with `k` (0 or 1) carried into the units column. A column carries when its
two digits plus the carry in reach `b`. (A base below 2 makes no sense and gives 0.) -/
def carriesFrom (b a c k : Nat) : Nat :=
  if _h : b < 2 ∨ (a = 0 ∧ c = 0) then 0
  else
    let out := if b ≤ a % b + c % b + k then 1 else 0
    out + carriesFrom b (a / b) (c / b) out
termination_by a + c
decreasing_by
  have hb : 1 < b := by omega
  have ha : a / b ≤ a := Nat.div_le_self a b
  have hc : c / b ≤ c := Nat.div_le_self c b
  rcases Nat.eq_zero_or_pos a with h0 | h0
  · have : c / b < c := Nat.div_lt_self (by omega) hb
    omega
  · have : a / b < a := Nat.div_lt_self h0 hb
    omega

/-- The tax: the number of carries when `a` and `c` are added in base `b`. -/
def carries (b a c : Nat) : Nat := carriesFrom b a c 0

/-- Taxed addition in base `b`: the sum plus the number of carries. -/
def add (b a c : Nat) : Nat := a + c + carries b a c

/-- `Total b n v` says that `v` is in S_b(n): some bracketing of `n` ones has the value `v`
under taxed addition in base `b`. A bracketing is a single 1, or two bracketings added. -/
inductive Total (b : Nat) : Nat → Nat → Prop
  | one : Total b 1 1
  | add {i j x y : Nat} : Total b i x → Total b j y → Total b (i + j) (add b x y)

/-- `x - ⌊x/b⌋`, the number of integers from 1 to `x` not divisible by `b`
(`phi_zero` and `phi_succ` prove that it counts them). -/
def phi (b x : Nat) : Nat := x - x / b

/-- `n + ⌊(n-1)/(b-1)⌋`, the `n`-th positive integer not divisible by `b`
(`not_dvd_g` and `phi_g` prove that it is). -/
def g (b n : Nat) : Nat := n + (n - 1) / (b - 1)

-- Small cases, to compare with hand calculation: 1+1 = 3, 3+1 = 6, 3+3 = 8 in base 2;
-- 99 + 1 carries twice in base ten, 5 + 5 once, 12 + 16 twice in base 3.
example : add 2 1 1 = 3 := by simp [add, carries, carriesFrom]
example : add 2 3 1 = 6 := by simp [add, carries, carriesFrom]
example : add 2 3 3 = 8 := by simp [add, carries, carriesFrom]
example : add 10 99 1 = 102 := by simp [add, carries, carriesFrom]
example : add 10 5 5 = 11 := by simp [add, carries, carriesFrom]
example : add 3 12 16 = 30 := by simp [add, carries, carriesFrom]

end Taxed
