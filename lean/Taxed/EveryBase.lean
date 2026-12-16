/-
Proposition 15(b), (c) and (d) of THEOREMS.md, for every base b ≥ 3.
In the note: Section 6.
-/
import Taxed.Tight

namespace Taxed

variable {b : Nat}

/-! ### g near b² -/

theorem sq_ge (hb : 3 ≤ b) : 3 * b ≤ b * b := Nat.mul_le_mul_right b hb

theorem lt_of_digits_lt_sq {K e : Nat} (h : b * K + e < b * b) : K < b := by
  rcases Nat.lt_or_ge K b with h1 | h1
  · exact h1
  · have := Nat.mul_le_mul_left b h1; omega

theorem digits_lt_sq {K e : Nat} (hK : K < b) (he : e < b) : b * K + e < b * b := by
  have := Nat.mul_le_mul_left b (show K + 1 ≤ b from hK)
  rw [Nat.mul_add] at this; omega

theorem g_sq_add (hb : 3 ≤ b) {s : Nat} (h1 : 1 ≤ s) (hs : s < b) :
    g b (b * b - b + s) = b * b + s := by
  have h := g_phi (by omega) (not_dvd_digits h1 hs b)
  have h2 := phi_digits hs b
  have h3 := sq_ge hb
  rwa [show phi b (b * b + s) = b * b - b + s by omega] at h

theorem g_sq_sub (hb : 3 ≤ b) : g b (b * b - b) = b * b - 1 := by
  have h := g_phi (by omega) (not_dvd_digits (show 1 ≤ b - 1 by omega) (show b - 1 < b by omega) (b - 1))
  have h2 := phi_digits (show b - 1 < b by omega) (b - 1)
  have h3 := sq_ge hb
  have h4 : b * (b - 1) = b * b - b := by rw [Nat.mul_sub, Nat.mul_one]
  rw [h4] at h h2
  rw [show phi b (b * b - b + (b - 1)) = b * b - b by omega] at h
  omega

theorem g_lt_sq (hb : 3 ≤ b) {n : Nat} (hn : n ≤ b * b - b) : g b n < b * b := by
  have h1 := g_mono (b := b) hn
  have h2 := g_sq_sub hb
  have h3 := sq_ge hb
  omega

/-! ### Part (c): the only totals for n < b² -/

/-- Both parts have at most b² - b ones. -/
theorem step_small (hb : 3 ≤ b) {i j : Nat} (hi : 1 ≤ i) (hj : 1 ≤ j)
    (hi2 : i ≤ b * b - b) (hj2 : j ≤ b * b - b) (hn : i + j ≤ b * b - 1) :
    add b (g b i) (g b j) = if i + j ≤ b * b - b then g b (i + j) else g b (i + j) + 1 := by
  have hb2 : 2 ≤ b := by omega
  have hB := sq_ge hb
  have pa := phi_g hb2 hi
  have pc := phi_g hb2 hj
  have da := not_dvd_g hb2 hi
  have dc := not_dvd_g hb2 hj
  have la := g_lt_sq hb hi2
  have lc := g_lt_sq hb hj2
  generalize g b i = a at *
  generalize g b j = c at *
  have ea := (Nat.div_add_mod a b).symm
  have ec := (Nat.div_add_mod c b).symm
  have hr := Nat.mod_lt a (show b > 0 by omega)
  have hs := Nat.mod_lt c (show b > 0 by omega)
  rw [Nat.dvd_iff_mod_eq_zero] at da dc
  have qa : a / b < b := lt_of_digits_lt_sq (e := a % b) (by omega)
  have qc : c / b < b := lt_of_digits_lt_sq (e := c % b) (by omega)
  -- in both cases u is g (i + j), and the b column carries exactly when u ≥ b²
  have finish : ∀ u K e, u = g b (i + j) → u = b * K + e → e < b →
      add b a c = u + (if b ≤ K then 1 else 0) →
      add b a c = if i + j ≤ b * b - b then g b (i + j) else g b (i + j) + 1 := by
    intro u K e hu hK he hadd
    rw [hadd, hu]
    by_cases h : i + j ≤ b * b - b
    · have h1 := g_lt_sq hb h
      have h2 := lt_of_digits_lt_sq (b := b) (K := K) (e := e) (by omega)
      rw [ite_eq_left h, ite_eq_right (by omega), Nat.add_zero]
    · have h1 := g_sq_add hb (show 1 ≤ i + j - (b * b - b) by omega) (by omega)
      rw [show b * b - b + (i + j - (b * b - b)) = i + j by omega] at h1
      have h2 : b ≤ K := by
        rcases Nat.lt_or_ge K b with h3 | h3
        · have := digits_lt_sq h3 he; omega
        · exact h3
      rw [ite_eq_right h, ite_eq_left h2]
  rcases Nat.lt_or_ge (a % b + c % b) b with h | h
  · have e1 : a + c = b * (a / b + c / b) + (a % b + c % b) := by rw [Nat.mul_add]; omega
    refine finish (a + c) (a / b + c / b) (a % b + c % b) ?_ e1 h ?_
    · have h1 := g_phi hb2 (x := a + c) (by rw [e1]; exact not_dvd_digits (by omega) h _)
      rw [phi_add_of_no_units_carry hb2 h, pa, pc] at h1
      exact h1.symm
    · unfold add carries
      rw [cf_none hb2 ea ec (by omega) (cf_digit hb2 qa qc (by omega)), Nat.add_zero]
  · have e1 : a + c + 1 = b * (a / b + c / b + 1) + (a % b + c % b + 1 - b) := by
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]; omega
    refine finish (a + c + 1) (a / b + c / b + 1) (a % b + c % b + 1 - b) ?_ e1 (by omega) ?_
    · have h1 := g_phi hb2 (not_dvd_of_units_carry hb2 h)
      rw [phi_add_of_units_carry hb2 h, pa, pc] at h1
      exact h1.symm
    · unfold add carries
      rw [cf_carry hb2 ea ec hr hs (by omega) (by omega) (cf_digit hb2 qa qc (by omega))]
      omega

