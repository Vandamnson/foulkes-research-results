import Extraction.Rare
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise

/-! Quantitative control when geometric cells are deleted or their phases change. -/
namespace FixedRank.Extraction
open Finset
noncomputable section

private theorem pert_denom {m : ℝ} {z : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1) :
    1 - rareU m z ≠ 0 := by
  intro h
  have hr := rareU_re hm hz
  rw [← sub_eq_zero.mp h, Complex.one_re] at hr
  norm_num at hr

theorem rarePhi_lipschitz {m : ℝ} {z w : ℂ} (hm : 0 ≤ m) (hz : ‖z‖ ≤ 1)
    (hw : ‖w‖ ≤ 1) : ‖rarePhi m z - rarePhi m w‖ ≤ m * ‖z-w‖ := by
  have he : rarePhi m z - rarePhi m w =
      ((m : ℂ)*(z-w)) * (rarePhi m z * rarePhi m w) := by
    unfold rarePhi
    field_simp [pert_denom hm hz, pert_denom hm hw]
    unfold rareU
    ring
  have hprod : ‖rarePhi m z‖ * ‖rarePhi m w‖ ≤ 1 :=
    (mul_le_mul (rarePhi_norm_le_one hm hz) (rarePhi_norm_le_one hm hw)
      (norm_nonneg _) zero_le_one).trans_eq (one_mul _)
  simp only [he, norm_mul, Complex.norm_of_nonneg hm]
  exact (mul_le_mul_of_nonneg_left hprod (mul_nonneg hm (norm_nonneg _))).trans_eq (mul_one _)

private theorem prod_perturb {ι : Type*} (S : Finset ι) (f g : ι → ℂ)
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

/-- Keep the cells in G with replacement phases w; omit the cells in S ∖ G. -/
theorem mixed_phase_error {ι : Type*} [DecidableEq ι] (S G : Finset ι) (hG : G ⊆ S)
    (m : ι → ℝ) (z w : ι → ℂ) (hm : ∀ i ∈ S, 0 ≤ m i)
    (hz : ∀ i ∈ S, ‖z i‖ ≤ 1) (hw : ∀ i ∈ G, ‖w i‖ ≤ 1) :
    ‖(∏ i ∈ S, rarePhi (m i) (z i)) - ∏ i ∈ G, rarePhi (m i) (w i)‖ ≤
      (∑ i ∈ G, m i * ‖z i-w i‖) + 2 * ∑ i ∈ S \ G, m i := by
  let g (i : ι) := if i ∈ G then rarePhi (m i) (w i) else 1
  have hg (i : ι) (hi : i ∈ S) : ‖g i‖ ≤ 1 := by
    by_cases h : i ∈ G
    · simpa only [g, ite_eq_left h] using rarePhi_norm_le_one (hm i hi) (hw i h)
    · simp [g, h]
  have hpg : (∏ i ∈ S, g i) = ∏ i ∈ G, rarePhi (m i) (w i) := by
    simp only [g, prod_ite_mem, inter_eq_right.mpr hG]
  rw [← hpg]
  apply (prod_perturb S _ g (fun i hi => rarePhi_norm_le_one (hm i hi) (hz i hi)) hg).trans
  rw [← sum_sdiff hG, add_comm, mul_sum]
  apply add_le_add
  · exact sum_le_sum fun i hi => by
      simpa only [g, ite_eq_left hi] using
        rarePhi_lipschitz (hm i (hG hi)) (hz i (hG hi)) (hw i hi)
  · refine sum_le_sum fun i hi => ?_
    obtain ⟨hs, hn⟩ := mem_sdiff.mp hi
    have h1 : rarePhi (m i) 1 = 1 := by simp [rarePhi, rareU]
    have h2 : ‖z i-1‖ ≤ 2 := by
      have h := norm_sub_le (z i) (1 : ℂ)
      rw [norm_one] at h
      linarith only [h, hz i hs]
    simp only [g, ite_eq_right hn]
    rw [← h1]
    exact (rarePhi_lipschitz (hm i hs) (hz i hs) (by simp)).trans
      ((mul_le_mul_of_nonneg_left h2 (hm i hs)).trans_eq (mul_comm _ _))

end
end FixedRank.Extraction
