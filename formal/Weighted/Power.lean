import Weighted.Clipped
import Weighted.Scale
import Weighted.Integral

/-! Integrating any fixed power of the angular radius against the true
decay envelope costs the corresponding inverse power of the scale,
in addition to the inverse volume of the scaled box. -/
namespace FixedRank.Weighted
open Extraction Decay
noncomputable section

theorem scaled_envelope (d A m : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, g ≤ A*a → ∀ t : ℝ, 0 ≤ t → t ≤ Real.pi →
      (scale d a g * t)^m * envelope d A a g t *
        (1+(scale d a g * t)^2)^(d+1) ≤ C := by
  obtain ⟨C,hC,h⟩ := clipped_bound m (d+1) (rate_pos d)
    (show 0 < 1+(A:ℝ)*Real.pi by positivity)
  refine ⟨Real.exp (cost d A) * C, by positivity, ?_⟩
  intro a g hga t ht ht'
  let x := scale d a g * t
  have hx : 0 ≤ x := by unfold x scale; positivity
  have hb := h x (min x (Real.sqrt a)) hx (le_min hx (Real.sqrt_nonneg _)) (scaled_clip hga ht ht')
  rw [envelope, scaled_loss d a g t ht]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hb (Real.exp_pos (cost d A)).le)
  unfold x
  exact le_of_eq (by ring)

theorem integrate_power (d A m : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → d+2 ≤ g → g ≤ A*a →
      ∀ b : ℝ, 0 ≤ b → ∀ F : (Fin (d+1) → ℝ) → ℂ,
      (∀ θ, (∀ i, |θ i| ≤ Real.pi) →
        ‖F θ‖ ≤ b * radius θ^m * envelope d A a g (radius θ)) →
      ‖average (d+1) F‖ * scale d a g ^ (m+(d+1)) ≤ b*C := by
  obtain ⟨C,hC,h⟩ := scaled_envelope d A m
  refine ⟨C,hC,?_⟩
  intro a g ha hg hga b hb F hF
  let s := scale d a g
  have hs : 0 < s := scale_pos ha hg
  have hh : ‖average (d+1) F‖ ≤ b*C/s^m * (1/s)^(d+1) := by
    refine integrate_envelope hs (by positivity) F ?_
    intro θ hθ
    obtain ⟨j,hj⟩ := radius_attained θ
    have hr : radius θ ≤ Real.pi := hj.trans_le (hθ j)
    have hp := h a g hga (radius θ) (radius_nonneg θ) hr
    apply (le_div_iff₀ (pow_pos hs m)).mpr
    refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
      (hF θ hθ) (by positivity)) (pow_pos hs _).le).trans ?_
    refine le_trans ?_ (mul_le_mul_of_nonneg_left hp hb)
    unfold s
    rw [mul_pow]
    exact le_of_eq (by ring)
  refine (mul_le_mul_of_nonneg_right hh (pow_pos hs _).le).trans ?_
  change b*C/s^m * (1/s)^(d+1) * s^(m+(d+1)) ≤ b*C
  rw [pow_add, div_pow, one_pow]
  exact le_of_eq (by field_simp; ring)

end
end FixedRank.Weighted