/-- One part, i = b² - b + s, has more than b² - b ones; then the other, j, is one digit. -/
theorem step_big (hb : 3 ≤ b) {s j : Nat} (hs : 1 ≤ s) (hj : 1 ≤ j) (h : s + j ≤ b - 1) :
    add b (b * b + (s + 1)) j = b * b + (s + j + 1) + if s + j = b - 1 then 1 else 0 := by
  have hb2 : 2 ≤ b := by omega
  unfold add carries
  split
  · rw [cf_carry hb2 rfl (show j = b * 0 + j by simp) (by omega) (by omega) (by omega) (by omega)
      (cf_absorb hb2 (by rw [Nat.mod_self]; omega))]
    omega
  · rw [cf_none hb2 rfl (show j = b * 0 + j by simp) (by omega) (cf_zero_right hb2 b)]
    omega

/-- What a total of n < b² ones can be. -/
def Expected (b n v : Nat) : Prop :=
  (n ≤ b * b - b ∧ v = g b n) ∨ (b * b - b < n ∧ v = g b n + 1) ∨
    (n = b * b - 1 ∧ v = b * b + b + 1)

theorem expected_big (hb : 3 ≤ b) {i j x : Nat} (hi : b * b - b < i) (hj : 1 ≤ j)
    (hn : i + j ≤ b * b - 1) (hx : Expected b i x) : Expected b (i + j) (add b x (g b j)) := by
  have hB := sq_ge hb
  have hgj : g b j = j := by
    unfold g; rw [Nat.div_eq_of_lt (by omega)]; rfl
  have hx2 : x = b * b + (i - (b * b - b) + 1) := by
    have h1 := g_sq_add hb (show 1 ≤ i - (b * b - b) by omega) (by omega)
    rw [show b * b - b + (i - (b * b - b)) = i by omega] at h1
    rcases hx with h | h | h <;> omega
  have h2 := g_sq_add hb (show 1 ≤ i + j - (b * b - b) by omega) (by omega)
  rw [show b * b - b + (i + j - (b * b - b)) = i + j by omega] at h2
  have h3 := step_big hb (show 1 ≤ i - (b * b - b) by omega) hj (by omega)
  rw [hgj, hx2, h3]
  unfold Expected
  rw [h2]
  split <;> omega

