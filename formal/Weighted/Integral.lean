import Weighted.Cauchy
import Decay.Uniform
import Proxy.Majorant

/-! A radial polynomial envelope integrates on the correct scale
by comparison with a product of one-dimensional Cauchy kernels. -/
namespace FixedRank.Weighted
open Finset Extraction Decay Proxy
noncomputable section
variable {d : ℕ}

theorem cauchy_product {s : ℝ} (hs : 0 < s) (θ : Fin (d+1) → ℝ) :
    1 / (1+(s * radius θ)^2)^(d+1) ≤ ∏ i, cauchy s (θ i) := by
  calc
    _ = ∏ _i : Fin (d+1), 1 / (1+(s * radius θ)^2) := by
      rw [prod_const, card_univ, Fintype.card_fin, div_pow, one_pow]
    _ ≤ _ := by
      refine prod_le_prod₀ (fun _ _ => by positivity) fun i _ => ?_
      unfold cauchy
      refine one_div_le_one_div_of_le (by positivity) (add_le_add le_rfl ?_)
      rw [← sq_abs (s * θ i), abs_mul, abs_of_pos hs]
      exact pow_le_pow_left₀ (by positivity) (mul_le_mul_of_nonneg_left (radius_le θ i) hs.le) _

theorem integrate_envelope {s C : ℝ} (hs : 0 < s) (hc : 0 ≤ C)
    (F : (Fin (d+1) → ℝ) → ℂ)
    (hf : ∀ θ, (∀ i, |θ i| ≤ Real.pi) → ‖F θ‖ * (1+(s * radius θ)^2)^(d+1) ≤ C) :
    ‖average (d+1) F‖ ≤ C * (1/s)^(d+1) := by
  let G (θ : Fin (d+1) → ℝ) := C * ∏ i, cauchy s (θ i)
  have hg : Continuous G := continuous_const.mul
    (continuous_finsetProd _ fun i _ => (cauchy_continuous s).comp (continuous_apply i))
  refine (average_majorant F G hg ?_).trans ?_
  · intro θ hθ
    have hθ' : ∀ i, |θ i| ≤ Real.pi := fun i => abs_le.mpr (hθ i)
    have h := (le_div_iff₀ (by positivity : 0 < (1+(s * radius θ)^2)^(d+1))).mpr (hf θ hθ')
    rw [div_eq_mul_one_div] at h
    exact h.trans (mul_le_mul_of_nonneg_left (cauchy_product hs θ) hc)
  · unfold G
    simp only [Complex.ofReal_mul C]
    rw [average_const_mul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
    exact mul_le_mul_of_nonneg_left ((Complex.re_le_norm _).trans (average_cauchy _ hs)) hc

end
end FixedRank.Weighted
