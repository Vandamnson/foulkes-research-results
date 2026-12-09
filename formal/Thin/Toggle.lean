import Series.PieriRule

/-! Cancellation of vertical and horizontal strips by changing the first
row on which the two endpoint diagrams differ. -/
namespace FixedRank.Thin

def Vertical {d : ℕ} (l t : Shape d) : Prop :=
  ∀ i, t i ≤ l i ∧ l i ≤ t i + 1

instance verticalDec {d : ℕ} (l t : Shape d) : Decidable (Vertical l t) := by
  unfold Vertical
  infer_instance

theorem toggle_exists {d : ℕ} (l m : Shape d) (hl : Antitone l) (hne : m ≠ l)
    (hex : ∃ t, Vertical l t ∧ Interlaces t m) :
    ∃ f : Shape d → Shape d, ∀ t, Vertical l t → Interlaces t m →
      Vertical l (f t) ∧ Interlaces (f t) m ∧ f (f t) = t ∧
        (mass (f t) = mass t + 1 ∨ mass t = mass (f t) + 1) := by
  obtain ⟨u, hu, hm⟩ := hex
  have hle (i : Fin (d+1)) : m i ≤ l i := (hm.1 i).trans (hu i).1
  let rows := Finset.univ.filter fun i => m i < l i
  have hrows : rows.Nonempty := by
    by_contra h
    apply hne
    funext i
    exact le_antisymm (hle i) (le_of_not_gt fun hi =>
      h ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩⟩)
  let r := rows.min' hrows
  have hr : m r < l r :=
    (Finset.mem_filter.mp (show r ∈ rows from Finset.min'_mem _ _)).2
  have before (i : Fin (d+1)) (hi : i < r) : m i = l i := by
    refine le_antisymm (hle i) (le_of_not_gt fun h => ?_)
    exact hi.not_ge (Finset.min'_le rows i
      (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩))
  -- Reflection in the midpoint of the two possible lengths.
  let f : Shape d → Shape d := fun t i =>
    if i = r then l r + l r - 1 - t r else t i
  have at_r (t : Shape d) : f t r = l r + l r - 1 - t r := by simp [f]
  have away (t : Shape d) {i : Fin (d+1)} (hi : i ≠ r) : f t i = t i := by simp [f,hi]
  refine ⟨f, ?_⟩
  intro t ht ht'
  have htr := ht r
  have hv : Vertical l (f t) := by
    intro i
    by_cases hi : i = r
    · rw [hi, at_r]
      omega
    · rw [away t hi]
      exact ht i
  refine ⟨hv, ⟨?_, ?_⟩, ?_, ?_⟩
  · intro i
    by_cases hi : i = r
    · rw [hi]
      have := hv r
      omega
    · rw [away t hi]
      exact ht'.1 i
  · intro i
    by_cases hi : i.succ = r
    · have hprev : i.castSucc < r := i.castSucc_lt_succ.trans_eq hi
      rw [before _ hprev]
      exact (hv i.succ).1.trans (hl i.castSucc_lt_succ.le)
    · rw [away t hi]
      exact ht'.2 i
  · funext i
    by_cases hi : i = r
    · rw [hi, at_r, at_r]
      omega
    · rw [away _ hi, away _ hi]
  · have hs : (∑ i ∈ Finset.univ.erase r, f t i) = ∑ i ∈ Finset.univ.erase r, t i :=
      Finset.sum_congr rfl fun _ hi => away t (Finset.mem_erase.mp hi).1
    have total (v : Shape d) : mass v = (∑ i ∈ Finset.univ.erase r, v i) + v r :=
      (Finset.sum_erase_add Finset.univ v (Finset.mem_univ r)).symm
    rw [total (f t), total t, hs, at_r]
    omega

end FixedRank.Thin