theorem Total.expected (hb : 3 ≤ b) {n v : Nat} (h : Total b n v) (hn : n ≤ b * b - 1) :
    Expected b n v := by
  have hB := sq_ge hb
  induction h with
  | one => exact .inl ⟨by omega, by simp [g]⟩
  | @add i j x y hx hy ihx ihy =>
    have hi := hx.pos
    have hj := hy.pos
    have ihx := ihx (by omega)
    have ihy := ihy (by omega)
    rcases Nat.lt_or_ge (b * b - b) i with h1 | h1
    · have e : y = g b j := by rcases ihy with h | h | h <;> omega
      rw [e]; exact expected_big hb h1 hj hn ihx
    · have ex : x = g b i := by rcases ihx with h | h | h <;> omega
      rcases Nat.lt_or_ge (b * b - b) j with h2 | h2
      · rw [add_comm (by omega), Nat.add_comm i j, ex]
        exact expected_big hb h2 hi (by omega) ihy
      · have ey : y = g b j := by rcases ihy with h | h | h <;> omega
        rw [ex, ey, step_small hb hi hj h1 h2 hn]
        unfold Expected
        split <;> omega

/-- Lemma 15.2 in the form used here: the bound g is reached outside the exceptional range. -/
theorem total_g (hb : 3 ≤ b) {n : Nat} (hn : 1 ≤ n) (h : n ≤ b * b - b ∨ b * b ≤ n) :
    Total b n (g b n) := by
  have hb2 : 2 ≤ b := by omega
  have hB := sq_ge hb
  have ht := tight_of_not_dvd hb (not_dvd_g hb2 hn) (by
    rcases h with h | h
    · have := g_lt_sq hb h; omega
    · have h1 := g_mono (b := b) (show b * b - b + (b - 1) ≤ n by omega)
      rw [g_sq_add hb (by omega) (by omega)] at h1
      have h2 : b * b + (b - 1) ≠ g b n := by
        intro h3
        have h4 := phi_g hb2 hn
        have h5 := phi_digits (show b - 1 < b by omega) b
        rw [← h3] at h4; omega
      omega)
  unfold Tight at ht
  rwa [phi_g hb2 hn] at ht

/-- In the exceptional range, g + 1 is reached: it is (b² - 1) ⊕ s. -/
theorem total_g_succ (hb : 3 ≤ b) {n : Nat} (h1 : b * b - b < n) (h2 : n ≤ b * b - 1) :
    Total b n (g b n + 1) := by
  have hB := sq_ge hb
  have h3 := (total_g hb (show 1 ≤ b * b - b by omega) (.inl (Nat.le_refl _))).add
    (total_g hb (show 1 ≤ n - (b * b - b) by omega) (.inl (by omega)))
  rw [step_small hb (by omega) (by omega) (by omega) (by omega) (by omega),
    show b * b - b + (n - (b * b - b)) = n by omega, ite_eq_right (by omega)] at h3
  exact h3

/-- The second total of b² - 1 ones: (b² + 2) ⊕ (b - 2). -/
theorem total_second (hb : 3 ≤ b) : Total b (b * b - 1) (b * b + b + 1) := by
  have hB := sq_ge hb
  have h1 := total_g_succ hb (show b * b - b < b * b - b + 1 by omega) (by omega)
  rw [g_sq_add hb (by omega) (by omega)] at h1
  have h2 := h1.add (total_digit (by omega) (show 1 ≤ b - 2 by omega) (by omega))
  rw [Nat.add_assoc (b * b) 1 1, step_big hb (by omega) (by omega) (by omega),
    ite_eq_left (by omega)] at h2
  rwa [show b * b - b + 1 + (b - 2) = b * b - 1 by omega,
    show b * b + (1 + (b - 2) + 1) + 1 = b * b + b + 1 by omega] at h2

/-- **Proposition 15(c), first half.** Fewer than b² - 1 ones have exactly one total. -/
theorem one_total (hb : 3 ≤ b) {n : Nat} (h1 : 1 ≤ n) (h2 : n < b * b - 1) :
    ∃ v, ∀ w, Total b n w ↔ w = v := by
  have hB := sq_ge hb
  rcases Nat.lt_or_ge (b * b - b) n with h | h
  · refine ⟨g b n + 1, fun w => ⟨fun hw => ?_, fun hw => hw ▸ total_g_succ hb h (by omega)⟩⟩
    rcases hw.expected hb (by omega) with h3 | h3 | h3 <;> omega
  · refine ⟨g b n, fun w => ⟨fun hw => ?_, fun hw => hw ▸ total_g hb h1 (.inl h)⟩⟩
    rcases hw.expected hb (by omega) with h3 | h3 | h3 <;> omega

