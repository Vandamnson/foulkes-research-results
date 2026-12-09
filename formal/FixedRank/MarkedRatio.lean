import FixedRank.Marked
import FixedRank.Thin

/-! The scalar comparison from short-row-expansion §6 with no asymptotic
input about partitions. Multiplication also handles a zero count. -/
namespace FixedRank
open Real

theorem marked_decay {n N r : ℕ} (hr : N ≤ r)
    (hd : 4 * r.sqrt + 5 ≤ N-n) :
    (noOnesCount n : ℝ) ≤ 2 * exp (-log 2 * ((N-n : ℕ) : ℝ) / (9 * √(r : ℝ))) *
      noOnesCount N := by
  let J := 4 * r.sqrt + 5
  let t := (N-n)/J
  have hJ : 0 < J := by unfold J; omega
  have hgap : N-n < (t+1)*J := by
    have hmod := Nat.mod_lt (N-n) hJ
    have heq := Nat.mod_add_div (N-n) J
    rw [Nat.add_mul,one_mul,Nat.mul_comm t J]
    unfold t
    omega
  have hr1 : 1 ≤ r := by omega
  have hr' : (1 : ℝ) ≤ r := by exact_mod_cast hr1
  have hroot : 1 ≤ √(r : ℝ) := by simpa using sqrt_le_sqrt hr'
  have hroot' : (r.sqrt : ℝ) ≤ √(r : ℝ) := by
    apply le_sqrt_of_sq_le
    exact_mod_cast Nat.sqrt_le' r
  have hJ' : (J : ℝ) ≤ 9 * √(r : ℝ) := by
    unfold J
    push_cast
    linarith only [hroot,hroot']
  have hgap' : ((N-n : ℕ) : ℝ) ≤ (t+1 : ℝ) * (9 * √(r : ℝ)) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hJ' (by positivity : (0:ℝ) ≤ t+1))
    exact_mod_cast hgap.le
  have hlog := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  have hcoeff : 1 ≤ 2 * exp (-log 2 * ((N-n : ℕ) : ℝ) / (9 * √(r : ℝ))) * (2:ℝ)^t := by
    conv_rhs =>
      lhs
      lhs
      rw [← Real.exp_log (by norm_num : (0:ℝ) < 2)]
    rw [← Real.exp_add, show (2:ℝ)^t = exp (t * log 2) by
      rw [Real.exp_nat_mul,Real.exp_log (by norm_num : (0:ℝ) < 2)], ← Real.exp_add]
    apply Real.one_le_exp_iff.mpr
    have hp : 0 < 9 * √(r : ℝ) := by linarith
    have hh := (div_le_iff₀ hp).mpr hgap'
    have hm := mul_le_mul_of_nonneg_left hh hlog.le
    rw [neg_mul,neg_div, mul_div_assoc]
    linarith only [hm]
  have hg : (2:ℝ)^t * (noOnesCount n : ℝ) ≤ (noOnesCount N : ℝ) := by
    exact_mod_cast marked_geometric hr hd
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hg (by positivity))
  rw [← mul_assoc]
  exact le_mul_of_one_le_left (by positivity) hcoeff

theorem marked_shift {n N r m : ℕ} {a : ℝ} (hr : N ≤ r)
    (hd : 4 * r.sqrt + 5 ≤ N-n)
    (hs : ((m-1 : ℕ) : ℝ) * a / 2 ≤ ((N-n : ℕ) : ℝ)) :
    (noOnesCount n : ℝ) ≤ 2 * exp (-((m-1 : ℕ) : ℝ) * (log 2 / 18 * a / √(r : ℝ))) *
      noOnesCount N := by
  refine (marked_decay hr hd).trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (by norm_num)) (by positivity))
  have hm := mul_le_mul_of_nonneg_left hs (Real.log_pos (by norm_num : (1:ℝ) < 2)).le
  rw [← div_div,← mul_div_assoc]
  exact div_le_div_of_nonneg_right (by linarith only [hm]) (Real.sqrt_nonneg _)

end FixedRank
