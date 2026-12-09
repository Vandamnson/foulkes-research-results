import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Gaussian envelope bound: on `[0, ∞)`, a polynomial weight
`x ^ m * (1 + x ^ 2) ^ r` times a Gaussian factor `exp (-(c * x ^ 2))` with
`0 < c` is uniformly bounded. The proof dominates `x ^ m` by `(1 + x ^ 2) ^ m`
and controls `(1 + x ^ 2) ^ (m + r)` with `Real.pow_div_factorial_le_exp`. -/

namespace FixedRank.Weighted

theorem exists_gaussian_bound (m r : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ C : ℝ, 0 < C ∧ ∀ x : ℝ, 0 ≤ x →
      x ^ m * (1 + x ^ 2) ^ r * Real.exp (-(c * x ^ 2)) ≤ C := by
  refine ⟨((m + r).factorial : ℝ) * Real.exp c / c ^ (m + r),
    div_pos (mul_pos (Nat.cast_pos.mpr (Nat.factorial_pos _)) (Real.exp_pos c))
      (pow_pos hc _), ?_⟩
  intro x hx
  have hy : 0 ≤ 1 + x ^ 2 := add_nonneg zero_le_one (sq_nonneg x)
  have hxy : x ≤ 1 + x ^ 2 := by nlinarith [sq_nonneg (x - 1)]
  have h1 : x ^ m * (1 + x ^ 2) ^ r ≤ (1 + x ^ 2) ^ (m + r) := by
    rw [pow_add]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hx hxy m) (pow_nonneg hy r)
  have hexp : Real.exp (c * (1 + x ^ 2)) = Real.exp c * Real.exp (c * x ^ 2) := by
    rw [← Real.exp_add]
    congr 1
    ring
  have hEF : Real.exp (c * x ^ 2) * Real.exp (-(c * x ^ 2)) = 1 := by
    rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
  have hfac := Real.pow_div_factorial_le_exp _ (mul_nonneg hc.le hy) (m + r)
  rw [div_le_iff₀ (Nat.cast_pos.mpr (Nat.factorial_pos _)), mul_pow, hexp] at hfac
  have hF : 0 ≤ Real.exp (-(c * x ^ 2)) := (Real.exp_pos _).le
  have h2 : c ^ (m + r) * (1 + x ^ 2) ^ (m + r) * Real.exp (-(c * x ^ 2))
      ≤ Real.exp c * ((m + r).factorial : ℝ) := by
    have h3 := mul_le_mul_of_nonneg_right hfac hF
    calc c ^ (m + r) * (1 + x ^ 2) ^ (m + r) * Real.exp (-(c * x ^ 2))
        ≤ Real.exp c * Real.exp (c * x ^ 2) * ((m + r).factorial : ℝ)
            * Real.exp (-(c * x ^ 2)) := h3
      _ = Real.exp c * ((m + r).factorial : ℝ)
            * (Real.exp (c * x ^ 2) * Real.exp (-(c * x ^ 2))) := by ring
      _ = Real.exp c * ((m + r).factorial : ℝ) := by rw [hEF, mul_one]
  calc x ^ m * (1 + x ^ 2) ^ r * Real.exp (-(c * x ^ 2))
      ≤ (1 + x ^ 2) ^ (m + r) * Real.exp (-(c * x ^ 2)) :=
        mul_le_mul_of_nonneg_right h1 hF
    _ ≤ ((m + r).factorial : ℝ) * Real.exp c / c ^ (m + r) := by
      rw [le_div_iff₀ (pow_pos hc _)]
      calc (1 + x ^ 2) ^ (m + r) * Real.exp (-(c * x ^ 2)) * c ^ (m + r)
          = c ^ (m + r) * (1 + x ^ 2) ^ (m + r) * Real.exp (-(c * x ^ 2)) := by ring
        _ ≤ Real.exp c * ((m + r).factorial : ℝ) := h2
        _ = ((m + r).factorial : ℝ) * Real.exp c := by ring

end FixedRank.Weighted

