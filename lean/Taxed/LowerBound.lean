/-
Lemma 15.1 and Proposition 15(a) of THEOREMS.md, for every base b ≥ 2, and Theorem 1 (b = 2).
In the note: Lemma 1 and Theorem 2.
-/
import Taxed.Defs

namespace Taxed

variable {b : Nat}

/-! ### What phi and g are -/

theorem phi_zero : phi b 0 = 0 := by simp [phi]

/-- Passing from `x` to `x + 1` adds 1 to `phi` unless `b` divides `x + 1`. So `phi b x`
counts the integers from 1 to `x` that `b` does not divide. -/
theorem phi_succ (x : Nat) :
    phi b (x + 1) = phi b x + if b ∣ x + 1 then 0 else 1 := by
  have h : (x + 1) / b = x / b + if b ∣ x + 1 then 1 else 0 := Nat.succ_div
  have h1 : x / b ≤ x := Nat.div_le_self x b
  unfold phi
  rw [h]
  split <;> omega

theorem phi_mono {x y : Nat} (h : x ≤ y) : phi b x ≤ phi b y := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih => rw [Nat.succ_eq_add_one, phi_succ]; omega

/-- `g b n` in the form (multiple of b) + (digit from 1 to b - 1). -/
theorem g_form (hb : 2 ≤ b) {n : Nat} (hn : 1 ≤ n) :
    g b n = b * ((n - 1) / (b - 1)) + ((n - 1) % (b - 1) + 1) := by
  have h := Nat.div_add_mod (n - 1) (b - 1)
  obtain ⟨m, rfl⟩ : ∃ m, b = m + 1 := ⟨b - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at *
  unfold g
  simp only [Nat.add_sub_cancel, Nat.add_mul, Nat.one_mul]
  omega

theorem not_dvd_g (hb : 2 ≤ b) {n : Nat} (hn : 1 ≤ n) : ¬ b ∣ g b n := by
  have hr : (n - 1) % (b - 1) < b - 1 := Nat.mod_lt _ (by omega)
  rw [g_form hb hn, Nat.dvd_iff_mod_eq_zero, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
  omega

theorem phi_g (hb : 2 ≤ b) {n : Nat} (hn : 1 ≤ n) : phi b (g b n) = n := by
  have hr : (n - 1) % (b - 1) < b - 1 := Nat.mod_lt _ (by omega)
  have hd : g b n / b = (n - 1) / (b - 1) := by
    have h0 : ((n - 1) % (b - 1) + 1) / b = 0 := Nat.div_eq_of_lt (by omega)
    rw [g_form hb hn, Nat.mul_add_div (by omega), h0, Nat.add_zero]
  unfold phi
  rw [hd]
  unfold g
  omega

/-- `phi b x ≥ n` forces `x ≥ g b n`. -/
theorem g_le_of_le_phi (hb : 2 ≤ b) {n x : Nat} (hn : 1 ≤ n) (h : n ≤ phi b x) :
    g b n ≤ x := by
  rcases Nat.lt_or_ge x (g b n) with hx | hx
  · -- otherwise x ≤ g - 1, and phi (g - 1) = n - 1 because b does not divide g
    obtain ⟨y, hy⟩ : ∃ y, g b n = y + 1 := ⟨g b n - 1, by omega⟩
    have h1 := phi_succ (b := b) y
    have h2 := not_dvd_g hb hn
    have h3 := phi_g hb hn
    rw [hy] at h2 h3
    rw [ite_eq_right h2] at h1
    have h4 := phi_mono (b := b) (show x ≤ y by omega)
    omega
  · exact hx

/-! ### Lemma 15.1: a units carry pays for itself -/

/-- If the units column does not carry, `phi` adds exactly. -/
theorem phi_add_of_no_units_carry (hb : 2 ≤ b) {a c : Nat} (h : a % b + c % b < b) :
    phi b (a + c) = phi b a + phi b c := by
  have hd : (a + c) / b = a / b + c / b := by
    rw [Nat.add_div (by omega), ite_eq_right (by omega)]; rfl
  have ha := Nat.div_le_self a b
  have hc := Nat.div_le_self c b
  unfold phi
  rw [hd]
  omega

/-- If the units column carries, `b` does not divide `a + c + 1` ... -/
theorem not_dvd_of_units_carry (hb : 2 ≤ b) {a c : Nat} (h : b ≤ a % b + c % b) :
    ¬ b ∣ a + c + 1 := by
  have hr : a % b < b := Nat.mod_lt _ (by omega)
  have hs : c % b < b := Nat.mod_lt _ (by omega)
  have ha := Nat.div_add_mod a b
  have hc := Nat.div_add_mod c b
  have e : a + c + 1 = b * (a / b + c / b + 1) + (a % b + c % b + 1 - b) := by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]; omega
  rw [e, Nat.dvd_iff_mod_eq_zero, Nat.mul_add_mod, Nat.mod_eq_of_lt (by omega)]
  omega

