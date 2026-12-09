import WeightedCycles.Mean
import Moments.OneStep
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Central.Powers

namespace FixedRank.TiltGaussian
open Finset Conditioned WeightedCycles
noncomputable section
variable {ι : Type*} [Fintype ι] {r y : ι → ℝ}

def energy (r y : ι → ℝ) := (∑ i, r i * (y i ^ 2 / 2)) / total r
def oscillation (r y : ι → ℝ) := mean r (fun i => wave (y i))

/-- Second-order Taylor polynomial of `wave` at `y i` (helper). -/
def quad (y : ι → ℝ) (i : ι) : ℂ :=
  1 + Complex.I * (y i : ℂ) - (y i : ℂ) ^ 2 / 2

omit [Fintype ι] in
theorem quad_weighted (r y : ι → ℝ) (i : ι) :
    (r i : ℂ) * quad y i =
      ((r i - r i * (y i ^ 2 / 2) : ℝ) : ℂ) + Complex.I * ((r i * y i : ℝ) : ℂ) := by
  unfold quad
  push_cast
  ring

theorem mean_quad (hp : 0 < total r) (hc : ∑ i, r i * y i = 0) :
    WeightedCycles.mean r (quad y) = ((1 - energy r y : ℝ) : ℂ) := by
  have htot : (∑ i, r i) = total r := rfl
  unfold WeightedCycles.mean WeightedCycles.weighted
  rw [sum_congr rfl fun i _ => quad_weighted r y i, sum_add_distrib, ← mul_sum,
    ← Complex.ofReal_sum, ← Complex.ofReal_sum, hc, Complex.ofReal_zero, mul_zero, add_zero,
    ← Complex.ofReal_div, sum_sub_distrib, sub_div, htot, div_self hp.ne']
  rfl

theorem taylor {B : ℝ} (hr : ∀ i, 0 ≤ r i) (hp : 0 < total r)
    (hy : ∀ i, |y i| ≤ B) (hc : ∑ i, r i * y i = 0) :
    ‖oscillation r y - ((1 - energy r y : ℝ):ℂ)‖ ≤ 5 * B^3 := by
  have he : oscillation r y - ((1 - energy r y : ℝ) : ℂ) =
      WeightedCycles.mean r (fun i => wave (y i) - quad y i) := by
    rw [← mean_quad hp hc]
    unfold oscillation WeightedCycles.mean WeightedCycles.weighted
    rw [← sub_div]
    congr 1
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    ring
  rw [he]
  exact WeightedCycles.mean_bound hr hp fun i => (Moments.wave_taylor (y i)).trans
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (abs_nonneg _) (hy i) 3) (by norm_num))

end
end FixedRank.TiltGaussian

