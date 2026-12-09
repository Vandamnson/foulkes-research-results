import Cross.Raw
import Cross.Vertical
import Series.Expansion

/-! Factor out the first coordinate in the cleared character, before
discarding terms with repeated or out-of-range exponents. -/
namespace FixedRank.Cross
open Finset
variable {d : ℕ}

theorem peel (F : Exponent (d+1) → ℤ) (l : Shape (d+1)) :
    Series.clear F (shifted l) = ∑ s : Finset (Fin (d+1)), (-1:ℤ)^s.card *
      Series.clear (fun p => F (Fin.cons ((l 0:ℤ) + (s.card:ℤ)) p)) (lower (tail l) s) := by
  let f := fun p : Fin (d+2) → ℕ => F (fun i => shifted l i + (p i:ℤ))
  refine (raw f).trans ?_
  refine sum_congr rfl fun s _ => congrArg (_ * ·) ?_
  refine sum_congr rfl fun τ _ => congrArg (_ * ·) ?_
  unfold f
  apply congrArg F
  funext i
  cases i using Fin.cases with
  | zero => simp [shifted]
  | succ i =>
    simp only [Fin.cons_succ,lower,shifted,tail,Fin.val_succ]
    split <;> omega

end FixedRank.Cross
