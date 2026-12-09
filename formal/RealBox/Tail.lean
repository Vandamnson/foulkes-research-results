import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

namespace FixedRank.RealBox

open MeasureTheory Set

theorem tail_bound (R : ℝ) (hR : 0 < R) (f : ℝ → ℝ) (hf : Integrable f)
    (hg : Integrable (fun x => x^2 * |f x|)) :
    |(∫ x : ℝ, f x) - ∫ x in -R..R, f x| ≤ (1/R^2) * ∫ x : ℝ, x^2 * |f x| := by
  have hle : -R ≤ R := by linarith
  rw [intervalIntegral.integral_of_le hle]
  have hS : MeasurableSet (Ioc (-R) R) := measurableSet_Ioc
  have hsplit := integral_add_compl hS hf
  have heq : (∫ x, f x) - ∫ x in Ioc (-R) R, f x = ∫ x in (Ioc (-R) R)ᶜ, f x := by
    linarith [hsplit]
  rw [heq]
  have hR2 : 0 < R^2 := by positivity
  calc |∫ x in (Ioc (-R) R)ᶜ, f x|
      ≤ ∫ x in (Ioc (-R) R)ᶜ, |f x| := by
        have := norm_integral_le_integral_norm (μ := volume.restrict (Ioc (-R) R)ᶜ) f
        simpa [Real.norm_eq_abs] using this
    _ ≤ ∫ x in (Ioc (-R) R)ᶜ, (1/R^2) * (x^2 * |f x|) := by
        apply setIntegral_mono_on hf.abs.integrableOn
          (hg.const_mul (1/R^2)).integrableOn hS.compl
        intro x hx
        have hx' : R ≤ |x| := by
          simp only [mem_compl_iff, mem_Ioc, not_and_or, not_lt, not_le] at hx
          rcases hx with h | h
          · linarith [neg_le_abs x]
          · linarith [le_abs_self x]
        have hx2 : R^2 ≤ x^2 := by
          nlinarith [mul_le_mul hx' hx' hR.le (abs_nonneg x), sq_abs x]
        calc |f x| = (1/R^2) * (R^2 * |f x|) := by
              rw [← mul_assoc, one_div_mul_cancel hR2.ne', one_mul]
          _ ≤ (1/R^2) * (x^2 * |f x|) := by
              apply mul_le_mul_of_nonneg_left _ (by positivity)
              exact mul_le_mul_of_nonneg_right hx2 (abs_nonneg _)
    _ = (1/R^2) * ∫ x in (Ioc (-R) R)ᶜ, x^2 * |f x| := integral_const_mul _ _
    _ ≤ (1/R^2) * ∫ x, x^2 * |f x| := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        exact setIntegral_le_integral hg
          (Filter.Eventually.of_forall fun x =>
            show (0:ℝ) ≤ x^2 * |f x| from by positivity)

end FixedRank.RealBox
