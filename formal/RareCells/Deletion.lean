import Concentration.Monomials

/-! Removing a specified coordinate from a monomial preserves the simplex
of degree at most g. On its positive support the deletion is injective.
The geometric mean decreases by at least the cost of the removed factor
when the monomial is restored. -/
namespace FixedRank.RareCells
open Finset
open Concentration (Letters)
noncomputable section
variable {d g : ℕ}

def occ (v : Letters d g) (j : Fin (d+1)) : ℕ := (v.val j).val

private def lowered (j : Fin (d+1)) (v : Letters d g) (i : Fin (d+1)) : Fin (g+1) :=
  ⟨occ v i - (if i = j then 1 else 0),
    lt_of_le_of_lt (Nat.sub_le _ _) (v.val i).isLt⟩

def drop (j : Fin (d+1)) (v : Letters d g) : Letters d g :=
  ⟨lowered j v, (sum_le_sum (fun i _ => Nat.sub_le (occ v i) (if i = j then 1 else 0))).trans v.property⟩

theorem occ_drop (j : Fin (d+1)) (v : Letters d g) (i : Fin (d+1)) :
    occ (drop j v) i = occ v i - (if i = j then 1 else 0) := rfl

@[simp] theorem occ_drop_self (j : Fin (d+1)) (v : Letters d g) :
    occ (drop j v) j = occ v j - 1 := by simp [occ_drop]

theorem occ_drop_of_ne (v : Letters d g) {i j : Fin (d+1)} (h : i ≠ j) :
    occ (drop j v) i = occ v i := by simp [occ_drop, h]

theorem occ_split {j : Fin (d+1)} {v : Letters d g} (hv : 0 < occ v j) (i : Fin (d+1)) :
    occ v i = occ (drop j v) i + (if i = j then 1 else 0) := by
  by_cases h : i = j
  · subst i
    rw [occ_drop_self, ite_eq_left (rfl : j = j)]
    exact (Nat.sub_add_cancel hv).symm
  · simp [h, occ_drop_of_ne v h]

theorem drop_inj {j : Fin (d+1)} {v w : Letters d g} (hv : 0 < occ v j) (hw : 0 < occ w j)
    (h : drop j v = drop j w) : v = w := by
  apply Subtype.ext
  funext i
  apply Fin.ext
  change occ v i = occ w i
  rw [occ_split hv i, occ_split hw i, h]

theorem drop_injOn (j : Fin (d+1)) :
    Set.InjOn (drop (g := g) j) {v | 0 < occ v j} :=
  fun _ hv _ hw h => drop_inj hv hw h

def rareDegree (R : Finset (Fin (d+1))) (v : Letters d g) : ℕ := ∑ i ∈ R, occ v i

theorem rareDegree_drop {R : Finset (Fin (d+1))} {j : Fin (d+1)} {v : Letters d g}
    (hj : j ∈ R) (hv : 0 < occ v j) : rareDegree R (drop j v) + 1 = rareDegree R v := by
  calc
    _ = (∑ i ∈ R, occ (drop j v) i) + ∑ i ∈ R, (if i = j then 1 else 0 : ℕ) := by
      simp [rareDegree, hj]
    _ = ∑ i ∈ R, (occ (drop j v) i + (if i = j then 1 else 0)) := by rw [sum_add_distrib]
    _ = _ := sum_congr rfl fun i _ => (occ_split hv i).symm

def param (z : ℝ) (x : Fin (d+1) → ℝ) (v : Letters d g) : ℝ :=
  z * ∏ i, x i ^ occ v i

def geomMean (z : ℝ) (x : Fin (d+1) → ℝ) (v : Letters d g) : ℝ :=
  param z x v / (1 - param z x v)

theorem param_drop (z : ℝ) (x : Fin (d+1) → ℝ) {j : Fin (d+1)} {v : Letters d g}
    (hv : 0 < occ v j) : param z x v = x j * param z x (drop j v) := by
  have hm : (∏ i, x i ^ occ v i) = (∏ i, x i ^ occ (drop j v) i) * x j := by
    calc
      _ = ∏ i, x i ^ occ (drop j v) i * (if i = j then x j else 1) := by
        refine prod_congr rfl fun i _ => ?_
        rw [occ_split hv i, pow_add]
        by_cases h : i = j <;> simp [h]
      _ = _ := by rw [prod_mul_distrib]; simp
  unfold param
  rw [hm]
  ac_rfl

theorem param_bounds {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (v : Letters d g) :
    0 ≤ param z x v ∧ param z x v < 1 := by
  have hp : (∏ i, x i ^ occ v i) ≤ 1 := prod_le_one₀
    (fun i _ => pow_nonneg (hx i).1 _) (fun i _ => pow_le_one₀ (hx i).1 (hx i).2)
  exact ⟨mul_nonneg hz.le (prod_nonneg fun i _ => pow_nonneg (hx i).1 _),
    ((mul_le_mul_of_nonneg_left hp hz.le).trans_eq (mul_one z)).trans_lt hz'⟩

theorem geomMean_nonneg {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (v : Letters d g) : 0 ≤ geomMean z x v := by
  obtain ⟨h0, h1⟩ := param_bounds hz hz' hx v
  exact div_nonneg h0 (sub_nonneg.mpr h1.le)

theorem geomMean_drop {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) {j : Fin (d+1)} {v : Letters d g} (hv : 0 < occ v j) :
    geomMean z x v ≤ x j * geomMean z x (drop j v) := by
  obtain ⟨h0, h1⟩ := param_bounds hz hz' hx (drop j v)
  have hm : param z x v ≤ param z x (drop j v) := by
    rw [param_drop z x hv]
    exact mul_le_of_le_one_left h0 (hx j).2
  calc
    _ ≤ param z x v / (1 - param z x (drop j v)) := div_le_div_of_nonneg_left
      (param_bounds hz hz' hx v).1 (sub_pos.mpr h1) (sub_le_sub_left hm 1)
    _ = _ := by rw [param_drop z x hv, geomMean, mul_div_assoc]

end
end FixedRank.RareCells
