import Errors.Minor
import Errors.Slack
import Layers.Formula

/-! Separate the scalar gates from the transverse alternant. The latter
has width at most two and one complete factor determined by the slack. -/
namespace FixedRank.Errors
open Layers Finset Equiv.Perm
noncomputable section
variable {d : ℕ}

theorem contribution_minor (n : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) :
    contribution n l s = ∑ x : Fin (d+3), ∑ y : Fin (d+2),
      if mass (tail l) + s.card ≤ n + mass s.sum + x.val ∧
          s.sum 0 + 1 ≤ l 1 + (x.succAbove y).val then
        (-1 : ℤ)^(x.val + y.val) *
          timesH (mass (tail (tail l)) - mass (minorShape x y) - mass (tail s.sum))
            (numerator (minorShape x y)) (unfilled (tail (tail l)) (tail s.sum))
      else 0 := by
  rw [contribution,sum_minorPerm]
  refine sum_congr rfl fun x _ => sum_congr rfl fun y _ => ?_
  rw [← slack_eq]
  split
  · next h =>
    rw [mul_sum]
    refine sum_congr rfl fun τ _ => ?_
    simp only [accepts_minor_iff,h.1,h.2,true_and,minorPerm_sign,tail]
    have ar (P : Prop) (D E : Decidable P) (a b : ℤ) :
        @ite ℤ P D (a*b) 0 = a * @ite ℤ P E b 0 := by
      by_cases hp : P <;> simp [hp]
    exact ar _ _ _ _ _
  · next hn =>
    refine sum_eq_zero fun τ _ => ite_eq_right ?_
    intro h
    have hh := (accepts_minor_iff x y τ n l s).mp h
    exact hn ⟨hh.1,hh.2.1⟩

end
end FixedRank.Errors
