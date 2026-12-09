import BinaryTilt.Peak
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.Analysis.SpecificLimits.Basic

/-! A product comparison on the binary line, including the equal-radius case. -/
namespace FixedRank.BinaryTilt
open Tilt Finset
noncomputable section

def line (q z : ℝ) (n : ℕ) := ∏ i ∈ range n, (1-z*q^i)⁻¹

theorem convolution (q z : ℝ) (n k : ℕ) :
    ∑ i ∈ range (k+1), z^i * realG q i n * (z*q^(n+1))^(k-i) =
    z^k * realG q k (n+1) := by
  induction k with
  | zero => simp [realG_zero_left]
  | succ k ih =>
    rw [sum_range_succ, Nat.sub_self, pow_zero, mul_one]
    have h : ∑ i ∈ range (k+1), z^i * realG q i n * (z*q^(n+1))^(k+1-i) =
        z^k * realG q k (n+1) * (z*q^(n+1)) := by
      rw [← ih, sum_mul]
      refine sum_congr rfl fun i hi => ?_
      have hi' := mem_range.mp hi
      rw [show k+1-i=k-i+1 by omega, pow_succ, ← mul_assoc]
    rw [h, realG_step, pow_succ z k]
    ring

theorem series {q z : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hz : 0 ≤ z) (hz1 : z < 1)
    (n : ℕ) : HasSum (fun k : ℕ => z^k * realG q k n) (line q z (n+1)) := by
  induction n with
  | zero => simpa [line,realG_zero_right] using hasSum_geometric_of_lt_one hz hz1
  | succ n ih =>
    have ht := hasSum_geometric_of_lt_one (mul_nonneg hz (pow_nonneg hq.le (n+1)))
      ((mul_le_of_le_one_right hz (pow_le_one₀ hq.le hq1)).trans_lt hz1)
    have hc := hasSum_sum_range_mul_of_summable_norm ih.summable.norm ht.summable.norm
    rw [ih.tsum_eq, ht.tsum_eq] at hc
    simp_rw [convolution] at hc
    unfold line at *
    rw [prod_range_succ]
    exact hc

theorem line_comparison {q z : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hz : 0 ≤ z) (hz1 : z < 1)
    {a : ℕ} (ha : 0 < a) (d : ℕ) :
    z^d * line q (ratio q a d*z) (a+d+1) ≤ ratio q a d ^ a * line q z (a+1) := by
  obtain ⟨hr,hr1⟩ := ratio_bounds hq ha d
  have hl := (series hq hq1 (mul_nonneg hr.le hz)
    ((mul_le_of_le_one_left hz hr1).trans_lt hz1) (a+d)).mul_left (z^d)
  have hh := (series hq hq1 hz hz1 a).mul_left (ratio q a d ^ a)
  refine hasSum_le_inj (fun k : ℕ => k+d) (fun _ _ h => Nat.add_right_cancel h) ?_ ?_ hl hh
  · intro i _
    exact mul_nonneg (pow_nonneg hr.le _) (mul_nonneg (pow_nonneg hz _) (realG_pos hq i a).le)
  · intro k
    rw [mul_pow, pow_add]
    convert mul_le_mul_of_nonneg_left (coefficient hq ha d k) (pow_nonneg hz (k+d)) using 1 <;>
      rw [pow_add] <;> ring

end
end FixedRank.BinaryTilt
