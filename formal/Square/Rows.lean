import Series.Adjoin
import Series.Weight
import Series.Slice
import FixedRank.Pack

/-! Row labels for the square character and the weight obtained by
forgetting the first coordinate. -/
namespace FixedRank.Square
open FixedRank.Series FixedRank.Radial.Words
noncomputable section
variable {d : ℕ}

abbrev Rows (k d : ℕ) :=
  {s : Multiset (Shape d) // s.card = k ∧ ∀ v ∈ s, mass v = 2}

theorem finite_rows (k d : ℕ) : Finite (Rows k d) := by
  classical
  let f : Grid k 2 d → Rows k d := fun w => ⟨pack w,pack_spec w⟩
  apply Finite.of_surjective f
  intro s
  obtain ⟨w, hw⟩ := pack_onto s.val s.property.1 s.property.2
  exact ⟨w, Subtype.ext hw⟩

def rowWeight (k d : ℕ) (x : Rows k d) : Shape d := x.val.sum

theorem row_counts (k d : ℕ) : counts (rowWeight k d) = weights k 2 := by
  funext p
  unfold counts weights weightCount
  apply congrArg Nat.cast
  exact Nat.card_congr {
    toFun := fun y => ⟨y.val.val,y.val.property.1,y.val.property.2,y.property⟩
    invFun := fun y => ⟨⟨y.val,y.property.1,y.property.2.1⟩,y.property.2.2⟩
    left_inv := fun _ => rfl
    right_inv := fun _ => rfl }

theorem slice_rows (k d : ℕ) :
    slice (k*2) (weights k 2) =
      counts (fun x : Rows k (d+1) => tail (rowWeight k (d+1) x)) := by
  rw [← row_counts k (d+1)]
  funext p
  unfold slice counts
  apply congrArg Nat.cast
  apply Nat.card_congr
  refine Equiv.subtypeEquiv (Equiv.refl _) fun x => ?_
  change (∀ i, (x.val.sum i : ℤ) = restore (k*2) p i) ↔
    (∀ i, (tail x.val.sum i : ℤ) = p i)
  constructor
  · intro h i
    simpa only [tail,restore,Fin.cons_succ] using h i.succ
  · intro h
    have hmass := total_mass x.property.2
    rw [x.property.1] at hmass
    exact fun i => congrFun (restore_tail _ hmass p h).symm i

end
end FixedRank.Square
