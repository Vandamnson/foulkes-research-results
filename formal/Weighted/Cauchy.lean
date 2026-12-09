import Extraction.AverageBounds
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! The product of one-dimensional Cauchy kernels has normalized torus
average bounded by an inverse power of its scale. -/
namespace FixedRank.Weighted
open Finset Extraction
noncomputable section

def cauchy (s t : ℝ) : ℝ := 1 / (1 + (s * t)^2)

theorem cauchy_continuous (s : ℝ) : Continuous (cauchy s) := by
  unfold cauchy
  exact continuous_const.div (by fun_prop) (fun t => by positivity)

theorem cauchy_pos (s t : ℝ) : 0 < cauchy s t := by
  unfold cauchy
  positivity

theorem mean_cauchy {s : ℝ} (hs : 0 < s) :
    ‖mean (fun t => (cauchy s t : ℂ))‖ ≤ 1 / s := by
  have hI : (∫ t in -Real.pi..Real.pi, cauchy s t) =
      s⁻¹ * (Real.arctan (s * Real.pi) - Real.arctan (s * -Real.pi)) := by
    calc
      _ = s⁻¹ • (∫ t in s * -Real.pi..s * Real.pi, (1 : ℝ) / (1 + t^2)) :=
        intervalIntegral.integral_comp_mul_left (fun t : ℝ => 1 / (1 + t^2)) hs.ne'
      _ = _ := by rw [smul_eq_mul, integral_one_div_one_add_sq]
  have hA : |Real.arctan (s * Real.pi) - Real.arctan (s * -Real.pi)| ≤
      2 * Real.pi := by
    apply abs_le.mpr
    constructor
    · linarith [Real.pi_pos, Real.neg_pi_div_two_lt_arctan (s * Real.pi),
        Real.arctan_lt_pi_div_two (s * -Real.pi)]
    · linarith [Real.pi_pos, Real.arctan_lt_pi_div_two (s * Real.pi),
        Real.neg_pi_div_two_lt_arctan (s * -Real.pi)]
  have hπ : 0 < 2 * Real.pi := mul_pos zero_lt_two Real.pi_pos
  have hn : ‖2 * (Real.pi : ℂ)‖ = 2 * Real.pi := by
    rw [show 2 * (Real.pi : ℂ) = ((2 * Real.pi : ℝ) : ℂ) by simp,
      Complex.norm_of_nonneg hπ.le]
  rw [mean, Complex.norm_div, hn, intervalIntegral.integral_ofReal, hI,
    Complex.norm_real, Real.norm_eq_abs, abs_mul, abs_of_pos (inv_pos.mpr hs),
    div_le_iff₀ hπ, one_div]
  exact mul_le_mul_of_nonneg_left hA (inv_pos.mpr hs).le

theorem average_cauchy (r : ℕ) {s : ℝ} (hs : 0 < s) :
    ‖average r (fun θ => ((∏ i, cauchy s (θ i) : ℝ) : ℂ))‖ ≤ (1 / s)^r := by
  have h := average_prod_separated (fun _ : Fin r => fun t => (cauchy s t : ℂ))
    (fun _ => Complex.continuous_ofReal.comp (cauchy_continuous s))
  simp only [Complex.ofReal_prod, h, prod_const, card_univ, Fintype.card_fin, norm_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) (mean_cauchy hs) r

end
end FixedRank.Weighted
