import Series.Weight

/-! If the lower-rank symmetric-square character is multiplicity-free
on even shapes, Pieri multiplication counts even inner shapes. -/
namespace FixedRank.Square
open FixedRank.Series Finset
open scoped Classical
variable {d : ℕ}

instance pieriFinite (l j : ℕ) (t : Shape d) :
    Finite {m : Shape d // Antitone m ∧ mass m = 2*l ∧ (∀ i, Even (m i)) ∧
      Interlaces t m ∧ mass t = mass m + j} := by
  let f : {m : Shape d // Antitone m ∧ mass m = 2*l ∧ (∀ i, Even (m i)) ∧
      Interlaces t m ∧ mass t = mass m + j} → (Fin (d+1) → Fin (2*l+1)) :=
    fun m i => ⟨m.val i, Nat.lt_succ_of_le ((slot_le_mass m.val i).trans_eq m.property.2.1)⟩
  apply Finite.of_injective f
  intro m n h
  exact Subtype.ext (funext fun i => congrArg Fin.val (congrFun h i))

theorem pieri_count (l j : ℕ) (t : Shape d) (ht : Antitone t)
    (ih : ∀ m : Shape d, IsShape l 2 m →
      coeff l 2 m = if (∀ i, Even (m i)) then 1 else 0) :
    timesH j (clear (weights l 2)) (shifted t) =
      (Nat.card {m : Shape d // Antitone m ∧ mass m = 2*l ∧ (∀ i, Even (m i)) ∧
        Interlaces t m ∧ mass t = mass m + j} : ℤ) := by
  obtain ⟨S, hS, he⟩ := timesH_expansion j t ht (weights l 2)
    (weights_symmetric l 2 d) (weights_homogeneous l 2 d)
  let R := S.filter fun m => (∀ i, Even (m i)) ∧ Interlaces t m ∧ mass t = mass m + j
  have hR (m : Shape d) : m ∈ R ↔ Antitone m ∧ mass m = 2*l ∧ (∀ i, Even (m i)) ∧
      Interlaces t m ∧ mass t = mass m + j := by
    unfold R
    rw [mem_filter, hS]
    change ((Antitone m ∧ mass m = l*2*1) ∧ _) ↔ _
    rw [Nat.mul_one, Nat.mul_comm l 2, and_assoc]
  let e : {m : Shape d // Antitone m ∧ mass m = 2*l ∧ (∀ i, Even (m i)) ∧
      Interlaces t m ∧ mass t = mass m + j} ≃ ↥R :=
    Equiv.subtypeEquivRight fun m => (hR m).symm
  rw [he, Nat.card_congr e, Nat.card_eq_fintype_card, Fintype.card_coe]
  unfold R
  rw [← Finset.sum_boole]
  refine sum_congr rfl fun m hm => ?_
  have hshape : IsShape l 2 m := ⟨((hS m).mp hm).1, ((hS m).mp hm).2.trans (mul_one _)⟩
  have hm' : clear (weights l 2) (shifted m) = if ∀ i, Even (m i) then 1 else 0 := by
    change cleared l 2 (shifted m) = _
    rw [cleared_dominant, ← coeff_eq_alternant hshape, ih m hshape]
  rw [hm']
  by_cases hg : mass t = mass m + j ∧ Interlaces t m
  · rw [ite_eq_left hg]
    simp [hg.1, hg.2]
  · have hn : ¬ ((∀ i, Even (m i)) ∧ Interlaces t m ∧ mass t = mass m + j) :=
      fun h => hg ⟨h.2.2, h.2.1⟩
    rw [ite_eq_right hg, ite_eq_right hn]

end FixedRank.Square
