import LowerCost.ExtraPower
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! The balanced scale H dominates the two remaining polynomial
factors. A sixteenth of one natural exponential per bit suffices. -/
namespace FixedRank.TailScale

theorem absorb_square {H R : ℕ} (hr : 0 < R) (hh : 6*R^3 ≤ H) :
    (H:ℝ)^2 ≤ Real.exp ((H:ℝ)/R) := by
  refine le_trans ?_ (Real.pow_div_factorial_le_exp _ (by positivity) 3)
  rw [le_div_iff₀ (by norm_num : (0:ℝ) < (Nat.factorial 3 : ℝ)),div_pow,
    le_div_iff₀ (by positivity : (0:ℝ) < (R:ℝ)^3)]
  have h : (6:ℝ)*R^3 ≤ H := by exact_mod_cast hh
  norm_num [Nat.factorial]
  linarith only [mul_le_mul_of_nonneg_left h (sq_nonneg (H:ℝ))]

theorem bit_rate {H C : ℕ} (hc : 0 < C) (hh : C ≤ H) :
    (H:ℝ)/(↑(16*C : ℕ)) + ((H:ℝ)/(↑(16*C : ℕ)) + (H:ℝ)/(↑(16*C : ℕ))) <
      ((H/C:ℕ):ℝ)*(1/2) := by
  have hb : 1 ≤ H/C := (Nat.le_div_iff_mul_le hc).mpr (by simpa)
  have hx : H ≤ 2*C*(H/C) := by
    have h := Nat.div_add_mod H C
    have hm := Nat.mod_lt H hc
    have hp := Nat.le_mul_of_pos_right C hb
    rw [Nat.mul_assoc]
    omega
  have h : (H:ℝ) ≤ 2*C*((H/C:ℕ):ℝ) := by exact_mod_cast hx
  have hh' := Nat.cast_pos (α:=ℝ) |>.mpr (hc.trans_le hh)
  rw [← add_div,← add_div,div_lt_iff₀ (by positivity)]
  push_cast
  linarith only [h,hh']

theorem dominates {H C x y : ℕ} {e : ℝ} (hc : 0 < C) (hh : C ≤ H)
    (hbig : 6*(16*C)^3 ≤ H) (hx : x ≤ H^2) (hy : y ≤ H^2)
    (he : (↑(16*C:ℕ):ℝ)*e ≤ H) :
    (x:ℝ)*((y:ℝ)*Real.exp e) < (2:ℝ)^(H/C) := by
  have h := absorb_square (by positivity) hbig
  have he' : e ≤ (H:ℝ)/↑(16*C:ℕ) := by
    rw [le_div_iff₀ (by positivity),mul_comm]; exact he
  have hx' := (show (x:ℝ) ≤ (H:ℝ)^2 by exact_mod_cast hx).trans h
  have hy' := (show (y:ℝ) ≤ (H:ℝ)^2 by exact_mod_cast hy).trans h
  refine lt_of_le_of_lt (mul_le_mul hx' (mul_le_mul hy' (Real.exp_le_exp.mpr he')
    (Real.exp_pos _).le (Real.exp_pos _).le) (by positivity) (Real.exp_pos _).le) ?_
  have hhalf : Real.exp (1/2) ≤ 2 := by
    rw [← Real.le_log_iff_exp_le (by norm_num : (0:ℝ) < 2)]
    refine le_trans ?_ (Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 2))
    norm_num
  refine lt_of_lt_of_le ?_ (pow_le_pow_left₀ (Real.exp_pos _).le hhalf (H/C))
  rw [← Real.exp_add,← Real.exp_add,← Real.exp_nat_mul,Real.exp_lt_exp]
  exact bit_rate hc hh

end FixedRank.TailScale
