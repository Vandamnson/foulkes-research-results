import Allocation.Character
import Allocation.Trivial
import Allocation.Peak

/-! Splitting a rectangular factor off an unlabelled product,
including the cases of singleton rows and singleton columns. -/
namespace FixedRank.Allocation
open Radial.Words Series Placement Finset
noncomputable section
variable {d : ℕ}

theorem realize (u : Multiset (ℕ × ℕ)) :
    ∃ (ι : Type) (_ : Fintype ι) (a b : ι → ℕ), rectangles a b = u := by
  induction u using Multiset.induction_on with
  | empty =>
    refine ⟨PEmpty, inferInstance, fun _ => 0, fun _ => 0, ?_⟩
    simp [rectangles]
  | cons t u ih =>
    obtain ⟨ι,fi,a,b,he⟩ := ih
    let _ := fi
    refine ⟨Option ι,inferInstance,addFactor t.1 a,addFactor t.2 b,?_⟩
    rw [rectangles_option,he]

theorem good_character (u : Multiset (ℕ × ℕ)) (d : ℕ) : Good (character d u) := by
  classical
  obtain ⟨ι,fi,a,b,rfl⟩ := realize u
  let _ := fi
  rw [← counts_character]
  exact good_product a b d

def value (u : Multiset (ℕ × ℕ)) (t : Shape d) : ℤ :=
  clear (character d u) (shifted t)

theorem value_nonneg (u : Multiset (ℕ × ℕ)) {t : Shape d} (ht : Antitone t) :
    0 ≤ value u t := (good_character u d).2.2 t ht

theorem value_rectangles {ι : Type} [Fintype ι] (a b : ι → ℕ) (t : Shape d) :
    value (rectangles a b) t = fiberSchur (prodWt a b) t := by
  rw [value, ← counts_character]
  rfl

theorem value_split (u : Multiset (ℕ × ℕ)) (m j : ℕ) {t : Shape d} (ht : Antitone t) :
    value ((m+1,j) ::ₘ u) t ≤ value ((1,j) ::ₘ (m,j) ::ₘ u) t := by
  classical
  obtain ⟨ι,fi,a,b,rfl⟩ := realize u
  let _ := fi
  have h := split_block m j a b t ht
  rw [← value_rectangles,← value_rectangles,rectangles_option,rectangles_option,rectangles_option] at h
  exact h

theorem value_linear (u : Multiset (ℕ × ℕ)) (m : ℕ) (t : Shape d) :
    value ((m,1) ::ₘ u) t = value ((1,m) ::ₘ u) t := by
  unfold value character
  rw [blocks_cons,blocks_cons,block_one_right,block_one_left]

theorem value_discard (u : Multiset (ℕ × ℕ)) (m : ℕ) (t : Shape d) :
    value ((m,0) ::ₘ u) t = value u t := by
  unfold value character
  rw [blocks_cons,block_zero_right]

end
end FixedRank.Allocation
