import Allocation.Cost

/-! Elementary size bounds relating the number of tags, the total
charge and the total degree of a multiset of tags. -/
namespace FixedRank.Allocation

variable {u : Multiset (ℕ × ℕ)} {e : ℕ × ℕ}

theorem card_le_degree (hu : ∀ e ∈ u, 1 ≤ e.2) : u.card ≤ degree u := by
  induction u using Multiset.induction_on with
  | empty => simp [degree]
  | cons a s ih =>
    have ha : 1 ≤ a.2 := hu a (Multiset.mem_cons.2 (Or.inl rfl))
    have hs : s.card ≤ degree s :=
      ih fun x hx => hu x (Multiset.mem_cons.2 (Or.inr hx))
    simp only [degree, Multiset.map_cons, Multiset.sum_cons, Multiset.card_cons] at hs ⊢
    omega

theorem reserve_ready (h : 2 ≤ degree u) : 2 ≤ u.card ∨ ∃ e ∈ u, 2 ≤ e.2 := by
  by_cases hc : 2 ≤ u.card
  · exact Or.inl hc
  right
  have hc' : u.card = 0 ∨ u.card = 1 := by omega
  rcases hc' with h0 | h1
  · obtain rfl := Multiset.card_eq_zero.mp h0
    simp [degree] at h
  · obtain ⟨a, rfl⟩ := Multiset.card_eq_one.mp h1
    refine ⟨a, Multiset.mem_singleton.2 rfl, ?_⟩
    simpa [degree] using h

theorem charge_le_of_mem (he : e ∈ u) : e.1 ≤ charge u := by
  obtain ⟨r, rfl⟩ := Multiset.exists_cons_of_mem he
  simp only [charge, Multiset.map_cons, Multiset.sum_cons]
  exact Nat.le_add_right _ _

theorem degree_le_of_mem (he : e ∈ u) : e.2 ≤ degree u := by
  obtain ⟨r, rfl⟩ := Multiset.exists_cons_of_mem he
  simp only [degree, Multiset.map_cons, Multiset.sum_cons]
  exact Nat.le_add_right _ _

end FixedRank.Allocation
