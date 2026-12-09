import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Field.Rat
import Mathlib.Order.Interval.Finset.Nat

/-! Polynomial continuation of the recurrence obtained by adjoining
one color. Evaluation at minus one recovers the alternating column sum. -/
namespace FixedRank.Hooks
open Polynomial Finset

theorem eq_of_eval_nat (P R : ℚ[X]) (h : ∀ t : ℕ, P.eval (t : ℚ) = R.eval (t : ℚ)) :
    P = R := by
  apply Polynomial.eq_of_infinite_eval_eq
  have hi : Function.Injective (fun t : ℕ => (t : ℚ)) := Nat.cast_injective
  apply (Set.infinite_range_of_injective hi).mono
  rintro _ ⟨t, rfl⟩
  exact h t

theorem extrapolate_step (P : ℚ[X]) (Q : ℕ → ℚ[X]) (k : ℕ)
    (h : ∀ t : ℕ, P.eval ((t : ℚ) + 1) =
      P.eval (t : ℚ) + ∑ i ∈ Icc 1 k, (Q i).eval (t : ℚ))
    (h0 : P.eval 0 = 0) :
    P.eval (-1) = -(∑ i ∈ Icc 1 k, (Q i).eval (-1)) := by
  have he : P.comp (X + 1) = P + ∑ i ∈ Icc 1 k, Q i := by
    apply eq_of_eval_nat
    intro t
    rw [eval_comp, eval_add, eval_X, eval_one, eval_add, eval_finsetSum]
    exact h t
  have hm := congrArg (Polynomial.eval (-1 : ℚ)) he
  rw [eval_comp, eval_add, eval_X, eval_one, neg_add_cancel, h0,
    eval_add, eval_finsetSum] at hm
  exact eq_neg_iff_add_eq_zero.mpr hm.symm

theorem extrapolate_signed (P : ℚ[X]) (Q : ℕ → ℚ[X]) (k : ℕ)
    (h : ∀ t : ℕ, P.eval ((t : ℚ) + 1) =
      P.eval (t : ℚ) + ∑ i ∈ Icc 1 k, (Q i).eval (t : ℚ))
    (h0 : P.eval 0 = 0) (D : ℕ → ℤ)
    (hD : ∀ i ∈ Icc 1 k, (D i : ℚ) = (-1 : ℚ) ^ (k - i) * (Q i).eval (-1)) :
    ((∑ i ∈ Icc 1 k, (-1 : ℤ) ^ (i - 1) * D i : ℤ) : ℚ) =
      (-1 : ℚ) ^ k * P.eval (-1) := by
  rw [extrapolate_step P Q k h h0, mul_neg, ← neg_mul, Finset.mul_sum, Int.cast_sum]
  apply Finset.sum_congr rfl
  intro i hi
  obtain ⟨hlo, hhi⟩ := Finset.mem_Icc.mp hi
  have he : (-1 : ℚ) ^ k = -((-1 : ℚ) ^ (i - 1 + (k - i))) := by
    calc
      _ = (-1 : ℚ) ^ (i - 1 + (k - i) + 1) :=
        congrArg (fun n : ℕ => (-1 : ℚ) ^ n) (show k = i - 1 + (k - i) + 1 by omega)
      _ = _ := by rw [pow_succ, mul_neg_one]
  rw [Int.cast_mul, Int.cast_pow, Int.cast_neg, Int.cast_one, hD i hi, ← mul_assoc,
    ← pow_add, he, neg_neg]

end FixedRank.Hooks
