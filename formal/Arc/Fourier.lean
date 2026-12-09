import Mathlib.Analysis.SpecialFunctions.Integrals.Basic

/-!
# Exact Fourier coefficient extraction over the symmetric arc `[-π, π]`

For a polynomial `eval N c q = ∑_{j ≤ N} c j * q ^ j` and any `ρ : ℂ`, integrating
`eval N c (ρ * e^{i t}) * e^{-i k t}` over `t ∈ [-π, π]` gives `2π * c k * ρ ^ k`
whenever `k ≤ N`.

-/

open intervalIntegral

namespace FixedRank.Arc

/-- Evaluation of the truncated power series `∑_{j ≤ N} c j * q ^ j`. -/
noncomputable def eval (N : ℕ) (c : ℕ → ℂ) (q : ℂ) : ℂ :=
  ∑ j ∈ Finset.range (N + 1), c j * q ^ j

/-- `exp (m i π) = exp (m i (-π))` for an integer `m`. -/
lemma exp_int_mul_I_pi (m : ℤ) :
    Complex.exp ((m : ℂ) * Complex.I * (Real.pi : ℂ)) =
      Complex.exp ((m : ℂ) * Complex.I * ((-Real.pi : ℝ) : ℂ)) := by
  have h : (m : ℂ) * Complex.I * (Real.pi : ℂ) =
      (m : ℂ) * Complex.I * ((-Real.pi : ℝ) : ℂ) + (m : ℂ) * (2 * (Real.pi : ℂ) * Complex.I) := by
    push_cast
    ring
  rw [h, Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one]

/-- The integral of a nonconstant mode `exp (m i t)` over `[-π, π]` vanishes. -/
lemma integral_exp_int_ne (m : ℤ) (hm : m ≠ 0) :
    (∫ t : ℝ in -Real.pi..Real.pi, Complex.exp ((m : ℂ) * Complex.I * (t : ℂ))) = 0 := by
  have hc : (m : ℂ) * Complex.I ≠ 0 :=
    mul_ne_zero (Int.cast_ne_zero.mpr hm) Complex.I_ne_zero
  rw [integral_exp_mul_complex hc, exp_int_mul_I_pi, sub_self, zero_div]

/-- The integral of the constant mode over `[-π, π]` is `2π`. -/
lemma integral_exp_int_zero :
    (∫ t : ℝ in -Real.pi..Real.pi, Complex.exp (((0 : ℤ) : ℂ) * Complex.I * (t : ℂ))) =
      2 * (Real.pi : ℂ) := by
  have h : (fun t : ℝ => Complex.exp (((0 : ℤ) : ℂ) * Complex.I * (t : ℂ))) =
      fun _ => (1 : ℂ) := by
    funext t
    simp
  rw [h, intervalIntegral.integral_const, Complex.real_smul, mul_one]
  push_cast
  ring

/-- Off-diagonal term integrates to zero. -/
lemma term_integral_ne (a : ℂ) {j k : ℕ} (h : j ≠ k) :
    (∫ t : ℝ in -Real.pi..Real.pi,
        a * Complex.exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ))) = 0 := by
  rw [intervalIntegral.integral_const_mul, integral_exp_int_ne _ (by omega), mul_zero]

/-- Diagonal term integrates to `2π * a`. -/
lemma term_integral_self (a : ℂ) (k : ℕ) :
    (∫ t : ℝ in -Real.pi..Real.pi,
        a * Complex.exp ((((k : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ))) =
      2 * (Real.pi : ℂ) * a := by
  rw [sub_self, intervalIntegral.integral_const_mul, integral_exp_int_zero]
  ring

/-- Each mode is interval integrable on `[-π, π]`. -/
lemma term_intervalIntegrable (a : ℂ) (m : ℤ) :
    IntervalIntegrable (fun t : ℝ => a * Complex.exp ((m : ℂ) * Complex.I * (t : ℂ)))
      MeasureTheory.volume (-Real.pi) Real.pi := by
  have hc : Continuous (fun t : ℝ => a * Complex.exp ((m : ℂ) * Complex.I * (t : ℂ))) := by
    fun_prop
  exact hc.intervalIntegrable _ _

/-- Pointwise expansion of the integrand into modes. -/
lemma integrand_eq (N : ℕ) (c : ℕ → ℂ) (ρ : ℂ) (k : ℕ) (t : ℝ) :
    eval N c (ρ * Complex.exp ((t : ℂ) * Complex.I)) *
        Complex.exp (-((k : ℂ) * (t : ℂ) * Complex.I)) =
      ∑ j ∈ Finset.range (N + 1),
        c j * ρ ^ j * Complex.exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ)) := by
  unfold eval
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  have hexp : Complex.exp ((j : ℂ) * ((t : ℂ) * Complex.I)) *
        Complex.exp (-((k : ℂ) * (t : ℂ) * Complex.I)) =
      Complex.exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ)) := by
    rw [← Complex.exp_add]
    congr 1
    push_cast
    ring
  rw [mul_pow, ← Complex.exp_nat_mul, ← hexp]
  ring

/-- Exact Fourier coefficient extraction over the symmetric arc. -/
theorem extract {N k : ℕ} (hk : k ≤ N) (c : ℕ → ℂ) (ρ : ℂ) :
    (∫ t : ℝ in -Real.pi..Real.pi,
        eval N c (ρ * Complex.exp ((t : ℂ) * Complex.I)) *
          Complex.exp (-((k : ℂ) * t * Complex.I))) =
      (2 * (Real.pi : ℂ)) * (c k * ρ ^ k) := by
  calc (∫ t : ℝ in -Real.pi..Real.pi,
          eval N c (ρ * Complex.exp ((t : ℂ) * Complex.I)) *
            Complex.exp (-((k : ℂ) * t * Complex.I)))
        = ∫ t : ℝ in -Real.pi..Real.pi, ∑ j ∈ Finset.range (N + 1),
            c j * ρ ^ j * Complex.exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ)) :=
          intervalIntegral.integral_congr (fun t _ => integrand_eq N c ρ k t)
    _ = ∑ j ∈ Finset.range (N + 1), ∫ t : ℝ in -Real.pi..Real.pi,
            c j * ρ ^ j * Complex.exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ)) := by
          rw [intervalIntegral.integral_finsetSum]
          intro j _
          exact term_intervalIntegrable _ _
    _ = ∫ t : ℝ in -Real.pi..Real.pi,
            c k * ρ ^ k * Complex.exp ((((k : ℤ) - (k : ℤ) : ℤ) : ℂ) * Complex.I * (t : ℂ)) := by
          refine Finset.sum_eq_single k (fun j _ hj => term_integral_ne _ hj) (fun hk' => ?_)
          exact absurd (Finset.mem_range.mpr (by omega)) hk'
    _ = (2 * (Real.pi : ℂ)) * (c k * ρ ^ k) := term_integral_self _ k

end FixedRank.Arc
