import Allocation.Blocks
import Series.SplitBlock
import Series.Adjoin

/-! Transport product labels along a reindexing or split off one
distinguished block. Both identities hold at every integer exponent. -/
namespace FixedRank.Allocation
open Radial.Words Series
noncomputable section

variable {d : ℕ} {ι κ : Type}

private theorem counts_of_equiv {α β : Type*} (f : α → Shape d) (g : β → Shape d)
    (e : α ≃ β) (he : ∀ y, f y = g (e y)) : counts f = counts g := by
  funext p
  unfold counts
  apply congrArg (Nat.cast : ℕ → ℤ)
  apply Nat.card_congr
  refine Equiv.subtypeEquiv e fun y => ?_
  rw [he]

theorem counts_block {β : Type*} [Finite β] (m j : ℕ) (wt : β → Shape d) :
    counts (fun z : Block d m j × β => z.1.val.sum + wt z.2) = block m j (counts wt) := by
  classical
  funext p
  let A := {z : Block d m j × β // ∀ i, ((z.1.val.sum + wt z.2) i : ℤ) = p i}
  let B (v : Block d m j) := {y : β // ∀ i, (wt y i : ℤ) = p i - (v.val.sum i : ℤ)}
  let e : A ≃ Σ v, B v := {
    toFun := fun z => ⟨z.val.1,z.val.2,fun i => by
      have h := z.property i
      simp only [Pi.add_apply,Nat.cast_add] at h
      omega⟩
    invFun := fun z => ⟨(z.1,z.2.val),fun i => by
      have h := z.2.property i
      simp only [Pi.add_apply,Nat.cast_add]
      omega⟩
    left_inv := fun _ => rfl
    right_inv := fun _ => rfl }
  change (Nat.card A : ℤ) = ∑ v : Block d m j, counts wt (fun i => p i - v.val.sum i)
  rw [Nat.card_congr e,Nat.card_sigma,Nat.cast_sum]
  rfl

theorem counts_addFactor [Fintype ι] (m j : ℕ) (a b : ι → ℕ) :
    counts (prodWt (d:=d) (addFactor m a) (addFactor j b)) =
      block m j (counts (prodWt (d:=d) a b)) := by
  let _ := prodLabel_finite a b d
  rw [← counts_block]
  let e : ProdLabel (addFactor m a) (addFactor j b) d ≃ Block d m j × ProdLabel a b d :=
    Equiv.piOptionEquivProd (β := fun t => Block d (addFactor m a t) (addFactor j b t))
  refine counts_of_equiv _ _ e fun y => ?_
  exact Fintype.sum_option (fun t => (y t).val.sum)

theorem counts_reindex [Fintype ι] [Fintype κ] (e : ι ≃ κ) (a b : κ → ℕ) :
    counts (prodWt (d:=d) (a ∘ e) (b ∘ e)) = counts (prodWt (d:=d) a b) := by
  symm
  let r : ProdLabel a b d ≃ ProdLabel (a ∘ e) (b ∘ e) d :=
    (Equiv.piCongrLeft (fun t => Block d (a t) (b t)) e).symm
  refine counts_of_equiv _ _ r fun y => ?_
  exact (Equiv.sum_comp e (fun t => (y t).val.sum)).symm

end
end FixedRank.Allocation
