import EdgeTransfer.Pointwise
import EdgeTransfer.Tail

/-! Both the main term and the original integrand satisfy the same
clipped Gaussian majorant, including the shifted first-row gap. -/
namespace FixedRank.EdgeError
open EdgeTransfer EdgeNormal EdgeWall

theorem model_decay {a : ℕ} (ha : 2 ≤ a) {z t ε L : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) (hL : 0 ≤ L) (u y w : ℝ) :
    ‖(leading a z t L u y w : ℂ)‖ ≤
      Real.exp (-(ε^2/600000)*a*(u^2+w^2+min (((a:ℝ)*y)^2) 1)) * (L*y^2/2) * 4 := by
  have hε1 := hzt.trans ((mul_le_of_le_one_right hz.le ht1).trans hz1.le)
  have hq := EdgeWall.lower ha hz hz1 zero_lt_one le_rfl ht ht1 hε
    (by simpa only [one_pow] using hε1) hzt u y w
  have he : -quad a z 1 t u y w/2 ≤
      -(ε^2/600000)*a*(u^2+w^2+min (((a:ℝ)*y)^2) 1) := by
    have hm := mul_le_mul_of_nonneg_left (min_le_left (((a:ℝ)*y)^2) 1)
      (by positivity : 0 ≤ ε^2*a)
    linarith only [hq,hm,show 0 ≤ ε^2*a*(u^2+((a:ℝ)*y)^2+w^2) by positivity]
  rw [Complex.norm_real,Real.norm_eq_abs,leading,abs_mul,abs_mul,abs_of_pos (Real.exp_pos _),
    abs_of_nonneg (sq_nonneg (1-t))]
  exact mul_le_mul (mul_le_mul (Real.exp_le_exp.mpr he) (sin_pair_bound L y hL)
    (abs_nonneg _) (Real.exp_pos _).le) (by nlinarith) (sq_nonneg _) (by positivity)

theorem difference_decay {A G : ℂ} {a c L u y w : ℝ}
    (hA : ‖A‖ ≤ Real.exp (-c*a*(u^2+w^2+min ((a*y)^2) 1))*(L*y^2/2)*4)
    (hG : ‖G‖ ≤ Real.exp (-c*a*(u^2+w^2+min ((a*y)^2) 1))*(L*y^2/2)*4) :
    ‖A-G‖ ≤ 4*L*y^2 * Real.exp (-(c/2)*a*(u^2+w^2+min ((a*y)^2) 1))^2 := by
  refine ((norm_sub_le A G).trans (add_le_add hA hG)).trans_eq ?_
  rw [sq (Real.exp _),← Real.exp_add,show -(c/2)*a*(u^2+w^2+min ((a*y)^2) 1) +
    -(c/2)*a*(u^2+w^2+min ((a*y)^2) 1) = -c*a*(u^2+w^2+min ((a*y)^2) 1) by ring]
  ring

end FixedRank.EdgeError
