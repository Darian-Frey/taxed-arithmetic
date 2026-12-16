/-
How carries behave when the last digit is split off, and when phi adds exactly.
Tools for Proposition 15(b) to (d).
-/
import Taxed.LowerBound

namespace Taxed

variable {b : Nat}

/-! ### Carries, one column at a time -/

theorem cf_zero_zero (k : Nat) : carriesFrom b 0 0 k = 0 := by
  rw [carriesFrom]; simp

theorem digits_div (hu : u < b) (A : Nat) : (b * A + u) / b = A := by
  rw [Nat.mul_add_div (by omega), Nat.div_eq_of_lt hu, Nat.add_zero]

theorem digits_mod (hu : u < b) (A : Nat) : (b * A + u) % b = u := by
  rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hu]

/-- The last column carries: one carry, and 1 goes into the next column. -/
theorem cf_carry (hb : 2 ≤ b) {a c A C u w k n : Nat} (ha : a = b * A + u) (hc : c = b * C + w)
    (hu : u < b) (hw : w < b) (hk : k ≤ 1) (h : b ≤ u + w + k)
    (hr : carriesFrom b A C 1 = n) : carriesFrom b a c k = 1 + n := by
  subst ha hc hr
  have h0 : ¬ (b < 2 ∨ (b * A + u = 0 ∧ b * C + w = 0)) := by omega
  rw [carriesFrom, dite_eq_right h0]
  simp only [digits_div hu, digits_div hw, digits_mod hu, digits_mod hw, ite_eq_left h]

/-- The last column does not carry: go on with nothing carried in. -/
theorem cf_none (hb : 2 ≤ b) {a c A C u w k n : Nat} (ha : a = b * A + u) (hc : c = b * C + w)
    (h : u + w + k < b) (hr : carriesFrom b A C 0 = n) : carriesFrom b a c k = n := by
  subst ha hc hr
  have hu : u < b := by omega
  have hw : w < b := by omega
  by_cases h0 : b * A + u = 0 ∧ b * C + w = 0
  · have hA : A = 0 := by
      rcases Nat.mul_eq_zero.mp (show b * A = 0 by omega) with h1 | h1 <;> omega
    have hC : C = 0 := by
      rcases Nat.mul_eq_zero.mp (show b * C = 0 by omega) with h1 | h1 <;> omega
    rw [h0.1, h0.2, hA, hC, cf_zero_zero, cf_zero_zero]
  · have h0 : ¬ (b < 2 ∨ (b * A + u = 0 ∧ b * C + w = 0)) := by omega
    rw [carriesFrom, dite_eq_right h0]
    simp only [digits_div hu, digits_div hw, digits_mod hu, digits_mod hw,
      ite_eq_right (show ¬ b ≤ u + w + k by omega), Nat.zero_add]

theorem cf_zero_right (hb : 2 ≤ b) (A : Nat) : carriesFrom b A 0 0 = 0 := by
  induction A using Nat.strongRecOn with
  | ind A ih =>
    rcases Nat.eq_zero_or_pos A with rfl | hA
    · exact cf_zero_zero 0
    · exact cf_none hb (Nat.div_add_mod A b).symm (show 0 = b * 0 + 0 by simp)
        (by have := Nat.mod_lt A (show b > 0 by omega); omega)
        (ih _ (Nat.div_lt_self hA hb))

/-- A carry into a last digit below b - 1 stops there. -/
theorem cf_absorb (hb : 2 ≤ b) {A : Nat} (h : A % b + 1 < b) : carriesFrom b A 0 1 = 0 :=
  cf_none hb (Nat.div_add_mod A b).symm (show 0 = b * 0 + 0 by simp) (by omega)
    (cf_zero_right hb _)

theorem cf_comm (hb : 2 ≤ b) (a c : Nat) :
    ∀ k, k ≤ 1 → carriesFrom b a c k = carriesFrom b c a k := by
  induction h : a + c using Nat.strongRecOn generalizing a c with
  | ind s ih =>
    intro k hk
    by_cases h0 : a = 0 ∧ c = 0
    · rw [h0.1, h0.2]
    · have ha := (Nat.div_add_mod a b).symm
      have hc := (Nat.div_add_mod c b).symm
      have hlt : a / b + c / b < s := by
        have h1 := Nat.div_le_self a b
        have h2 := Nat.div_le_self c b
        rcases Nat.eq_zero_or_pos a with h3 | h3
        · have := Nat.div_lt_self (show 0 < c by omega) hb; omega
        · have := Nat.div_lt_self h3 hb; omega
      have hu := Nat.mod_lt a (show b > 0 by omega)
      have hw := Nat.mod_lt c (show b > 0 by omega)
      have ih := ih _ hlt (a / b) (c / b) rfl
      by_cases h1 : b ≤ a % b + c % b + k
      · rw [cf_carry hb ha hc hu hw hk h1 rfl, cf_carry hb hc ha hw hu hk (by omega) rfl,
          ih 1 (Nat.le_refl 1)]
      · rw [cf_none hb ha hc (by omega) rfl, cf_none hb hc ha (by omega) rfl, ih 0 (by omega)]

