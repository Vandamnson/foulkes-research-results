import ProfileGain.Factor

/-! The profile comparison from fixed-bulk §15 with finite constants.
For a slot i paired with w put A=a-i, D=n-a, E=i-w. -/
namespace FixedRank.ProfileGain
open Tilt
noncomputable section
variable {q : ℝ} {a A D E : ℕ}

def increment (q : ℝ) (a D E : ℕ) : ℝ :=
  (min D a:ℕ) * (E:ℝ) * q^(4*a) / (3*(a:ℝ)^2)

theorem increment_mem (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a) (he : E ≤ 2*a) :
    0 ≤ increment q a D E ∧ increment q a D E ≤ 1 := by
  unfold increment
  refine ⟨by positivity, (div_le_one (by positivity)).mpr ?_⟩
  have hd : ((min D a:ℕ):ℝ) ≤ a := by exact_mod_cast min_le_right D a
  have he' : (E:ℝ) ≤ 2*a := by exact_mod_cast he
  apply le_trans (mul_le_of_le_one_right (by positivity) (pow_le_one₀ hq.le hu))
  linarith only [mul_le_mul hd he' (Nat.cast_nonneg E) (Nat.cast_nonneg a),
    sq_nonneg (a:ℝ)]

theorem ratio_lower (hq : 0 < q) (hu : q ≤ 1) (hA : 0 < A)
    (ha : A ≤ a) (he : A+E ≤ 2*a) :
    1 + increment q a D E ≤ ratio q A D E := by
  have hpa := hA.trans_le ha
  have hx := br_pos hq hA
  have hy := br_pos hq (show 0 < A+D+E by omega)
  have hz := br_nn hq D
  rw [ratio_exact hq hA, increment]
  apply add_le_add_right
  apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
  have h1 := short_fraction (D := D) hq hu he
  have h2 : br q A ≤ (a:ℝ) := (br_le hq hu A).trans (Nat.cast_le.mpr ha)
  have h3 : (E:ℝ) * q^(3*a) ≤ q^A * br q E := by
    calc
      _ ≤ (E:ℝ) * q^(A+E) := mul_le_mul_of_nonneg_left
        (pow_le_pow_of_le_one hq.le hu (by omega)) (Nat.cast_nonneg E)
      _ = q^A * ((E:ℝ) * q^E) := by rw [pow_add]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (br_lower hq hu E) (pow_nonneg hq.le A)
  have h4 := mul_le_mul h1 h2 hx.le (by positivity)
  have h5 := mul_le_mul h4 h3 (by positivity) (by positivity)
  rw [show 4*a = a+3*a by omega, pow_add]
  linarith only [h5]

end
end FixedRank.ProfileGain
