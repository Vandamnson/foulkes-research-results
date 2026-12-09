import RareCells.Deletion

/-! Deleting one occurrence from a monomial bounds the total mean contributed
by letters containing at least two occurrences in a designated set of coordinates. -/
namespace FixedRank.RareCells
open Finset Concentration
noncomputable section
variable {d g : ℕ}

/-- Expand the rare degree into its constituent occurrence counts before summing. -/
theorem degree_sum (R : Finset (Fin (d+1))) (S : Finset (Letters d g)) (f : Letters d g → ℝ) :
    (∑ v ∈ S, (rareDegree R v : ℝ) * f v) =
      ∑ j ∈ R, ∑ v ∈ S, (occ v j : ℝ) * f v := by
  simp only [rareDegree, Nat.cast_sum, sum_mul]
  exact sum_comm

theorem composite_coordinate (R : Finset (Fin (d+1))) {z : ℝ}
    {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1)
    (j : Fin (d+1)) (hj : j ∈ R) :
    (∑ v : Letters d g with 2 ≤ rareDegree R v, (occ v j : ℝ) * geomMean z x v) ≤
      (2 * x j) * (∑ v : Letters d g, (rareDegree R v : ℝ) * geomMean z x v) := by
  classical
  let S : Finset (Letters d g) := univ.filter fun v => 2 ≤ rareDegree R v
  let P := S.filter fun v => 0 < occ v j
  let W (v : Letters d g) := (rareDegree R v : ℝ) * geomMean z x v
  have hP {v : Letters d g} (hv : v ∈ P) : 0 < occ v j := (mem_filter.mp hv).2
  have hS {v : Letters d g} (hv : v ∈ P) : 2 ≤ rareDegree R v :=
    (mem_filter.mp (mem_filter.mp hv).1).2
  have hW (v : Letters d g) : 0 ≤ W v :=
    mul_nonneg (Nat.cast_nonneg _) (geomMean_nonneg hz hz' hx v)
  have hinj : Set.InjOn (drop j) (↑P : Set (Letters d g)) := by
    intro v hv w hw he
    exact drop_inj (hP hv) (hP hw) he
  have hdrop : (∑ v ∈ P, W (drop j v)) ≤ ∑ v, W v := by
    calc
      _ = ∑ w ∈ P.image (drop j), W w := (sum_image hinj).symm
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) fun v _ _ => hW v
  change (∑ v ∈ S, (occ v j : ℝ) * geomMean z x v) ≤ (2 * x j) * ∑ v, W v
  calc
    _ = ∑ v ∈ P, (occ v j : ℝ) * geomMean z x v := by
      symm
      apply sum_subset (filter_subset _ _)
      intro v hv hnot
      have h : ¬ 0 < occ v j := fun hp => hnot (mem_filter.mpr ⟨hv,hp⟩)
      rw [Nat.eq_zero_of_not_pos h, Nat.cast_zero, zero_mul]
    _ ≤ ∑ v ∈ P, (2 * x j) * W (drop j v) := by
      refine sum_le_sum fun v hv => ?_
      have hocc : occ v j ≤ rareDegree R v :=
        single_le_sum (fun i _ => Nat.zero_le (occ v i)) hj
      have hdeg := rareDegree_drop hj (hP hv)
      have hlarge := hS hv
      have hocc' : occ v j ≤ 2 * rareDegree R (drop j v) := by omega
      have hcast : (occ v j : ℝ) ≤ 2 * (rareDegree R (drop j v) : ℝ) := by exact_mod_cast hocc'
      calc
        _ ≤ (2 * (rareDegree R (drop j v) : ℝ)) * (x j * geomMean z x (drop j v)) :=
          mul_le_mul hcast (geomMean_drop hz hz' hx (hP hv)) (geomMean_nonneg hz hz' hx v)
            (mul_nonneg (by norm_num) (Nat.cast_nonneg _))
        _ = _ := by dsimp only [W]; ring
    _ = (2 * x j) * ∑ v ∈ P, W (drop j v) := (mul_sum ..).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left hdrop (mul_nonneg (by norm_num) (hx j).1)

/-- At any cap and any fugacity below one, multiple rare occurrences have total
mean at most twice the sum of the rare weights times the total rare mean. -/
theorem composite_mass_le (g : ℕ) (R : Finset (Fin (d+1))) {z : ℝ}
    {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    (∑ v : Letters d g with 2 ≤ rareDegree R v, (rareDegree R v : ℝ) * geomMean z x v) ≤
      2 * (∑ j ∈ R, x j) * (∑ v : Letters d g, (rareDegree R v : ℝ) * geomMean z x v) := by
  rw [degree_sum]
  calc
    _ ≤ ∑ j ∈ R, (2 * x j) * (∑ v : Letters d g, (rareDegree R v : ℝ) * geomMean z x v) :=
      sum_le_sum fun j hj => composite_coordinate R hz hz' hx j hj
    _ = _ := by rw [← sum_mul, ← mul_sum]

end
end FixedRank.RareCells
