import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.LinearCombination

namespace FixedRank.EdgeProfile

open MeasureTheory

theorem gauss_sin_cos (b c : ℝ) (hb : 0 < b) :
    2*b * (∫ x : ℝ, x * Real.sin (c*x) * Real.exp (-b*x^2)) =
      c * ∫ x : ℝ, Real.cos (c*x) * Real.exp (-b*x^2) := by
  -- derivatives
  have hu : ∀ x : ℝ, HasDerivAt (fun x => Real.sin (c*x)) (Real.cos (c*x) * c) x := by
    intro x
    have h := ((hasDerivAt_id' x).const_mul c).sin
    simpa using h
  have hv : ∀ x : ℝ, HasDerivAt (fun x => Real.exp (-b*x^2))
      (-2*b*(x*Real.exp (-b*x^2))) x := by
    intro x
    have h := (((hasDerivAt_id' x).pow 2).const_mul (-b)).exp
    convert! h using 1
    norm_num
    ring
  -- integrability
  have hE : Integrable (fun x : ℝ => Real.exp (-b*x^2)) := integrable_exp_neg_mul_sq hb
  have hI1 : Integrable (fun x : ℝ => -2*b*(x*Real.exp (-b*x^2))) :=
    (integrable_mul_exp_neg_mul_sq hb).const_mul (-2*b)
  have h1 : Integrable (fun x : ℝ => Real.sin (c*x) * (-2*b*(x*Real.exp (-b*x^2)))) := by
    refine hI1.mono ?_ ?_
    · exact (by fun_prop : Continuous fun x : ℝ =>
        Real.sin (c*x) * (-2*b*(x*Real.exp (-b*x^2)))).aestronglyMeasurable
    · refine ae_of_all _ (fun x => ?_)
      show ‖Real.sin (c*x) * (-2*b*(x*Real.exp (-b*x^2)))‖ ≤ ‖-2*b*(x*Real.exp (-b*x^2))‖
      rw [norm_mul]
      exact mul_le_of_le_one_left (norm_nonneg _)
        (by rw [Real.norm_eq_abs]; exact Real.abs_sin_le_one _)
  have h2 : Integrable (fun x : ℝ => Real.cos (c*x) * c * Real.exp (-b*x^2)) := by
    refine (hE.const_mul c).mono ?_ ?_
    · exact (by fun_prop : Continuous fun x : ℝ =>
        Real.cos (c*x) * c * Real.exp (-b*x^2)).aestronglyMeasurable
    · refine ae_of_all _ (fun x => ?_)
      show ‖Real.cos (c*x) * c * Real.exp (-b*x^2)‖ ≤ ‖c * Real.exp (-b*x^2)‖
      rw [mul_assoc, norm_mul]
      exact mul_le_of_le_one_left (norm_nonneg _)
        (by rw [Real.norm_eq_abs]; exact Real.abs_cos_le_one _)
  have h3 : Integrable (fun x : ℝ => Real.sin (c*x) * Real.exp (-b*x^2)) := by
    refine hE.mono ?_ ?_
    · exact (by fun_prop : Continuous fun x : ℝ =>
        Real.sin (c*x) * Real.exp (-b*x^2)).aestronglyMeasurable
    · refine ae_of_all _ (fun x => ?_)
      show ‖Real.sin (c*x) * Real.exp (-b*x^2)‖ ≤ ‖Real.exp (-b*x^2)‖
      rw [norm_mul]
      exact mul_le_of_le_one_left (norm_nonneg _)
        (by rw [Real.norm_eq_abs]; exact Real.abs_sin_le_one _)
  -- integration by parts
  have key := integral_mul_deriv_eq_deriv_mul_of_integrable
    (u := fun x : ℝ => Real.sin (c*x))
    (v := fun x : ℝ => Real.exp (-b*x^2))
    (u' := fun x : ℝ => Real.cos (c*x) * c)
    (v' := fun x : ℝ => -2*b*(x*Real.exp (-b*x^2)))
    (fun x _ => hu x) (fun x _ => hv x) h1 h2 h3
  have key' : ∫ x : ℝ, Real.sin (c*x) * (-2*b*(x*Real.exp (-b*x^2))) =
      -∫ x : ℝ, Real.cos (c*x) * c * Real.exp (-b*x^2) := key
  have h4 : ∫ x : ℝ, Real.sin (c*x) * (-2*b*(x*Real.exp (-b*x^2))) =
      -2*b * ∫ x : ℝ, x * Real.sin (c*x) * Real.exp (-b*x^2) := by
    rw [← integral_const_mul]
    congr 1
    funext x
    ring
  have h5 : ∫ x : ℝ, Real.cos (c*x) * c * Real.exp (-b*x^2) =
      c * ∫ x : ℝ, Real.cos (c*x) * Real.exp (-b*x^2) := by
    rw [← integral_const_mul]
    congr 1
    funext x
    ring
  rw [h4, h5] at key'
  linear_combination -key'

end FixedRank.EdgeProfile
