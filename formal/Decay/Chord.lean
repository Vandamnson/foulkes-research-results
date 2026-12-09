import Conditioned.Recurrence
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Ring

/-! A lower bound on the chord length of the unit circle over the
principal interval, including both endpoints. -/
namespace FixedRank.Decay

theorem wave_lower (t : ℝ) (ht : |t| ≤ Real.pi) :
    (4 / Real.pi ^ 2) * |t| ^ 2 ≤ ‖Conditioned.wave t - 1‖ ^ 2 := by
  have hre : (Conditioned.wave t).re = Real.cos t := by
    rw [Conditioned.wave, mul_comm, Complex.exp_ofReal_mul_I_re]
  rw [Complex.norm_sub_one_sq_eq_of_norm_eq_one (Conditioned.wave_norm t), hre, sq_abs]
  calc
    _ = 2 * (2 / Real.pi ^ 2 * t ^ 2) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left
      (le_sub_comm.mp (Real.cos_le_one_sub_mul_cos_sq ht)) zero_le_two

end FixedRank.Decay
