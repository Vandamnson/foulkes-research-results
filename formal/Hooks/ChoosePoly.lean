import Hooks.MultiPoly

/-! Falling factorials divided by factorials continue subset counts
to a polynomial whose value at minus one is the alternating sign. -/
namespace FixedRank.Hooks
open Polynomial
noncomputable section

def binomPoly : ℕ → ℚ[X]
  | 0 => 1
  | j + 1 => C (((j+1 : ℕ) : ℚ)⁻¹) * ((X - (j : ℚ[X])) * binomPoly j)

theorem binomPoly_step (j : ℕ) :
    ((j+1 : ℕ) : ℚ[X]) * binomPoly (j+1) = (X - (j : ℚ[X])) * binomPoly j := by
  have hj : ((j+1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero j)
  rw [binomPoly,← mul_assoc,← C_eq_natCast (j+1),← map_mul,mul_inv_cancel₀ hj,map_one,one_mul]

private theorem binomPoly_eval_step (j : ℕ) (x : ℚ) :
    ((j+1 : ℕ) : ℚ) * (binomPoly (j+1)).eval x = (x-j) * (binomPoly j).eval x := by
  have h := congrArg (Polynomial.eval x) (binomPoly_step j)
  simpa only [eval_mul,eval_natCast,eval_sub,eval_X] using h

theorem binomPoly_nat (j t : ℕ) :
    (binomPoly j).eval (t : ℚ) = (t.choose j : ℚ) := by
  induction j with
  | zero => simp [binomPoly]
  | succ j ih =>
    have hj : ((j+1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero j)
    apply mul_left_cancel₀ hj
    rw [binomPoly_eval_step,ih]
    by_cases ht : j ≤ t
    · rw [← Nat.cast_sub ht,← Nat.cast_mul,← Nat.cast_mul,
        Nat.mul_comm (t-j),Nat.mul_comm (j+1),Nat.choose_succ_right_eq]
    · have h : t < j := Nat.lt_of_not_ge ht
      rw [Nat.choose_eq_zero_of_lt h,Nat.choose_eq_zero_of_lt (by omega : t < j+1),
        Nat.cast_zero,mul_zero,mul_zero]

theorem binomPoly_neg_one (j : ℕ) : (binomPoly j).eval (-1) = (-1 : ℚ)^j := by
  induction j with
  | zero => simp [binomPoly]
  | succ j ih =>
    have hj : ((j+1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero j)
    have he : (-1 : ℚ) - j = -((j+1 : ℕ) : ℚ) := by
      rw [Nat.cast_succ,neg_add_rev,sub_eq_add_neg]
    apply mul_left_cancel₀ hj
    rw [binomPoly_eval_step,ih,he,neg_mul,pow_succ,mul_neg_one,mul_neg]

end
end FixedRank.Hooks
