import Series.Adjoin
import Series.Products

/-! Operators for adjoining multisets of equal-degree rows. Commutativity
makes a product of these operators independent of the order of its factors. -/
namespace FixedRank.Allocation
open Radial.Words Series Finset
noncomputable section
variable {d : ℕ}

abbrev Block (d m j : ℕ) :=
  {s : Multiset (Shape d) // s.card = m ∧ ∀ v ∈ s, mass v = j}

theorem block_finite (d m j : ℕ) : Finite (Block d m j) := by
  classical
  let f : Grid m j d → Block d m j := fun w => ⟨pack w, pack_spec w⟩
  apply Finite.of_surjective f
  intro s
  obtain ⟨w, hw⟩ := pack_onto s.val s.property.1 s.property.2
  exact ⟨w, Subtype.ext hw⟩

instance blockFintype (d m j : ℕ) : Fintype (Block d m j) :=
  letI := block_finite d m j
  Fintype.ofFinite _

def block (m j : ℕ) (F : Exponent d → ℤ) (p : Exponent d) : ℤ :=
  ∑ y : Block d m j, F (fun i => p i - (y.val.sum i : ℤ))

theorem block_commute (m j n k : ℕ) (F : Exponent d → ℤ) :
    block m j (block n k F) = block n k (block m j F) := by
  funext p
  unfold block
  rw [sum_comm]
  refine sum_congr rfl fun y _ => sum_congr rfl fun z _ => congrArg F ?_
  funext i
  exact sub_right_comm _ _ _

private def pairBlock (t : ℕ × ℕ) (F : Exponent d → ℤ) : Exponent d → ℤ :=
  block t.1 t.2 F

private instance pairBlock_comm : LeftCommutative (pairBlock (d := d)) :=
  ⟨fun t s F => block_commute t.1 t.2 s.1 s.2 F⟩

def blocks (u : Multiset (ℕ × ℕ)) (F : Exponent d → ℤ) : Exponent d → ℤ :=
  u.foldr pairBlock F

theorem blocks_zero (F : Exponent d → ℤ) : blocks 0 F = F := rfl

theorem blocks_cons (t : ℕ × ℕ) (u : Multiset (ℕ × ℕ)) (F : Exponent d → ℤ) :
    blocks (t ::ₘ u) F = block t.1 t.2 (blocks u F) :=
  Multiset.foldr_cons pairBlock F t u

theorem blocks_add (u v : Multiset (ℕ × ℕ)) (F : Exponent d → ℤ) :
    blocks (u+v) F = blocks u (blocks v F) :=
  Multiset.foldr_add pairBlock F u v

end
end FixedRank.Allocation