/-- **Proposition 15(c), second half.** b² - 1 ones have exactly the totals b² + b and
b² + b + 1. -/
theorem two_totals (hb : 3 ≤ b) (v : Nat) :
    Total b (b * b - 1) v ↔ v = b * b + b ∨ v = b * b + b + 1 := by
  have hB := sq_ge hb
  have hg := g_sq_add hb (show 1 ≤ b - 1 by omega) (by omega)
  rw [show b * b - b + (b - 1) = b * b - 1 by omega] at hg
  constructor
  · intro h
    rcases h.expected hb (Nat.le_refl _) with h3 | h3 | h3 <;> omega
  · rintro (rfl | rfl)
    · have h := total_g_succ hb (show b * b - b < b * b - 1 by omega) (Nat.le_refl _)
      rwa [hg, show b * b + (b - 1) + 1 = b * b + b by omega] at h
    · exact total_second hb

/-! ### Part (b): the minimum -/

/-- **Proposition 15(b).** The least total of n ones is n + ⌊(n-1)/(b-1)⌋, and 1 more when
b² - b + 1 ≤ n ≤ b² - 1. -/
theorem minimum (hb : 3 ≤ b) {n : Nat} (hn : 1 ≤ n) :
    let m := n + (n - 1) / (b - 1) + if b * b - b + 1 ≤ n ∧ n ≤ b * b - 1 then 1 else 0
    Total b n m ∧ ∀ v, Total b n v → m ≤ v := by
  have hB := sq_ge hb
  show Total b n (g b n + _) ∧ ∀ v, Total b n v → g b n + _ ≤ v
  split
  · rename_i h
    refine ⟨total_g_succ hb (by omega) h.2, fun v hv => ?_⟩
    have h1 := g_sq_add hb (show 1 ≤ b - 1 by omega) (by omega)
    have h2 := g_mono (b := b) (show n ≤ b * b - b + (b - 1) by omega)
    rcases hv.expected hb h.2 with h3 | h3 | h3 <;> omega
  · exact ⟨total_g hb hn (by omega), fun v hv => lower_bound (by omega) hv⟩

/-! ### Part (d): the numbers never reached -/

/-- `x` is a total of some number of ones. -/
def Reached (b x : Nat) : Prop := ∃ n, Total b n x

theorem Reached.add {a c : Nat} (ha : Reached b a) (hc : Reached b c) :
    Reached b (Taxed.add b a c) :=
  let ⟨_, h1⟩ := ha
  let ⟨_, h2⟩ := hc
  ⟨_, h1.add h2⟩

theorem reached_of_not_dvd (hb : 3 ≤ b) {x : Nat} (hd : ¬ b ∣ x) (hx : x ≠ b * b + 1) :
    Reached b x := by
  have hB := sq_ge hb
  by_cases h : b * b < x ∧ x < b * b + b
  · -- x = b² + r with 2 ≤ r ≤ b - 1: part (c)
    have h1 := total_g_succ hb (n := b * b - b + (x - b * b - 1)) (by omega) (by omega)
    rw [g_sq_add hb (by omega) (by omega),
      show b * b + (x - b * b - 1) + 1 = x by omega] at h1
    exact ⟨_, h1⟩
  · exact ⟨_, tight_of_not_dvd hb hd h⟩

theorem pred_mod (hb : 2 ≤ b) {p : Nat} (hp : 1 ≤ p) (h : p % b ≠ 0) : (p - 1) % b + 1 < b := by
  have h1 := Nat.mod_lt (p - 1) (show b > 0 by omega)
  rcases Nat.lt_or_ge ((p - 1) % b + 1) b with h2 | h2
  · exact h2
  · exfalso; apply h
    have h3 : p = p - 1 + 1 := by omega
    rw [h3, Nat.add_mod, Nat.mod_eq_of_lt (show 1 < b by omega),
      show (p - 1) % b + 1 = b by omega, Nat.mod_self]

