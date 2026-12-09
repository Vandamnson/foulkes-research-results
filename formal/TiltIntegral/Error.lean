import TiltGaussian.Ordinary
import TiltIntegral.Scale

/-! The multiplier can be any angular function bounded by a polynomial
on the rescaled box. The estimate is uniform over the multiplier, and
in particular over the shape occurring in a Weyl correction. -/
namespace FixedRank.TiltIntegral
open Finset Conditioned WeightedCycles Concentration Decay Weighted TiltGaussian
open Extraction (basisWeight tiltedCharacter H average)
noncomputable section
variable {d a g : ℕ}

def quadratic (g : ℕ) (x w : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℝ :=
  energy (@basisWeight d g x) (residual w (Fin.cons 0 θ))

def model (a g : ℕ) (x w : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℂ :=
  wave (coord w (Fin.cons 0 θ))^a * (Real.exp (-((a:ℝ)*quadratic g x w θ)):ℂ) * (H a g x:ℂ)

def difference (a g : ℕ) (x w : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℂ :=
  tiltedCharacter a g x (Fin.cons 0 θ) - model a g x w θ

def Controlled (a g m : ℕ) (W : ℝ) (U : (Fin (d+1) → ℝ) → ℂ) : Prop :=
  ∀ θ, (∀ i, |θ i| ≤ Real.pi) → ‖U θ‖ ≤ W * poly m (scale d a g * radius θ)

structure Regular (a g : ℕ) (x : Fin (d+2) → ℝ) (c K : ℝ) : Prop where
  weights : ∀ v : Letters d g, c ≤ basisWeight x v ∧ basisWeight x v ≤ 1
  degree : d+2 ≤ g
  first : 4*(a:ℝ) ≤ total (@basisWeight d g x)
  second : 9*(a:ℝ)^2 ≤ K * total (@basisWeight d g x)

structure Calibrated (g : ℕ) (x w : Fin (d+2) → ℝ) : Prop where
  nonneg : ∀ i, 0 ≤ w i
  sum : ∑ i, w i = g
  marks : ∀ i, TiltGain.marked x g i = w i * charSum x g

theorem regular_nonneg {x : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (h : Regular a g x c K) : 0 ≤ H a g x :=
  TiltGain.char_nonneg (w := @basisWeight d g x) (fun v => hc.le.trans (h.weights v).1) a

theorem difference_le {x w : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (h : Regular a g x c K) (hw : Calibrated g x w)
    (θ : Fin (d+1) → ℝ) (hθ : ∀ i, |θ i| ≤ Real.pi) :
    ‖difference a g x w θ‖ * Real.sqrt a ≤
      charge d K * H a g x * poly 3 (scale d a g * radius θ) *
        Real.exp (-((a:ℝ) * (c * loss d g (radius θ)))) := by
  have hH := regular_nonneg hc h
  have he := (ordinary_gaussian hc h.weights hw.nonneg hw.sum hw.marks
    h.degree h.first h.second θ hθ).2
  have hR := scaled_remainder a K h.degree (radius_nonneg θ)
  refine (mul_le_mul_of_nonneg_right he (Real.sqrt_nonneg _)).trans ?_
  let V := Real.exp (-((a:ℝ) * (c * loss d g (radius θ))))
  have hh := mul_le_mul_of_nonneg_right hR (mul_nonneg (show 0 ≤ V from (Real.exp_pos _).le) hH)
  dsimp only [V] at hh
  linarith only [hh]

theorem integrated_error (d A m : ℕ) {c : ℝ} (hc : 0 < c) (K : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → g ≤ A*a →
      ∀ x w : Fin (d+2) → ℝ, Regular a g x c K → Calibrated g x w →
      ∀ W : ℝ, 0 ≤ W → ∀ U : (Fin (d+1) → ℝ) → ℂ, Controlled a g m W U →
        ‖average (d+1) (fun θ => difference a g x w θ * U θ)‖ *
          Real.sqrt a * scale d a g ^ (d+1) ≤ C * W * H a g x := by
  obtain ⟨D,hD,hint⟩ := integrate d A (3+m) hc
  have hq := charge_nonneg d K
  refine ⟨1 + charge d K * D, by positivity, ?_⟩
  intro a g ha hga x w h hw W hW U hU
  have hH := regular_nonneg hc h
  refine le_trans (hint a g ha h.degree hga (charge d K * H a g x * W)
    (Real.sqrt a) (by positivity) (by positivity) _ ?_) ?_
  · intro θ hθ
    rw [norm_mul, mul_right_comm, poly_add]
    refine (mul_le_mul (difference_le hc h hw θ hθ) (hU θ hθ) (norm_nonneg _)
      (mul_nonneg (mul_nonneg (by positivity) (poly_nonneg _ _)) (Real.exp_pos _).le)).trans ?_
    exact le_of_eq (by ring)
  · linarith only [mul_nonneg hW hH]

end
end FixedRank.TiltIntegral
