import Bulk.Harmonic

/-! A fixed-cutoff variance bound in arbitrary rank. The hypothesis on
the second cost needs a constant for the chosen cutoff only. -/
namespace FixedRank.BulkCheck
open Real Finset
variable {a : ℕ} {u v C L : ℝ}

theorem normalized_floor (ha : 1 ≤ a) (hu : 0 < u) (hv : 0 ≤ v)
    (hL : 1 ≤ L) (hC : 1 ≤ C) (hcost : L*((a:ℝ)*v) ≤ C)
    (hcount : countLine a u v ≤ L*a) :
    1 ≤ u * (L * exp (2*C)) := by
  have hLp : 0 < L := by linarith
  have hCp : 0 < C := by linarith
  have hf := line_floor ha hu hv (div_pos hCp hLp)
    ((le_div_iff₀ hLp).mpr (by rwa [mul_comm])) hcount
  have he : C/L * (L+1) ≤ 2*C := by
    rw [div_mul_eq_mul_div, div_le_iff₀ hLp]
    linarith only [mul_le_mul_of_nonneg_left hL hCp.le]
  have hs := (div_le_iff₀ hLp).mp (hf.trans
    (mul_le_mul_of_nonneg_left (exp_le_exp.mpr he) hu.le))
  linarith only [hC, hs]

theorem normalized_variance {ι : Type*} (S : Finset ι) (x : ι → ℝ)
    (ha : 1 ≤ a) (hu : 0 < u) (hv : 0 ≤ v) (hL : 1 ≤ L) (hC : 1 ≤ C)
    (hcost : L*((a:ℝ)*v) ≤ C) (hcount : countLine a u v ≤ L*a)
    (hx : ∀ i ∈ S, u ≤ x i)
    (htotal : (∑ i ∈ S, cells (x i) 0 0) ≤ L*a) :
    (∑ i ∈ S, cells (x i) 0 0 * (1 + cells (x i) 0 0)) ≤
      (1 + exp (2*C)) * L^2 * a := by
  have hf := normalized_floor ha hu hv hL hC hcost hcount
  have hLp : 0 < L := by linarith
  have hb (i : ι) (hi : i ∈ S) : cells (x i) 0 0 ≤ L * exp (2*C) := by
    simp only [cells, mul_zero, add_zero]
    apply le_trans (one_div_le_one_div_of_le hu (by linarith [hx i hi, add_one_le_exp (x i)]))
    exact (div_le_iff₀ hu).mpr (by rwa [mul_comm])
  calc
    _ ≤ ∑ i ∈ S, cells (x i) 0 0 * (L*(1+exp (2*C))) := by
      refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_
        (cells_pos (hu.trans_le (hx i hi)) le_rfl 0).le
      linarith only [hL, hb i hi]
    _ ≤ (L*a) * (L*(1+exp (2*C))) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right htotal (by positivity)
    _ = _ := by ring

end FixedRank.BulkCheck
