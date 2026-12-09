import Arc.Fourier

/-! A uniform bound on the integration circle bounds each weighted coefficient. -/
namespace FixedRank.Arc

theorem coefficient_bound {N k : ℕ} (hk : k ≤ N) (c : ℕ → ℂ) (ρ : ℂ) (M : ℝ)
    (h : ∀ t : ℝ, t ∈ Set.Icc (-Real.pi) Real.pi →
      ‖eval N c (ρ * Complex.exp ((t : ℂ) * Complex.I))‖ ≤ M) :
    ‖c k * ρ ^ k‖ ≤ M := by
  have hpi : 0 < 2 * Real.pi := mul_pos zero_lt_two Real.pi_pos
  have hn : ‖2 * (Real.pi : ℂ)‖ = 2 * Real.pi := by
    have hc : 2 * (Real.pi : ℂ) = ((2 * Real.pi : ℝ) : ℂ) := by simp
    rw [hc, Complex.norm_of_nonneg hpi.le]
  apply (mul_le_mul_iff_right₀ hpi).mp
  calc
    2 * Real.pi * ‖c k * ρ ^ k‖ = ‖(2 * (Real.pi : ℂ)) * (c k * ρ ^ k)‖ := by
      rw [Complex.norm_mul (2 * (Real.pi : ℂ)), hn]
    _ ≤ M * |Real.pi - -Real.pi| := by
      rw [← extract hk c ρ]
      apply intervalIntegral.norm_integral_le_of_norm_le_const
      intro t ht
      rw [Set.uIoc_of_le (neg_le_self Real.pi_pos.le)] at ht
      have he : -((k : ℂ) * (t : ℂ) * Complex.I) =
          ((-((k : ℝ) * t) : ℝ) : ℂ) * Complex.I := by
        rw [Complex.ofReal_neg, Complex.ofReal_mul, Complex.ofReal_natCast, neg_mul]
      rw [Complex.norm_mul, he, Complex.norm_exp_ofReal_mul_I, mul_one]
      exact h t ⟨ht.1.le, ht.2⟩
    _ = 2 * Real.pi * M := by
      rw [sub_neg_eq_add, ← two_mul, abs_of_pos hpi, mul_comm M]

end FixedRank.Arc
