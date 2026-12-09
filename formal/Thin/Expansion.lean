import Thin.Gaussian
import Thin.Newton

/-! The partial fractions identity for a finite binary rectangle,
in formal power series, with the common denominator kept on the left. -/
namespace FixedRank.Thin
open PowerSeries Finset
noncomputable section

theorem gaussian_expand (b a : ℕ) :
    gaussian b a * denom X a =
      ∑ j ∈ range (a+1), (-1 : PowerSeries ℤ)^j * X^(j*b+j*(j+1)/2) * gaussian j (a-j) := by
  rw [gaussian_finite]
  have h := newton (X : PowerSeries ℤ) (X^b) gaussian
    gaussian_zero_left gaussian_zero_right gaussian_step a
  simp only [← pow_add,← pow_mul,← Nat.add_assoc] at h
  rw [h]
  refine sum_congr rfl fun j _ => ?_
  rw [Nat.mul_comm j b, pow_add, mul_assoc ((-1 : PowerSeries ℤ)^j)]

end
end FixedRank.Thin
