import Moments.Center

/-! A common angular shift contributes one square in the diagonal
direction. Frequencies of the prescribed total have no linear variation
in that direction. -/
namespace FixedRank.Diagonal
open Finset Moments
variable {n r : ℕ}

theorem squares_center [NeZero n] (φ : Fin n → ℝ) (s : ℝ) :
    (∑ i, (φ i + s)^2) =
      (∑ i, (center φ i)^2) + (n : ℝ) * (s + avg φ)^2 := by
  calc
    _ = ∑ i, ((center φ i)^2 + (2 * (s + avg φ)) * center φ i + (s + avg φ)^2) := by
      refine sum_congr rfl fun i _ => ?_
      unfold center
      ring
    _ = _ := by
      rw [sum_add_distrib, sum_add_distrib, ← mul_sum, sum_center, mul_zero, add_zero,
        sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]

theorem avg_anchor (θ : Fin r → ℝ) (hθ : ∀ i, |θ i| ≤ Real.pi) :
    |avg (Fin.cons 0 θ : Fin (r+1) → ℝ)| ≤ Real.pi - Real.pi / ((r : ℝ) + 1) := by
  have h : |∑ i, θ i| ≤ (r : ℝ) * Real.pi := by
    calc
      _ ≤ ∑ i, |θ i| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ _i : Fin r, Real.pi := sum_le_sum fun i _ => hθ i
      _ = _ := by rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hp : 0 < (r : ℝ) + 1 := by positivity
  rw [avg, Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, zero_add, Nat.cast_add, Nat.cast_one]
  rw [abs_div, abs_of_pos hp, div_le_iff₀ hp, sub_mul, div_mul_cancel₀ _ hp.ne']
  linarith only [h]

theorem linear_phase (k : Fin n → ℤ) (μ : ℝ)
    (hk : (∑ i, (k i : ℝ)) = (n : ℝ) * μ) (φ : Fin n → ℝ) (s : ℝ) :
    (∑ i, ((k i : ℝ) - μ) * (φ i + s)) =
      (∑ i, (k i : ℝ) * φ i) - ((n : ℝ) * μ) * avg φ := by
  have hs : (∑ i, ((k i : ℝ) - μ)) = 0 := by
    rw [sum_sub_distrib, hk, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, sub_self]
  have hφ : (∑ i, φ i) = (n : ℝ) * avg φ := by
    by_cases hn : n = 0
    · subst n
      simp
    · rw [avg, mul_div_cancel₀ _ (Nat.cast_ne_zero.mpr hn)]
  simp only [mul_add, sum_add_distrib, ← sum_mul, hs, zero_mul, add_zero]
  simp only [sub_mul, sum_sub_distrib, ← mul_sum, hφ]
  ring

end FixedRank.Diagonal
