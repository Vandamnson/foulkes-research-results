import Proxy.Majorant
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! A lower bound on the centered Gaussian over the actual torus box.
The coordinate intervals of length 2/s stay inside that box. -/
namespace FixedRank.TiltIntegral
open Finset Extraction Proxy
noncomputable section

theorem interval_lower {s : ℝ} (hs : 1 ≤ s) :
    Real.exp (-1) / Real.pi ≤
      ((∫ t in -Real.pi..Real.pi, Real.exp (-(s*t)^2)) / (2 * Real.pi)) * s := by
  let f := fun t : ℝ => Real.exp (-(s*t)^2)
  have hf : Continuous f := by unfold f; fun_prop
  have hs0 : 0 < s := zero_lt_one.trans_le hs
  have hl : 1/s ≤ Real.pi := (one_div_le_one_div_of_le zero_lt_one hs).trans
    (by linarith [Real.two_le_pi])
  have ha := neg_le_self (show 0 ≤ 1/s by positivity)
  have hadd : (∫ t in -(1/s)..1/s, Real.exp (-1)) ≤ ∫ t in -(1/s)..1/s, f t := by
    refine intervalIntegral.integral_mono_on ha (continuous_const.intervalIntegrable _ _)
      (hf.intervalIntegrable _ _) ?_
    intro t ht
    have hb : |s*t| ≤ 1 := by
      rw [abs_mul, abs_of_pos hs0]
      exact (mul_le_mul_of_nonneg_left (abs_le.mpr ht) hs0.le).trans_eq (mul_one_div_cancel hs0.ne')
    have hh := pow_le_pow_left₀ (abs_nonneg _) hb 2
    rw [sq_abs, one_pow] at hh
    exact Real.exp_le_exp.mpr (neg_le_neg hh)
  have hi := hadd.trans (intervalIntegral.integral_mono_interval (neg_le_neg hl) ha hl
    (Filter.Eventually.of_forall fun t => (Real.exp_pos _).le) (hf.intervalIntegrable _ _))
  rw [intervalIntegral.integral_const, smul_eq_mul] at hi
  refine le_trans ?_ (mul_le_mul_of_nonneg_right
    (div_le_div_of_nonneg_right hi (by positivity : 0 ≤ 2 * Real.pi)) hs0.le)
  exact le_of_eq (by field_simp; ring)

theorem lower (r : ℕ) {s : ℝ} (hs : 1 ≤ s) (E : (Fin r → ℝ) → ℝ) (he : Continuous E)
    (hb : ∀ θ, E θ ≤ ∑ i, (s * θ i)^2) :
    (Real.exp (-1) / Real.pi)^r ≤ (average r (fun θ => (Real.exp (-E θ) : ℂ))).re * s^r := by
  let f := fun t : ℝ => Real.exp (-(s*t)^2)
  have hf : Continuous f := by unfold f; fun_prop
  have hp := average_majorant (fun θ : Fin r → ℝ => ∏ i, (f (θ i) : ℂ))
    (fun θ => Real.exp (-E θ)) he.neg.rexp (by
      intro θ _
      rw [← Complex.ofReal_prod, Complex.norm_of_nonneg
        (prod_nonneg fun _ _ => (Real.exp_pos _).le)]
      rw [← Real.exp_sum, sum_neg_distrib]
      exact Real.exp_le_exp.mpr (neg_le_neg (hb θ)))
  rw [average_prod_separated (fun _ : Fin r => fun t => (f t:ℂ))
        (fun _ => Complex.continuous_ofReal.comp hf),
      prod_const, card_univ, Fintype.card_fin, mean_ofReal, norm_pow,
      Complex.norm_real, Real.norm_eq_abs] at hp
  have hl := (interval_lower hs).trans (mul_le_mul_of_nonneg_right (le_abs_self _)
    (zero_le_one.trans hs))
  have hh := pow_le_pow_left₀ (by positivity) hl r
  rw [mul_pow] at hh
  exact hh.trans (mul_le_mul_of_nonneg_right hp (pow_nonneg (zero_le_one.trans hs) _))

end
end FixedRank.TiltIntegral
