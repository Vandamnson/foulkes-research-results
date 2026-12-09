import CapSlice.Sum
import BinarySource.Source
import BinarySource.Compositions
import FixedRank.Symmetry
import Mathlib.Data.Nat.Choose.Bounds

/-! With at most t units in the middle coordinate, enumerate the last
coordinate by binary partitions and the remaining middle-coordinate
choices by weak compositions. A nonempty fiber supplies a nonnegative
shape even if no sign assumption has been made on the leading exponent. -/
namespace FixedRank.WiderStrip
open BinarySource BinaryBridge

theorem cost_word {a k : ℕ} {l : Shape 2} (hk : k ≤ l 1) :
    CapSlice.cost a k l ≤ binaryCount a k (l 2) *
      Nat.card (Word (l 1-k) a (l 1-k)) := by
  let p := CapSlice.residual k (CapSlice.top (a+1) k l)
  change weightCount a k p ≤ _
  by_cases hp : 0 < weightCount a k p
  · obtain ⟨u,_,_,hu⟩ := (weight_positive_iff a k p).mp hp
    let τ : Equiv.Perm (Fin 3) := Equiv.swap 1 2
    let q : Shape 2 := u.sum ∘ τ
    have he : p ∘ τ = fun i => (q i : ℤ) := funext fun i => (hu (τ i)).symm
    have h₁ : q 1 = l 2 := by
      apply Nat.cast_injective (R:=ℤ)
      change (u.sum (Equiv.swap 1 2 1) : ℤ) = _
      rw [Equiv.swap_apply_left,hu]
      simp [p,CapSlice.residual,CapSlice.top,show (2 : Fin 3) ≠ 1 by decide,
        show (2 : Fin 3) ≠ 0 by decide]
    have h₂ : q 2 = l 1 - k := by
      apply Nat.cast_injective (R:=ℤ)
      change (u.sum (Equiv.swap 1 2 2) : ℤ) = _
      rw [Equiv.swap_apply_right,hu,Nat.cast_sub hk]
      simp [p,CapSlice.residual,CapSlice.top]
    rw [← weightCount_perm a k p τ,he,← h₁,← h₂]
    exact source a k q
  · exact (Nat.eq_zero_of_not_pos hp).le.trans (Nat.zero_le _)

theorem cost_le {a k t : ℕ} {l : Shape 2} (ha : 1 ≤ a) (hk : k ≤ l 1)
    (ht : l 1 ≤ k+t) : CapSlice.cost a k l ≤ binaryCount a k (l 2) * (a+t)^t := by
  refine (cost_word hk).trans (Nat.mul_le_mul_left _ ?_)
  rw [word_card_choose_sum]
  exact (Nat.choose_le_pow _ _).trans
    ((Nat.pow_le_pow_left (by omega : l 1-k+a-1 ≤ a+t) _).trans
      (Nat.pow_le_pow_right (by omega : 0 < a+t) (by omega)))

end FixedRank.WiderStrip
