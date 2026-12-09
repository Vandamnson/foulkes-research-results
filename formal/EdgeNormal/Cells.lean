import EdgeEnergy.Joint
import Variation.Bounds
import Moments.Taylor

/-! Centered factors for the independent geometric occupation numbers. -/
namespace FixedRank.EdgeNormal
open Finset Conditioned Extraction
noncomputable section

def centered (m t : ℝ) : ℂ := wave (-m*t) * rarePhi m (wave t)
def variance (m : ℝ) := m*(1+m)
def gaussian (m t : ℝ) := Real.exp (-(variance m*t^2/2))

theorem centered_bound {m : ℝ} (hm : 0 ≤ m) (t : ℝ) : ‖centered m t‖ ≤ 1 := by
  rw [centered,norm_mul,wave_norm,one_mul]
  exact rarePhi_norm_le_one hm (wave_norm t).le

theorem gaussian_bound {m : ℝ} (hm : 0 ≤ m) (t : ℝ) : ‖(gaussian m t:ℂ)‖ ≤ 1 := by
  rw [gaussian,Complex.norm_of_nonneg (Real.exp_pos _).le,Real.exp_le_one_iff]
  unfold variance
  exact neg_nonpos.mpr (by positivity)

theorem denominator {m : ℝ} (hm : 0 ≤ m) (t : ℝ) : 1 ≤ ‖1 - rareU m (wave t)‖ := by
  refine le_trans ?_ (Complex.re_le_norm _)
  rw [Complex.sub_re,Complex.one_re]
  linarith only [rareU_re hm (wave_norm t).le]

theorem prod_perturb {ι : Type*} (S : Finset ι) (f g : ι → ℂ)
    (hf : ∀ i ∈ S, ‖f i‖ ≤ 1) (hg : ∀ i ∈ S, ‖g i‖ ≤ 1) :
    ‖(∏ i ∈ S, f i) - ∏ i ∈ S, g i‖ ≤ ∑ i ∈ S, ‖f i-g i‖ := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih =>
    have hGS : ‖∏ j ∈ S, g j‖ ≤ 1 :=
      (Finset.norm_prod_le S g).trans (prod_le_one₀ (fun _ _ => norm_nonneg _)
        (fun j hj => hg j (mem_insert_of_mem hj)))
    have hF := hf i (mem_insert_self i S)
    have hIH := ih (fun j hj => hf j (mem_insert_of_mem hj))
      (fun j hj => hg j (mem_insert_of_mem hj))
    rw [prod_insert hi, prod_insert hi, sum_insert hi]
    apply (norm_sub_le_norm_sub_add_norm_sub _ (f i * ∏ j ∈ S, g j) _).trans
    rw [← mul_sub, ← sub_mul, norm_mul, norm_mul, add_comm]
    exact add_le_add ((mul_le_mul_of_nonneg_left hGS (norm_nonneg _)).trans_eq (mul_one _))
      (((mul_le_mul_of_nonneg_right hF (norm_nonneg _)).trans_eq (one_mul _)).trans hIH)

end
end FixedRank.EdgeNormal
