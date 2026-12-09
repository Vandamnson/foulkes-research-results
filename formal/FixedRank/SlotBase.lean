import FixedRank.Horizontal

/-! Tail configurations stratified by their number of slots of maximal degree. -/
namespace FixedRank
noncomputable section
variable {d : ℕ}

/-- Repeated slots contribute with their multiplicity. -/
def slotDegreeCount (b : ℕ) (s : Multiset (Shape d)) : ℕ :=
  s.countP (fun w => mass w = b)

abbrev SlotFiber (a b k : ℕ) (y : Exponent d) :=
  {s : Multiset (Shape d) // Fits a b s ∧ slotDegreeCount b s = k ∧
    ∀ i, (s.sum i : ℤ) = y i}

def slotWeight (a b k : ℕ) (y : Exponent d) : ℕ :=
  Nat.card (SlotFiber a b k y)

def removeWeight (y : Exponent d) (m : ℕ) (w : Shape d) : Exponent d :=
  fun i => y i - (m : ℤ) * (w i : ℤ)

instance slotFiberFinite (a b k : ℕ) (y : Exponent d) :
    Finite (SlotFiber a b k y) := by
  classical
  let f : SlotFiber a b k y → (Fin (d+1) → Fin (b+1)) → Fin (a+1) := fun s v =>
    ⟨s.val.count (fun i => (v i).val),
      Nat.lt_succ_of_le ((Multiset.count_le_card _ _).trans s.property.1.1)⟩
  apply Finite.of_injective f
  intro s t h
  apply Subtype.ext
  apply Multiset.ext.mpr
  intro v
  by_cases hv : mass v ≤ b
  · let w : Fin (d+1) → Fin (b+1) := fun i =>
      ⟨v i, Nat.lt_succ_of_le ((slot_le_mass v i).trans hv)⟩
    exact congrArg Fin.val (congrFun h w)
  · have hs : v ∉ s.val := fun hm => hv (s.property.1.2 v hm).2
    have ht : v ∉ t.val := fun hm => hv (t.property.1.2 v hm).2
    rw [Multiset.count_eq_zero_of_notMem hs, Multiset.count_eq_zero_of_notMem ht]

end
end FixedRank
