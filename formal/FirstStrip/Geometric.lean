import Thin.Rectangle
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset

/-! The rectangle recurrence is bounded termwise by the geometric
product over the possible positive row lengths. -/
namespace FixedRank.FirstStrip
open Finset Thin

theorem partition_bound (a b s : ℕ) {q : ℝ} (hq : 0 < q) (hu : q < 1) :
    (binaryCount a b s : ℝ) * q^s ≤ ∏ i ∈ range b, (1-q^(i+1))⁻¹ := by
  let P := fun n : ℕ => ∏ i ∈ range n, (1-q^(i+1))⁻¹
  have hp (i : ℕ) : 0 < 1-q^(i+1) :=
    sub_pos.mpr (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero i))
  have hone (n : ℕ) : 1 ≤ P n := one_le_prod₀ fun i _ =>
    (one_le_inv₀ (hp i)).mpr (sub_le_self _ (pow_nonneg hq.le _))
  have hstep (n : ℕ) : P n + P (n+1)*q^(n+1) = P (n+1) := by
    have h : P (n+1) * (1-q^(n+1)) = P n := by
      unfold P
      rw [prod_range_succ,mul_assoc,inv_mul_cancel₀ (hp n).ne',mul_one]
    rw [mul_sub,mul_one] at h
    exact (sub_eq_iff_eq_add.mp h).symm
  change _ ≤ P b
  induction a generalizing b s with
  | zero =>
    rw [binaryCount_zero_left]
    by_cases h : s = 0
    · subst s; simpa using hone b
    · rw [ite_eq_right h,Nat.cast_zero,zero_mul]
      exact zero_le_one.trans (hone b)
  | succ a ih =>
    induction b generalizing s with
    | zero =>
      rw [binaryCount_zero_right]
      by_cases h : s = 0
      · subst s; simpa using hone 0
      · rw [ite_eq_right h,Nat.cast_zero,zero_mul]
        exact zero_le_one.trans (hone 0)
    | succ b ihb =>
      rw [binaryCount_step,Nat.cast_add,add_mul]
      refine (add_le_add (ihb s) ?_).trans_eq (hstep b)
      by_cases h : b+1 ≤ s
      · have hpow : q^s = q^(s-(b+1))*q^(b+1) := by rw [← pow_add,Nat.sub_add_cancel h]
        rw [ite_eq_left h,hpow,← mul_assoc]
        exact mul_le_mul_of_nonneg_right (ih (b+1) (s-(b+1))) (pow_nonneg hq.le _)
      · rw [ite_eq_right h,Nat.cast_zero,zero_mul]
        exact mul_nonneg (zero_le_one.trans (hone _)) (pow_nonneg hq.le _)

end FixedRank.FirstStrip
