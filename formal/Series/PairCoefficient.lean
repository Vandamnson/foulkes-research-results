import Series.LinearSlots
import Series.PairMap

/-! A noncolumn constituent of a tensor power survives a symmetric
pair, with a polynomial upper bound for the loss of multiplicity. -/
namespace FixedRank.Series
open Radial Radial.Words
noncomputable section
variable {d : ℕ} {α : Type} [Fintype α] [DecidableEq α]

private theorem two_perms (π : Equiv.Perm (Fin 2)) :
    π = 1 ∨ π = Equiv.swap 0 1 := by
  have hne : π 0 ≠ π 1 := π.injective.ne (by decide)
  by_cases h : π 0 = 0
  · left
    have h1 : π 1 = 1 := by omega
    apply Equiv.ext
    intro i
    rcases (show i = 0 ∨ i = 1 by omega) with rfl | rfl
    · exact h
    · exact h1
  · right
    have h0 : π 0 = 1 := by omega
    have h1 : π 1 = 0 := by omega
    apply Equiv.ext
    intro i
    rcases (show i = 0 ∨ i = 1 by omega) with rfl | rfl
    · rw [Equiv.swap_apply_left,h0]
    · rw [Equiv.swap_apply_right,h1]

omit [Fintype α] in
theorem rowPack_pair :
    pairInvariant (.inl 0) (.inl 1) (rowPack (α:=α) (d:=d) 2) := by
  intro w z h
  obtain ⟨π,hπ⟩ := rowPack_relabel 2 w z h
  rcases two_perms π with rfl | rfl
  · left
    rw [← hπ]
    funext s
    cases s <;> rfl
  · right
    rw [← hπ]
    funext s
    cases s with
    | inl i =>
      rcases (show i = 0 ∨ i = 1 by omega) with rfl | rfl
      · simp
      · simp
    | inr i =>
      rw [Function.comp_apply,Equiv.swap_apply_of_ne_of_ne (by simp) (by simp)]
      rfl

/-- Here α indexes all the remaining linear letters. The two added
letters are indexed separately by Fin 2. -/
theorem pair_coefficient (α : Type) [Fintype α] [DecidableEq α]
    (l : Shape d) (hl : Antitone l) (h : 2 ≤ l 0) :
    fiberSchur (wordWt (α:=Fin 2 ⊕ α)) l ≤
      ((Fintype.card α + 2 : ℕ) : ℤ)^2 *
        timesH 2 (clear (counts (wordWt (α:=α)))) (shifted l) := by
  rw [word_schur l hl, ← letter_clear,
    fiber_schur_eq (rowPack 2) (plusLetter 2 wordWt) (rowPack_onto 2 d)
      (rowPack_count 2) (rowPack_orbits 2) l hl]
  have hb := pair_loss (rowPack_orbits (α:=α) (d:=d) 2) rowPack_pair
    (by simp) (fun i => (l i : ℤ)) 0 (by exact_mod_cast h)
  rw [Fintype.card_sum,Fintype.card_fin,add_comm 2] at hb
  exact_mod_cast hb

end
end FixedRank.Series
