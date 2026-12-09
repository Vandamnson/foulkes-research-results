import Concentration.Character

/-! Adding zero-weight letters leaves the complete homogeneous character unchanged. -/

namespace FixedRank.Concentration

theorem charSum_extend_zero {ι κ : Type*} [Fintype ι] [Fintype κ]
    [DecidableEq ι] [DecidableEq κ] (e : ι ↪ κ) (w : κ → ℝ)
    (a : ℕ) (hw : ∀ k, k ∉ Set.range e → w k = 0) :
    charSum w a = charSum (w ∘ e) a := by
  have hinj := Sym.map_injective e.injective a
  let emb : Sym ι a ↪ Sym κ a := ⟨Sym.map e, hinj⟩
  have h1 : ∀ s : Sym ι a, mass (w ∘ e) s.val = mass w (emb s).val := by
    intro s
    change (s.val.map (w ∘ e)).prod = ((s.val.map e).map w).prod
    rw [Multiset.map_map]
  have pre : ∀ m : Multiset κ, (∀ k ∈ m, k ∈ Set.range e) →
      ∃ m' : Multiset ι, m'.map e = m := by
    intro m
    refine Multiset.induction_on m ?_ ?_
    · intro _
      exact ⟨0, by simp⟩
    · intro k m ih h
      obtain ⟨i, hi⟩ := h k (Multiset.mem_cons.2 (Or.inl rfl))
      obtain ⟨m', hm'⟩ := ih (fun x hx => h x (Multiset.mem_cons.2 (Or.inr hx)))
      exact ⟨i ::ₘ m', by rw [Multiset.map_cons, hi, hm']⟩
  have hzero : ∀ t ∈ (Finset.univ : Finset (Sym κ a)),
      t ∉ Finset.univ.map emb → mass w t.val = 0 := by
    intro t _ ht
    by_contra hne
    apply ht
    have hall : ∀ k ∈ t.val, k ∈ Set.range e := by
      intro k hk
      by_contra hk'
      apply hne
      rw [← Multiset.cons_erase hk, mass_cons, hw k hk', zero_mul]
    obtain ⟨m', hm'⟩ := pre t.val hall
    have hcard : Multiset.card m' = a := by
      have ht2 := t.2
      rw [← hm', Multiset.card_map] at ht2
      exact ht2
    refine Finset.mem_map.2 ⟨⟨m', hcard⟩, Finset.mem_univ _, ?_⟩
    exact Subtype.ext hm'
  unfold charSum
  symm
  calc ∑ s : Sym ι a, mass (w ∘ e) s.val
      = ∑ s : Sym ι a, mass w (emb s).val :=
        Finset.sum_congr rfl (fun s _ => h1 s)
    _ = ∑ t ∈ Finset.univ.map emb, mass w t.val :=
        (Finset.sum_map Finset.univ emb (fun t : Sym κ a => mass w t.val)).symm
    _ = ∑ t : Sym κ a, mass w t.val :=
        Finset.sum_subset (Finset.subset_univ _) hzero

end FixedRank.Concentration
