import Shells.Common

/-! A geometric characteristic function is controlled by the real
part of its denominator. This estimate stays uniform at large mean. -/
namespace FixedRank.EdgeEnergy
open Extraction Conditioned Margin Real

theorem contraction {p : ℝ} (hp : 0 ≤ p) (hp1 : p < 1) (θ : ℝ) :
    ‖rarePhi (occ p) (wave θ)‖ ≤ Real.exp (-(p*(1-cos θ))/3) := by
  let t := p*(1-cos θ)
  have hc := sub_nonneg.mpr (cos_le_one θ)
  have ht : 0 ≤ t := mul_nonneg hp hc
  have ht2 : t ≤ 2 := (mul_le_of_le_one_left hc hp1.le).trans (by linarith [neg_one_le_cos θ])
  have hm : p ≤ occ p := by
    rw [occ,le_div_iff₀ (sub_pos.mpr hp1)]
    exact mul_le_of_le_one_right hp (sub_le_self _ hp)
  have hden : 1+t ≤ ‖1-rareU (occ p) (wave θ)‖ := by
    refine le_trans ?_ (Complex.re_le_norm _)
    rw [rareU,wave,mul_comm Complex.I,Complex.sub_re,Complex.one_re,Complex.re_ofReal_mul,
      Complex.sub_re, Complex.one_re,Complex.exp_ofReal_mul_I_re]
    unfold t
    linarith only [mul_le_mul_of_nonneg_right hm hc]
  have ht1 : 0 < 1+t := by positivity
  rw [rarePhi,norm_div,norm_one]
  refine (div_le_div_of_nonneg_left zero_le_one ht1 hden).trans ?_
  change 1 / (1+t) ≤ Real.exp (-t/3)
  refine le_trans ?_ (Real.add_one_le_exp _)
  rw [div_le_iff₀ ht1]
  nlinarith only [mul_nonneg ht (sub_nonneg.mpr ht2)]

end FixedRank.EdgeEnergy
