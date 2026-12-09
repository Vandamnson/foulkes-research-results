import TiltBridge.Prefactor
import BinaryTilt.Product
namespace FixedRank.TiltBridge
open BinaryTilt Conditioned Finset
noncomputable section

theorem enlarged (q z t : ℝ) {a N : ℕ} (ha : a ≤ N) :
    tailCost q (shells z t) a N = ∑ j ∈ range a, cost q (shells z t j) (a-j) := by
  unfold tailCost
  symm
  apply sum_subset (range_mono ha)
  intro j _ hj
  have he := Nat.sub_eq_zero_of_le (le_of_not_gt (mt mem_range.mpr hj))
  simp [he,cost]

theorem identity {a N : ℕ} (ha : a ≤ N) {z : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1) :
    product (x 1) z (shells z (x 2)) a N = (prefactor a z x)⁻¹ := by
  rw [product, ← exp_cost (hx 1).1 (hx 1).2 hz.le hz1, enlarged _ _ _ ha, ← Real.exp_add,
    ← prefactor_log a hz hz1 hx hx0, Real.exp_neg, Real.exp_log (prefactor_pos a hz hz1 hx)]

theorem envelope {ρ z t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (ht : 0 < t) (ht1 : t ≤ 1) (htr : t ≤ ρ) (j : ℕ) :
    0 ≤ shells z t j ∧ shells z t j ≤ ρ ∧ shells z t j ≤ ρ^j := by
  have h := mul_le_of_le_one_left (pow_nonneg ht.le (j+1)) hz1.le
  refine ⟨mul_nonneg hz.le (pow_nonneg ht.le _),h.trans ?_,h.trans ?_⟩
  · exact (pow_le_of_le_one ht.le ht1 (Nat.succ_ne_zero j)).trans htr
  · exact (pow_le_pow_of_le_one ht.le ht1 (Nat.le_succ j)).trans (pow_le_pow_left₀ ht.le htr j)

end
end FixedRank.TiltBridge
