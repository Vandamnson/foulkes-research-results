import FixedRank.BulkUniformity

/-! For a line of any finite length, the first moment times the
slope is bounded by the total expected count. The endpoint term is
retained during the induction, so the bound also covers zero slope. -/
namespace FixedRank.BulkCheck
open Real Finset
noncomputable section

def cells (u v : ℝ) (i : ℕ) : ℝ := 1 / (Real.exp (u + (i:ℝ)*v) - 1)

variable {u v : ℝ}

theorem cells_pos (hu : 0 < u) (hv : 0 ≤ v) (i : ℕ) : 0 < cells u v i := by
  apply one_div_pos.mpr
  apply sub_pos.mpr
  apply Real.one_lt_exp_iff.mpr
  positivity

theorem cells_step (hu : 0 < u) (hv : 0 ≤ v) (i : ℕ) :
    (1+v) * cells u v (i+1) ≤ cells u v i := by
  have hden (j : ℕ) : 0 < Real.exp (u + (j:ℝ)*v) - 1 :=
    sub_pos.mpr (Real.one_lt_exp_iff.mpr (by positivity))
  unfold cells
  rw [mul_one_div, div_le_div_iff₀ (hden (i+1)) (hden i)]
  have he : u + ((i+1:ℕ):ℝ)*v = u + (i:ℝ)*v + v := by
    rw [Nat.cast_add_one]
    ring
  rw [he, Real.exp_add (u + (i:ℝ)*v) v]
  have hm := mul_le_mul_of_nonneg_left (Real.add_one_le_exp v)
    (Real.exp_pos (u + (i:ℝ)*v)).le
  linarith only [hm, hv]

theorem off_moment_endpoint (hu : 0 < u) (hv : 0 ≤ v) (m : ℕ) :
    v * (∑ i ∈ range (m+1), (i:ℝ) * cells u v i) + ((m:ℝ)+1)*cells u v m ≤
      ∑ i ∈ range (m+1), cells u v i := by
  induction m with
  | zero => simp
  | succ m ih =>
    have hs := mul_le_mul_of_nonneg_left (cells_step hu hv m)
      (show 0 ≤ (m:ℝ)+1 by positivity)
    rw [sum_range_succ _ (m+1), sum_range_succ _ (m+1), Nat.cast_add_one]
    linarith only [ih, hs]

theorem off_moment (hu : 0 < u) (hv : 0 ≤ v) (m : ℕ) :
    v * (∑ i ∈ range (m+1), (i:ℝ) * cells u v i) ≤
      ∑ i ∈ range (m+1), cells u v i := by
  exact (le_add_of_nonneg_right (mul_nonneg (by positivity : 0 ≤ (m:ℝ)+1)
    (cells_pos hu hv m).le)).trans (off_moment_endpoint hu hv m)

end
end FixedRank.BulkCheck
