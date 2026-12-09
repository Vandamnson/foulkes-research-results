import BinaryTilt.Moments
import BinaryTilt.Series

/-! The second term of the logarithmic expansion is enough to pay
for a uniform loss on a long transverse line. -/
namespace FixedRank.BinaryTilt
open Tilt Finset
noncomputable section

theorem discount {q u : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hu : 0 ≤ u) (hu1 : u < 1)
    {a : ℕ} (ha : 0 < a) (d : ℕ) :
    (1-ratio q a d)*u^2*br (q^2) a / 2 ≤ cost q u a - cost q (ratio q a d*u) (a+d) := by
  obtain ⟨hr,hr1⟩ := ratio_bounds hq ha d
  have hd := (cost_series hq hq1 hu hu1 a).sub
    (cost_series hq hq1 (mul_nonneg hr.le hu)
      ((mul_le_of_le_one_left hu hr1).trans_lt hu1) (a+d))
  refine le_trans ?_ (le_hasSum hd 1 ?_)
  · norm_num
    have hh := moment hq hq1 ha d 1
    norm_num at hh
    linarith only [mul_le_mul_of_nonneg_left hh (sq_nonneg u)]
  · intro k _
    rw [sub_nonneg]
    apply div_le_div_of_nonneg_right _ (by positivity)
    rw [mul_pow, mul_comm (ratio q a d ^ (k+1)), mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (pow_nonneg hu _)
    exact (moment hq hq1 ha d k).trans (mul_le_of_le_one_left
      (br_pos (pow_pos hq _) ha).le (pow_le_one₀ hr.le hr1))

theorem exp_cost {q u : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hu : 0 ≤ u) (hu1 : u < 1)
    (n : ℕ) : Real.exp (cost q u n) = line q u n := by
  unfold cost line
  rw [Real.exp_sum]
  refine prod_congr rfl fun i _ => ?_
  rw [Real.exp_neg, Real.exp_log (sub_pos.mpr
    ((mul_le_of_le_one_right hu (pow_le_one₀ hq.le hq1)).trans_lt hu1))]

end
end FixedRank.BinaryTilt
