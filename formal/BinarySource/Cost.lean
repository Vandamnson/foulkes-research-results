import BinarySource.Margin
import Mathlib.Data.Nat.Choose.Bounds

namespace FixedRank.BinarySource

theorem composition_cost {a s : ℕ} (ha : 1 ≤ a) :
    ((s+a-1).choose (a-1) : ℝ) ≤ Real.exp a * (1+(s:ℝ)/a)^a := by
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have he : (s:ℝ)+a = a*(1+(s:ℝ)/a) := by rw [mul_add,mul_one,mul_div_cancel₀ _ ha0.ne',add_comm]
  refine (Nat.cast_le.mpr (choose_bound a s ha)).trans ((Nat.choose_le_pow_div a (s+a)).trans ?_)
  rw [Nat.cast_add,he,mul_pow,mul_div_right_comm]
  exact mul_le_mul_of_nonneg_right (Real.pow_div_factorial_le_exp _ ha0.le _) (by positivity)

theorem binary_cost {a m : ℕ} (hm : m ≤ 4*a) : ((a+m).choose a : ℝ) ≤ (32:ℝ)^a := by
  have h := (Nat.choose_le_two_pow (a+m) a).trans
    (Nat.pow_le_pow_right (by decide : 0 < 2) (show a+m ≤ 5*a by omega))
  rw [pow_mul] at h
  exact_mod_cast (show (a+m).choose a ≤ 32^a from h)

theorem margin_cost {a m s : ℕ} (ha : 1 ≤ a) (hm : m ≤ 4*a) :
    Real.exp (1*a) * ((a+m).choose a : ℝ) * ((s+a-1).choose (a-1) : ℝ) ≤
    (Real.exp 3 * (2*(1+15)*(1+(s:ℝ)/a)))^a := by
  have h2 : Real.exp (1*a) * Real.exp a ≤ (Real.exp 3)^a := by
    rw [← Real.exp_add,← Real.exp_nat_mul,Real.exp_le_exp]
    linarith [Nat.cast_nonneg (α:=ℝ) a]
  calc
    _ ≤ Real.exp (1*a) * (32:ℝ)^a * (Real.exp a * (1+(s:ℝ)/a)^a) :=
      mul_le_mul (mul_le_mul_of_nonneg_left (binary_cost hm) (Real.exp_pos _).le)
        (composition_cost ha) (by positivity) (by positivity)
    _ = Real.exp (1*a) * Real.exp a * ((32:ℝ)^a * (1+(s:ℝ)/a)^a) := by ring
    _ ≤ (Real.exp 3)^a * ((32:ℝ)^a * (1+(s:ℝ)/a)^a) :=
      mul_le_mul_of_nonneg_right h2 (by positivity)
    _ = _ := by rw [mul_pow, mul_pow (2*(1+15):ℝ)]; norm_num

end FixedRank.BinarySource
