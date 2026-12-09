import Mathlib.Algebra.BigOperators.Fin
import BinaryBridge.Ratio
import Mathlib.Data.Fintype.Sum
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! The three anchor fibres have sizes 3, 4 and 5. The remaining
fibres are singletons. A permutation that creates no new collision
must therefore act on the labels of the singleton fibres. -/
namespace FixedRank.AnchorClasses
open Finset Equiv BinaryBridge
variable {n : ℕ}

abbrev Slot (n : ℕ) := Fin 3 ⊕ Fin 4 ⊕ Fin 5 ⊕ Fin n

def free (i : Fin n) : Slot n := .inr (.inr (.inr i))

def color : Slot n → ℕ
  | .inl _ => 0
  | .inr (.inl _) => 1
  | .inr (.inr (.inl _)) => 2
  | .inr (.inr (.inr i)) => i.val+3

theorem color_free (i : Fin n) : color (free i) = i.val+3 := rfl

def size (i : Slot n) : ℕ := ∑ j : Slot n, if color i = color j then 1 else 0

theorem size_eq (i : Slot n) : size i = if color i < 3 then color i+3 else 1 := by
  rcases i with i|i|i|i
  · simp [size,Fintype.sum_sum_type,color]
  · simp [size,Fintype.sum_sum_type,color]
  · simp [size,Fintype.sum_sum_type,color]
  · simp [size,Fintype.sum_sum_type,color,Fin.val_inj,
      show i.val+3 ≠ 1 by omega,show i.val+3 ≠ 2 by omega,show ¬i.val+3 < 3 by omega]

def Survives (σ : Perm (Slot n)) : Prop :=
  ∀ i j, color (σ i) = color (σ j) → color i = color j

theorem preserves {σ : Perm (Slot n)} (h : Survives σ) (i : Slot n) :
    size (σ i) = size i := by
  have hle (j : Slot n) : size (σ j) ≤ size j := by
    unfold size
    rw [← Equiv.sum_comp σ (fun k => if color (σ j) = color k then (1:ℕ) else 0)]
    apply sum_le_sum
    intro k _
    by_cases he : color (σ j) = color (σ k)
    · simp [he,h j k he]
    · simp [he]
  exact (sum_eq_sum_iff_of_le fun j _ => hle j).mp (Equiv.sum_comp σ size) i (mem_univ _)

theorem induced {σ : Perm (Slot n)} (h : Survives σ) :
    ∃ ρ : Perm (Fin n), ∀ i, color (σ i) = index ρ (color i) := by
  have hf (i : Fin n) : ∃ j : Fin n, color (σ (free i)) = j.val+3 := by
    have he := preserves h (free i)
    rw [size_eq,size_eq,color_free] at he
    have h3 : 3 ≤ color (σ (free i)) := by split_ifs at he <;> omega
    revert h3
    generalize σ (free i) = k
    rcases k with k|k|k|k
    · simp [color]
    · simp [color]
    · simp [color]
    · exact fun _ => ⟨k,rfl⟩
  choose f hf using hf
  have hin : Function.Injective f := by
    intro i j he
    have eq := h (free i) (free j) (by rw [hf,hf,he])
    rw [color_free,color_free] at eq
    exact Fin.ext (Nat.add_right_cancel eq)
  let ρ := Equiv.ofBijective f (Finite.injective_iff_bijective.mp hin)
  refine ⟨ρ,fun i => ?_⟩
  by_cases hi : color i < 3
  · have he := preserves h i
    rw [size_eq,size_eq,ite_eq_left hi] at he
    rw [index,ite_eq_left hi]
    split_ifs at he <;> omega
  · rcases i with i|i|i|i
    · simp [color] at hi
    · simp [color] at hi
    · simp [color] at hi
    · change color (σ (free i)) = index ρ (i.val+3)
      rw [hf,index_last,Nat.add_comm]
      rfl

end FixedRank.AnchorClasses
