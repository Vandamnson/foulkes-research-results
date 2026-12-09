import Errors.Repeated
import Errors.Remainder

/-! Locate every discrepancy. Each condition involves only the list of
slot sizes, so it can be tested before summing over transverse weights. -/
namespace FixedRank.Errors
open Finset Layers
noncomputable section
variable {d n g : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}

def crowded (n u T k M : ℕ) : Prop :=
  (n < k ∨ n+2 ≤ k+u) ∧ M + 2*n ≤ T + 2*k + 2*u

theorem unmarked_support (hl : Antitone l) (ho : occ g s = 0)
    (h : remainder n g l s ≠ 0) :
    crowded n (l 2) (mass (tail l)) s.card (mass s.sum) := by
  have hz := (over_card_eq_zero_iff g s).mpr ho
  have hk : n < s.card ∨ n+2 ≤ s.card + l 2 := by
    by_contra h'
    exact h (few_exact hl (by omega) (by omega) hz)
  refine ⟨hk,?_⟩
  by_contra hn
  have hf : ¬ FitsCore g (mass (tail l)) s := fun h' => by have := h'.1; omega
  have hq : chargeSum n l s = 0 := by
    by_contra h'
    have := charge_bound h'
    omega
  apply h
  rw [remainder,ite_eq_right hf,hq,weightTerm_zero _ _ (by omega),mul_zero,sub_zero,sub_zero]

theorem marked_remainder (ho : occ g s ≠ 0) :
    remainder n g l s = chargeSum n l s +
      (((over g s).card : ℤ) - 1) * weightTerm (tail l) s.sum := by
  have hf : ¬ FitsCore g (mass (tail l)) s :=
    fun h => ho ((occ_eq_zero_iff g s).mpr h.2)
  rw [remainder,ite_eq_right hf]
  ring

theorem marked_support (ho : occ g s ≠ 0) (h : remainder n g l s ≠ 0) :
    mass s.sum + n + 1 ≤ mass (tail l) + s.card ∨
      2 ≤ occ g s ∧ mass s.sum = mass (tail l) := by
  rw [marked_remainder ho] at h
  by_cases hq : chargeSum n l s = 0
  · rw [hq,zero_add] at h
    obtain ⟨ha,hb⟩ := mul_ne_zero_iff.mp h
    refine Or.inr ⟨?_,weightTerm_mass _ _ hb⟩
    by_contra hn
    have := over_card_eq_one_of_occ_eq_one (show occ g s = 1 by omega)
    omega
  · exact Or.inl (charge_bound hq)

theorem support (hl : Antitone l) (h : remainder n g l s ≠ 0) :
    (occ g s = 0 ∧ crowded n (l 2) (mass (tail l)) s.card (mass s.sum)) ∨
    (1 ≤ occ g s ∧ mass s.sum + n + 1 ≤ mass (tail l) + s.card) ∨
    (2 ≤ occ g s ∧ mass s.sum = mass (tail l)) := by
  by_cases ho : occ g s = 0
  · exact Or.inl ⟨ho,unmarked_support hl ho h⟩
  · exact Or.inr ((marked_support ho h).imp_left fun h' => ⟨by omega,h'⟩)

end
end FixedRank.Errors
