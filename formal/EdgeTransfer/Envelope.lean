import Weighted.Integral
import Weighted.Clipped

/-! Anisotropic torus integration by a product of three Cauchy kernels. -/
namespace FixedRank.EdgeTransfer
open Finset Weighted Extraction Proxy
noncomputable section

theorem ellipsoid {r : ℕ} (s : Fin r → ℝ) (hs : ∀ i, 0 < s i)
    {C : ℝ} (hc : 0 ≤ C) (F : (Fin r → ℝ) → ℂ)
    (hf : ∀ θ, (∀ i, |θ i| ≤ Real.pi) → ‖F θ‖ * (∏ i, (1+(s i * θ i)^2)) ≤ C) :
    ‖average r F‖ ≤ C * ∏ i, (1/s i) := by
  let G (θ : Fin r → ℝ) := C * ∏ i, cauchy (s i) (θ i)
  have hg : Continuous G := continuous_const.mul
    (continuous_finsetProd _ fun i _ => (cauchy_continuous (s i)).comp (continuous_apply i))
  refine (average_majorant F G hg ?_).trans ?_
  · intro θ hθ
    have h := hf θ (fun i => abs_le.mpr (hθ i))
    unfold G cauchy
    rw [prod_div_distrib,prod_const_one,← div_eq_mul_one_div]
    exact (le_div_iff₀ (prod_pos fun i _ => by positivity)).mpr h
  · unfold G
    have h := average_prod_separated (fun i : Fin r => fun t => (cauchy (s i) t : ℂ))
      (fun i => Complex.continuous_ofReal.comp (cauchy_continuous (s i)))
    simp only [Complex.ofReal_mul C,Complex.ofReal_prod,average_const_mul,h,Complex.mul_re,
      Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
    refine mul_le_mul_of_nonneg_left ((Complex.re_le_norm _).trans ?_) hc
    rw [norm_prod]
    exact prod_le_prod₀ (fun _ _ => norm_nonneg _) (fun i _ => mean_cauchy (hs i))

theorem coordinate {c : ℝ} (hc : 0 < c) (m r : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a : ℝ, 1 ≤ a → ∀ x : ℝ, 0 ≤ x → x ≤ Real.pi*a*Real.sqrt a →
      x^m * Real.exp (-(c * min (x^2) a)) * (1+x^2)^r ≤ C := by
  obtain ⟨C,hC,h⟩ := clipped_bound m r hc (by positivity : 0 < 1+Real.pi)
  refine ⟨C,hC,?_⟩
  intro a ha x hx hxa
  have ha0 : 0 ≤ a := zero_le_one.trans ha
  have he : x ≤ (1+Real.pi)*(1+min (x^2) a)^2 := by
    rcases le_total (x^2) a with hle | hle
    · rw [min_eq_left hle]
      have hp : x ≤ 1+x^2 := by nlinarith [sq_nonneg (x-1)]
      exact hp.trans ((le_self_pow₀ (le_add_of_nonneg_right (sq_nonneg _)) (by decide : 2 ≠ 0)).trans
        (le_mul_of_one_le_left (sq_nonneg _) (le_add_of_nonneg_right Real.pi_pos.le)))
    · rw [min_eq_right hle]
      have hs : Real.sqrt a ≤ a := by nlinarith [Real.sq_sqrt ha0]
      refine hxa.trans ?_
      rw [pow_two,← mul_assoc]
      exact mul_le_mul (mul_le_mul (by linarith) (by linarith) ha0 (by positivity))
        (by linarith) (Real.sqrt_nonneg _) (by positivity)
  have hm := le_min (sq_nonneg x) ha0
  have hb := h x (Real.sqrt (min (x^2) a)) hx (Real.sqrt_nonneg _)
    (by rwa [Real.sq_sqrt hm])
  rw [Real.sq_sqrt hm,mul_right_comm] at hb
  exact hb

end
end FixedRank.EdgeTransfer
