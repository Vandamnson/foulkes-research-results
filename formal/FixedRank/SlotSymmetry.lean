import FixedRank.SlotBase

/-! Coordinate permutations preserve a slot's mass, the number of slots
of maximal degree and the constraints defining the weight fiber. -/
namespace FixedRank
variable {d : ℕ}

private theorem slot_perm_sum (s : Multiset (Shape d)) (τ : Equiv.Perm (Fin (d+1))) :
    (s.map (fun v => v ∘ τ)).sum = s.sum ∘ τ := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [Multiset.map_cons, Multiset.sum_cons, ih, Multiset.sum_cons]
    rfl

private theorem slot_perm_count (b : ℕ) (s : Multiset (Shape d))
    (τ : Equiv.Perm (Fin (d+1))) :
    slotDegreeCount b (s.map (fun v => v ∘ τ)) = slotDegreeCount b s := by
  unfold slotDegreeCount
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    have h : mass (v ∘ τ) = mass v := Equiv.sum_comp τ v
    simp only [Multiset.map_cons,Multiset.countP_cons,h,ih]

private theorem slot_perm_property {a b k : ℕ} {p : Exponent d} {s : Multiset (Shape d)}
    (h : Fits a b s ∧ slotDegreeCount b s = k ∧ ∀ i, (s.sum i : ℤ) = p i)
    (τ : Equiv.Perm (Fin (d+1))) :
    let t := s.map (fun v => v ∘ τ)
    Fits a b t ∧ slotDegreeCount b t = k ∧ ∀ i, (t.sum i : ℤ) = (p ∘ τ) i := by
  dsimp only
  refine ⟨⟨by rw [Multiset.card_map]; exact h.1.1, ?_⟩,
    (slot_perm_count b s τ).trans h.2.1, ?_⟩
  · intro v hv
    obtain ⟨w,hw,rfl⟩ := Multiset.mem_map.mp hv
    have he : mass (w ∘ τ) = mass w := Equiv.sum_comp τ w
    rw [he]
    exact h.1.2 w hw
  · intro i
    rw [slot_perm_sum]
    exact h.2.2 (τ i)

theorem slotWeight_perm (a b k : ℕ) (p : Exponent d) (τ : Equiv.Perm (Fin (d+1))) :
    slotWeight a b k (p ∘ τ) = slotWeight a b k p := by
  unfold slotWeight
  symm
  apply Nat.card_congr
  exact {
    toFun := fun x => ⟨_,slot_perm_property x.property τ⟩
    invFun := fun x => ⟨_,by
      simpa only [Function.comp_assoc,Equiv.self_comp_symm,Function.comp_id] using
        slot_perm_property x.property τ.symm⟩
    left_inv := by
      intro x
      apply Subtype.ext
      change ((x.val.map fun v => v ∘ τ).map fun v => v ∘ τ.symm) = x.val
      simp [Multiset.map_map,Function.comp_def]
    right_inv := by
      intro x
      apply Subtype.ext
      change ((x.val.map fun v => v ∘ τ.symm).map fun v => v ∘ τ) = x.val
      simp [Multiset.map_map,Function.comp_def] }

theorem slotWeight_lower (a b k : ℕ) (p : Exponent d) (h : slotWeight a b k p ≠ 0) :
    ∀ i, 0 ≤ p i := by
  unfold slotWeight at h
  obtain ⟨x⟩ := (Nat.card_pos_iff.mp (Nat.pos_of_ne_zero h)).1
  intro i
  rw [← x.property.2.2 i]
  exact Nat.cast_nonneg _

end FixedRank
