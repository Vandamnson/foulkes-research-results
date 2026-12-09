import FirstStrip.Geometric
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Nat.Factorial.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A finite elementary Euler-product estimate. Split the positive
part sizes at D, using factorials below D and a geometric sum above. -/
namespace FixedRank.FirstStrip
open Finset
noncomputable section
variable {D : ℕ} {q : ℝ}

theorem ratio (hD : 0 < (D:ℝ)) (he : q = Real.exp (-1 / D)) (i : ℕ) :
    ((D:ℝ)+(i+1))*q^(i+1) ≤ D := by
  rw [he,← Real.exp_nat_mul,Nat.cast_add,Nat.cast_one,
    show ((i:ℝ)+1)*(-1 / D) = -(((i:ℝ)+1)/D) by ring,Real.exp_neg,← div_eq_mul_inv]
  rw [div_le_iff₀ (Real.exp_pos _)]
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (((i:ℝ)+1)/D)) hD.le
  rwa [mul_add,mul_div_cancel₀ _ hD.ne',mul_one,add_comm] at h

theorem head_bound (hD : 0 < (D:ℝ)) (he : q = Real.exp (-1 / D)) (hu : q < 1) :
    ∏ i ∈ range D, (1-q^(i+1))⁻¹ ≤ Real.exp (2*D) := by
  have hq : 0 < q := he.symm ▸ Real.exp_pos _
  have hp (i : ℕ) : 0 < 1-q^(i+1) :=
    sub_pos.mpr (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero i))
  calc
    _ ≤ ∏ i ∈ range D, (2*(D:ℝ))/((i:ℝ)+1) := by
      refine prod_le_prod₀ (fun i _ => (inv_pos.mpr (hp i)).le) fun i hi => ?_
      have hi' : (i:ℝ)+1 ≤ D := by exact_mod_cast (mem_range.mp hi : i+1 ≤ D)
      rw [inv_le_iff_one_le_mul₀ (hp i),mul_comm (_ / _) _,← mul_div_assoc,le_div_iff₀ (by positivity),one_mul]
      calc
        _ ≤ (1-q^(i+1)) * ((D:ℝ)+(i+1)) := by linarith only [ratio hD he i]
        _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) (hp i).le
    _ = (2*(D:ℝ))^D / (D.factorial:ℝ) := by
      rw [prod_div_distrib,prod_const,card_range,← prod_range_add_one_eq_factorial,Nat.cast_prod]
      simp
    _ ≤ _ := Real.pow_div_factorial_le_exp _ (by positivity) _

theorem tail_bound (hD : 0 < (D:ℝ)) (he : q = Real.exp (-1 / D)) (hu : q < 1) (b : ℕ) :
    ∏ i ∈ range b, (1-q^(D+i+1))⁻¹ ≤ Real.exp (2*D) := by
  have hq : 0 < q := he.symm ▸ Real.exp_pos _
  have hs : (∑ i ∈ range b, q^(D+i+1)) ≤ D := by
    have h (i : ℕ) : q^(D+i+1) ≤ (D:ℝ)*q^(D+i) - (D:ℝ)*q^(D+(i+1)) := by
      have h0 := ratio hD he 0
      simp only [Nat.cast_zero,zero_add,pow_one] at h0
      rw [← Nat.add_assoc,pow_succ]
      nlinarith only [mul_le_mul_of_nonneg_right h0 (pow_nonneg hq.le (D+i))]
    refine (sum_le_sum fun i _ => h i).trans ?_
    rw [sum_range_sub' (fun i => (D:ℝ)*q^(D+i))]
    exact (sub_le_self _ (by positivity)).trans
      (mul_le_of_le_one_right hD.le (pow_le_one₀ hq.le hu.le))
  calc
    _ ≤ ∏ i ∈ range b, Real.exp (2*q^(D+i+1)) := by
      refine prod_le_prod₀ (fun i _ => (inv_pos.mpr (sub_pos.mpr
        (pow_lt_one₀ hq.le hu (Nat.succ_ne_zero _)))).le) fun i _ => ?_
      have hh : 2*q^(D+i+1) ≤ 1 := by
        apply le_of_mul_le_mul_left _ hD
        have hi : (D:ℝ) ≤ ((D+i:ℕ):ℝ)+1 := by push_cast; linarith [Nat.cast_nonneg (α:=ℝ) i]
        nlinarith only [ratio hD he (D+i),mul_le_mul_of_nonneg_right hi (pow_nonneg hq.le (D+i+1))]
      apply le_trans _ (Real.add_one_le_exp _)
      rw [inv_le_iff_one_le_mul₀ (by linarith : 0 < 1-q^(D+i+1))]
      nlinarith only [mul_le_mul_of_nonneg_right hh (pow_nonneg hq.le (D+i+1))]
    _ ≤ _ := by
      rw [← Real.exp_sum,← mul_sum,Real.exp_le_exp]
      exact mul_le_mul_of_nonneg_left hs (by norm_num)

end
end FixedRank.FirstStrip
