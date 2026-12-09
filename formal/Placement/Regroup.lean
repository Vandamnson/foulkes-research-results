import Placement.Base
import Placement.Budget
import Placement.Marked
import Placement.Collapse

/-! Eliminate all distinct-value statistics from the signed correction.
Every gate in the resulting formula is constant on each profile. -/
namespace FixedRank.Placement
open Errors Layers Finset
noncomputable section
variable {d a n g : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}

def returned (g : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) : ℤ :=
  if 1 ≤ occ g s ∧ g + mass s.sum < mass (tail l)
  then weightTerm (tail (tail l)) (tail s.sum) else 0

def grouped (n g : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) : ℤ :=
  base n g l s + returned g l s

theorem regroup (n : ℕ) (hg : 1 ≤ g) (hl : Antitone l) (hu : l 2 ≤ g) :
    errorSum n g l = ∑ s : Core (2*mass (tail l)) (2*mass (tail l)) (d+2),
      grouped n g l s.val := by
  have ht : Antitone (tail l) := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
  unfold errorSum grouped
  simp_rw [split_base,markedCount]
  rw [sum_add_distrib,sum_add_distrib,marked_sum hg (tail l)]
  apply congrArg (_ + ·)
  refine sum_congr rfl fun s _ => ?_
  rw [collapse_row (tail l) s.val.sum ht hu,returned]
  by_cases ho : 1 ≤ occ g s.val <;> simp [ho]

theorem grouped_tail (he : grouped n g l s ≠ 0) :
    mass (tail s.sum) ≤ mass (tail (tail l)) := by
  by_cases hb : base n g l s = 0
  · rw [grouped,hb,zero_add,returned] at he
    split at he
    · exact (weightTerm_mass _ _ he).le
    · exact (he rfl).elim
  · exact base_tail hb

theorem grouped_eligible (ha : a ≤ n) (hg : a ≤ g) (hl : Antitone l)
    (he : grouped n g l s ≠ 0) : eligible a g l s := by
  by_cases hb : base n g l s = 0
  · rw [grouped,hb,zero_add,returned] at he
    split at he
    · next h => exact Or.inr (Or.inl ⟨h.1,by have := h.2; omega⟩)
    · exact (he rfl).elim
  · unfold eligible
    rcases base_support hl hb with ⟨hz,hc⟩ | ⟨ho,hq⟩ | hw
    · refine Or.inl ⟨hz,?_⟩
      unfold crowded at *
      omega
    · exact Or.inr (Or.inl ⟨ho,by omega⟩)
    · exact Or.inr (Or.inr hw)

end
end FixedRank.Placement
