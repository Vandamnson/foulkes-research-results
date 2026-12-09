import EdgeWall.Quadratic

/-! The first-row contrast is orthogonal to both remaining directions
at the grouped calibration. This holds before taking any limit. -/
namespace FixedRank.EdgeProfile
open Finset EdgeNormal CompactEdge
noncomputable section

def contrast (a : ℕ) (z t : ℝ) := quad a z 1 t (-(a:ℝ)/2) 1 (1/2)

theorem split (a : ℕ) (z t u y v : ℝ) :
    quad a z 1 t (u-a*y/2) y (v+y/2) =
      quad a z 1 t u 0 v + y^2 * contrast a z t := by
  unfold contrast quad tri weight angle
  simp only [one_pow,one_mul]
  rw [mul_sum,← sum_add_distrib]
  refine sum_congr rfl fun j hj => ?_
  simp only [← mul_sum]
  rw [EdgeEnergy.sum_sq_closed,EdgeEnergy.sum_sq_closed,EdgeEnergy.sum_sq_closed]
  have hja : j ≤ a+1 := (mem_range.mp hj).le
  rw [Nat.cast_sub hja, Nat.cast_add_one]
  ring

theorem contrast_lower {a : ℕ} (ha : 2 ≤ a) {z t ε : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) :
    ε^2*(a:ℝ)^3/500 ≤ contrast a z t := by
  have hε1 := hzt.trans ((mul_le_of_le_one_right hz.le ht1).trans hz1.le)
  refine le_trans ?_ (EdgeWall.lower ha hz hz1 zero_lt_one le_rfl ht ht1 hε
    (by simpa only [one_pow] using hε1) hzt (-(a:ℝ)/2) 1 (1/2))
  rw [show ε^2*(a:ℝ)^3/500 = ε^2*((a:ℝ)/500*((a:ℝ)*1)^2) by ring]
  refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left ?_ (by positivity)) (sq_nonneg _)
  exact (le_add_of_nonneg_left (sq_nonneg _)).trans (le_add_of_nonneg_right (sq_nonneg _))

theorem split_exp (a : ℕ) (z t u y v : ℝ) :
    Real.exp (-quad a z 1 t (u-a*y/2) y (v+y/2)/2) =
    Real.exp (-quad a z 1 t u 0 v/2) * Real.exp (-(contrast a z t/2)*y^2) := by
  rw [split,← Real.exp_add]
  congr 1
  ring

end
end FixedRank.EdgeProfile
