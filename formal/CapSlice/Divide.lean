import CapSlice.Cut
import FixedRank.GridWeight

/-! The normalized restriction to words with a zero in each row sends
highest vectors that vanish on the other words to highest vectors. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
noncomputable section
variable {a b d : ℕ}

theorem cut_row (f : GridFun a (b+1) d) (hf : f ∈ invariant a (b+1) d)
    (hz : ∀ u i, row u i 0 = 0 → f u = 0)
    (w : Grid a b d) (r : Fin a) (i j : Ix d) (hij : i < j) :
    (∑ t : Fin b, if w (r,t) = i then cut f (Function.update w (r,t) j) else 0) * factor w =
    ∑ t : Fin (b+1), if padGrid w (r,t) = i then
      f (Function.update (padGrid w) (r,t) j) else 0 := by
  have hj := (lt_of_le_of_lt (Fin.zero_le i) hij).ne'
  by_cases hi : i = 0
  · subst i
    exact cut_zero_row f hf hz w r j hj
  rw [Fin.sum_univ_succ,ite_eq_right (show padGrid w (r,0) ≠ i by simp [padGrid,Ne.symm hi]),
    zero_add,sum_mul]
  refine sum_congr rfl fun t _ => ?_
  rw [show padGrid w (r,t.succ) = w (r,t) by simp [padGrid],← pad_update]
  split
  next ht =>
    have hn : (row w r 0 : ℂ) + 1 ≠ 0 := by exact_mod_cast Nat.succ_ne_zero (row w r 0)
    have he : factor (Function.update w (r,t) j) = factor w := by
      apply mul_right_cancel₀ hn
      simpa [ht,hi] using factor_update w r t j hj
    rw [cut_apply,he,div_mul_cancel₀ _ (factor_ne _)]
  next => rw [zero_mul]

theorem cut_highest (f : GridFun a (b+1) d) (hf : f ∈ invariant a (b+1) d)
    (hz : ∀ u i, row u i 0 = 0 → f u = 0)
    (i j : Ix d) (hij : i < j) (hh : E i j f = 0) : E i j (cut f) = 0 := by
  funext w
  apply mul_right_cancel₀ (factor_ne w)
  rw [E_apply,Fintype.sum_prod_type,sum_mul,Pi.zero_apply,zero_mul]
  have h := congrFun hh (padGrid w)
  rw [E_apply,Fintype.sum_prod_type,Pi.zero_apply] at h
  exact (sum_congr rfl fun r _ => cut_row f hf hz w r i j hij).trans h

def shift (a : ℕ) (p : Exponent d) : Exponent d :=
  fun i => p i + if i = 0 then (a:ℤ) else 0

theorem cut_weight (p : Exponent d) (f : invariant a (b+1) d)
    (hf : f ∈ (gridAction a (b+1) d).weight (shift a p)) :
    (⟨cut f.val,cut_invariant _ f.property⟩ : invariant a b d) ∈ (gridAction a b d).weight p := by
  rw [grid_weight_iff] at hf ⊢
  intro w hw
  change cut f.val w = 0
  rw [cut_apply,hf _ ?_,zero_div]
  intro hc
  apply hw
  refine ⟨(pack_spec w).1,(pack_spec w).2,fun i => ?_⟩
  have h : ((∑ r, row (padGrid w) r) i : ℤ) = shift a p i := hc.2.2 i
  change ((∑ r, row w r) i : ℤ) = p i
  rw [Finset.sum_apply] at h ⊢
  simp only [row_pad,sum_add_distrib,sum_const,card_univ,Fintype.card_fin,smul_eq_mul,
    Nat.cast_add,shift] at h
  split_ifs at h <;> simpa using h

theorem cut_faithful (f : GridFun a (b+1) d) (hf : f ∈ invariant a (b+1) d)
    (hz : ∀ u i, row u i 0 = 0 → f u = 0) (h : cut f = 0) : f = 0 := by
  funext w
  by_cases hp : ∀ i, 0 < row w i 0
  · obtain ⟨u,hu⟩ := pad_onto w hp
    have he := congrFun h u
    rw [cut_apply,Pi.zero_apply,div_eq_zero_iff] at he
    rw [← invariant_iff.mp hf _ _ hu]
    exact he.resolve_right (factor_ne _)
  push Not at hp
  obtain ⟨i,hi⟩ := hp
  exact hz w i (Nat.eq_zero_of_le_zero hi)

end
end FixedRank.CapSlice
