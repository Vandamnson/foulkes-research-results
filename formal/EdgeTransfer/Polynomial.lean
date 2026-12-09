import EdgeTransfer.Transverse

namespace FixedRank.EdgeTransfer

theorem poly_bound (x y w : ℝ) :
    y^2*(|x|+2*|y|+|w|) ≤ 4*((1+x^2)^2*(1+y^2)^2*(1+w^2)^2) := by
  let P := (1+x^2)*(1+y^2)*(1+w^2)
  have h (u : ℝ) : |u| ≤ 1+u^2 := by nlinarith [sq_nonneg (|u|-1),sq_abs u]
  have hp (u : ℝ) : 1 ≤ 1+u^2 := le_add_of_nonneg_right (sq_nonneg _)
  have hx : 1+x^2 ≤ P :=
    (le_mul_of_one_le_right (by positivity) (hp y)).trans
      (le_mul_of_one_le_right (by positivity) (hp w))
  have hy : 1+y^2 ≤ P :=
    (le_mul_of_one_le_left (by positivity) (hp x)).trans
      (le_mul_of_one_le_right (by positivity) (hp w))
  have hw : 1+w^2 ≤ P :=
    le_mul_of_one_le_left (by positivity) (one_le_mul_of_one_le_of_one_le (hp x) (hp y))
  have hb : |x|+2*|y|+|w| ≤ 4*P := by linarith only [hx,hy,hw,h x,h y,h w]
  refine (mul_le_mul (show y^2 ≤ P by linarith only [hy]) hb (by positivity)
    (by unfold P; positivity)).trans_eq ?_
  unfold P
  ring

theorem exp_bound {a c : ℝ} (ha : 0 < a) (hc : 0 < c) (u y w : ℝ) :
    Real.exp (-c*a*(u^2+w^2+min ((a*y)^2) 1)) ≤
      Real.exp (-(c*min ((Real.sqrt a*u)^2) a)) *
      Real.exp (-(c*min ((a*Real.sqrt a*y)^2) a)) *
      Real.exp (-(c*min ((Real.sqrt a*w)^2) a)) := by
  rw [← Real.exp_add,← Real.exp_add,Real.exp_le_exp]
  have hy : min ((a*Real.sqrt a*y)^2) a = a*min ((a*y)^2) 1 := by
    rw [mul_min_of_nonneg _ _ ha.le,mul_one,mul_pow,mul_pow,Real.sq_sqrt ha.le]
    congr 1
    ring
  rw [hy,mul_pow (Real.sqrt a) u,mul_pow (Real.sqrt a) w,Real.sq_sqrt ha.le]
  linarith only [mul_le_mul_of_nonneg_left (min_le_left (a*u^2) a) hc.le,
    mul_le_mul_of_nonneg_left (min_le_left (a*w^2) a) hc.le]

end FixedRank.EdgeTransfer
