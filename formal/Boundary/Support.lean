import Layers.Exceptional

/-! At the first boundary beyond the stable interior, the only hit
whose zero is later than the first two positions has quadratic slots
and no contribution in their second coordinate. -/

namespace FixedRank.Boundary
open Layers
variable {d a : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}
  {σ : Equiv.Perm (Fin (d+3))}

/-- The zero value of the permutation absorbs the entire clipping deficit. -/
theorem hit_card_le (h : Hit a l s σ) : s.card ≤ a := by
  obtain ⟨i, hi⟩ := σ.surjective 0
  have he := h.at_zero hi
  have hz := h i
  rw [hi, Fin.val_zero, he] at hz
  omega

theorem edge_slot_zero (hz : s.sum 1 = 0) : ∀ v ∈ s, v 1 = 0 := by
  intro v hv
  obtain ⟨t, ht⟩ := Multiset.exists_cons_of_mem hv
  rw [ht, Multiset.sum_cons, Pi.add_apply] at hz
  omega

private theorem all_pairs (hs : ∀ v ∈ s, 2 ≤ mass v)
    (hm : mass s.sum = 2*s.card) : ∀ v ∈ s, mass v = 2 := by
  intro v hv
  have hl := hs v hv
  obtain ⟨t, he⟩ := Multiset.exists_cons_of_mem hv
  rw [he] at hs hm
  have ht := core_size (s := t) (fun w hw => hs w (Multiset.mem_cons_of_mem hw))
  rw [mass_cons, Multiset.card_cons] at hm
  omega

/-- In the boundary case every inequality in the late-zero estimate
is sharp. This statement accepts an arbitrary multiset of nonunit
slots, with no assumed upper bound on their mass. -/
theorem edge_support (hs : ∀ v ∈ s, 2 ≤ mass v) (hl : Antitone l)
    (ht : mass (tail l) + l 2 = 2*a+3) (h : Hit a l s σ)
    (h0 : σ 0 ≠ 0) (h1 : σ 1 ≠ 0) :
    σ 0 = 1 ∧ σ 2 = 0 ∧ s.sum 1 = 0 ∧ s.card + l 2 = a+2 ∧
      ∀ v ∈ s, mass v = 2 := by
  have hc := hit_card_le h
  have hb := h.boundary h0
  have hm : mass s.sum ≤ mass (tail l) := by omega
  let c : Core (mass (tail l)) (mass (tail l)) (d+2) :=
    ⟨s, hm, fun v hv => ⟨hs v hv, (member_mass_le hv).trans hm⟩⟩
  obtain ⟨h2, hq, he⟩ := Hit.late_equality (s := c) h h0 hl ht h1
  change mass s.sum = 2*s.card at he
  have hz := h.at_zero (i := (1 : Fin (d+2)).succ) h2
  rw [bounds_succ] at hz
  change (s.sum 1 : ℤ) + 2 - l 2 = (s.card : ℤ) - a at hz
  exact ⟨Fin.ext hq, h2, by omega, by omega, all_pairs hs he⟩

end FixedRank.Boundary
