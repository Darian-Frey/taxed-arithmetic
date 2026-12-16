/-
Lemma 15.2 of THEOREMS.md: for b ≥ 3, every number not divisible by b is tight,
except those strictly between b² and b² + b.
Numbers are written b * (b * H + t) + r, with t and r the last two digits.
-/
import Taxed.Carries

namespace Taxed

variable {b : Nat}

/-- One digit: r is r ones, with no carry. -/
theorem total_digit (hb : 2 ≤ b) {r : Nat} (h1 : 1 ≤ r) (hr : r < b) : Total b r r := by
  induction r with
  | zero => omega
  | succ r ih =>
    rcases Nat.eq_zero_or_pos r with rfl | h
    · exact .one
    · have h2 := (ih h (by omega)).add .one
      have h3 : carries b r 1 = 0 := by
        unfold carries
        rw [cf_digit hb (by omega) (by omega) (by omega), ite_eq_right (by omega)]
      rwa [add, h3] at h2

theorem tight_digit (hb : 2 ≤ b) {r : Nat} (h1 : 1 ≤ r) (hr : r < b) : Tight b r := by
  have h : phi b r = r := by simp [phi, Nat.div_eq_of_lt hr]
  unfold Tight; rw [h]; exact total_digit hb h1 hr

/-- H = 0: two digits. -/
theorem tight_two (hb : 2 ≤ b) {t r : Nat} (ht : t < b) (h1 : 1 ≤ r) (hr : r < b) :
    Tight b (b * t + r) := by
  induction t generalizing r with
  | zero => simpa using tight_digit hb h1 hr
  | succ t ih =>
    have h := tight1 hb (ih (by omega) (show 1 ≤ b - 1 by omega) (by omega)) (tight_digit hb h1 hr)
      (by rw [digits_mod (by omega), Nat.mod_eq_of_lt hr]; omega)
      (cf_carry hb rfl (show r = b * 0 + r by simp) (by omega) hr (by omega) (by omega)
        (cf_absorb hb (by rw [Nat.mod_eq_of_lt (by omega)]; omega)))
    have e : b * t + (b - 1) + r + 1 = b * (t + 1) + r := by rw [Nat.mul_add]; omega
    rwa [e] at h

/-- b² + b = (b² - 1) ⊕ (b - 1), with two carries. -/
theorem tight_sq_add (hb : 2 ≤ b) : Tight b (b * (b * 1 + 1)) := by
  have e : b * (b - 1) + (b - 1) + (b - 1) + 2 = b * (b * 1 + 1) := by
    have := Nat.le_mul_of_pos_left b (show 0 < b by omega)
    simp only [Nat.mul_add, Nat.mul_sub, Nat.mul_one]; omega
  have h := tight2 hb (tight_two hb (show b - 1 < b by omega) (show 1 ≤ b - 1 by omega) (by omega))
    (tight_digit hb (show 1 ≤ b - 1 by omega) (by omega))
    (by rw [digits_mod (by omega), Nat.mod_eq_of_lt (by omega)]; omega)
    (cf_carry hb rfl (show b - 1 = b * 0 + (b - 1) by simp) (by omega) (by omega) (by omega)
      (by omega) (n := 1) (by rw [cf_digit hb (by omega) (by omega) (by omega)]; simp; omega))
    (by rw [e]; exact Nat.dvd_mul_right _ _)
  rwa [e] at h

/-- The statement of Lemma 15.2 for one value of H. -/
def Good (b H : Nat) : Prop :=
  ∀ t r, t < b → 1 ≤ r → r < b → (H ≠ 1 ∨ 1 ≤ t) → Tight b (b * (b * H + t) + r)

