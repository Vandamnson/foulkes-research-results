import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.Complex.Basic

namespace FixedRank.Conditioned

theorem bounded_backwards {f : ℤ → ℂ} {x : ℂ} (hx : ‖x‖ < 1) {M : ℝ}
    (hM : ∀ k, ‖f k‖ ≤ M) (hrec : ∀ k : ℤ, k < 0 → f k = x * f (k-1)) :
    ∀ k : ℤ, k < 0 → f k = 0 := by
  have iter : ∀ n : ℕ, ∀ k : ℤ, k < 0 → f k = x ^ n * f (k - (n : ℤ)) := by
    intro n
    induction n with
    | zero =>
      intro k _
      simp
    | succ n ih =>
      intro k hk
      have hkn : k - (n : ℤ) < 0 := by omega
      have hcast : k - (n : ℤ) - 1 = k - ((n + 1 : ℕ) : ℤ) := by
        push_cast
        ring
      rw [ih k hk, hrec (k - (n : ℤ)) hkn, hcast, pow_succ]
      ring
  intro k hk
  have hbound : ∀ n : ℕ, ‖f k‖ ≤ ‖x‖ ^ n * M := by
    intro n
    rw [iter n k hk, norm_mul, norm_pow]
    exact mul_le_mul_of_nonneg_left (hM _) (pow_nonneg (norm_nonneg x) n)
  have htend : Filter.Tendsto (fun n : ℕ => ‖x‖ ^ n * M) Filter.atTop (nhds 0) := by
    have h := (tendsto_pow_atTop_nhds_zero_of_lt_one (norm_nonneg x) hx).mul_const M
    rwa [zero_mul] at h
  have hle : ‖f k‖ ≤ 0 := ge_of_tendsto' htend hbound
  have hzero : ‖f k‖ = 0 := le_antisymm hle (norm_nonneg _)
  exact norm_eq_zero.mp hzero

end FixedRank.Conditioned

