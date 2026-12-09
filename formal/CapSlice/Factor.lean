import FixedRank.GridInvariant
import Mathlib.Tactic.Ring

/-! Normalization for removing one copy of the first letter from every row.
The functions here are coordinates on *ordered* tensor words. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
noncomputable section
variable {a b d : ℕ}

def factor (w : Grid a b d) : ℂ := ∏ i, ((row w i 0 : ℂ) + 1)

theorem factor_ne (w : Grid a b d) : factor w ≠ 0 := by
  apply prod_ne_zero_iff.mpr
  intro i _
  exact_mod_cast Nat.succ_ne_zero (row w i 0)

theorem factor_inv (u v : Grid a b d) (h : pack u = pack v) :
    factor u = factor v := by
  obtain ⟨ρ,hρ⟩ := multiset_reindex (row u) (row v) h
  exact Fintype.prod_equiv ρ.symm _ _ (fun i => by rw [← hρ (ρ.symm i),Equiv.apply_symm_apply])

theorem row_eq_sum (w : Grid a b d) (i : Fin a) (j : Ix d) :
    row w i j = ∑ t, if j = w (i,t) then (1 : ℕ) else 0 := by
  simp only [row,hist,Multiset.count_map,sum_boole,Finset.card,Finset.filter_val,Nat.cast_id]

theorem update_count (w : Grid a b d) (i : Fin a) (t : Fin b) (j : Ix d) (hj : j ≠ 0) :
    row (Function.update w (i,t) j) i 0 + (if w (i,t) = 0 then 1 else 0) = row w i 0 := by
  rw [row_eq_sum,row_eq_sum,← add_sum_erase _ _ (mem_univ t),
    ← add_sum_erase _ (fun k => if (0:Ix d) = w (i,k) then (1:ℕ) else 0) (mem_univ t)]
  simp only [Function.update_self,ite_eq_right (Ne.symm hj),zero_add]
  rw [add_comm]
  congr 1
  · simp only [eq_comm]
  · refine sum_congr rfl fun k hk => ?_
    rw [Function.update_of_ne (show (i,k) ≠ (i,t) from fun h =>
      (mem_erase.mp hk).1 (congrArg Prod.snd h))]

theorem update_elsewhere (w : Grid a b d) (i : Fin a) (t : Fin b) (j : Ix d)
    (k : Fin a) (hk : k ≠ i) : row (Function.update w (i,t) j) k = row w k := by
  unfold row
  congr 1
  funext s
  exact Function.update_of_ne (show (k,s) ≠ (i,t) from fun h => hk (congrArg Prod.fst h)) _ _

theorem factor_update (w : Grid a b d) (i : Fin a) (t : Fin b) (j : Ix d) (hj : j ≠ 0) :
    factor (Function.update w (i,t) j) * ((row w i 0 : ℂ) + 1) =
    factor w * ((row w i 0 : ℂ) + if w (i,t) = 0 then 0 else 1) := by
  let u := Function.update w (i,t) j
  have hu : (∏ k ∈ univ.erase i, ((row u k 0 : ℂ) + 1)) =
      ∏ k ∈ univ.erase i, ((row w k 0 : ℂ) + 1) := by
    refine prod_congr rfl fun k hk => ?_
    rw [show row u k = _ from update_elsewhere w i t j k (mem_erase.mp hk).1]
  have hh : (row u i 0 : ℂ) + 1 = (row w i 0 : ℂ) + if w (i,t) = 0 then 0 else 1 := by
    have hc := update_count w i t j hj
    split
    next h => simp only [h,ite_true] at hc; rw [add_zero]; exact_mod_cast hc
    next h => simp only [ite_eq_right h,add_zero] at hc; rw [show row u i 0 = _ from hc]
  change factor u * _ = _
  unfold factor
  rw [← mul_prod_erase _ _ (mem_univ i),← mul_prod_erase _
    (fun k => ((row w k 0 : ℂ) + 1)) (mem_univ i),hu,hh]
  ring

end
end FixedRank.CapSlice
