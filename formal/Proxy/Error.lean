import Proxy.Transform
import Proxy.Majorant
import Walls.Estimate

/-! A weighted integral bound for perturbing an equal-radius character.
Two angular factors per pair remain inside the error integral. The
label-dependent factor is outside and will cancel against the model. -/
namespace FixedRank.Proxy
open Finset Extraction Conditioned Coupling Walls
noncomputable section
variable {r : ℕ}

def deviation (F G : (Fin (r+1) → ℝ) → ℂ) : ℝ :=
  (average r (fun θ =>
    (((‖F (Fin.cons 0 θ) - G (Fin.cons 0 θ)‖ * angularProduct (Fin.cons 0 θ) ^ 2) : ℝ) : ℂ))).re

theorem wall_le (l : Fin r → ℕ) (hl : Antitone l) (φ : Fin r → ℝ) :
    ‖wall l φ‖ ≤ (Fintype.card (Equiv.Perm (Fin r)) : ℝ)⁻¹ *
      gaps (wallIndex l) * angularProduct φ ^ 2 := by
  rw [wall, mul_right_comm, norm_mul, norm_inv, phase_norm, inv_one, mul_one]
  exact double_wall_le l hl φ 1 zero_lt_one

theorem deviation_bound (l : Fin (r+1) → ℕ) (hl : Antitone l)
    {F G : (Fin (r+1) → ℝ) → ℂ} (hF : Continuous F) (hG : Continuous G) :
    ‖average r (test l F) - average r (test l G)‖ ≤
      (Fintype.card (Equiv.Perm (Fin (r+1))) : ℝ)⁻¹ * gaps (wallIndex l) * deviation F G := by
  let c := (Fintype.card (Equiv.Perm (Fin (r+1))) : ℝ)⁻¹ * gaps (wallIndex l)
  let E (φ : Fin (r+1) → ℝ) := ‖F φ - G φ‖ * angularProduct φ ^ 2
  have hc : Continuous E := by
    unfold E angularProduct
    fun_prop
  rw [← average_sub (test_continuous l hF) (test_continuous l hG)]
  refine (average_majorant _ (fun θ => c * E (Fin.cons 0 θ))
    (continuous_const.mul (hc.comp continuous_anchor)) ?_).trans (le_of_eq ?_)
  · intro θ _
    rw [test, test, ← sub_mul, norm_mul]
    refine (mul_le_mul_of_nonneg_left (wall_le l hl _) (norm_nonneg _)).trans (le_of_eq ?_)
    change _ * (c * _) = c * (_ * _)
    exact mul_left_comm _ _ _
  · simp only [Complex.ofReal_mul c]
    rw [average_const_mul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
    rfl

theorem ordinary_transform {d a g : ℕ} {l : Shape (d+1)} (hl : IsShape a g l) :
    average (d+1) (test l (tiltedCharacter a g (fun _ => 1))) = (coeff a g l : ℂ) := by
  let x : Fin (d+2) → ℝ := fun _ => 1
  have hx : ∀ i, 0 < x i := fun _ => zero_lt_one
  have hm : mon x l = 1 := by simp [mon, x]
  have he (θ : Fin (d+1) → ℝ) : test l (tiltedCharacter a g x) θ =
      signedFunction a g l x θ * correction univ l (Fin.cons 0 θ) := by
    simp only [test, wall, signedFunction, weylFactor, x, mul_assoc]
  change average (d+1) (test l (tiltedCharacter a g x)) = _
  rw [funext he, signed_correction hl x hx univ univ_nonempty (fun _ _ _ => rfl),
    signed_integral hl x hx, hm, Complex.ofReal_one, one_mul]

end
end FixedRank.Proxy
