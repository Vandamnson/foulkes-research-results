import Allocation.Blocks
import FixedRank.FirstBoundary

/-! Empty and degree-zero blocks contribute the identity. A single
row or a multiset of degree-one rows gives one complete factor. -/
namespace FixedRank.Allocation
open Finset
variable {d : ℕ}

theorem block_zero_left (j : ℕ) (F : Exponent d → ℤ) : block 0 j F = F := by
  funext p
  let z : Block d 0 j := ⟨0, by simp⟩
  rw [block, sum_eq_single_of_mem z (mem_univ _)]
  · simp [z]
  · intro y _ hy
    exact (hy (Subtype.ext (Multiset.card_eq_zero.mp y.property.1))).elim

theorem block_zero_right (m : ℕ) (F : Exponent d → ℤ) : block m 0 F = F := by
  funext p
  let z : Block d m 0 := ⟨Multiset.replicate m 0, Multiset.card_replicate _ _, by
    intro v hv
    rw [Multiset.eq_of_mem_replicate hv]
    simp [mass]⟩
  rw [block, sum_eq_single_of_mem z (mem_univ _)]
  · simp [z, Multiset.sum_replicate]
  · intro y _ hy
    have he : y.val = Multiset.replicate y.val.card 0 := by
      apply Multiset.eq_replicate_card.mpr
      intro v hv
      funext i
      exact Nat.eq_zero_of_le_zero ((slot_le_mass v i).trans_eq (y.property.2 v hv))
    rw [y.property.1] at he
    exact (hy (Subtype.ext he)).elim

theorem block_one_left (j : ℕ) (F : Exponent d → ℤ) : block 1 j F = timesH j F := by
  funext p
  unfold block timesH
  refine sum_bij (fun y _ => y.val.sum) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro y _
    apply (mem_monomials _).mpr
    rw [total_mass y.property.2, y.property.1, one_mul]
  · intro y _ z _ he
    have single (x : Block d 1 j) : x.val = {x.val.sum} := by
      obtain ⟨v, hv⟩ := Multiset.card_eq_one.mp x.property.1
      rw [hv, Multiset.sum_singleton]
    apply Subtype.ext
    exact (single y).trans ((congrArg (fun v => ({v} : Multiset (Shape d))) he).trans
      (single z).symm)
  · intro v hv
    let y : Block d 1 j := ⟨{v}, Multiset.card_singleton _, by
      intro w hw
      rw [Multiset.mem_singleton.mp hw]
      exact (mem_monomials _).mp hv⟩
    exact ⟨y, mem_univ _, Multiset.sum_singleton _⟩

theorem block_one_right (m : ℕ) (F : Exponent d → ℤ) : block m 1 F = timesH m F := by
  funext p
  unfold block timesH
  refine sum_bij (fun y _ => y.val.sum) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro y _
    apply (mem_monomials _).mpr
    rw [total_mass y.property.2, y.property.1, mul_one]
  · intro y _ z _ he
    apply Subtype.ext
    exact (units_multiset_sum _ y.property.2).symm.trans
      ((congrArg units he).trans (units_multiset_sum _ z.property.2))
  · intro v hv
    let y : Block d m 1 := ⟨units v,
      (card_units v).trans ((mem_monomials _).mp hv), units_mem_one v⟩
    exact ⟨y, mem_univ _, units_sum v⟩

end FixedRank.Allocation
