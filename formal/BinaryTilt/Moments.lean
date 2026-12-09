import BinaryTilt.Peak
import Mathlib.Analysis.SpecialFunctions.Log.Deriv

/-! Rescaling a longer geometric progression to the same sum decreases
every higher power sum. The lost second moment gives a log-product gap. -/
namespace FixedRank.BinaryTilt
open Tilt Finset
noncomputable section

theorem moment_cross {q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (a d k : ℕ) :
    br q a * br (q^(k+1)) (a+d) ≤ br (q^(k+1)) a * br q (a+d) := by
  induction d with
  | zero => simp [mul_comm]
  | succ d ih =>
    have hl : br q a * (q^(k+1))^(a+d) ≤ br (q^(k+1)) a * q^(a+d) := by
      unfold br
      rw [sum_mul, sum_mul]
      refine sum_le_sum fun i hi => ?_
      have hi' := mem_range.mp hi
      rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add]
      apply pow_le_pow_of_le_one hq.le hq1
      nlinarith only [Nat.mul_le_mul_left k (show i ≤ a+d by omega)]
    have hs (x : ℝ) : br x (a+d+1) = br x (a+d) + x^(a+d) := sum_range_succ _ _
    rw [← Nat.add_assoc, hs, hs, mul_add, mul_add]
    exact add_le_add ih hl

theorem moment {q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) {a : ℕ} (ha : 0 < a)
    (d k : ℕ) : ratio q a d ^ (k+1) * br (q^(k+1)) (a+d) ≤
      ratio q a d ^ k * br (q^(k+1)) a := by
  rw [pow_succ,mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (pow_nonneg (ratio_bounds hq ha d).1.le _)
  unfold ratio
  rw [div_mul_eq_mul_div, div_le_iff₀ (br_pos hq (show 0 < a+d by omega))]
  exact moment_cross hq hq1 a d k

def cost (q u : ℝ) (n : ℕ) := ∑ i ∈ range n, -Real.log (1-u*q^i)

theorem cost_series {q u : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hu : 0 ≤ u) (hu1 : u < 1)
    (n : ℕ) : HasSum (fun k : ℕ => u^(k+1) * br (q^(k+1)) n / ((k:ℝ)+1)) (cost q u n) := by
  induction n with
  | zero => simp [br,cost]
  | succ n ih =>
    have h := Real.hasSum_pow_div_log_of_abs_lt_one (show |u*q^n| < 1 by
      rw [abs_of_nonneg (mul_nonneg hu (pow_nonneg hq.le _))]
      exact (mul_le_of_le_one_right hu (pow_le_one₀ hq.le hq1)).trans_lt hu1)
    unfold cost
    rw [sum_range_succ]
    convert ih.add h using 1
    funext k
    unfold br
    rw [sum_range_succ, mul_add, add_div, mul_pow, ← pow_mul, Nat.mul_comm (k+1), pow_mul]
    rfl

end
end FixedRank.BinaryTilt
