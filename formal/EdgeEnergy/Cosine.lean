import EdgeEnergy.Arithmetic
import Tilt.Lag
import Mathlib.Analysis.Real.Pi.Bounds

/-! Quadratic bounds on a cosine deficit on and off the principal interval. -/
namespace FixedRank.EdgeEnergy
open Real Finset

theorem cosine_lower (v : ℝ) (hv : |v| ≤ π) : v^2 ≤ 8*(1-cos v) := by
  have hp : 0 < π^2 := by positivity
  have hpi : π^2 ≤ 16 := by nlinarith only [pi_pos,pi_lt_four]
  have hk : (1:ℝ)/8 ≤ 2/π^2 := by
    rw [le_div_iff₀ hp]
    linarith only [hpi]
  linarith only [mul_le_mul_of_nonneg_right hk (sq_nonneg v),cos_le_one_sub_mul_cos_sq hv]

theorem cosine_upper (v : ℝ) : 1-cos v ≤ v^2 := by
  have h := cos_two_mul_eq_one_sub (v/2)
  rw [mul_div_cancel₀ v (by norm_num : (2:ℝ) ≠ 0)] at h
  have hs := pow_le_pow_left₀ (abs_nonneg _) (abs_sin_le_abs : |sin (v/2)| ≤ |v/2|) 2
  rw [sq_abs,sq_abs] at hs
  linarith only [hs,h,sq_nonneg v]

end FixedRank.EdgeEnergy
