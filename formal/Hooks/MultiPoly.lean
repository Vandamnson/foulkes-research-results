import Mathlib.Algebra.Field.Rat
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Data.Nat.Choose.Basic

/-! The polynomial counting multisets on a variable palette, and the
composition that counts indistinguishable rows of a prescribed type. -/
namespace FixedRank.Hooks
open Polynomial
noncomputable section

def multiPoly : ℕ → ℚ[X]
  | 0 => 1
  | p + 1 => C (((p+1 : ℕ) : ℚ)⁻¹) * ((X + (p : ℚ[X])) * multiPoly p)

theorem multiPoly_step (p : ℕ) :
    ((p+1 : ℕ) : ℚ[X]) * multiPoly (p+1) = (X + (p : ℚ[X])) * multiPoly p := by
  have hp : ((p+1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero p)
  rw [multiPoly,← mul_assoc,← C_eq_natCast (p+1),← map_mul,mul_inv_cancel₀ hp,map_one,one_mul]

theorem multiPoly_rec (p : ℕ) (hp : 0 < p) :
    (p : ℚ[X]) * multiPoly p = (X + (p : ℚ[X]) - 1) * multiPoly (p-1) := by
  cases p with
  | zero => exact (Nat.lt_irrefl 0 hp).elim
  | succ p =>
    rw [multiPoly_step,show p.succ - 1 = p by omega,Nat.cast_succ,← add_assoc,
      add_sub_cancel_right]

private theorem multi_step_nat (t p : ℕ) :
    (p+1) * Nat.multichoose t (p+1) = (t+p) * Nat.multichoose t p := by
  cases t with
  | zero => cases p <;> simp
  | succ t =>
    rw [Nat.multichoose_eq,Nat.multichoose_eq,
      show t.succ + (p+1) - 1 = t+p+1 by omega,
      show t.succ + p - 1 = t+p by omega,
      show t.succ + p = t+p+1 by omega,Nat.mul_comm (p+1)]
    exact (Nat.add_one_mul_choose_eq (t+p) p).symm

theorem multiPoly_nat (p t : ℕ) :
    (multiPoly p).eval (t : ℚ) = (Nat.multichoose t p : ℚ) := by
  induction p with
  | zero => simp [multiPoly]
  | succ p ih =>
    have hp : ((p+1 : ℕ) : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero p)
    have h := congrArg (Polynomial.eval (t : ℚ)) (multiPoly_step p)
    simp only [eval_mul,eval_natCast,eval_add,eval_X,ih] at h
    apply mul_left_cancel₀ hp
    rw [h,← Nat.cast_add,← Nat.cast_mul,← Nat.cast_mul,multi_step_nat]

theorem multiPoly_zero_eval (p : ℕ) :
    (multiPoly p).eval 0 = if p = 0 then 1 else 0 := by
  have h := multiPoly_nat p 0
  cases p <;> simpa using h

theorem multiPoly_one_eval (p : ℕ) : (multiPoly p).eval 1 = 1 := by
  simpa using multiPoly_nat p 1

theorem multiPoly_one : multiPoly 1 = X := by
  simp [multiPoly]

theorem multiPoly_neg_many (p : ℕ) : (multiPoly (p+2)).eval (-1) = 0 := by
  induction p with
  | zero => simp [multiPoly]
  | succ p ih =>
    change (multiPoly ((p+2)+1)).eval (-1) = 0
    rw [multiPoly,eval_mul,eval_mul,ih,mul_zero,mul_zero]

theorem multiPoly_neg_one (p : ℕ) :
    (multiPoly p).eval (-1) = if p = 0 then 1 else if p = 1 then -1 else 0 := by
  cases p with
  | zero => simp [multiPoly]
  | succ p =>
    cases p with
    | zero => simp [multiPoly_one]
    | succ p => simpa using multiPoly_neg_many p

/-- The first index is the degree inside a single row, and the second
index is the number of indistinguishable rows with the given tag. -/
def multiNest (p h : ℕ) : ℚ[X] := (multiPoly h).comp (multiPoly p)

theorem multiNest_nat (p h t : ℕ) :
    (multiNest p h).eval (t : ℚ) = (Nat.multichoose (Nat.multichoose t p) h : ℚ) := by
  rw [multiNest,eval_comp,multiPoly_nat,multiPoly_nat]

theorem multiNest_zero_eval (p h : ℕ) :
    (multiNest p h).eval 0 = if p = 0 ∨ h = 0 then 1 else 0 := by
  rw [multiNest,eval_comp,multiPoly_zero_eval]
  by_cases hp : p = 0
  · simp [hp,multiPoly_one_eval]
  · simp [hp,multiPoly_zero_eval]

theorem multiNest_neg_one (p h : ℕ) :
    (multiNest p h).eval (-1) =
      if p = 0 ∨ h = 0 then 1 else if p = 1 ∧ h = 1 then -1 else 0 := by
  rw [multiNest,eval_comp,multiPoly_neg_one p]
  by_cases hp : p = 0
  · simp [hp,multiPoly_one_eval]
  by_cases hp' : p = 1
  · rw [ite_eq_right hp,ite_eq_left hp',multiPoly_neg_one h]
    simp [hp']
  · simp [hp,hp',multiPoly_zero_eval]

end
end FixedRank.Hooks
