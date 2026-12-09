import BinaryTilt.Separation
import Mathlib.Algebra.Ring.GeomSum

/-! A transverse width that grows with the shape. The estimates remain
finite at t = 1 and do not require separate choices of a cutoff. -/
namespace FixedRank.MovingScale
open Finset Tilt
noncomputable section

theorem br_nonneg {t : ℝ} (ht : 0 < t) (n : ℕ) : 0 ≤ br t n := by
  unfold br
  exact sum_nonneg fun _ _ => pow_nonneg ht.le _

theorem br_blocks {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) (n k : ℕ) :
    br t (k*n) ≤ (k:ℝ)*br t n := by
  induction k with
  | zero => simp [br]
  | succ k ih =>
    rw [Nat.succ_mul,br_add,Nat.cast_add_one,add_mul,one_mul]
    exact add_le_add ih (mul_le_of_le_one_left (br_nonneg ht _) (pow_le_one₀ ht.le ht1))

theorem width_floor {t s b : ℝ} (ht : 0 < t) (ht1 : t ≤ 1)
    {a : ℕ} (hs1 : s ≤ a*b)
    (hm : (1-t)*s ≤ t*b) (hb : 0 ≤ b) :
    s ≤ 2*b*br t (a+1) := by
  have h0 := br_nonneg ht (a+1)
  have h1 := mul_le_mul_of_nonneg_right (hm.trans (mul_le_of_le_one_left hb ht1)) h0
  have hg : br t (a+1)*(1-t) = 1-t^(a+1) := geom_sum_mul_neg t (a+1)
  have hc : (a:ℝ)*t^(a+1) ≤ br t (a+1) :=
    (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.le_succ a))
      (pow_nonneg ht.le _)).trans (BinaryTilt.br_floor ht ht1 le_rfl)
  linarith only [h1,congrArg (fun v => v*s) hg,
    mul_le_mul_of_nonneg_right hs1 (pow_nonneg ht.le (a+1)),mul_le_mul_of_nonneg_left hc hb]

end
end FixedRank.MovingScale
