import FixedRank.GridInvariant
import FixedRank.Weights
import FixedRank.FiberFunctions
import FixedRank.WordForm
import FixedRank.Character

/-! Weight dimensions of invariant grid functions. The packing fibers
are precisely the points counted by the core multiset character. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {a b d : ℕ}

theorem E_diag_apply (i : Ix d) (f : GridFun a b d) (w : Grid a b d) :
    E i i f w = ((pack w).sum i : ℂ) * f w := by
  have hsum : (pack w).sum = ∑ r, row w r := rfl
  rw [E_apply,Fintype.sum_prod_type,hsum,Finset.sum_apply,Nat.cast_sum,sum_mul]
  apply sum_congr rfl
  intro r _
  have hcount : (row w r i : ℂ) =
      ∑ t : Fin b, if i = w (r,t) then (1 : ℂ) else 0 := by
    simp only [row,hist,Multiset.count_map,sum_boole,Finset.card,Finset.filter_val]
  rw [hcount,sum_mul]
  refine sum_congr rfl fun t _ => ?_
  by_cases h : w (r,t) = i
  · subst i
    simp
  · simp [h,Ne.symm h]

def labelCondition (a b : ℕ) (p : Exponent d) (s : Multiset (Shape d)) : Prop :=
  s.card = a ∧ (∀ v ∈ s, mass v = b) ∧ ∀ i, (s.sum i : ℤ) = p i

theorem grid_weight_iff (p : Exponent d) (f : invariant a b d) :
    f ∈ (gridAction a b d).weight p ↔
    ∀ w, ¬ labelCondition a b p (pack w) → f.val w = 0 := by
  rw [Action.mem_weight]
  constructor
  · intro h w hw
    by_contra hne
    refine hw ⟨(pack_spec w).1,(pack_spec w).2,fun i => ?_⟩
    have hv := congrArg (fun g : invariant a b d => g.val w) (h i)
    change E i i f.val w = (p i : ℂ) * f.val w at hv
    rw [E_diag_apply] at hv
    exact_mod_cast mul_right_cancel₀ hne hv
  · intro h i
    apply Subtype.ext
    funext w
    change E i i f.val w = (p i : ℂ) * f.val w
    rw [E_diag_apply]
    by_cases hw : labelCondition a b p (pack w)
    · rw [← hw.2.2 i,Int.cast_natCast]
    · rw [h w hw,mul_zero,mul_zero]

theorem grid_weight_count (a b : ℕ) (p : Exponent d) :
    Module.finrank ℂ ((gridAction a b d).weight p) = weightCount a b p := by
  let U := invariant a b d
  let S := (gridAction a b d).weight p
  let _ : Finite {s // labelCondition a b p s} := weight_finite a b p
  rw [(Submodule.equivMapOfInjective U.subtype U.injective_subtype S).finrank_eq]
  apply finrank_fiber_functions (pack (a:=a) (b:=b) (d:=d)) (labelCondition a b p)
  · intro F
    constructor
    · rintro ⟨g,hg,rfl⟩
      exact ⟨g.property,(grid_weight_iff p g).mp hg⟩
    · rintro ⟨hF,hz⟩
      exact ⟨⟨F,hF⟩,(grid_weight_iff p _).mpr hz,rfl⟩
  · exact fun s hs => pack_onto s hs.1 hs.2.1

def gridForm (a b d : ℕ) : (gridAction a b d).PositiveForm :=
  (action (Fin a × Fin b) d).onSubForm (invariant a b d) E_invariant
    (wordForm _ (fun _ _ => rfl))

theorem grid_highest_coeff (a b : ℕ) (l : Shape d) (hl : IsShape a b l) :
    coeff a b l = (Module.finrank ℂ ((gridAction a b d).highest (fun i => l i)) : ℤ) := by
  rw [coeff_eq_alternant hl,← cleared_dominant,← Action.weyl_dimension _ (gridForm a b d) l hl.1]
  simp only [cleared,grid_weight_count]

end
end FixedRank.Radial.Words
