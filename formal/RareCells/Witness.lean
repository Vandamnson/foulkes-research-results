import RareCells.Deletion
import Tilt.Brackets
import Mathlib.Algebra.BigOperators.Fin

/-! The monomials t e_k + e_j for t < g lie in the full simplex.
Their contributions give a geometric series lower bound on the expected
occupation of coordinate j, also when j and k are the same coordinate. -/
namespace FixedRank.RareCells
open Finset
open Concentration (Letters)
noncomputable section
variable {d g : ℕ}

def witness (j k : Fin (d+1)) (t : Fin g) : Letters d g := by
  let w (i : Fin (d+1)) : ℕ := (if i = k then t.val else 0) + (if i = j then 1 else 0)
  have ht := t.isLt
  have hb (i : Fin (d+1)) : w i < g+1 := by
    unfold w
    split_ifs <;> omega
  refine ⟨fun i => ⟨w i, hb i⟩, ?_⟩
  change (∑ i, w i) ≤ g
  simp [w, sum_add_distrib]

theorem occ_witness (j k : Fin (d+1)) (t : Fin g) (i : Fin (d+1)) :
    occ (witness j k t) i = (if i = k then t.val else 0) + (if i = j then 1 else 0) := rfl

theorem witness_injective (j k : Fin (d+1)) : Function.Injective (witness (g := g) j k) := by
  intro t s h
  have he := congrArg (fun v => occ v k) h
  simp only [occ_witness, Nat.add_right_cancel_iff] at he
  exact Fin.ext he

private theorem product_single (x : Fin (d+1) → ℝ) (j : Fin (d+1)) (t : ℕ) :
    (∏ i, x i ^ (if i = j then t else 0)) = x j ^ t := by
  calc
    _ = ∏ i, (if i = j then x j ^ t else 1) := by
      refine prod_congr rfl fun i _ => ?_
      by_cases h : i = j <;> simp [h]
    _ = _ := by simp

theorem param_witness (z : ℝ) (x : Fin (d+1) → ℝ) (j k : Fin (d+1)) (t : Fin g) :
    param z x (witness j k t) = z * x k ^ t.val * x j := by
  simp only [param, occ_witness, pow_add, prod_mul_distrib, product_single, pow_one, mul_assoc]

theorem param_le_mean {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (v : Letters d g) : param z x v ≤ geomMean z x v := by
  obtain ⟨h0,h1⟩ := param_bounds hz hz' hx v
  apply (le_div_iff₀ (sub_pos.mpr h1)).mpr
  exact (mul_le_mul_of_nonneg_left (sub_le_self 1 h0) h0).trans_eq (mul_one _)

theorem witness_bound {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (j k : Fin (d+1)) :
    z * Tilt.br (x k) g * x j ≤ ∑ v : Letters d g, (occ v j : ℝ) * geomMean z x v := by
  classical
  have he : z * Tilt.br (x k) g * x j = ∑ t : Fin g, z * x k ^ t.val * x j := by
    rw [Tilt.br, ← Fin.sum_univ_eq_sum_range, mul_sum, sum_mul]
  rw [he]
  refine sum_le_sum_of_injOn (witness j k) (witness_injective j k).injOn (subset_univ _) ?_ ?_
  · intro t _
    have hp : 1 ≤ occ (witness j k t) j := by simp [occ_witness]
    have hG := geomMean_nonneg hz hz' hx (witness j k t)
    calc
      _ = param z x (witness j k t) := (param_witness z x j k t).symm
      _ ≤ _ := (param_le_mean hz hz' hx _).trans
        (le_mul_of_one_le_left hG (by exact_mod_cast hp))
  · intro v _ _
    exact mul_nonneg (Nat.cast_nonneg _) (geomMean_nonneg hz hz' hx v)

end
end FixedRank.RareCells
