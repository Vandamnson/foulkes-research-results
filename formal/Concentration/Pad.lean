import Concentration.Fibers

/-! Enlarge a profile by placing every new occurrence in the distinguished
fiber. The remaining coordinates and their total are unchanged. -/
namespace FixedRank.Concentration
open Finset
variable {ι : Type*} [Fintype ι] {a : ℕ}

theorem tail_count (m : Counts (Option ι) a) :
    (m.val none).val + (∑ i, (m.val (some i)).val) = a :=
  (Fintype.sum_option (fun j => (m.val j).val)).symm.trans m.property

theorem tail_le (m : Counts (Option ι) a) : (∑ i, (m.val (some i)).val) ≤ a := by
  have := tail_count m
  omega

def pad (D : ℕ) (m : Counts (Option ι) a) : Counts (Option ι) (a+D) := by
  let f : Option ι → Fin (a+D+1)
    | none => ⟨(m.val none).val+D, by have := (m.val none).isLt; omega⟩
    | some i => ⟨(m.val (some i)).val, by have := (m.val (some i)).isLt; omega⟩
  refine ⟨f, ?_⟩
  rw [Fintype.sum_option]
  change (m.val none).val+D + (∑ i, (m.val (some i)).val) = a+D
  have := tail_count m
  omega

@[simp] theorem pad_none (D : ℕ) (m : Counts (Option ι) a) :
    ((pad D m).val none).val = (m.val none).val + D := rfl

@[simp] theorem pad_some (D : ℕ) (m : Counts (Option ι) a) (i : ι) :
    ((pad D m).val (some i)).val = (m.val (some i)).val := rfl

theorem pad_injective (D : ℕ) : Function.Injective (@pad ι _ a D) := by
  intro m n h
  apply Subtype.ext
  funext j
  apply Fin.ext
  cases j with
  | none =>
    have he := congrArg (fun c : Counts (Option ι) (a+D) => (c.val none).val) h
    exact Nat.add_right_cancel (show (m.val none).val+D = (n.val none).val+D from he)
  | some i =>
    exact congrArg (fun c : Counts (Option ι) (a+D) => (c.val (some i)).val) h

end FixedRank.Concentration
