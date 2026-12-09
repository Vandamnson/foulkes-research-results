import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

namespace FixedRank.Diagonal

open MeasureTheory Set

theorem tail_bound {t L R b : ℝ} (ht : 0 < t) (hb : 0 ≤ b) (hl : L ≤ -b) (hr : b ≤ R)
    (F : ℝ → ℂ) (hi : Integrable F) (hF : ∀ x, ‖F x‖ ≤ Real.exp (-(t/2) * x^2)) :
    ‖(∫ x in L..R, F x) - (∫ x : ℝ, F x)‖ ≤
      Real.exp (-(t/4)*b^2) * Real.sqrt (Real.pi / (t/4)) := by
  have hLR : L ≤ R := by linarith
  have ht4 : 0 < t / 4 := by linarith
  have hSm : MeasurableSet (Ioc L R) := measurableSet_Ioc
  have hsplit :
      (∫ x in Ioc L R, F x) + (∫ x in (Ioc L R)ᶜ, F x) = ∫ x : ℝ, F x :=
    integral_add_compl hSm hi
  have hdiff :
      (∫ x in L..R, F x) - (∫ x : ℝ, F x) = -(∫ x in (Ioc L R)ᶜ, F x) := by
    rw [intervalIntegral.integral_of_le hLR, ← hsplit]
    ring
  rw [hdiff, norm_neg]
  have hg : Integrable
      (fun x : ℝ => Real.exp (-(t/4)*b^2) * Real.exp (-(t/4) * x^2)) :=
    (integrable_exp_neg_mul_sq ht4).const_mul _
  calc ‖∫ x in (Ioc L R)ᶜ, F x‖
      ≤ ∫ x in (Ioc L R)ᶜ, ‖F x‖ := norm_integral_le_integral_norm _
    _ ≤ ∫ x in (Ioc L R)ᶜ, Real.exp (-(t/4)*b^2) * Real.exp (-(t/4) * x^2) := by
        apply integral_mono_ae hi.norm.integrableOn hg.integrableOn
        filter_upwards [ae_restrict_mem hSm.compl] with x hx
        have hx' : ¬ (L < x ∧ x ≤ R) := hx
        have hx2 : b^2 ≤ x^2 := by
          by_cases h1 : L < x
          · have h2 : R < x := not_le.mp (fun h => hx' ⟨h1, h⟩)
            nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ x - b)
              (by linarith : (0:ℝ) ≤ x + b)]
          · have h2 : x ≤ L := not_lt.mp h1
            nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ -x - b)
              (by linarith : (0:ℝ) ≤ -x + b)]
        have key : Real.exp (-(t/2) * x^2) ≤
            Real.exp (-(t/4)*b^2) * Real.exp (-(t/4) * x^2) := by
          rw [← Real.exp_add]
          apply Real.exp_le_exp.mpr
          nlinarith [mul_nonneg ht4.le (sub_nonneg.mpr hx2)]
        exact (hF x).trans key
    _ ≤ ∫ x : ℝ, Real.exp (-(t/4)*b^2) * Real.exp (-(t/4) * x^2) :=
        setIntegral_le_integral hg
          (Filter.Eventually.of_forall fun x =>
            (mul_pos (Real.exp_pos _) (Real.exp_pos _)).le)
    _ = Real.exp (-(t/4)*b^2) * Real.sqrt (Real.pi / (t/4)) := by
        rw [integral_const_mul, integral_gaussian]

end FixedRank.Diagonal