/-- Hb² = ((H - 1)b² - 1) ⊕ (b² - 1), with two carries, if H ≥ 2 and H is not 1 mod b. -/
theorem tight_mul_sq (hb : 3 ≤ b) {h : Nat} (hm : (h + 2) % b ≠ 1) (hG : Good b h) :
    Tight b (b * (b * (h + 2))) := by
  have hb2 : 2 ≤ b := by omega
  have ha := hG (b - 1) (b - 1) (by omega) (by omega) (by omega) (by omega)
  have hc := tight_two hb2 (show b - 1 < b by omega) (show 1 ≤ b - 1 by omega) (by omega)
  have e : b * (b * h + (b - 1)) + (b - 1) + (b * (b - 1) + (b - 1)) + 2 = b * (b * (h + 2)) := by
    have := Nat.le_mul_of_pos_left b (show 0 < b by omega)
    simp only [Nat.mul_add, Nat.mul_sub, Nat.mul_one]
    have : b * (b * 2) = b * b + b * b := by rw [← Nat.mul_assoc, Nat.mul_two]
    omega
  have hh : h % b + 1 < b := by
    have h1 := Nat.mod_lt h (show b > 0 by omega)
    rcases Nat.lt_or_ge (h % b + 1) b with h2 | h2
    · exact h2
    · exfalso; apply hm
      rw [Nat.add_mod, Nat.mod_eq_of_lt (show 2 < b by omega),
        show h % b + 2 = b + 1 by omega, Nat.add_mod_left, Nat.mod_eq_of_lt (by omega)]
  have h := tight2 hb2 ha hc
    (by rw [digits_mod (by omega), digits_mod (by omega)]; omega)
    (cf_carry hb2 rfl rfl (by omega) (by omega) (by omega) (by omega)
      (cf_carry hb2 rfl (show b - 1 = b * 0 + (b - 1) by simp) (by omega) (by omega) (by omega)
        (by omega) (cf_absorb hb2 hh)))
    (by rw [e]; exact Nat.dvd_mul_right _ _)
  rwa [e] at h

/-- Every m ≥ 1 is a power of b, or splits into two parts that add without a carry. -/
theorem power_or_split (hb : 2 ≤ b) (m : Nat) (hm : 1 ≤ m) :
    (∃ k, m = b ^ k) ∨ ∃ m₁ m₂, 1 ≤ m₁ ∧ 1 ≤ m₂ ∧ m = m₁ + m₂ ∧ carriesFrom b m₁ m₂ 0 = 0 := by
  induction m using Nat.strongRecOn with
  | ind m ih =>
    have e := Nat.div_add_mod m b
    have hd := Nat.mod_lt m (show b > 0 by omega)
    have hq := Nat.div_lt_self hm hb
    generalize m / b = q at *
    generalize m % b = d at *
    rcases Nat.eq_zero_or_pos q with rfl | hq1
    · rw [Nat.mul_zero] at e
      rcases Nat.lt_or_ge d 2 with h | h
      · exact .inl ⟨0, by rw [Nat.pow_zero]; omega⟩
      · refine .inr ⟨1, d - 1, by omega, by omega, by omega, ?_⟩
        rw [cf_digit hb (by omega) (by omega) (by omega), ite_eq_right (by omega)]
    · have hbq := Nat.mul_pos (show 0 < b by omega) hq1
      rcases Nat.eq_zero_or_pos d with rfl | hd1
      · rcases ih q hq hq1 with ⟨k, hk⟩ | ⟨m₁, m₂, h1, h2, h3, h4⟩
        · exact .inl ⟨k + 1, by rw [Nat.pow_succ, ← hk, Nat.mul_comm]; omega⟩
        · refine .inr ⟨b * m₁, b * m₂, Nat.mul_pos (by omega) h1, Nat.mul_pos (by omega) h2, ?_, ?_⟩
          · rw [← Nat.mul_add, ← h3]; omega
          · exact cf_none hb (show _ = b * m₁ + 0 by simp) (show _ = b * m₂ + 0 by simp) (by omega) h4
      · exact .inr ⟨b * q, d, hbq, hd1, e.symm,
          cf_none hb (show _ = b * q + 0 by simp) (show d = b * 0 + d by simp) (by omega)
            (cf_zero_right hb q)⟩

/-- (b - 1)b^k + b^k carries exactly once. -/
theorem carries_power (hb : 2 ≤ b) (k : Nat) : carriesFrom b ((b - 1) * b ^ k) (b ^ k) 0 = 1 := by
  induction k with
  | zero =>
    rw [Nat.pow_zero, Nat.mul_one, cf_digit hb (by omega) (by omega) (by omega),
      ite_eq_left (by omega)]
  | succ k ih =>
    refine cf_none hb (A := (b - 1) * b ^ k) (C := b ^ k) (u := 0) (w := 0) ?_ ?_ (by omega) ih
    · rw [Nat.pow_succ, Nat.add_zero, ← Nat.mul_assoc, Nat.mul_comm]
    · rw [Nat.pow_succ, Nat.add_zero, Nat.mul_comm]

