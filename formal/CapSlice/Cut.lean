import CapSlice.Slice
import CapSlice.Factor
import Hooks.Alternating
import Mathlib.Algebra.BigOperators.Fin

/-! Divide out the first letter on the subspace vanishing on the coordinate
hyperplanes. The case of a row with no first letters uses that vanishing. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
noncomputable section
variable {a b d : ℕ}

def cut : GridFun a (b+1) d →ₗ[ℂ] GridFun a b d where
  toFun f w := f (padGrid w) / factor w
  map_add' f g := by funext w; exact add_div _ _ _
  map_smul' c f := by funext w; exact (mul_div_assoc _ _ _)

theorem cut_apply (f : GridFun a (b+1) d) (w : Grid a b d) :
    cut f w = f (padGrid w) / factor w := rfl

theorem cut_invariant (f : GridFun a (b+1) d) (hf : f ∈ invariant a (b+1) d) :
    cut f ∈ invariant a b d := by
  intro u v he
  rw [cut_apply,cut_apply,factor_inv _ _ he,invariant_iff.mp hf _ _ (pad_inv _ _ he)]

theorem pad_update (w : Grid a b d) (r : Fin a) (t : Fin b) (j : Ix d) :
    padGrid (Function.update w (r,t) j) = Function.update (padGrid w) (r,t.succ) j := by
  funext z
  rcases z with ⟨s,k⟩
  cases k using Fin.cases with
  | zero => simp [padGrid,Function.update,Ne.symm (Fin.succ_ne_zero t)]
  | succ k => simp [padGrid,Function.update]

theorem pad_switch (f : GridFun a (b+1) d) (hf : f ∈ invariant a (b+1) d)
    (w : Grid a b d) (r : Fin a) (t : Fin b) (j : Ix d) (ht : w (r,t) = 0) :
    f (padGrid (Function.update w (r,t) j)) = f (Function.update (padGrid w) (r,0) j) := by
  rw [pad_update]
  apply invariant_iff.mp hf
  let p : Fin a × Fin (b+1) := (r,t.succ)
  let q : Fin a × Fin (b+1) := (r,0)
  have hp : padGrid w p = 0 := by simp [padGrid,p,ht]
  have hq : padGrid w q = 0 := by simp [padGrid,q]
  have he : Function.update (padGrid w) p j =
      Function.update (padGrid w) q j ∘ Equiv.swap p q := by
    funext z
    by_cases h : z = p
    · subst z; simp
    by_cases h' : z = q
    · subst z; simp [h,Ne.symm h,hp,hq]
    rw [Function.comp_apply,Equiv.swap_apply_of_ne_of_ne h h',
      Function.update_of_ne h,Function.update_of_ne h']
  rw [he]
  exact pack_swap_row _ _ _ _

theorem cut_zero_row (f : GridFun a (b+1) d) (hf : f ∈ invariant a (b+1) d)
    (hz : ∀ u i, row u i 0 = 0 → f u = 0)
    (w : Grid a b d) (r : Fin a) (j : Ix d) (hj : j ≠ 0) :
    (∑ t : Fin b, if w (r,t) = 0 then cut f (Function.update w (r,t) j) else 0) * factor w =
    ∑ t : Fin (b+1), if padGrid w (r,t) = 0 then
      f (Function.update (padGrid w) (r,t) j) else 0 := by
  let y := f (Function.update (padGrid w) (r,0) j)
  have hc : (row w r 0 : ℂ) = ∑ t, if w (r,t) = 0 then (1 : ℂ) else 0 := by
    rw [row_eq_sum,Nat.cast_sum]
    simp [eq_comm]
  have hright : (∑ t : Fin (b+1), if padGrid w (r,t) = 0 then
      f (Function.update (padGrid w) (r,t) j) else 0) = ((row w r 0 : ℂ)+1)*y := by
    rw [Fin.sum_univ_succ,add_mul,one_mul,add_comm _ y,hc,sum_mul]
    congr 1
    · refine sum_congr rfl fun t _ => ?_
      rw [show padGrid w (r,t.succ) = w (r,t) by simp [padGrid],← pad_update]
      split
      next h => rw [pad_switch f hf w r t j h,one_mul]
      next => rw [zero_mul]
  rw [hright]
  by_cases hr : row w r 0 = 0
  · have hy : y = 0 := by
      apply hz _ r
      have h := update_count (padGrid w) r 0 j hj
      rw [row_pad,hr,show padGrid w (r,0) = 0 by simp [padGrid]] at h
      simpa using h
    rw [hy,mul_zero]
    suffices ∀ t, w (r,t) ≠ 0 by simp [this]
    intro t ht
    have h : 0 < row w r 0 := Multiset.count_pos.mpr
      (Multiset.mem_map.mpr ⟨t,mem_univ_val _,ht⟩)
    omega
  have hn : (row w r 0 : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hr
  apply mul_right_cancel₀ hn
  rw [sum_mul,sum_mul,show ((row w r 0 : ℂ)+1)*y*row w r 0 =
    (row w r 0 : ℂ)*(((row w r 0 : ℂ)+1)*y) by ring,hc,sum_mul]
  refine sum_congr rfl fun t _ => ?_
  rw [← hc]
  split
  next ht =>
    rw [one_mul,cut_apply,pad_switch f hf w r t j ht,mul_assoc,
      ← show factor (Function.update w (r,t) j) * ((row w r 0 : ℂ)+1) =
        factor w * (row w r 0 : ℂ) by simpa [ht] using factor_update w r t j hj,
      ← mul_assoc,div_mul_cancel₀ _ (factor_ne _),mul_comm]
  next => simp

end
end FixedRank.CapSlice
