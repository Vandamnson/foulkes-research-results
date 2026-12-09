import FixedRank.GridWeight
import FixedRank.PackDelete

/-! Restrict an invariant function to grids with one pure row of ones.
Removing that row subtracts the inner degree from weight coordinate one.
This restriction can be tested in any row, since the functions are invariant. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
noncomputable section
variable {a b d : ℕ}

def residual (b : ℕ) (p : Exponent (d+1)) : Exponent (d+1) :=
  fun i => p i - if i = 1 then (b:ℤ) else 0

def oneRow (b d : ℕ) : Shape (d+1) := hist (fun _ : Fin b => (1 : Ix (d+1)))

theorem oneRow_apply (j : Ix (d+1)) : oneRow b d j = if j = 1 then b else 0 := by
  simp [oneRow,hist,Multiset.count_replicate,eq_comm (a := 1) (b := j)]

def insertOne (u : Grid a b (d+1)) : Grid (a+1) b (d+1) :=
  fun z => Fin.cases 1 (fun k => u (k,z.2)) z.1

theorem pack_insertOne (u : Grid a b (d+1)) :
    pack (insertOne u) = oneRow b d ::ₘ pack u := by
  unfold pack
  rw [Fin.univ_succ a,cons_val,map_val,Multiset.map_cons,Multiset.map_map]
  rfl

def evalOne (a b d : ℕ) : invariant (a+1) b (d+1) →ₗ[ℂ] invariant a b (d+1) where
  toFun f := ⟨fun w => f.val (insertOne w),by
    intro u v h
    exact f.property _ _ (by rw [pack_insertOne,pack_insertOne,h])⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem evalOne_weight (p : Exponent (d+1)) (f : invariant (a+1) b (d+1))
    (hf : f ∈ (gridAction (a+1) b (d+1)).weight p) :
    evalOne a b d f ∈ (gridAction a b (d+1)).weight (residual b p) := by
  rw [grid_weight_iff] at hf ⊢
  intro w hw
  apply hf (insertOne w)
  intro hl
  refine hw ⟨(pack_spec w).1,(pack_spec w).2,fun j => ?_⟩
  have he := hl.2.2 j
  rw [pack_insertOne,Multiset.sum_cons,Pi.add_apply,Nat.cast_add,oneRow_apply] at he
  rw [residual,← he]
  split <;> simp

def probe (a b : ℕ) (p : Exponent (d+1)) :
    (gridAction (a+1) b (d+1)).highest p →ₗ[ℂ] (gridAction a b (d+1)).weight (residual b p) :=
  ((evalOne a b d).restrict (evalOne_weight p)).comp
    ((gridAction (a+1) b (d+1)).highest p).subtype

theorem probe_apply {p : Exponent (d+1)} (f : (gridAction (a+1) b (d+1)).highest p)
    (w : Grid a b (d+1)) : (probe a b p f).val.val w = f.val.val.val (insertOne w) := rfl

theorem row_one (w : Grid (a+1) b (d+1)) (i : Fin (a+1)) (hi : row w i 1 = b) :
    row w i = oneRow b d := by
  have hm : mass (row w i) = b := mass_hist _
  funext j
  rw [oneRow_apply]
  by_cases hj : j = 1
  · subst j; simpa using hi
  · have hpair : row w i j + row w i 1 ≤ b := by
      rw [← sum_pair hj]
      exact (sum_le_sum_of_subset (subset_univ _)).trans_eq hm
    rw [ite_eq_right hj]
    omega

theorem probe_zero {p : Exponent (d+1)} (f : (gridAction (a+1) b (d+1)).highest p)
    (hf : probe a b p f = 0) (w : Grid (a+1) b (d+1)) (i : Fin (a+1))
    (hi : row w i 1 = b) : f.val.val.val w = 0 := by
  have he : pack w = pack (insertOne (delete i w)) := by
    rw [pack_delete i w,row_one w i hi,pack_insertOne]
  rw [f.val.val.property _ _ he,← probe_apply,hf]
  rfl

end
end FixedRank.CapSlice
