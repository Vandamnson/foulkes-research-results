import ScaleBox.Approximation

namespace FixedRank.ScaleBox
open Finset Tilt CompactEdge EdgeNormal
noncomputable section

theorem mixed {m D : ℝ} (hm : 0 ≤ m) (hd : 0 ≤ D) (u : ℝ) :
    D * (variance m * u^2) ≤ cubic m * |u|^3 + D^3*cubic m := by
  have h : D*u^2 ≤ |u|^3+D^3 := by
    have h1 := mul_nonneg (abs_nonneg u) (sq_nonneg (|u|-D))
    have h2 := mul_nonneg hd (sq_nonneg (|u|-D))
    have h3 := mul_nonneg (sq_nonneg D) (abs_nonneg u)
    rw [← sq_abs u]
    linarith only [h1,h2,h3]
  have hc : 0 ≤ cubic m := by unfold cubic; positivity
  have hv : variance m ≤ cubic m := by
    unfold variance cubic
    linarith only [pow_nonneg hm 3]
  linarith only [mul_le_mul_of_nonneg_right hv (mul_nonneg hd (sq_nonneg u)),
    mul_le_mul_of_nonneg_left h hc]

theorem upper {a : ℕ} (ha : 1 ≤ a) {z q t K : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hj : 1 ≤ br t (a+1)) (hk : z*br t (a+1) ≤ K) (x y w : ℝ) :
    quad a z q t x y w ≤ ((a:ℝ)+1)*(12336*K)*(span a (br t (a+1)) x y w)^2 := by
  let J := br t (a+1)
  let D := span a J x y w
  have hj0 : 0 < J := lt_of_lt_of_le zero_lt_one hj
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hd : 0 ≤ D := span_nonneg a hj0.le x y w
  rcases hd.eq_or_lt with hzero | hd'
  · have hx : x = 0 := abs_eq_zero.mp (by
      unfold D span at hzero
      linarith only [hzero,abs_nonneg x,show 0 ≤ (a:ℝ)*|y|+J*|w| by positivity])
    have hy : y = 0 := by
      apply abs_eq_zero.mp
      apply (mul_eq_zero.mp (show (a:ℝ)*|y| = 0 by
        unfold D span at hzero
        linarith only [hzero,abs_nonneg x,show 0 ≤ (a:ℝ)*|y| by positivity,
          show 0 ≤ J*|w| by positivity])).resolve_left ha0.ne'
    have hw : w = 0 := by
      unfold D span at hzero
      simpa [hx,hy,hj0.ne'] using hzero.symm
    simp [hx,hy,hw,quad,tri,angle,span]
  have ht3 := triangle hz hz2 hq hq1 ht ht1 hk x y w
  have ht0 := triangle hz hz2 hq hq1 ht ht1 hk 1 0 0
  simp only [angle,mul_zero,add_zero,abs_one,one_pow,mul_one,span,abs_zero] at ht0
  have hmix : D * quad a z q t x y w ≤
      tri a (fun i j => cubic (weight z q t i j)*|angle x y w i j|^3) +
      D^3 * tri a (fun i j => cubic (weight z q t i j)) := by
    unfold quad tri
    simp only [mul_sum,← sum_add_distrib]
    exact sum_le_sum fun j _ => sum_le_sum fun i _ =>
      mixed (cell hz hz2 hq hq1 ht ht1 i j).1 hd _
  apply le_of_mul_le_mul_left _ hd'
  refine (hmix.trans (add_le_add ht3 (mul_le_mul_of_nonneg_left ht0 (pow_nonneg hd 3)))).trans_eq ?_
  unfold D J
  ring

end
end FixedRank.ScaleBox
