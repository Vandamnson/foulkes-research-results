import Tilt.Product
import Tilt.Lag

/-! A uniform lower bound on the Bernoulli variances on one window
gives a phase-independent lower bound for the entire cosine deficit. -/
namespace FixedRank.Tilt
open Finset

theorem weighted_deficit {L m n : ℕ} {φ η c : ℝ}
    (hL : 2 ≤ L) (hη : 0 < η) (hπ : 2 * η ≤ Real.pi)
    (hsize : 3 * η ≤ (L : ℝ) * |φ|) (hφ : |φ| ≤ Real.pi)
    (hc : 0 ≤ c) (hm : m + L ≤ n) (p : ℕ → ℝ)
    (hp : ∀ i, 0 ≤ p i ∧ p i ≤ 1)
    (hw : ∀ i ∈ range L, c ≤ p (m + i) * (1 - p (m + i))) (α : ℝ) :
    c * L * (1 - Real.cos η) / 8 ≤
      ∑ i ∈ range n, p i * (1 - p i) * (1 - Real.cos (α + ((i : ℝ) + 1) * φ)) := by
  let A (i : ℕ) := p i * (1 - p i) * (1 - Real.cos (α + ((i : ℝ) + 1) * φ))
  have hA : ∀ i, 0 ≤ A i := fun i =>
    mul_nonneg (mul_nonneg (hp i).1 (sub_nonneg.mpr (hp i).2))
      (sub_nonneg.mpr (Real.cos_le_one _))
  let x := α + ((m : ℝ) + 1) * φ
  have hd := deficit hL hη hπ hsize hφ x
  calc
    c * L * (1 - Real.cos η) / 8
        ≤ c * ∑ i ∈ range L, (1 - Real.cos (x + (i : ℝ) * φ)) := by
          linarith only [mul_le_mul_of_nonneg_left hd hc]
    _ ≤ ∑ i ∈ range L, A (m + i) := by
          rw [Finset.mul_sum]
          refine sum_le_sum fun i hi => ?_
          have he : x + (i : ℝ) * φ = α + (((m + i : ℕ) : ℝ) + 1) * φ := by
            unfold x
            rw [Nat.cast_add]
            ring
          rw [he]
          exact mul_le_mul_of_nonneg_right (hw i hi) (sub_nonneg.mpr (Real.cos_le_one _))
    _ ≤ ∑ i ∈ range (m + L), A i := by
          rw [sum_range_add]
          exact le_add_of_nonneg_left (sum_nonneg fun i _ => hA i)
    _ ≤ ∑ i ∈ range n, A i :=
          sum_le_sum_of_subset_of_nonneg (range_mono hm) fun i _ _ => hA i

end FixedRank.Tilt
