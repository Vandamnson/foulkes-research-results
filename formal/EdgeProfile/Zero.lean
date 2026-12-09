import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.MeasureTheory.Integral.Bochner.Basic

/-! The zero-frequency case retains a positive second moment. -/
namespace FixedRank.EdgeProfile
open MeasureTheory

theorem second_moment {b : ℝ} (hb : 0 < b) :
    Integrable (fun x : ℝ => x^2/2 * Real.exp (-b*x^2)) := by
  have he : Integrable (fun x : ℝ => x^2 * Real.exp (-b*x^2)) := by
    simpa only [Real.rpow_two] using
      integrable_rpow_mul_exp_neg_mul_sq hb (by norm_num : (-1:ℝ) < 2)
  simp_rw [div_mul_eq_mul_div]
  exact he.div_const 2

theorem second_pos {b : ℝ} (hb : 0 < b) :
    0 < ∫ x : ℝ, x^2/2 * Real.exp (-b*x^2) := by
  refine integral_pos_of_integrable_nonneg_nonzero (x:=1) (by fun_prop)
    (second_moment hb) (fun x => ?_) ?_
  · change 0 ≤ x^2/2 * Real.exp (-b*x^2)
    positivity
  · positivity

end FixedRank.EdgeProfile
