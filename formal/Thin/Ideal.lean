import Thin.Principal

/-! Use precisely the partitions below the requested partition.
This makes the finite two-strip identity unconditional in the shape. -/
namespace FixedRank.Thin
open Finset
noncomputable section
variable {d : ℕ} {R : Type*} [CommRing R]

def below (l : Shape d) : Finset (Shape d) := by
  classical
  exact (univ.image fun v : (i : Fin (d+1)) → Fin (l i+1) =>
    (fun i => (v i).val : Shape d)).filter Antitone

theorem mem_below (l t : Shape d) :
    t ∈ below l ↔ Antitone t ∧ ∀ i, t i ≤ l i := by
  classical
  unfold below
  rw [mem_filter]
  constructor
  · rintro ⟨hv,ht⟩
    obtain ⟨v,_,rfl⟩ := mem_image.mp hv
    exact ⟨ht,fun i => Nat.le_of_lt_succ (v i).isLt⟩
  · rintro ⟨ht,h⟩
    exact ⟨mem_image.mpr ⟨fun i => ⟨t i,Nat.lt_succ_of_le (h i)⟩,mem_univ _,rfl⟩,ht⟩

theorem below_down (l : Shape d) : Downward (below l) := by
  refine ⟨fun t ht => ((mem_below l t).mp ht).1,?_⟩
  intro t ht m hm h
  exact (mem_below l m).mpr ⟨hm, fun i => (h i).trans (((mem_below l t).mp ht).2 i)⟩

theorem principal_identity (q : R) (n : ℕ) (l : Shape d) (hl : Antitone l) :
    (∑ t ∈ below l, if Vertical l t then
      (-q)^(mass l - mass t) * ∑ m ∈ below l,
        if Vertical t m then (-1 : R)^(mass t - mass m) *
          tableau (below l) (powers q (n+2)) m else 0
      else 0) = q^(2 * mass l) * tableau (below l) (powers q n) l :=
  principal_remove_two (below_down l) q n l ((mem_below l l).mpr ⟨hl,fun _ => le_rfl⟩)

end
end FixedRank.Thin