/-- ... and `phi` adds exactly once the units carry has been paid as tax. -/
theorem phi_add_of_units_carry (hb : 2 ≤ b) {a c : Nat} (h : b ≤ a % b + c % b) :
    phi b (a + c + 1) = phi b a + phi b c := by
  have hd : (a + c) / b = a / b + c / b + 1 := by
    rw [Nat.add_div (by omega), ite_eq_left h]
  have hs := phi_succ (b := b) (a + c)
  rw [ite_eq_right (not_dvd_of_units_carry hb h)] at hs
  have ha := Nat.div_le_self a b
  have hc := Nat.div_le_self c b
  have hac := Nat.div_le_self (a + c) b
  rw [hs]
  unfold phi
  omega

/-- A units carry is at least one carry. -/
theorem one_le_carries (hb : 2 ≤ b) {a c : Nat} (h : b ≤ a % b + c % b) :
    1 ≤ carries b a c := by
  have h0 : ¬ (b < 2 ∨ (a = 0 ∧ c = 0)) := by
    rintro (h1 | ⟨rfl, rfl⟩)
    · omega
    · simp at h; omega
  unfold carries
  rw [carriesFrom, dite_eq_right h0]
  simp only [Nat.add_zero, ite_eq_left h]
  omega

/-- **Lemma 15.1.** `phi` of a taxed sum is at least the sum of the `phi`s. -/
theorem phi_add_le (hb : 2 ≤ b) (a c : Nat) : phi b a + phi b c ≤ phi b (add b a c) := by
  unfold add
  rcases Nat.lt_or_ge (a % b + c % b) b with h | h
  · rw [← phi_add_of_no_units_carry hb h]
    exact phi_mono (by omega)
  · rw [← phi_add_of_units_carry hb h]
    have := one_le_carries hb h
    exact phi_mono (by omega)

/-! ### Proposition 15(a): the lower bound -/

theorem Total.pos {n v : Nat} (h : Total b n v) : 1 ≤ n := by
  induction h with
  | one => exact Nat.le_refl 1
  | add _ _ h1 h2 => omega

theorem Total.le_phi (hb : 2 ≤ b) {n v : Nat} (h : Total b n v) : n ≤ phi b v := by
  induction h with
  | one => simp [phi, Nat.div_eq_of_lt (show 1 < b by omega)]
  | @add i j x y _ _ h1 h2 => exact Nat.le_trans (Nat.add_le_add h1 h2) (phi_add_le hb x y)

/-- **Proposition 15(a).** In every base `b ≥ 2`, every total of `n` ones is at least
`n + ⌊(n-1)/(b-1)⌋`, the `n`-th positive integer not divisible by `b`. -/
theorem lower_bound (hb : 2 ≤ b) {n v : Nat} (h : Total b n v) :
    n + (n - 1) / (b - 1) ≤ v :=
  g_le_of_le_phi hb h.pos (h.le_phi hb)

/-- **Theorem 1.** In base 2, every total of `n` ones is at least `2n - 1`. -/
theorem lower_bound_two {n v : Nat} (h : Total 2 n v) : 2 * n - 1 ≤ v := by
  have h1 := lower_bound (Nat.le_refl 2) h
  have h2 := h.pos
  simp at h1
  omega

/-! ### The theorems are about something: four ones can make 7 and 8 in base 2,
and the bound is reached. -/

example : Total 2 4 7 := by
  have h := ((Total.one (b := 2)).add .one |>.add .one).add .one
  simpa [add, carries, carriesFrom] using h

example : Total 2 4 8 := by
  have h := ((Total.one (b := 2)).add .one).add ((Total.one (b := 2)).add .one)
  simpa [add, carries, carriesFrom] using h

end Taxed

#print axioms Taxed.phi_add_le
#print axioms Taxed.lower_bound
#print axioms Taxed.lower_bound_two
