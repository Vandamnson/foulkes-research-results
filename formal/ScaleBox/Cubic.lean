import MovingScale.Moments
import MovingScale.Weight
import EdgeNormal.Joint

/-! Control both quadratic and cubic angular moments using one
majorant in the normalized variables. -/
namespace FixedRank.ScaleBox
open Finset CompactEdge Tilt EdgeNormal
noncomputable section

def span (a : ℕ) (J x y w : ℝ) := |x|+(a:ℝ)*|y|+J*|w|

theorem span_nonneg (a : ℕ) {J : ℝ} (hJ : 0 ≤ J) (x y w : ℝ) : 0 ≤ span a J x y w := by
  unfold span; positivity

theorem cube_add {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) : (a+b)^3 ≤ 4*(a^3+b^3) := by
  linarith only [mul_nonneg (add_nonneg ha hb) (sq_nonneg (a-b))]

theorem angle_bound {a i : ℕ} (hi : i ≤ a) (j : ℕ) {J : ℝ} (hJ : 0 ≤ J) (x y w : ℝ) :
    |angle x y w i j|^3 ≤ 4*((span a J x y w)^3 + (j:ℝ)^3 * |w|^3) := by
  have h := (abs_add_le (x+(j:ℝ)*w) ((i:ℝ)*y)).trans
    (add_le_add (abs_add_le _ _) le_rfl)
  rw [abs_mul,abs_mul,Nat.abs_cast,Nat.abs_cast] at h
  have hd : |angle x y w i j| ≤ span a J x y w + (j:ℝ)*|w| := by
    unfold span angle
    linarith only [h,mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hi : (i:ℝ) ≤ a)
      (abs_nonneg y),mul_nonneg hJ (abs_nonneg w)]
  rw [← mul_pow]
  exact (pow_le_pow_left₀ (abs_nonneg _) hd 3).trans
    (cube_add (span_nonneg a hJ x y w) (by positivity))

theorem cell {z q t : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1) (i j : ℕ) :
    0 ≤ weight z q t i j ∧ weight z q t i j ≤ 1 ∧
    cubic (weight z q t i j) ≤ 6*z*t^j := by
  obtain ⟨hl,hu⟩ := MovingScale.weight_bounds hz hz2 hq hq1 ht ht1 i j
  have h0 : 0 ≤ weight z q t i j := (by positivity : 0 ≤ q^i*(z*t^j)).trans hl
  have h1 : weight z q t i j ≤ 1 :=
    hu.trans ((mul_le_of_le_one_right (by positivity) (pow_le_one₀ ht.le ht1)).trans
      (by linarith only [hz2]))
  refine ⟨h0,h1,?_⟩
  unfold cubic
  linarith only [hu,pow_le_of_le_one h0 h1 (by decide : 2 ≠ 0),
    pow_le_of_le_one h0 h1 (by decide : 3 ≠ 0)]

theorem cubic_sum {t z D w J K : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) (hz : 0 < z)
    (hd : 0 ≤ D) {n : ℕ} (he : br t n = J) (hk : z*J ≤ K) (hw : J*|w| ≤ D) :
    (∑ j ∈ range n, 6*z*t^j*(4*(D^3+(j:ℝ)^3*|w|^3))) ≤ 6168*K*D^3 := by
  have hj : 0 ≤ J := (MovingScale.br_nonneg ht n).trans_eq he
  have hc := MovingScale.cubic ht ht1 n
  rw [he] at hc
  have hv : (4*J)^4*|w|^3 ≤ 256*J*D^3 := by
    have hu := pow_le_pow_left₀ (mul_nonneg hj (abs_nonneg w)) hw 3
    linarith only [mul_le_mul_of_nonneg_left hu hj]
  calc
    _ = 24*z*(J*D^3+(∑ j ∈ range n, (j:ℝ)^3*t^j)*|w|^3) := by
      rw [← he,br,sum_mul,sum_mul,← sum_add_distrib,mul_sum]
      refine sum_congr rfl fun j _ => ?_
      ring
    _ ≤ 24*z*(J*D^3+256*J*D^3) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      exact add_le_add le_rfl ((mul_le_mul_of_nonneg_right hc (by positivity)).trans hv)
    _ ≤ _ := by linarith only [mul_le_mul_of_nonneg_right hk (pow_nonneg hd 3)]

end
end FixedRank.ScaleBox
