import DegreePad.Spread

namespace FixedRank.DegreePad
open Finset
variable {α : Type*}

theorem apart {κ : α → ℕ} {t : ℕ} {l : List α}
    (hs : l.Pairwise (fun x y => κ x ≤ κ y)) (hl : l.length = 2*t)
    (hc : ∀ c, (l.map κ).count c ≤ t) (i : ℕ) (hi : i < t) :
    κ (l[i]'(by omega)) ≠ κ (l[t+i]'(by omega)) := by
  intro he
  let w := (l.drop i).take (t+1)
  have hw : w.length = t+1 := by
    unfold w; rw [List.length_take,List.length_drop]
    omega
  have hle (j k : ℕ) (hj : j < l.length) (hk : k < l.length) (h : j ≤ k) :
      κ l[j] ≤ κ l[k] := by
    rcases h.eq_or_lt with h|h
    · subst k; exact le_rfl
    · exact List.pairwise_iff_getElem.mp hs j k hj hk h
  have hcount : (w.map κ).count (κ (l[i]'(by omega))) = (w.map κ).length := by
    apply List.count_eq_length.mpr
    intro b hb
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hb
    obtain ⟨j,hj,rfl⟩ := List.getElem_of_mem ha
    change _ = κ (((l.drop i).take (t+1))[j]'hj)
    rw [List.getElem_take,List.getElem_drop]
    apply Nat.le_antisymm
    · exact hle _ _ _ _ (by omega)
    · rw [he]
      exact hle _ _ _ _ (by omega)
  have hsub : w.Sublist l :=
    (List.take_sublist _ _).trans (List.drop_sublist _ _)
  have h := ((hsub.map κ).count_le (κ (l[i]'(by omega)))).trans (hc _)
  rw [hcount,List.length_map,hw] at h
  omega

theorem pairing [BEq α] [LawfulBEq α] [Fintype α] (κ : α → ℕ) (d : α → ℕ) {t : ℕ}
    (ht : ∑ i, d i = 2*t) (hc : ∀ c, (∑ i, if c = κ i then d i else 0) ≤ t) :
    ∃ E : List (α × α), E.length = t ∧
      (∀ e ∈ E, κ e.1 ≠ κ e.2) ∧
      ∀ i, (E.map Prod.fst).count i + (E.map Prod.snd).count i = d i := by
  obtain ⟨l,hs,hl,h1,h2⟩ := spread κ d ht hc
  have hL : (l.take t).length = t := by rw [List.length_take]; omega
  have hR : (l.drop t).length = t := by rw [List.length_drop]; omega
  refine ⟨(l.take t).zip (l.drop t),by simp [hL,hR],?_,?_⟩
  · intro e he
    obtain ⟨i,hi,rfl⟩ := List.getElem_of_mem he
    have hi' : i < t := by simpa [hL,hR] using hi
    simp only [List.getElem_zip,List.getElem_take,List.getElem_drop]
    exact apart hs hl h2 i hi'
  · intro i
    rw [List.map_fst_zip (hL.trans hR.symm).le,List.map_snd_zip (hR.trans hL.symm).le,
      ← List.count_append,List.take_append_drop,h1]

end FixedRank.DegreePad