theorem add_comm (hb : 2 ≤ b) (a c : Nat) : add b a c = add b c a := by
  unfold add carries
  rw [cf_comm hb a c 0 (by omega)]; omega

/-- Two one-digit numbers and a carry in. -/
theorem cf_digit (hb : 2 ≤ b) {a c k : Nat} (ha : a < b) (hc : c < b) (hk : k ≤ 1) :
    carriesFrom b a c k = if b ≤ a + c + k then 1 else 0 := by
  have h1 : a = b * 0 + a := by simp
  have h2 : c = b * 0 + c := by simp
  split
  · exact cf_carry hb h1 h2 ha hc hk (by assumption) (cf_zero_zero 1)
  · exact cf_none hb h1 h2 (by omega) (cf_zero_zero 0)

/-! ### phi and g once more -/

theorem phi_digits (hu : u < b) (A : Nat) : phi b (b * A + u) + A = b * A + u := by
  have h := Nat.div_le_self (b * A + u) b
  unfold phi
  rw [digits_div hu] at *
  omega

theorem not_dvd_digits (h1 : 1 ≤ u) (hu : u < b) (A : Nat) : ¬ b ∣ b * A + u := by
  rw [Nat.dvd_iff_mod_eq_zero, digits_mod hu]; omega

/-- A number not divisible by `b` is the `g` of its own `phi`. -/
theorem g_phi (hb : 2 ≤ b) {x : Nat} (h : ¬ b ∣ x) : g b (phi b x) = x := by
  have hx : 1 ≤ x := by
    rcases Nat.eq_zero_or_pos x with rfl | h1
    · simp at h
    · exact h1
  obtain ⟨y, rfl⟩ : ∃ y, x = y + 1 := ⟨x - 1, by omega⟩
  have h1 := phi_succ (b := b) y
  rw [ite_eq_right h] at h1
  have h2 := g_le_of_le_phi hb (show 1 ≤ phi b (y + 1) by omega) (Nat.le_refl _)
  have h3 := phi_g hb (show 1 ≤ phi b (y + 1) by omega)
  rcases Nat.lt_or_ge (g b (phi b (y + 1))) (y + 1) with h4 | h4
  · have h5 := phi_mono (b := b) (show g b (phi b (y + 1)) ≤ y by omega)
    omega
  · omega

theorem g_mono {m n : Nat} (h : m ≤ n) : g b m ≤ g b n := by
  have := Nat.div_le_div_right (c := b - 1) (show m - 1 ≤ n - 1 by omega)
  unfold g; omega

/-! ### Tight numbers: the four situations T0 to T3 -/

/-- `x` is tight if it is a total of `phi b x` ones, the most its size allows. -/
def Tight (b x : Nat) : Prop := Total b (phi b x) x

theorem tight_add {a c x : Nat} (ha : Tight b a) (hc : Tight b c) (hx : add b a c = x)
    (hp : phi b x = phi b a + phi b c) : Tight b x := by
  have h := Total.add ha hc
  rw [hx, ← hp] at h
  exact h

/-- T0: nothing carries. -/
theorem tight0 (hb : 2 ≤ b) {a c : Nat} (ha : Tight b a) (hc : Tight b c)
    (h : carries b a c = 0) : Tight b (a + c) := by
  refine tight_add ha hc (by unfold add; omega) (phi_add_of_no_units_carry hb ?_)
  rcases Nat.lt_or_ge (a % b + c % b) b with h1 | h1
  · exact h1
  · have := one_le_carries hb h1; omega

/-- T1: the units carry and nothing else does. -/
theorem tight1 (hb : 2 ≤ b) {a c : Nat} (ha : Tight b a) (hc : Tight b c)
    (hu : b ≤ a % b + c % b) (h : carries b a c = 1) : Tight b (a + c + 1) :=
  tight_add ha hc (by unfold add; omega) (phi_add_of_units_carry hb hu)

/-- T2: the units and one other column carry, and the total is divisible by `b`. -/
theorem tight2 (hb : 2 ≤ b) {a c : Nat} (ha : Tight b a) (hc : Tight b c)
    (hu : b ≤ a % b + c % b) (h : carries b a c = 2) (hd : b ∣ a + c + 2) :
    Tight b (a + c + 2) := by
  refine tight_add ha hc (by unfold add; omega) ?_
  have h1 := phi_succ (b := b) (a + c + 1)
  rw [ite_eq_left hd] at h1
  exact h1.trans (phi_add_of_units_carry hb hu)

/-- T3: one column carries, not the units, and the total is divisible by `b`. -/
theorem tight3 (hb : 2 ≤ b) {a c : Nat} (ha : Tight b a) (hc : Tight b c)
    (hu : a % b + c % b < b) (h : carries b a c = 1) (hd : b ∣ a + c + 1) :
    Tight b (a + c + 1) := by
  refine tight_add ha hc (by unfold add; omega) ?_
  have h1 := phi_succ (b := b) (a + c)
  rw [ite_eq_left hd] at h1
  exact h1.trans (phi_add_of_no_units_carry hb hu)

end Taxed
