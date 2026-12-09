import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Ring

/-! Propagate a one-step approximation through a power, retaining
the common exponential decay of both factors. -/
namespace FixedRank.Central

theorem powers_error (u v : ℂ) (a : ℕ) {c D : ℝ} (hc : c ≤ 1) (hd : 0 ≤ D)
    (hu : ‖u‖ ≤ Real.exp (-c)) (hv : ‖v‖ ≤ Real.exp (-c)) (he : ‖u - v‖ ≤ D) :
    ‖u^a - v^a‖ ≤ (a : ℝ) * D * Real.exp 1 * Real.exp (-((a : ℝ) * c)) := by
  have hcancel : Real.exp c * Real.exp (-c) = 1 := by
    rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
  have h : ∀ n : ℕ, ‖u^n - v^n‖ ≤ (n : ℝ) * D * Real.exp c * Real.exp (-c)^n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have hvn : ‖v^n‖ ≤ Real.exp (-c)^n := by
        rw [norm_pow]
        exact pow_le_pow_left₀ (norm_nonneg _) hv n
      calc
        _ = ‖(u^n - v^n) * u + v^n * (u - v)‖ := by
          rw [pow_succ, pow_succ]
          congr 1
          ring
        _ ≤ ‖(u^n - v^n) * u‖ + ‖v^n * (u - v)‖ := norm_add_le _ _
        _ ≤ (n : ℝ) * D * Real.exp c * Real.exp (-c)^n * Real.exp (-c) +
            Real.exp (-c)^n * D := by
          rw [norm_mul, norm_mul]
          exact add_le_add (mul_le_mul ih hu (norm_nonneg _) ((norm_nonneg _).trans ih))
            (mul_le_mul hvn he (norm_nonneg _) ((norm_nonneg _).trans hvn))
        _ = (n : ℝ) * D * Real.exp c * Real.exp (-c)^n * Real.exp (-c) +
            Real.exp c * Real.exp (-c) * (Real.exp (-c)^n * D) := by rw [hcancel, one_mul]
        _ = _ := by rw [Nat.cast_succ, pow_succ]; ring
  refine (h a).trans ?_
  rw [← Real.exp_nat_mul, mul_neg]
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr hc) (mul_nonneg (Nat.cast_nonneg _) hd))
    (Real.exp_pos _).le

end FixedRank.Central