/-- A multiple q of b, q ≥ b, is A + C with exactly one carry, C ≥ 2, and A = 1 only if q = b. -/
theorem split_one_carry (hb : 3 ≤ b) (p : Nat) (hp : 1 ≤ p) :
    ∃ A C, A + C = b * p ∧ carriesFrom b A C 0 = 1 ∧ 2 ≤ C ∧ (A = 1 → p = 1) := by
  have hb2 : 2 ≤ b := by omega
  induction p using Nat.strongRecOn with
  | ind p ih =>
    have e := Nat.div_add_mod p b
    by_cases h : p % b = 0
    · have h1 : 1 ≤ p / b := by
        rcases Nat.eq_zero_or_pos (p / b) with h2 | h2
        · rw [h2, h] at e; simp at e; omega
        · exact h2
      obtain ⟨A, C, h2, h3, h4, _⟩ := ih (p / b) (Nat.div_lt_self hp hb2) h1
      have h5 : 3 * C ≤ b * C := Nat.mul_le_mul_right C hb
      refine ⟨b * A, b * C, ?_, ?_, by omega, ?_⟩
      · rw [← Nat.mul_add, h2]; congr 1; omega
      · exact cf_none hb2 (show _ = b * A + 0 by simp) (show _ = b * C + 0 by simp) (by omega) h3
      · intro h6
        have := Nat.eq_one_of_mul_eq_one_right h6
        omega
    · have hbp : b * (p - 1) + b = b * p := by
        rw [← Nat.mul_succ]; congr 1; omega
      refine ⟨b * (p - 1) + 1, b - 1, by omega, ?_, by omega, ?_⟩
      · refine cf_carry hb2 rfl (show b - 1 = b * 0 + (b - 1) by simp) (by omega) (by omega)
          (by omega) (by omega) (n := 0) (cf_absorb hb2 ?_)
        exact pred_mod hb2 hp h
      · intro h6
        rcases Nat.mul_eq_zero.mp (show b * (p - 1) = 0 by omega) with h7 | h7 <;> omega

/-- If q = A + C + 1 with exactly one carry when 1 is carried in, then b(q + 1) is reached. -/
theorem reached_of_units (hb : 3 ≤ b) {A C q : Nat} (h : A + C + 1 = q)
    (hc : carriesFrom b A C 1 = 1) : Reached b (b * (q + 1)) := by
  have hb2 : 2 ≤ b := by omega
  have r : ∀ A, Reached b (b * A + (b - 1)) := by
    intro A
    refine reached_of_not_dvd hb (not_dvd_digits (by omega) (by omega) A) ?_
    intro h1
    have h2 := digits_mod (show b - 1 < b by omega) A
    rw [h1, digits_mod (show 1 < b by omega) b] at h2; omega
  have h1 := (r A).add (r C)
  unfold Taxed.add carries at h1
  rw [cf_carry hb2 rfl rfl (by omega) (by omega) (by omega) (by omega) hc] at h1
  have e : b * A + (b - 1) + (b * C + (b - 1)) + (1 + 1) = b * (q + 1) := by
    rw [← h]; simp only [Nat.mul_add, Nat.mul_one]; omega
  rwa [e] at h1

