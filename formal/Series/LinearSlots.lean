import Series.Refine
import Series.Adjoin

/-! Tensor powers as a repeated product of linear letters. The
coefficient of a single symmetric factor is handled by plusLetter. -/
namespace FixedRank.Series
open Finset Radial Radial.Words
noncomputable section
variable {d : ℕ} {α : Type} [Fintype α] [DecidableEq α]

def wordWt (w : Word α d) : Shape d := fun i => ∑ s, if w s = i then 1 else 0

theorem word_count (p : Exponent d) :
    Module.finrank ℂ ((action α d).weight p) =
      Nat.card {w : Word α d // ∀ i, (wordWt w i : ℤ) = p i} := by
  apply finrank_fiber_functions id (fun w : Word α d => ∀ i, (wordWt w i : ℤ) = p i)
  · intro f
    rw [Action.mem_weight]
    constructor
    · intro h
      refine ⟨fun _ _ he => congrArg f he,?_⟩
      intro w hn
      by_contra hne
      apply hn
      intro i
      have hv := congrFun (h i) w
      change E i i f w = (p i : ℂ) * f w at hv
      rw [E_fiber_diag id wordWt (fun _ _ => rfl)] at hv
      exact_mod_cast mul_right_cancel₀ hne hv
    · rintro ⟨_,h⟩ i
      funext w
      change E i i f w = (p i : ℂ) * f w
      rw [E_fiber_diag id wordWt (fun _ _ => rfl)]
      by_cases he : ∀ j, (wordWt w j : ℤ) = p j
      · change (wordWt w i : ℂ) * _ = _
        rw [← he i,Int.cast_natCast]
      · rw [h w he,mul_zero,mul_zero]
  · exact fun w _ => ⟨w,rfl⟩

theorem word_schur (l : Shape d) (hl : Antitone l) :
    fiberSchur (wordWt (α:=α)) l =
    (Module.finrank ℂ ((action α d).highest (fun i => l i)) : ℤ) := by
  have h := Action.weyl_dimension (action α d) (wordForm _ (fun _ _ => rfl)) l hl
  simpa only [fiberSchur,word_count] using h

def rowLetter (j : ℕ) (x : Fin j → Ix d) : Letter d j :=
  ⟨hist x,(mem_monomials _).mpr (mass_hist x)⟩

def rowPack (j : ℕ) (w : Word (Fin j ⊕ α) d) : Letter d j × Word α d :=
  (rowLetter j (w ∘ Sum.inl), w ∘ Sum.inr)

omit [Fintype α] [DecidableEq α] in
theorem rowPack_onto (j d : ℕ) : Function.Surjective (rowPack (α:=α) (d:=d) j) := by
  rintro ⟨v,w⟩
  obtain ⟨x,hx⟩ := hist_onto v.val ((mem_monomials _).mp v.property)
  exact ⟨Sum.elim x w,Prod.ext (Subtype.ext hx) rfl⟩

omit [DecidableEq α] in
theorem rowPack_count (j : ℕ) (w : Word (Fin j ⊕ α) d) (i : Ix d) :
    plusLetter j wordWt (rowPack j w) i =
      ∑ s, if w s = i then 1 else 0 := by
  rw [Fintype.sum_sum_type]
  change hist (w ∘ Sum.inl) i + _ = _ + _
  congr 1
  simp only [hist,Multiset.count_map,eq_comm (a := i),sum_boole,
    Nat.cast_id,Finset.card,Finset.filter_val,Function.comp_apply]

omit [Fintype α] [DecidableEq α] in
theorem rowPack_perm (j : ℕ) (w : Word (Fin j ⊕ α) d) (π : Equiv.Perm (Fin j)) :
    rowPack j (w ∘ Equiv.sumCongr π (Equiv.refl α)) = rowPack j w := by
  refine Prod.ext (Subtype.ext ?_) rfl
  funext i
  change (univ.val.map ((w ∘ Sum.inl) ∘ π)).count i = (univ.val.map (w ∘ Sum.inl)).count i
  rw [← Multiset.map_map, Multiset.map_univ_val_equiv]

omit [Fintype α] [DecidableEq α] in
theorem rowPack_relabel (j : ℕ) (w z : Word (Fin j ⊕ α) d)
    (h : rowPack j w = rowPack j z) :
    ∃ π : Equiv.Perm (Fin j), w ∘ Equiv.sumCongr π (Equiv.refl α) = z := by
  have hm : univ.val.map (w ∘ Sum.inl) = univ.val.map (z ∘ Sum.inl) :=
    Multiset.ext.mpr (fun i => congrFun (congrArg (fun u => u.1.val) h) i)
  obtain ⟨π,hπ⟩ := multiset_reindex _ _ hm
  refine ⟨π,?_⟩
  funext s
  cases s with
  | inl i => exact hπ i
  | inr i => exact congrFun (congrArg Prod.snd h) i

omit [Fintype α] [DecidableEq α] in
theorem rowPack_orbits (j : ℕ) (w z : Word (Fin j ⊕ α) d)
    (h : rowPack j w = rowPack j z) :
    ∃ π : Equiv.Perm (Fin j ⊕ α), w ∘ π = z ∧
      ∀ x : Word (Fin j ⊕ α) d, rowPack j (x ∘ π) = rowPack j x := by
  obtain ⟨π,hπ⟩ := rowPack_relabel j w z h
  exact ⟨_,hπ,fun x => rowPack_perm j x π⟩

end
end FixedRank.Series
