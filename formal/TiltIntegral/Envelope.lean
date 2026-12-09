import Weighted.Power

/-! Integrate a polynomial envelope in scaled angular coordinates.
The parameter Z carries any normalization common to all angles.
Taking Z to be the square root of the count keeps the gain in the
weighted Gaussian error. -/
namespace FixedRank.TiltIntegral
open Extraction Decay Weighted
noncomputable section

def poly (m : ℕ) (y : ℝ) := (1+y^2)^m

theorem poly_nonneg (m : ℕ) (y : ℝ) : 0 ≤ poly m y := by unfold poly; positivity

theorem poly_add (m k : ℕ) (y : ℝ) : poly (m+k) y = poly m y * poly k y :=
  pow_add _ _ _

theorem poly_mono {m k : ℕ} (h : m ≤ k) (y : ℝ) : poly m y ≤ poly k y :=
  pow_le_pow_right₀ (le_add_of_nonneg_right (sq_nonneg _)) h

theorem poly_one (y : ℝ) : y ≤ poly 1 y := by
  rw [poly, pow_one]
  nlinarith [sq_nonneg (y-1)]

theorem envelope (d A m : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, g ≤ A*a → ∀ t : ℝ, 0 ≤ t → t ≤ Real.pi →
      poly m (scale d a g * t) * Real.exp (-((a:ℝ) * (c * loss d g t))) *
        (1+(scale d a g * t)^2)^(d+1) ≤ C := by
  obtain ⟨C,hC,h⟩ := clipped_bound 0 (m+(d+1)) (mul_pos hc (rate_pos d))
    (show 0 < 1+(A:ℝ)*Real.pi by positivity)
  refine ⟨C,hC,?_⟩
  intro a g hga t ht ht'
  let x := scale d a g * t
  have hx : 0 ≤ x := by unfold x scale; positivity
  have hb := h x (min x (Real.sqrt a)) hx (le_min hx (Real.sqrt_nonneg _)) (scaled_clip hga ht ht')
  rw [pow_zero, one_mul, pow_add] at hb
  rw [mul_left_comm (a:ℝ) c, scaled_loss d a g t ht, ← mul_assoc c, mul_right_comm]
  exact hb

theorem integrate (d A m : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → d+2 ≤ g → g ≤ A*a →
      ∀ Q Z : ℝ, 0 ≤ Q → 0 < Z → ∀ F : (Fin (d+1) → ℝ) → ℂ,
      (∀ θ, (∀ i, |θ i| ≤ Real.pi) → ‖F θ‖ * Z ≤
        Q * poly m (scale d a g * radius θ) * Real.exp (-((a:ℝ) * (c * loss d g (radius θ))))) →
      ‖average (d+1) F‖ * Z * scale d a g ^ (d+1) ≤ Q*C := by
  obtain ⟨C,hC,h⟩ := envelope d A m hc
  refine ⟨C,hC,?_⟩
  intro a g ha hg hga Q Z hQ hZ F hF
  let s := scale d a g
  have hs : 0 < s := scale_pos ha hg
  have hh : ‖average (d+1) F‖ ≤ Q*C/Z * (1/s)^(d+1) := by
    refine integrate_envelope hs (by positivity) F ?_
    intro θ hθ
    obtain ⟨j,hj⟩ := radius_attained θ
    have hr : radius θ ≤ Real.pi := hj.trans_le (hθ j)
    have hp := h a g hga (radius θ) (radius_nonneg θ) hr
    apply (le_div_iff₀ hZ).mpr
    rw [mul_right_comm]
    apply (mul_le_mul_of_nonneg_right (hF θ hθ) (by positivity)).trans
    exact le_trans (le_of_eq (by unfold s; ring)) (mul_le_mul_of_nonneg_left hp hQ)
  refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hh hZ.le)
    (pow_pos hs _).le).trans ?_
  change Q*C/Z * (1/s)^(d+1) * Z * s^(d+1) ≤ Q*C
  rw [div_pow, one_pow]
  exact le_of_eq (by field_simp)

end
end FixedRank.TiltIntegral