/-- **Lemma 15.2**, with the number written b(bH + t) + r. -/
theorem good (hb : 3 ≤ b) (H : Nat) : Good b H := by
  have hb2 : 2 ≤ b := by omega
  induction H using Nat.strongRecOn with
  | ind H ih =>
    intro t r ht h1 hr hH
    -- Hb² ⊕ L, once Hb² is known to be tight
    have fromSq : ∀ t, t < b → Tight b (b * (b * H)) → Tight b (b * t + r) →
        Tight b (b * (b * H + t) + r) := by
      intro t ht h2 h3
      have h := tight0 hb2 h2 h3
        (cf_none hb2 (show _ = b * (b * H) + 0 by simp) rfl (by omega)
          (cf_none hb2 (show _ = b * H + 0 by simp) (show t = b * 0 + t by simp) (by omega)
            (cf_zero_right hb2 H)))
      rwa [← Nat.add_assoc, ← Nat.mul_add] at h
    by_cases hm : H % b = 1
    · -- H = bm + 1
      have e := Nat.div_add_mod H b
      rw [hm] at e
      generalize H / b = m at e
      subst e
      rcases Nat.eq_zero_or_pos m with rfl | hm1
      · -- H = 1
        have ht1 : 1 ≤ t := by simp at hH; omega
        have h := tight0 hb2 (tight_sq_add hb2) (tight_two hb2 (show t - 1 < b by omega) h1 hr)
          (cf_none hb2 (show _ = b * (b * 1 + 1) + 0 by simp) rfl (by omega)
            (cf_none hb2 rfl (show t - 1 = b * 0 + (t - 1) by simp) (by omega) (cf_zero_right hb2 1)))
        rw [← Nat.add_assoc, ← Nat.mul_add, Nat.add_assoc (b * 1),
          show 1 + (t - 1) = t by omega] at h
        simpa using h
      · have hbm : 3 * m ≤ b * m := Nat.mul_le_mul_right m hb
        rcases Nat.eq_zero_or_pos t with rfl | ht1
        · -- t = 0
          rcases power_or_split hb2 m hm1 with ⟨k, hk⟩ | ⟨m₁, m₂, h3, h4, h5, h6⟩
          · refine fromSq 0 ht ?_ (by simpa using tight_digit hb2 h1 hr)
            have hcar := carries_power hb2 k
            rw [← hk] at hcar
            have hs : (b - 1) * m + m = b * m := by
              rw [← Nat.succ_mul]; congr 1; omega
            have ha := ih ((b - 1) * m) (by omega) (b - 2) (b - 2) (by omega) (by omega) (by omega)
              (by omega)
            have hc := ih m (by omega) 1 1 (by omega) (by omega) (by omega) (by omega)
            have e : b * (b * ((b - 1) * m) + (b - 2)) + (b - 2) + (b * (b * m + 1) + 1) + 1
                = b * (b * (b * m + 1)) := by
              have h7 : b * (b * ((b - 1) * m) + (b - 2)) + b * (b * m + 1)
                  = b * (b * (b * m) + (b - 1)) := by
                rw [← Nat.mul_add, ← hs, Nat.mul_add b ((b - 1) * m) m]; congr 1; omega
              have h8 : b * (b * (b * m + 1)) = b * (b * (b * m) + (b - 1)) + b := by
                rw [← Nat.mul_succ, Nat.mul_add b (b * m) 1]; congr 1; omega
              omega
            have h := tight3 hb2 ha hc
              (by rw [digits_mod (by omega), digits_mod (by omega)]; omega)
              (cf_none hb2 rfl rfl (by omega) (cf_none hb2 rfl rfl (by omega) hcar))
              (by rw [e]; exact Nat.dvd_mul_right _ _)
            rwa [e] at h
          · have hbm2 : 3 * m₂ ≤ b * m₂ := Nat.mul_le_mul_right m₂ hb
            have hbm1 : 3 * m₁ ≤ b * m₁ := Nat.mul_le_mul_right m₁ hb
            have hs : b * m = b * m₁ + b * m₂ := by rw [h5, Nat.mul_add]
            have ha := ih (b * m₁ + 1) (by omega) 0 r (by omega) h1 hr (by omega)
            have hc : Tight b (b * (b * (b * m₂))) := by
              have h7 := tight_mul_sq hb (h := b * m₂ - 2)
                (by rw [show b * m₂ - 2 + 2 = b * m₂ by omega, Nat.mul_mod_right]; omega)
                (ih _ (by omega))
              rwa [show b * m₂ - 2 + 2 = b * m₂ by omega] at h7
            have h := tight0 hb2 ha hc
              (cf_none hb2 rfl (show _ = b * (b * (b * m₂)) + 0 by simp) (by omega)
                (cf_none hb2 rfl (show _ = b * (b * m₂) + 0 by simp) (by omega)
                  (cf_none hb2 rfl (show _ = b * m₂ + 0 by simp) (by omega) h6)))
            have e : b * (b * (b * m₁ + 1) + 0) + r + b * (b * (b * m₂))
                = b * (b * (b * m + 1) + 0) + r := by
              rw [hs]; simp only [Nat.mul_add]; omega
            rwa [e] at h
        · -- t ≥ 1
          have hc := ih (b * m) (by omega) (t - 1) r (by omega) h1 hr (by omega)
          have h := tight0 hb2 (tight_sq_add hb2) hc
            (cf_none hb2 (show _ = b * (b * 1 + 1) + 0 by simp) rfl (by omega)
              (cf_none hb2 rfl rfl (by omega)
                (cf_none hb2 (show 1 = b * 0 + 1 by simp) (show _ = b * m + 0 by simp) (by omega)
                  (by rw [cf_comm hb2 _ _ 0 (by omega)]; exact cf_zero_right hb2 m))))
          have e : b * (b * 1 + 1) + (b * (b * (b * m) + (t - 1)) + r)
              = b * (b * (b * m + 1) + t) + r := by
            rw [← Nat.add_assoc, ← Nat.mul_add]; congr 2
            rw [Nat.mul_add b (b * m) 1]; omega
          rwa [e] at h
    · rcases Nat.lt_or_ge H 2 with h2 | h2
      · have h0 : H = 0 := by
          rcases Nat.eq_zero_or_pos H with h3 | h3
          · exact h3
          · exact absurd (by rw [show H = 1 by omega, Nat.mod_eq_of_lt (by omega)]) hm
        subst h0
        simpa using tight_two hb2 ht h1 hr
      · refine fromSq t ht ?_ (tight_two hb2 ht h1 hr)
        obtain ⟨h, rfl⟩ : ∃ h, H = h + 2 := ⟨H - 2, by omega⟩
        exact tight_mul_sq hb hm (ih h (by omega))

/-- **Lemma 15.2.** For b ≥ 3, every number not divisible by b is tight, except perhaps
those strictly between b² and b² + b. -/
theorem tight_of_not_dvd (hb : 3 ≤ b) {x : Nat} (hd : ¬ b ∣ x)
    (hx : ¬ (b * b < x ∧ x < b * b + b)) : Tight b x := by
  have e1 := Nat.div_add_mod x b
  have e2 := Nat.div_add_mod (x / b) b
  have hr := Nat.mod_lt x (show b > 0 by omega)
  have ht := Nat.mod_lt (x / b) (show b > 0 by omega)
  have h1 : 1 ≤ x % b := by
    rw [Nat.dvd_iff_mod_eq_zero] at hd; omega
  have h := good hb (x / b / b) (x / b % b) (x % b) ht h1 hr (by
    by_cases h3 : x / b / b = 1
    · by_cases h4 : 1 ≤ x / b % b
      · exact .inr h4
      · exfalso; apply hx
        have h5 : x / b = b := by rw [h3] at e2; omega
        rw [h5] at e1; omega
    · exact .inl h3)
  rwa [e2, e1] at h

end Taxed
