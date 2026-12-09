import EdgeNormal.Cells
import EdgeNormal.Taylor

/-! A cubic approximation for any number of centered geometric factors,
valid without a pointwise small-angle restriction. -/
namespace FixedRank.EdgeNormal
open Finset Conditioned Extraction
noncomputable section

def cubic (m : ℝ) := m+m^2+m^3

theorem one_error {m : ℝ} (hm : 0 ≤ m) (t : ℝ) :
    ‖centered m t - (gaussian m t:ℂ)‖ ≤ 14*cubic m*|t|^3 := by
  let P : ℝ := 1-m*(1+m)*t^2/2
  have h := centered_taylor wave Moments.wave_taylor Variation.wave_bound m t hm (denominator hm t)
  have h₁ : ‖centered m t - (P:ℂ)‖ ≤ 10*cubic m*|t|^3 := by
    rw [centered,rarePhi,rareU,← mul_div_assoc,mul_one]
    unfold P
    push_cast
    exact h
  have h₂ : ‖(P:ℂ) - (gaussian m t:ℂ)‖ ≤ 4*cubic m*|t|^3 := by
    rw [norm_sub_rev,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs]
    exact exp_neg_sub_linear_bound m t hm
  exact (norm_sub_le_norm_sub_add_norm_sub _ (P:ℂ) _).trans
    ((add_le_add h₁ h₂).trans_eq (by ring))

theorem product_error {ι : Type*} (S : Finset ι) (m t : ι → ℝ) (hm : ∀ i ∈ S, 0 ≤ m i) :
    ‖(∏ i ∈ S, centered (m i) (t i)) - ((Real.exp (-(∑ i ∈ S,
       variance (m i)*(t i)^2)/2)):ℂ)‖ ≤ 14 * ∑ i ∈ S, cubic (m i)*|t i|^3 := by
  have h : (∏ i ∈ S, (gaussian (m i) (t i):ℂ)) =
      ((Real.exp (-(∑ i ∈ S, variance (m i)*(t i)^2)/2)):ℂ) := by
    rw [← Complex.ofReal_prod]
    unfold gaussian
    rw [← Real.exp_sum,sum_neg_distrib,← sum_div,neg_div]
  rw [← h,mul_sum]
  refine (prod_perturb S _ _ (fun i hi => centered_bound (hm i hi) _)
    (fun i hi => gaussian_bound (hm i hi) _)).trans ?_
  refine sum_le_sum fun i hi => ?_
  rw [← mul_assoc]
  exact one_error (hm i hi) _

end
end FixedRank.EdgeNormal
