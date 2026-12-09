import BinaryTilt.Gap
import BinaryTilt.Padding

/-! The binary comparison and the gains from all remaining lines can
be combined before taking any limit. The padding constant is uniform in q. -/
namespace FixedRank.BinaryTilt
open Tilt Finset
noncomputable section

def saving (q v : ℝ) (a d : ℕ) := (1-ratio q a d)*v^2*br (q^2) a / 2

def tailCost (q : ℝ) (u : ℕ → ℝ) (n N : ℕ) :=
  ∑ j ∈ range N, cost q (u j) (n-j)

theorem tail_comparison {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ q : ℝ, 0 < q → q ≤ 1 → ∀ u : ℕ → ℝ,
      (∀ j, 0 ≤ u j ∧ u j ≤ ρ ∧ u j ≤ ρ^j) →
      ∀ a d N : ℕ, 0 < a → 0 < N →
      tailCost q (fun j => ratio q a d*u j) (a+d) N ≤
        tailCost q u a N + (K-saving q (u 0) a d) := by
  obtain ⟨K,hK,h⟩ := padding hr hr1
  refine ⟨K,hK,?_⟩
  intro q hq hq1 u hu a d N ha hN
  obtain ⟨hp,hp1⟩ := ratio_bounds hq ha d
  let v := fun j => ratio q a d*u j
  have ht (j : ℕ) : u j < 1 := (hu j).2.1.trans_lt hr1
  have hs (j : ℕ) : saving q (u j) a d ≤ cost q (u j) a - cost q (v j) (a+d-j) := by
    have hle := cost_mono hq hq1 (mul_nonneg hp.le (hu j).1)
      ((mul_le_of_le_one_left (hu j).1 hp1).trans_lt (ht j)) (Nat.sub_le (a+d) j)
    exact (discount hq hq1 (hu j).1 (ht j) ha d).trans (sub_le_sub_left hle _)
  have ht' : saving q (u 0) a d ≤ ∑ j ∈ range N, (cost q (u j) a - cost q (v j) (a+d-j)) := by
    refine (hs 0).trans (single_le_sum (f:=fun j => cost q (u j) a - cost q (v j) (a+d-j))
      (fun j _ => le_trans ?_ (hs j)) (mem_range.mpr hN))
    exact div_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.mpr hp1) (sq_nonneg _))
      (br_pos (pow_pos hq _) ha).le) (by norm_num)
  rw [sum_sub_distrib] at ht'
  change tailCost q v (a+d) N ≤ _
  unfold tailCost
  linarith only [ht',h q hq hq1 u hu a N]

end
end FixedRank.BinaryTilt
