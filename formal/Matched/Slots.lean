import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Logic.Equiv.Fintype

/-! Each slot belongs to one block and has a position in that block.
One chosen block can occupy the initial positions without reordering it. -/
namespace FixedRank.Matched
open Finset

abbrev Slots {ι : Type*} (m : ι → ℕ) := Σ i : ι, Fin (m i)

theorem prod_slots {ι : Type*} [Fintype ι] (m : ι → ℕ) {k : ℕ}
    (e : Fin k ≃ Slots m) (f : ι → ℕ → ℝ) :
    (∏ i, ∏ j ∈ range (m i), f i j) = ∏ j : Fin k, f (e j).1 (e j).2.val := by
  calc
    _ = ∏ i, ∏ j : Fin (m i), f i j.val :=
      prod_congr rfl fun i _ => (Fin.prod_univ_eq_prod_range (f i) (m i)).symm
    _ = ∏ x : Slots m, f x.1 x.2.val :=
      (Fintype.prod_sigma (fun x : Slots m => f x.1 x.2.val)).symm
    _ = _ := (e.prod_comp (fun x : Slots m => f x.1 x.2.val)).symm

theorem slots_first {ι : Type*} [Fintype ι] (m : ι → ℕ) (u : ι) :
    ∃ e : Fin (∑ i, m i) ≃ Slots m, ∀ j : Fin (m u),
      ∃ k : Fin (∑ i, m i), k.val = j.val ∧ e k = ⟨u,j⟩ := by
  classical
  let put : Fin (m u) → Slots m := fun j => ⟨u,j⟩
  have hput : Function.Injective put :=
    fun _ _ h => Fin.ext (congrArg (fun x : Slots m => x.2.val) h)
  have hcard : Fintype.card (Slots m) = ∑ i, m i := by
    simp only [Slots, Fintype.card_sigma, Fintype.card_fin]
  have hu : m u ≤ ∑ i, m i := by
    simpa only [Fintype.card_fin, hcard] using Fintype.card_le_of_injective put hput
  let e₀ := (Fintype.equivFinOfCardEq hcard).symm
  let headSlot : Fin (m u) → Fin (∑ i, m i) := fun j => ⟨j.val,j.isLt.trans_le hu⟩
  have hp : Function.Injective headSlot :=
    fun _ _ h => Fin.ext (congrArg (fun x : Fin (∑ i, m i) => x.val) h)
  obtain ⟨σ,hσ⟩ := Equiv.Perm.exists_extending_pair (e₀ ∘ headSlot) put
    (e₀.injective.comp hp) hput
  exact ⟨e₀.trans σ,fun j => ⟨headSlot j,rfl,hσ j⟩⟩

end FixedRank.Matched
