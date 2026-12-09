import Thin.Product
import Thin.Rectangle
import Mathlib.RingTheory.PowerSeries.Inverse

/-! The actual multiset counts satisfy the formal Gaussian product
identity in integer power series. No analytic hypotheses are needed. -/
namespace FixedRank.Thin
open PowerSeries Finset
noncomputable section

def gaussian (b a : ℕ) : PowerSeries ℤ :=
  PowerSeries.mk fun n => (binaryCount b a n : ℤ)

theorem gaussian_coeff (b a r : ℕ) :
    PowerSeries.coeff r (gaussian b a) = (binaryCount b a r : ℤ) := by
  rw [gaussian,coeff_mk]

theorem gaussian_zero_left (a : ℕ) : gaussian 0 a = 1 := by
  ext n
  rw [gaussian_coeff,binaryCount_zero_left,PowerSeries.coeff_one]
  split <;> simp

theorem gaussian_zero_right (b : ℕ) : gaussian b 0 = 1 := by
  ext n
  rw [gaussian_coeff,binaryCount_zero_right,PowerSeries.coeff_one]
  split <;> simp

theorem gaussian_step (b a : ℕ) :
    gaussian (b+1) (a+1) = gaussian (b+1) a + X^(a+1) * gaussian b (a+1) := by
  ext n
  rw [map_add,coeff_X_pow_mul',gaussian_coeff,binaryCount_step,gaussian_coeff,gaussian_coeff]
  split <;> simp

theorem gaussian_denoms (b a : ℕ) :
    gaussian b a * denom X b * denom X a = denom X (b+a) :=
  gaussian_product X gaussian gaussian_zero_left gaussian_zero_right gaussian_step b a

theorem denom_unit (a : ℕ) : IsUnit (denom (X : PowerSeries ℤ) a) := by
  induction a with
  | zero => rw [denom_zero]; exact isUnit_one
  | succ n ih =>
    rw [denom_succ]
    exact ih.mul (isUnit_iff_constantCoeff.mpr (by simp))

theorem gaussian_finite (b a : ℕ) :
    gaussian b a * denom X a = ∏ i ∈ range a, (1 - (X : PowerSeries ℤ) ^ (b+i+1)) := by
  apply (denom_unit b).mul_right_inj.mp
  rw [mul_left_comm,← mul_assoc,gaussian_denoms]
  unfold denom
  rw [prod_range_add]

end
end FixedRank.Thin
