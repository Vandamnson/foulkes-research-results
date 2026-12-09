import Capture.Variance

/-! The obstruction reaches the whole count variance. A prescribed
threshold for a, even one depending on B, cannot remove it. -/
namespace FixedRank.BulkCheck

theorem no_uniform_variance :
    ¬ ∃ (C : ℝ) (B₀ : ℕ), ∀ B : ℕ, B₀ ≤ B → ∃ a₀ : ℕ,
      ∀ a : ℕ, a₀ ≤ a → B < a → ∃ u v w : ℝ,
        Saddle a B u v w ∧ variance a u v w ≤ C * (B:ℝ)^2 * a := by
  rintro ⟨C,B₀,h⟩
  obtain ⟨k,hk⟩ := exists_nat_gt (9 * |C|)
  let K := k+B₀+1
  let B := 2*K+1
  have hK : 1 ≤ K := by unfold K; omega
  have hbig : 9 * |C| < (K:ℝ) :=
    hk.trans_le (Nat.cast_le.mpr (by unfold K; omega))
  obtain ⟨a₀,ha₀⟩ := h B (by unfold B K; omega)
  let m := a₀+B+1
  have hm : 1 ≤ m := by unfold m; omega
  have hsize : m ≤ K*m := Nat.le_mul_of_pos_left _ hK
  obtain ⟨u,v,w,hs,hv⟩ := ha₀ (K*m) (by unfold m at *; omega) (by unfold m at *; omega)
  have hlo := hs.variance_lower hK hm rfl rfl
  have ha : (0:ℝ) < ↑(K*m) := Nat.cast_pos.mpr (Nat.mul_pos hK hm)
  have hbad := le_of_mul_le_mul_right (hlo.trans hv) ha
  have hb : (B:ℝ) ≤ 3*K := by exact_mod_cast (show B ≤ 3*K by unfold B; omega)
  have hk' : (0:ℝ) < K := Nat.cast_pos.mpr hK
  have hu : C * (B:ℝ)^2 ≤ |C| * (3*(K:ℝ))^2 :=
    mul_le_mul (le_abs_self _) (pow_le_pow_left₀ (Nat.cast_nonneg _) hb 2)
      (sq_nonneg _) (abs_nonneg _)
  have hlt := mul_lt_mul_of_pos_right hbig (pow_pos hk' 2)
  linarith only [hbad,hu,hlt]

end FixedRank.BulkCheck