/-- Every multiple of b above b² is reached. -/
theorem reached_mul (hb : 3 ≤ b) {q : Nat} (hq : b ≤ q) : Reached b (b * (q + 1)) := by
  have hb2 : 2 ≤ b := by omega
  have e := Nat.div_add_mod q b
  have hq0 := Nat.mod_lt q (show b > 0 by omega)
  have hp : 1 ≤ q / b := Nat.div_pos hq (by omega)
  generalize q / b = p at *
  generalize q % b = q₀ at *
  by_cases h : p % b = 0
  · have e2 := Nat.div_add_mod p b
    have h1 : 1 ≤ p / b := by
      rcases Nat.eq_zero_or_pos (p / b) with h2 | h2
      · rw [h2, h] at e2; simp at e2; omega
      · exact h2
    obtain ⟨A, C, h2, h3, h4, h5⟩ := split_one_carry hb (p / b) h1
    rw [show b * (p / b) = p by omega] at h2
    have e3 : b * A + b * C = b * p := by rw [← Nat.mul_add, h2]
    rcases Nat.eq_zero_or_pos q₀ with h6 | h6
    · -- the units do not carry: (bA' + b - 2) ⊕ (bC' + 1), A' = bA, C' = bC
      have hC : 3 * C ≤ b * C := Nat.mul_le_mul_right C hb
      by_cases h7 : b * (b * A) + (b - 2) = b * b + 1
      · -- only b = 3 and x = 30 = 12 ⊕ 16
        have h8 := digits_mod (show b - 2 < b by omega) (b * A)
        rw [h7, digits_mod (show 1 < b by omega) b] at h8
        have h9 : b = 3 := by omega
        subst h9
        have h10 := h5 (by omega)
        have h11 : q = 9 := by omega
        subst h11
        have h12 : Reached 3 12 := ⟨_, (two_totals (b := 3) (by omega) 12).mpr (by omega)⟩
        have h13 := h12.add (reached_of_not_dvd (b := 3) (by omega) (x := 16) (by omega) (by omega))
        simpa [Taxed.add, carries, carriesFrom] using h13
      · have ra := reached_of_not_dvd hb
          (not_dvd_digits (show 1 ≤ b - 2 by omega) (by omega) (b * A)) h7
        have rc := reached_of_not_dvd hb
          (not_dvd_digits (show 1 ≤ 1 by omega) (show 1 < b by omega) (b * C)) (by
            intro h8
            have := Nat.eq_of_mul_eq_mul_left (show 0 < b by omega)
              (show b * (b * C) = b * b by omega)
            have := Nat.mul_le_mul_left b h4
            omega)
        have h8 := ra.add rc
        unfold Taxed.add carries at h8
        rw [cf_none hb2 rfl rfl (by omega)
          (cf_none hb2 (show _ = b * A + 0 by simp) (show _ = b * C + 0 by simp) (by omega) h3)] at h8
        have e4 : b * (b * A) + (b - 2) + (b * (b * C) + 1) + 1 = b * (q + 1) := by
          rw [← e, ← e3, h6]; simp only [Nat.mul_add]; omega
        rwa [e4] at h8
    · exact reached_of_units hb (A := b * A + (q₀ - 1)) (C := b * C) (by omega)
        (cf_none hb2 rfl (show _ = b * C + 0 by simp) (by omega) h3)
  · have hbp : b * (p - 1) + b = b * p := by
      rw [← Nat.mul_succ]; congr 1; omega
    exact reached_of_units hb (A := b * (p - 1) + (b - 1)) (C := q₀) (by omega)
      (cf_carry hb2 rfl (show q₀ = b * 0 + q₀ by simp) (by omega) hq0 (by omega) (by omega) (n := 0)
        (cf_absorb hb2 (pred_mod hb2 hp h)))

/-- **Proposition 15(d).** The positive integers that are no total are exactly
b, 2b, …, b² and b² + 1. -/
theorem unreached (hb : 3 ≤ b) {x : Nat} (hx : 1 ≤ x) :
    (¬ ∃ n, Total b n x) ↔ (b ∣ x ∧ x ≤ b * b) ∨ x = b * b + 1 := by
  have hb2 : 2 ≤ b := by omega
  have hB := sq_ge hb
  constructor
  · intro h
    by_cases h1 : x = b * b + 1
    · exact .inr h1
    by_cases h2 : b ∣ x
    · refine .inl ⟨h2, ?_⟩
      rcases Nat.lt_or_ge (b * b) x with h3 | h3
      · obtain ⟨K, rfl⟩ := h2
        have h4 : b < K := Nat.lt_of_mul_lt_mul_left h3
        have h5 := reached_mul hb (show b ≤ K - 1 by omega)
        rw [show K - 1 + 1 = K by omega] at h5
        exact absurd h5 h
      · exact h3
    · exact absurd (reached_of_not_dvd hb h2 h1) h
  · rintro h ⟨n, hn⟩
    have hpos := hn.pos
    rcases Nat.lt_or_ge n (b * b) with h1 | h1
    · rcases hn.expected hb (by omega) with h2 | h2 | h2
      · have h3 := not_dvd_g hb2 hpos
        have h4 := g_lt_sq hb h2.1
        rw [← h2.2] at h3 h4
        rcases h with h | h
        · exact h3 h.1
        · omega
      · have h3 := g_sq_add hb (show 1 ≤ n - (b * b - b) by omega) (by omega)
        rw [show b * b - b + (n - (b * b - b)) = n by omega] at h3
        omega
      · omega
    · have h2 := lower_bound hb2 hn
      have h3 : b + 1 ≤ (n - 1) / (b - 1) := by
        rw [Nat.le_div_iff_mul_le (by omega), Nat.mul_sub, Nat.add_mul]; omega
      omega

end Taxed

#print axioms Taxed.tight_of_not_dvd
#print axioms Taxed.minimum
#print axioms Taxed.one_total
#print axioms Taxed.two_totals
#print axioms Taxed.unreached
