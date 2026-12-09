import ScaleBox.Rectangle
import ScaleBox.Select
import EdgeEnergy.Joint

namespace FixedRank.ScaleBox
open Finset Real Tilt CompactEdge EdgeEnergy Conditioned
noncomputable section

theorem restrict {a m n : ℕ} (hab : m+n ≤ a+1)
    {z q t ε : ℝ} (hz : 0 < z) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t)
    (hqa : ε ≤ q^(a+1)) (htn : ∀ j < n, 1/2 ≤ t^j)
    (x y w : ℝ) :
    (ε*(z/2))*(∑ j ∈ range n, e (x+(j:ℝ)*w) y m) ≤ tri a (loss z q t x y w) := by
  have hp (i j : ℕ) : 0 ≤ loss z q t x y w i j :=
    mul_nonneg (by positivity) (sub_nonneg.mpr (cos_le_one _))
  rw [mul_sum,tri]
  refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg (range_mono (by omega : n ≤ a+1))
    fun j _ _ => sum_nonneg fun i _ => hp i j)
  refine sum_le_sum fun j hj => ?_
  have hj' := mem_range.mp hj
  rw [e, mul_sum]
  refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg (range_mono (by omega : m ≤ a+1-j))
    fun i _ _ => hp i j)
  refine sum_le_sum fun i hi => ?_
  have hi' := mem_range.mp hi
  have hqi := hqa.trans (pow_le_pow_of_le_one hq.le hq1 (show i ≤ a+1 by omega))
  have htj : z/2 ≤ z*t^j := by linarith only [mul_le_mul_of_nonneg_left (htn j hj') hz.le]
  exact mul_le_mul_of_nonneg_right (mul_le_mul hqi htj (by positivity) (pow_nonneg hq.le _))
    (sub_nonneg.mpr (cos_le_one _))

def energy (a : ℕ) (J x y w : ℝ) :=
  x^2 + min (((a:ℝ)*y)^2) 1 + min ((J*w)^2) 1

theorem lower {a : ℕ} (ha : 8 ≤ a) {z q t ε : ℝ}
    (hz : 0 < z) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (he : 0 < ε) (hqa : ε ≤ q^(a+1))
    (hJ : 8 ≤ br t (a+1)) (hzJ : 1/4 ≤ z*br t (a+1))
    {x y w : ℝ} (hx : |x| ≤ π) (hy : |y| ≤ π) (hw : |w| ≤ π) :
    ε*a*energy a (br t (a+1)) x y w ≤ 2359296000000 * tri a (loss z q t x y w) := by
  obtain ⟨m,n,hm,hn,hmn,hma,hnJ,htn⟩ := select ha ht ht1 hJ
  have hlow : (a:ℝ) ≤ 256*((m:ℝ)*n)*z := by
    have hh : 1 ≤ 32*(n:ℝ)*z := by linarith only [hzJ,mul_le_mul_of_nonneg_left hnJ hz.le]
    linarith only [hma,mul_le_mul_of_nonneg_left hh (Nat.cast_nonneg m)]
  let P := ((x^2+min (((m:ℝ)*y)^2) 1)+min (((n:ℝ)*w)^2) 1)
  have hp : 0 ≤ P := by unfold P; positivity
  have hcomp : energy a (br t (a+1)) x y w ≤ 64*P := by
    unfold energy P
    linarith only [clip (Nat.cast_nonneg a) hma y,
      clip (MovingScale.br_nonneg ht _) hnJ w,sq_nonneg x]
  have hr : (m:ℝ)*n*P ≤ 72000000 * ∑ j ∈ range n, e (x+(j:ℝ)*w) y m :=
    rectangle hm hn x y w hx hy hw
  have hl := restrict hmn hz hq hq1 ht hqa htn x y w
  linarith only [mul_le_mul_of_nonneg_left hcomp (show 0 ≤ ε*a by positivity),
    mul_le_mul_of_nonneg_right hlow (mul_nonneg he.le hp),
    mul_le_mul_of_nonneg_left hr (mul_pos he hz).le,hl]

theorem joint_decay {a : ℕ} (ha : 8 ≤ a) {z ε : ℝ} {x φ : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    (he : 0 < ε) (hqA : ε ≤ x 1^(a+1))
    (hJ : 8 ≤ br (x 2) (a+1)) (hzJ : 1/4 ≤ z*br (x 2) (a+1))
    {α : ℝ} (hα : |α| ≤ π) (hφ : φ 0 = 0) (hy : |φ 1| ≤ π) (hw : |φ 2| ≤ π) :
    ‖joint a z x φ α‖ ≤
      exp (-(ε/7077888000000)*a*energy a (br (x 2) (a+1)) α (φ 1) (φ 2)) := by
  have h := lower ha hz (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 he hqA hJ hzJ hα hy hw
  refine (joint_loss hz hz1 hx hx0 hφ α).trans (Real.exp_le_exp.mpr ?_)
  linarith only [h]

end
end FixedRank.ScaleBox
