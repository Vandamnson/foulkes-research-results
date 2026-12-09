import Conditioned.Recurrence
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Global third-order Taylor remainder estimate for the unit-circle wave
`t ↦ exp (I t)`. -/

namespace FixedRank.Moments

/-- Elementary bound `exp 1 ≤ 4`, derived from `x + 1 ≤ exp x` at `x = -1/2`. -/
theorem exp_one_le_four : Real.exp 1 ≤ 4 := by
  have ha : (1 / 2 : ℝ) ≤ Real.exp (-(1 / 2)) := by
    linarith [Real.add_one_le_exp (-(1 / 2 : ℝ))]
  have hb : Real.exp (1 / 2) * Real.exp (-(1 / 2)) = 1 := by
    rw [← Real.exp_add]
    norm_num
  have hc : Real.exp 1 = Real.exp (1 / 2) * Real.exp (1 / 2) := by
    rw [← Real.exp_add]
    norm_num
  have hpos : 0 < Real.exp (1 / 2) := Real.exp_pos _
  have hd : Real.exp (1 / 2) ≤ 2 := by
    nlinarith [mul_le_mul_of_nonneg_left ha hpos.le]
  rw [hc]
  nlinarith [mul_le_mul hd hd hpos.le (by norm_num : (0 : ℝ) ≤ 2)]

theorem wave_taylor (t : ℝ) :
    ‖Conditioned.wave t - (1 + Complex.I * (t : ℂ) - (t : ℂ) ^ 2 / 2)‖ ≤ 5 * |t| ^ 3 := by
  have hx : ‖Complex.I * (t : ℂ)‖ = |t| := by
    rw [norm_mul, Complex.norm_I, one_mul, Complex.norm_real, Real.norm_eq_abs]
  rcases le_or_gt |t| 1 with ht | ht
  · have hsum : ∑ m ∈ Finset.range 3, (Complex.I * (t : ℂ)) ^ m / (m.factorial : ℂ)
        = 1 + Complex.I * (t : ℂ) - (t : ℂ) ^ 2 / 2 := by
      rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_one]
      have e0 : ((Nat.factorial 0 : ℕ) : ℂ) = 1 := by
        rw [Nat.factorial_zero, Nat.cast_one]
      have e1 : ((Nat.factorial 1 : ℕ) : ℂ) = 1 := by
        rw [Nat.factorial_one, Nat.cast_one]
      have e2 : ((Nat.factorial 2 : ℕ) : ℂ) = 2 := by
        rw [Nat.factorial_two]
        norm_num
      rw [e0, e1, e2, mul_pow _ _ 2, Complex.I_sq]
      ring
    have hb := Complex.norm_exp_sub_sum_le_norm_mul_exp (Complex.I * (t : ℂ)) 3
    rw [hsum, hx] at hb
    have he : Real.exp |t| ≤ 5 := by
      have h1 := Real.exp_le_exp.mpr ht
      linarith [exp_one_le_four]
    have h3 : 0 ≤ |t| ^ 3 := pow_nonneg (abs_nonneg t) 3
    show ‖Complex.exp (Complex.I * (t : ℂ)) - (1 + Complex.I * (t : ℂ) - (t : ℂ) ^ 2 / 2)‖
        ≤ 5 * |t| ^ 3
    calc ‖Complex.exp (Complex.I * (t : ℂ)) - (1 + Complex.I * (t : ℂ) - (t : ℂ) ^ 2 / 2)‖
        ≤ |t| ^ 3 * Real.exp |t| := hb
      _ ≤ |t| ^ 3 * 5 := mul_le_mul_of_nonneg_left he h3
      _ = 5 * |t| ^ 3 := mul_comm _ _
  · have hw : ‖Conditioned.wave t‖ = 1 := Conditioned.wave_norm t
    have hq : ‖(t : ℂ) ^ 2 / 2‖ = |t| ^ 2 / 2 := by
      rw [norm_div, norm_pow, Complex.norm_real, Real.norm_eq_abs]
      norm_num
    have h1' := norm_sub_le (Conditioned.wave t) (1 + Complex.I * (t : ℂ) - (t : ℂ) ^ 2 / 2)
    have h2' := norm_sub_le (1 + Complex.I * (t : ℂ)) ((t : ℂ) ^ 2 / 2)
    have h3' := norm_add_le (1 : ℂ) (Complex.I * (t : ℂ))
    rw [hw] at h1'
    rw [hq] at h2'
    rw [norm_one, hx] at h3'
    have hA : 1 ≤ |t| := ht.le
    have hA2 : |t| ≤ |t| ^ 2 := by
      nlinarith [mul_le_mul_of_nonneg_left hA (abs_nonneg t)]
    have hA3 : |t| ^ 2 ≤ |t| ^ 3 := by
      nlinarith [mul_le_mul_of_nonneg_left hA (sq_nonneg |t|)]
    linarith

end FixedRank.Moments

