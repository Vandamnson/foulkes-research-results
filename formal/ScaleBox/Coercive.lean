import ScaleBox.Loss
import ScaleBox.Cubic

namespace FixedRank.ScaleBox
open Finset Real Tilt CompactEdge EdgeEnergy EdgeNormal
noncomputable section

theorem loss_le_quad {a : ℕ} {z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (x y w : ℝ) :
    tri a (loss z q t x y w) ≤ quad a z q t x y w := by
  unfold quad tri
  refine sum_le_sum fun j _ => sum_le_sum fun i _ => ?_
  have hm := (MovingScale.weight_bounds hz hz2 hq hq1 ht ht1 i j).1
  have hv : weight z q t i j ≤ variance (weight z q t i j) :=
    le_mul_of_one_le_right (cell hz hz2 hq hq1 ht ht1 i j).1
      (le_add_of_nonneg_right (cell hz hz2 hq hq1 ht ht1 i j).1)
  have hp : 0 ≤ q^i*(z*t^j) := by positivity
  exact mul_le_mul (hm.trans hv) (cosine_upper (angle x y w i j))
    (sub_nonneg.mpr (cos_le_one _)) (hp.trans (hm.trans hv))

theorem quad_scale (a : ℕ) (z q t x y w v : ℝ) :
    quad a z q t (v*x) (v*y) (v*w) = v^2 * quad a z q t x y w := by
  unfold quad tri
  simp only [mul_sum]
  refine sum_congr rfl fun j _ => sum_congr rfl fun i _ => ?_
  unfold angle
  ring

theorem coercive {a : ℕ} (ha : 8 ≤ a) {z q t ε : ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (he : 0 < ε) (hqa : ε ≤ q^(a+1))
    (hJ : 8 ≤ br t (a+1)) (hzJ : 1/4 ≤ z*br t (a+1)) (x y w : ℝ) :
    ε*a*(x^2+((a:ℝ)*y)^2+(br t (a+1)*w)^2) ≤ 2359296000000 * quad a z q t x y w := by
  let J := br t (a+1)
  have hj : 1 ≤ J := by unfold J; linarith only [hJ]
  have hj0 : 0 ≤ J := le_trans zero_le_one hj
  have ha1 : 1 ≤ (a:ℝ) := by exact_mod_cast (show 1 ≤ a by omega)
  let D := span a J x y w
  have hd : 0 ≤ D := span_nonneg a hj0 x y w
  let v := (1+D)⁻¹
  have hv : 0 < v := by unfold v; positivity
  have hh (u : ℝ) (hu : |u| ≤ D) : |v*u| ≤ 1 := by
    rw [abs_mul,abs_of_pos hv]
    exact (inv_mul_le_iff₀ (by positivity : 0 < 1+D)).mpr (by linarith only [hu])
  have hx := hh x (by unfold D span; linarith only [show 0 ≤ (a:ℝ)*|y|+J*|w| by positivity])
  have hy : |(a:ℝ)*(v*y)| ≤ 1 := by
    rw [mul_left_comm]
    apply hh
    rw [abs_mul,Nat.abs_cast]
    unfold D span
    linarith only [abs_nonneg x,show 0 ≤ J*|w| by positivity]
  have hw : |J*(v*w)| ≤ 1 := by
    rw [mul_left_comm]
    apply hh
    rw [abs_mul,abs_of_nonneg hj0]
    exact le_add_of_nonneg_left (by positivity)
  have slide {p u : ℝ} (hp : 1 ≤ p) (hu : |p*u| ≤ 1) : |u| ≤ π := by
    rw [abs_mul,abs_of_nonneg (zero_le_one.trans hp)] at hu
    exact ((le_mul_of_one_le_left (abs_nonneg u) hp).trans hu).trans (by linarith [pi_gt_three])
  have hc := (lower ha hz hq hq1 ht ht1 he hqa hJ hzJ
    (hx.trans (by linarith [pi_gt_three])) (slide ha1 hy) (slide hj hw)).trans
    (mul_le_mul_of_nonneg_left (loss_le_quad hz hz2 hq hq1 ht ht1 _ _ _) (by norm_num))
  have unclip {u : ℝ} (hu : |u| ≤ 1) : min (u^2) 1 = u^2 := by
    exact min_eq_left (by simpa only [sq_abs,one_pow] using pow_le_pow_left₀ (abs_nonneg u) hu 2)
  rw [quad_scale,energy,unclip hy,unclip hw] at hc
  apply le_of_mul_le_mul_left _ (pow_pos hv 2)
  linarith only [hc]

end
end FixedRank.ScaleBox
