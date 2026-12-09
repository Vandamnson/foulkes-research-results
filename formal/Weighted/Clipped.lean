import Weighted.Polynomial
import Mathlib.Tactic.Positivity

/-! The quadratic exponent stops growing outside the central box.
If the available angles grow only polynomially on the rescaled box,
the clipped exponent still absorbs any prescribed polynomial. -/
namespace FixedRank.Weighted

theorem clipped_bound (m r : ℕ) {c B : ℝ} (hc : 0 < c) (hb : 0 < B) :
    ∃ C : ℝ, 0 < C ∧ ∀ x y : ℝ, 0 ≤ x → 0 ≤ y → x ≤ B * (1+y^2)^2 →
      x^m * (1+x^2)^r * Real.exp (-(c * y^2)) ≤ C := by
  obtain ⟨D,hD,h⟩ := exists_gaussian_bound 0 (2*m+4*r) hc
  refine ⟨B^m * (1+B^2)^r * D, by positivity, ?_⟩
  intro x y hx hy hxy
  have h1 : (1:ℝ) ≤ (1+y^2)^4 := one_le_pow₀ (le_add_of_nonneg_right (sq_nonneg _))
  have h2 : 1 + x^2 ≤ (1+B^2) * (1+y^2)^4 := by
    have hl := pow_le_pow_left₀ hx hxy 2
    rw [mul_pow, ← pow_mul] at hl
    rw [add_mul, one_mul]
    exact add_le_add h1 hl
  have hp := mul_le_mul (pow_le_pow_left₀ hx hxy m)
    (pow_le_pow_left₀ (by positivity) h2 r) (by positivity) (by positivity)
  have he := h y hy
  rw [pow_zero, one_mul] at he
  refine (mul_le_mul_of_nonneg_right hp (Real.exp_pos _).le).trans ?_
  calc
    _ = B^m * (1+B^2)^r * ((1+y^2)^(2*m+4*r) * Real.exp (-(c * y^2))) := by
      rw [mul_pow, mul_pow (1+B^2), pow_add, pow_mul, pow_mul]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_left he (by positivity)

end FixedRank.Weighted
