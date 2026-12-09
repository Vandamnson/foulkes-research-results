import RareCells.Deletion

/-! Marked monomials and an unmarked coordinate. Removing a copy of the
unmarked coordinate keeps all marked occurrences and decreases the total
degree. This bounds the unmarked moment of the marked cells, including at
unit coordinate weight by the degree cap. -/
namespace FixedRank.RareCells
open Finset Concentration
noncomputable section
variable {d : ℕ}

def markedLetters (g : ℕ) (R : Finset (Fin (d+1))) : Finset (Letters d g) :=
  univ.filter fun v => 0 < rareDegree R v

def markedMass (g : ℕ) (z : ℝ) (x : Fin (d+1) → ℝ) (R : Finset (Fin (d+1))) : ℝ :=
  ∑ v ∈ markedLetters g R, geomMean z x v

def transverseMoment (g : ℕ) (z : ℝ) (x : Fin (d+1) → ℝ)
    (R : Finset (Fin (d+1))) (l : Fin (d+1)) : ℝ :=
  ∑ v ∈ markedLetters g R, (occ v l : ℝ) * geomMean z x v

theorem rareDegree_drop_unmarked {g : ℕ} {l : Fin (d+1)} {R : Finset (Fin (d+1))}
    (hl : l ∉ R) (v : Letters d g) : rareDegree R (drop l v) = rareDegree R v := by
  apply sum_congr rfl
  intro j hj
  exact occ_drop_of_ne v (fun h => hl (h ▸ hj))

theorem transverse_rec (g : ℕ) (R : Finset (Fin (d+1))) {l : Fin (d+1)} (hl : l ∉ R)
    {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    transverseMoment g z x R l ≤ x l * (transverseMoment g z x R l + markedMass g z x R) := by
  classical
  let S := markedLetters g R
  let P := S.filter fun v => 0 < occ v l
  let W (v : Letters d g) := ((occ v l : ℝ) + 1) * geomMean z x v
  have hP {v : Letters d g} (hv : v ∈ P) : 0 < occ v l := (mem_filter.mp hv).2
  have hW (v : Letters d g) : 0 ≤ W v :=
    mul_nonneg (by positivity) (geomMean_nonneg hz hz' hx v)
  have himage : P.image (drop l) ⊆ S := by
    intro w hw
    obtain ⟨v, hv, rfl⟩ := mem_image.mp hw
    have hm : 0 < rareDegree R v := (mem_filter.mp (mem_filter.mp hv).1).2
    exact mem_filter.mpr ⟨mem_univ _, by rwa [rareDegree_drop_unmarked hl v]⟩
  have hinj : Set.InjOn (drop l) (↑P : Set (Letters d g)) :=
    fun _ hv _ hw he => drop_inj (hP hv) (hP hw) he
  have hdrop : (∑ v ∈ P, W (drop l v)) ≤ ∑ v ∈ S, W v := by
    calc
      _ = ∑ v ∈ P.image (drop l), W v := (sum_image hinj).symm
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg himage fun v _ _ => hW v
  have hws : (∑ v ∈ S, W v) = transverseMoment g z x R l + markedMass g z x R := by
    simp only [W, S, transverseMoment, markedMass, add_mul, one_mul, sum_add_distrib]
  calc
    _ = ∑ v ∈ P, (occ v l : ℝ) * geomMean z x v := by
      symm
      apply sum_subset (filter_subset _ _)
      intro v hv hn
      have he : ¬ 0 < occ v l := fun h => hn (mem_filter.mpr ⟨hv, h⟩)
      rw [Nat.eq_zero_of_not_pos he, Nat.cast_zero, zero_mul]
    _ ≤ ∑ v ∈ P, x l * W (drop l v) := by
      refine sum_le_sum fun v hv => ?_
      have hnat : occ v l = occ (drop l v) l + 1 := by
        rw [occ_drop_self]
        exact (Nat.sub_add_cancel (hP hv)).symm
      have hreal : (occ v l : ℝ) = (occ (drop l v) l : ℝ) + 1 := by exact_mod_cast hnat
      rw [hreal]
      calc
        _ ≤ ((occ (drop l v) l : ℝ) + 1) * (x l * geomMean z x (drop l v)) :=
          mul_le_mul_of_nonneg_left (geomMean_drop hz hz' hx (hP hv)) (by positivity)
        _ = x l * W (drop l v) := by dsimp only [W]; ring
    _ = x l * ∑ v ∈ P, W (drop l v) := (mul_sum ..).symm
    _ ≤ x l * ∑ v ∈ S, W v := mul_le_mul_of_nonneg_left hdrop (hx l).1
    _ = _ := by rw [hws]

theorem transverse_ratio (g : ℕ) (R : Finset (Fin (d+1))) {l : Fin (d+1)} (hl : l ∉ R)
    {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (hlx : x l < 1) :
    transverseMoment g z x R l ≤ x l / (1-x l) * markedMass g z x R := by
  rw [div_mul_eq_mul_div, le_div_iff₀ (sub_pos.mpr hlx)]
  linarith only [transverse_rec g R hl hz hz' hx]

theorem transverse_cap (g : ℕ) (R : Finset (Fin (d+1))) (l : Fin (d+1))
    {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    transverseMoment g z x R l ≤ (g : ℝ) * markedMass g z x R := by
  unfold transverseMoment markedMass
  rw [mul_sum]
  apply sum_le_sum
  intro v _
  have he : occ v l ≤ g := Nat.le_of_lt_succ (v.val l).isLt
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast he) (geomMean_nonneg hz hz' hx v)


/-- Effective number of occurrences for one unmarked coordinate, including
the endpoint where the geometric-factor bound has zero denominator. -/
def transverseScale (g : ℕ) (y : ℝ) : ℝ :=
  if y < 1 then min (g : ℝ) (y / (1-y)) else g

theorem transverse_effective (g : ℕ) (R : Finset (Fin (d+1))) {l : Fin (d+1)} (hl : l ∉ R)
    {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    transverseMoment g z x R l ≤ transverseScale g (x l) * markedMass g z x R := by
  have hcap := transverse_cap g R l hz hz' hx
  by_cases h : x l < 1
  · by_cases hsmall : (g : ℝ) ≤ x l / (1-x l)
    · simpa only [transverseScale, ite_eq_left h, min_eq_left hsmall] using hcap
    · simpa only [transverseScale, ite_eq_left h, min_eq_right (le_of_not_ge hsmall)] using
        transverse_ratio g R hl hz hz' hx h
  · simpa only [transverseScale, ite_eq_right h] using hcap

end
end FixedRank.RareCells
