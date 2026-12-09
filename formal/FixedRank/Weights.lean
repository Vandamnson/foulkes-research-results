import FixedRank.Schur

namespace FixedRank
variable {d : ℕ}

/-- Each weight count is finite even before taking the alternating sum. -/
theorem weight_finite (a b : ℕ) (p : Exponent d) :
    Finite {s : Multiset (Shape d) // s.card = a ∧ (∀ v ∈ s, mass v = b) ∧
      ∀ i, (s.sum i : ℤ) = p i} := by
  classical
  let W := {s : Multiset (Shape d) // s.card = a ∧ (∀ v ∈ s, mass v = b) ∧
      ∀ i, (s.sum i : ℤ) = p i}
  let f : W → (Fin (d+1) → Fin (b+1)) → Fin (a+1) := fun s v =>
    ⟨s.val.count (fun i => (v i).val),
      Nat.lt_succ_of_le ((Multiset.count_le_card _ _).trans_eq s.property.1)⟩
  apply Finite.of_injective f
  intro s t h
  apply Subtype.ext
  apply Multiset.ext.mpr
  intro v
  by_cases hv : mass v = b
  · let w : Fin (d+1) → Fin (b+1) := fun i =>
      ⟨v i, Nat.lt_succ_of_le ((slot_le_mass v i).trans_eq hv)⟩
    exact congrArg Fin.val (congrFun h w)
  · have hs : v ∉ s.val := fun hm => hv (s.property.2.1 v hm)
    have ht : v ∉ t.val := fun hm => hv (t.property.2.1 v hm)
    rw [Multiset.count_eq_zero_of_notMem hs, Multiset.count_eq_zero_of_notMem ht]

theorem weight_positive_iff (a b : ℕ) (p : Exponent d) : 0 < weightCount a b p ↔
    ∃ s : Multiset (Shape d), s.card = a ∧ (∀ v ∈ s, mass v = b) ∧
      ∀ i, (s.sum i : ℤ) = p i := by
  unfold weightCount
  rw [Nat.card_pos_iff, and_iff_left (weight_finite a b p)]
  exact nonempty_subtype

end FixedRank
