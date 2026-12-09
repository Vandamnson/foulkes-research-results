import Saddle.Minimum
import Saddle.Differential

/-! Calibration for convex combinations of vertex costs with all pure directions
present. A positive target for each vertex suffices. -/
namespace FixedRank.Saddle
open Finset
noncomputable section
variable {K : Type*} [Fintype K] {n : ℕ}

theorem exists_calibration (c : K → Fin n → ℝ) (w : Fin n → ℝ)
    (hc : ∀ k i, 0 ≤ c k i) (hn : ∀ k, ∑ i, c k i = 1)
    (hpure : ∀ i, ∃ k, ∀ j, c k j = if j=i then 1 else 0) (hw : ∀ i, 0 < w i) :
    ∃ t : Fin n → ℝ, (∀ i, 0 < t i) ∧ (∀ k, 0 < cost c t k) ∧
      ∀ i, (∑ k, c k i / (Real.exp (cost c t k)-1)) = w i := by
  obtain ⟨t,ht,hmin⟩ := exists_local_min c w hc hn hpure hw
  have hpos (k) : 0 < cost c t k := by
    obtain ⟨i,hi⟩ : ∃ i, 0 < c k i := by
      by_contra! h
      have he : ∑ i, c k i = 0 := sum_eq_zero fun i _ => le_antisymm (h i) (hc k i)
      linarith only [he,hn k]
    exact (mul_pos hi (ht i)).trans_le
      (single_le_sum (f := fun j => c k j * t j) (fun j _ => mul_nonneg (hc k j) (ht j).le) (mem_univ i))
  exact ⟨t,ht,hpos,mean_equations c w t hmin hpos⟩

end
end FixedRank.Saddle
