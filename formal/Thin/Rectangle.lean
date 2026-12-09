import FixedRank.Binary

/-! The rectangle recurrence for binary weights. Separate diagrams
containing a full row from those fitting in a narrower rectangle. -/
namespace FixedRank.Thin
open Finset
variable {a b : ℕ}

theorem binaryCount_zero_left (a r : ℕ) :
    binaryCount 0 a r = if r = 0 then 1 else 0 := by
  have hw (s : Sym (Fin (a+1)) 0) : binaryWeight s = 0 := by
    rw [Sym.eq_nil_of_card_zero s]
    simp [binaryWeight]
  by_cases hr : r = 0
  · subst r
    simp [binaryCount,hw]
  · simp [binaryCount,hw,hr,Ne.symm hr]

theorem binaryCount_zero_right (b r : ℕ) :
    binaryCount b 0 r = if r = 0 then 1 else 0 := by
  rw [binaryCount_swap,binaryCount_zero_left]

private theorem cast_weight (s : Sym (Fin (a+1)) b) :
    binaryWeight (s.map Fin.castSucc) = binaryWeight s := by
  rw [binaryWeight, Sym.coe_map, Multiset.map_map]
  rfl

private theorem no_last (s : Sym (Fin (a+1)) b) :
    Fin.last (a+1) ∉ s.map Fin.castSucc := by
  intro h
  obtain ⟨x,_,he⟩ := Sym.mem_map.mp h
  have hv := congrArg Fin.val he
  rw [Fin.val_castSucc,Fin.val_last] at hv
  exact x.isLt.ne hv

private theorem narrow (s : Sym (Fin (a+2)) b) (hs : Fin.last (a+1) ∉ s) :
    ∃ t : Sym (Fin (a+1)) b, t.map Fin.castSucc = s := by
  have hlt (x : {x // x ∈ s}) : x.val.val < a+1 := by
    have hn : x.val ≠ Fin.last (a+1) := fun he => hs (he ▸ x.property)
    have hi := x.val.isLt
    by_contra h
    apply hn
    apply Fin.ext
    rw [Fin.val_last]
    omega
  let f : {x // x ∈ s} → Fin (a+1) := fun x => ⟨x.val.val,hlt x⟩
  refine ⟨s.attach.map f,?_⟩
  have he : Fin.castSucc ∘ f = (Subtype.val : {x // x ∈ s} → Fin (a+2)) := by
    funext x
    exact Fin.ext rfl
  rw [Sym.map_map,he,Sym.attach_map_coe]

private theorem full_weight (s : Sym (Fin (a+2)) b) :
    binaryWeight (Sym.cons (Fin.last (a+1)) s) = a+1 + binaryWeight s := by
  rw [binaryWeight,Sym.coe_cons,Multiset.map_cons,Multiset.sum_cons,Fin.val_last]
  rfl

theorem binaryCount_step (b a r : ℕ) :
    binaryCount (b+1) (a+1) r = binaryCount (b+1) a r +
      (if a+1 ≤ r then binaryCount b (a+1) (r-(a+1)) else 0) := by
  let S := univ.filter (fun s : Sym (Fin (a+2)) (b+1) => binaryWeight s = r)
  let last := Fin.last (a+1)
  have hsmall : (S.filter (fun s => last ∉ s)).card = binaryCount (b+1) a r := by
    symm
    unfold binaryCount
    refine card_bij (fun s _ => s.map Fin.castSucc) ?_ ?_ ?_
    · intro s hs
      exact mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,(cast_weight s).trans
        (mem_filter.mp hs).2⟩,no_last s⟩
    · intro s _ t _ he
      have hi : Function.Injective (@Fin.castSucc (a+1)) :=
        fun _ _ h => Fin.ext (congrArg (fun x : Fin (a+2) => x.val) h)
      exact Sym.map_injective hi _ he
    · intro s hs
      obtain ⟨hs',hn⟩ := mem_filter.mp hs
      obtain ⟨t,ht⟩ := narrow s hn
      have hw : binaryWeight t = r := by
        rw [← cast_weight t,ht]
        exact (mem_filter.mp hs').2
      exact ⟨t,mem_filter.mpr ⟨mem_univ _,hw⟩,ht⟩
  have hlarge : (S.filter (fun s => last ∈ s)).card =
      if a+1 ≤ r then binaryCount b (a+1) (r-(a+1)) else 0 := by
    by_cases hr : a+1 ≤ r
    · rw [ite_eq_left hr]
      symm
      unfold binaryCount
      refine card_bij (fun s _ => Sym.cons last s) ?_ ?_ ?_
      · intro s hs
        have hw := (mem_filter.mp hs).2
        refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _,?_⟩,Sym.mem_cons_self _ _⟩
        exact (full_weight s).trans (by omega)
      · exact fun s _ t _ he => (Sym.cons_inj_right last s t).mp he
      · intro s hs
        obtain ⟨hs',hm⟩ := mem_filter.mp hs
        have hw := (mem_filter.mp hs').2
        obtain ⟨t,ht⟩ := Sym.exists_cons_of_mem hm
        have he := (full_weight t).symm.trans (congrArg binaryWeight ht.symm)
        exact ⟨t,mem_filter.mpr ⟨mem_univ _,by omega⟩,ht.symm⟩
    · rw [ite_eq_right hr,card_eq_zero]
      apply eq_empty_of_forall_notMem
      intro s hs
      obtain ⟨hs',hm⟩ := mem_filter.mp hs
      have hw := (mem_filter.mp hs').2
      obtain ⟨t,ht⟩ := Sym.exists_cons_of_mem hm
      have he := (full_weight t).symm.trans (congrArg binaryWeight ht.symm)
      omega
  change S.card = _
  rw [← hsmall,← hlarge]
  exact (card_filter_add_card_filter_not (s := S) (fun s => last ∈ s)).symm.trans (Nat.add_comm _ _)

end FixedRank.Thin
