import Central.Comparison
import Proxy.Error
import Proxy.Floor

/-! Approximation of the ordinary Schur coefficient by a signed Gaussian
integral on the anchored box. The main integral retains the exact Weyl
and row-shift factors. Its evaluation is a separate question. -/
namespace FixedRank.Central
open Extraction Decay Weighted Proxy Walls
noncomputable section
variable {d a g : ℕ}

def gaussianIntegral (a g : ℕ) (l : Shape (d+1)) : ℂ :=
  average (d+1) (fun θ => gaussian a g θ * wall l (Fin.cons 0 θ))

def wallScale (l : Shape (d+1)) : ℝ :=
  (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ)⁻¹ * gaps (wallIndex l)

theorem wallScale_pos {l : Shape (d+1)} (hl : Antitone l) : 0 < wallScale l :=
  mul_pos (inv_pos.mpr (Nat.cast_pos.mpr Fintype.card_pos)) (gapScale_pos l hl)

theorem signed_error {l : Shape (d+1)} (hl : IsShape a g l) :
    ‖(coeff a g l : ℂ) / (H a g (fun _ : Fin (d+2) => 1) : ℂ) - gaussianIntegral a g l‖ ≤
      wallScale l * weighted d (fun θ => actual a g θ - gaussian a g θ) := by
  let x := fun _ : Fin (d+2) => (1:ℝ)
  let F (φ : Fin (d+2) → ℝ) := tiltedCharacter a g x φ / (H a g x : ℂ)
  let G (φ : Fin (d+2) → ℝ) := gaussianLetter g φ ^ a
  have hF : Continuous F := by unfold F tiltedCharacter phase; fun_prop
  have hG : Continuous G := by unfold G gaussianLetter Conditioned.wave Moments.energy Moments.center Moments.avg; fun_prop
  have he (θ : Fin (d+1) → ℝ) : test l F θ =
      (H a g x : ℂ)⁻¹ * test l (tiltedCharacter a g x) θ := by
    unfold test F
    ring
  have h₁ : average (d+1) (test l F) = (coeff a g l : ℂ) / (H a g x : ℂ) := by
    rw [funext he, average_const_mul]
    unfold x
    rw [ordinary_transform hl, div_eq_mul_inv, mul_comm]
  have h := deviation_bound l hl.1 hF hG
  rw [h₁] at h
  refine h.trans (mul_le_mul_of_nonneg_left ?_ (wallScale_pos hl.1).le)
  exact Complex.re_le_norm _

theorem signed_gaussian (d A : ℕ) (hd : 1 ≤ d) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → threshold d A ≤ g → a ≤ A*g → g ≤ A*a →
      ∀ l : Shape (d+1), IsShape a g l →
      ‖(coeff a g l : ℂ) / (H a g (fun _ : Fin (d+2) => 1) : ℂ) - gaussianIntegral a g l‖ *
        scale d a g ^ order d * Real.sqrt a ≤ wallScale l * C := by
  obtain ⟨C,hC,h⟩ := integrated_gaussian d A hd
  refine ⟨C,hC,?_⟩
  intro a g ha hg hag hga l hl
  have hs := scale_pos ha (ratio_bounds hd hg hag).1
  refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (signed_error hl)
    (pow_pos hs _).le) (Real.sqrt_nonneg _)).trans ?_
  rw [mul_assoc (wallScale l), mul_assoc (wallScale l)]
  exact mul_le_mul_of_nonneg_left (h a g ha hg hag hga) (wallScale_pos hl.1).le

end
end FixedRank.Central
