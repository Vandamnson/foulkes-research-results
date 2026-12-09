import BinaryTilt.Moments
import BinaryTilt.Budget

/-! Missing entries at the ends of the transverse lines have bounded
total cost, uniformly in both the width and number of lines. -/
namespace FixedRank.BinaryTilt
open Finset
noncomputable section

theorem cost_mono {q u : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hu : 0 ≤ u) (hu1 : u < 1) :
    Monotone (cost q u) := by
  apply monotone_nat_of_le_succ
  intro i
  unfold cost
  rw [sum_range_succ]
  refine le_add_of_nonneg_right (neg_nonneg.mpr (Real.log_nonpos ?_ ?_))
  · exact sub_nonneg.mpr ((mul_le_of_le_one_right hu (pow_le_one₀ hq.le hq1)).trans hu1.le)
  · exact sub_le_self _ (mul_nonneg hu (pow_nonneg hq.le _))

theorem padding {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ q : ℝ, 0 < q → q ≤ 1 → ∀ (u : ℕ → ℝ), (∀ j, 0 ≤ u j ∧ u j ≤ ρ ∧ u j ≤ ρ^j) →
      ∀ n N : ℕ, (∑ j ∈ range N, cost q (u j) n) ≤
      (∑ j ∈ range N, cost q (u j) (n-j)) + K := by
  obtain ⟨B,hB,hb⟩ := budget ρ hr hr1
  have hden := sub_pos.mpr hr1
  refine ⟨B/(1-ρ), div_pos hB hden, ?_⟩
  intro q hq hq1 u hu n N
  have h (j i : ℕ) : -Real.log (1-u j*q^i) ≤ ρ^j/(1-ρ) := by
    have hx := mul_le_of_le_one_right (hu j).1 (pow_le_one₀ hq.le hq1 (n:=i))
    have hy := sub_le_sub_left (hx.trans (hu j).2.1) 1
    have hp := hden.trans_le hy
    have hl := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
    rw [Real.log_inv] at hl
    refine hl.trans ?_
    rw [show (1-u j*q^i)⁻¹-1 = u j*q^i/(1-u j*q^i) by field_simp; ring]
    exact div_le_div₀ (pow_nonneg hr _) (hx.trans (hu j).2.2) hden hy
  calc
    _ ≤ ∑ j ∈ range N, (cost q (u j) (n-j) + (j:ℝ)*(ρ^j/(1-ρ))) :=
      sum_le_sum fun j _ => truncate _ _ (div_nonneg (pow_nonneg hr _) hden.le) (h j) n j
    _ ≤ _ := by
      rw [sum_add_distrib]
      simp_rw [← mul_div_assoc]
      rw [← Finset.sum_div]
      exact add_le_add_right (div_le_div_of_nonneg_right (hb N) hden.le) _

end
end FixedRank.BinaryTilt
