import Hooks.Continue
import Hooks.PaletteWeight

/-! A polynomial expression for positive palette sizes determines
the column coefficient. Zero colors need no separate counting formula. -/
namespace FixedRank.Hooks
open Polynomial Finset
noncomputable section

theorem eq_of_eval_pos (P R : ℚ[X])
    (h : ∀ t : ℕ, P.eval ((t+1 : ℕ) : ℚ) = R.eval ((t+1 : ℕ) : ℚ)) : P = R := by
  apply Polynomial.eq_of_infinite_eval_eq
  have hi : Function.Injective (fun t : ℕ => ((t+1 : ℕ) : ℚ)) := by
    intro i j he
    exact Nat.add_right_cancel (Nat.cast_injective he)
  apply (Set.infinite_range_of_injective hi).mono
  rintro _ ⟨t,rfl⟩
  exact h t

theorem column_count (a b : ℕ) (x y : ℤ) (k : ℕ)
    {α : Type} [Fintype α] (P : α → ℚ[X]) (good : α → Prop) [DecidablePred good]
    (hp : ∀ t : ℕ, ∑ s, (P s).eval ((t+1 : ℕ) : ℚ) =
      (Nat.card (PaletteConfig a b x y k (t+1)) : ℚ))
    (hm : ∀ s, (P s).eval (-1) = if good s then (-1 : ℚ)^k else 0) :
    column a b k x y = (Nat.card {s // good s} : ℤ) := by
  have hr := binary_regular a b x y
  have he : palettePoly (binaryFamily a b x y) k = ∑ s, P s := by
    apply eq_of_eval_pos
    intro t
    rw [palettePoly_nat hr,palette_weight,eval_finsetSum,hp,Int.cast_natCast]
  change col (binaryFamily a b x y) k = _
  apply Int.cast_injective (α := ℚ)
  rw [column_continuation hr,he,eval_finsetSum,mul_sum,Int.cast_natCast,
    Nat.card_eq_fintype_card,Fintype.card_subtype,← sum_boole]
  refine sum_congr rfl fun s _ => ?_
  rw [hm]
  split
  · rw [← mul_pow,neg_mul_neg,one_mul,one_pow]
  · rw [mul_zero]

end
end FixedRank.Hooks
