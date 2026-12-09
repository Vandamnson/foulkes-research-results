import BinaryTilt.Comparison

namespace FixedRank.BinaryTilt
open Finset
noncomputable section

def product (q z : ℝ) (u : ℕ → ℝ) (n N : ℕ) :=
  line q z (n+1) * Real.exp (tailCost q u n N)

theorem product_comparison {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ q z : ℝ, 0 < q → q ≤ 1 → 0 ≤ z → z < 1 →
      ∀ u : ℕ → ℝ, (∀ j, 0 ≤ u j ∧ u j ≤ ρ ∧ u j ≤ ρ^j) →
      ∀ a d N : ℕ, 0 < a → 0 < N →
      z^(a+d) * product q (ratio q a d*z) (fun j => ratio q a d*u j) (a+d) N ≤
        (ratio q a d*z)^a * product q z u a N * Real.exp (K-saving q (u 0) a d) := by
  obtain ⟨K,hK,h⟩ := tail_comparison hr hr1
  refine ⟨K,hK,?_⟩
  intro q z hq hq1 hz hz1 u hu a d N ha hN
  have hx := Real.exp_le_exp.mpr (h q hq hq1 u hu a d N ha hN)
  rw [Real.exp_add] at hx
  have hp := (ratio_bounds hq ha d).1
  have hl : 0 < line q z (a+1) := by
    rw [← exp_cost hq hq1 hz hz1]
    exact Real.exp_pos _
  have hb := mul_le_mul (line_comparison hq hq1 hz hz1 ha d) hx (Real.exp_pos _).le
    (mul_nonneg (pow_nonneg hp.le _) hl.le)
  unfold product
  rw [pow_add, mul_pow]
  convert mul_le_mul_of_nonneg_left hb (pow_nonneg hz a) using 1 <;> ring

end
end FixedRank.BinaryTilt
