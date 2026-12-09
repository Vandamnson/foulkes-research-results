import TiltIntegral.Quadratic
import TiltIntegral.Lower
import Separated.Framework
import TiltIntegral.Source

/-! The centered Gaussian has a uniformly positive rescaled mass.
A polynomially bounded perturbation contributes at most a constant
times its size at that same scale. -/
namespace FixedRank.Separated
open Finset TiltIntegral Decay Weighted
open Extraction (average)
noncomputable section
variable {d a g : ℕ}

def gaussian (a g : ℕ) (x w : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℂ :=
  (Real.exp (-((a:ℝ) * quadratic g x w θ)) : ℂ)

def minimumMass (d : ℕ) : ℝ :=
  (Real.exp (-1) / Real.pi)^(d+1) / (2 * (factor d:ℝ))^(d+1)

theorem min_pos (d : ℕ) : 0 < minimumMass d := by
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  unfold minimumMass
  positivity

theorem gaussian_cont (a g : ℕ) (x w : Fin (d+2) → ℝ) :
    Continuous (gaussian a g x w) :=
  Complex.continuous_ofReal.comp (quadratic_continuous a g x w).neg.rexp

theorem gaussian_mass {x w : Fin (d+2) → ℝ} {c K : ℝ}
    (hc : 0 < c) (ha : 1 ≤ a) (h : Regular a g x c K) (hw : Calibrated g x w) :
    minimumMass d ≤ (average (d+1) (gaussian a g x w)).re * scale d a g ^ (d+1) := by
  have hf : 1 ≤ (factor d:ℝ) := Nat.one_le_cast.mpr (by unfold factor; omega)
  have hs : 1 ≤ scale d a g := by
    unfold scale
    apply one_le_mul_of_one_le_of_one_le (Nat.one_le_cast.mpr (width_pos h.degree))
    simpa only [Real.sqrt_one] using Real.sqrt_le_sqrt (Nat.one_le_cast.mpr ha : (1:ℝ) ≤ a)
  have hs' : 1 ≤ 2 * (factor d:ℝ) * scale d a g :=
    one_le_mul_of_one_le_of_one_le (by linarith) hs
  have hl := lower (d+1) hs' _ (quadratic_continuous a g x w) (quadratic_le hc h hw)
  rw [mul_pow, mul_comm ((2*(factor d:ℝ))^(d+1)), ← mul_assoc] at hl
  rw [minimumMass, div_le_iff₀ (pow_pos (show 0 < 2*(factor d:ℝ) by linarith) _)]
  exact hl

theorem gaussian_control (d A m : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → g ≤ A*a →
      ∀ (x w : Fin (d+2) → ℝ) (K : ℝ), Regular a g x c K → Calibrated g x w →
      ∀ W : ℝ, 0 ≤ W → ∀ U : (Fin (d+1) → ℝ) → ℂ, Controlled a g m W U →
      ‖average (d+1) (fun θ => gaussian a g x w θ * U θ)‖ * scale d a g ^ (d+1) ≤ W*C := by
  obtain ⟨C,hC,hint⟩ := integrate d A m hc
  refine ⟨C,hC,?_⟩
  intro a g ha hga x w K h hw W hW U hU
  have hh := hint a g ha h.degree hga W 1 hW zero_lt_one
    (fun θ => gaussian a g x w θ * U θ) (by
      intro θ hθ
      have he : c * loss d g (radius θ) ≤ quadratic g x w θ :=
        (TiltGaussian.ordinary_gaussian hc h.weights hw.nonneg hw.sum hw.marks
          h.degree h.first h.second θ hθ).1
      rw [mul_one, norm_mul, mul_comm, gaussian, Complex.norm_of_nonneg (Real.exp_pos _).le]
      exact mul_le_mul (hU θ hθ)
        (Real.exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left he (Nat.cast_nonneg _))))
        (Real.exp_pos _).le (mul_nonneg hW (poly_nonneg _ _)))
  rw [mul_one] at hh
  exact hh

end
end FixedRank.Separated

/-! The first error comes from replacing the character by its Gaussian.
The second comes from replacing the normalized Weyl factor by one.
Both are measured in the scale of a single coefficient. -/
namespace FixedRank.Separated
open Finset TiltIntegral Decay Weighted Conditioned
open Extraction (H average average_sub average_const_mul phase)
noncomputable section
variable {d a g : ℕ}

def leading (a g : ℕ) (x w : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℂ :=
  (H a g x : ℂ) * (gaussian a g x w θ * perturb x (Fin.cons 0 θ))

theorem leading_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i)
    (a g : ℕ) (w : Fin (d+2) → ℝ) : Continuous (leading a g x w) :=
  continuous_const.mul ((gaussian_cont a g x w).mul (perturb_cont hx))

theorem model_eq {x w : Fin (d+2) → ℝ} {l : Shape (d+1)}
    (hl : ∀ i, (a:ℝ)*w i = (l i:ℝ)) (g : ℕ) (θ : Fin (d+1) → ℝ) :
    model a g x w θ * U x l θ = leading a g x w θ := by
  have hn : phase (Fin.cons 0 θ) l ≠ 0 :=
    norm_ne_zero_iff.mp ((phase_norm _ _).trans_ne one_ne_zero)
  rw [model, wave_coord_pow hl θ, U, leading, gaussian]
  field_simp

theorem split_error {x w : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : StrictAnti x)
    {l : Shape (d+1)} (hl : ∀ i, (a:ℝ)*w i = (l i:ℝ)) (g : ℕ) :
    average (d+1) (fun θ => difference a g x w θ * U x l θ) =
      average (d+1) (integrand a g l x) - average (d+1) (leading a g x w) := by
  rw [← average_sub (integrand_cont hx ho a g l) (leading_cont hx a g w)]
  refine congrArg (average (d+1)) (funext fun θ => ?_)
  rw [difference, sub_mul, model_eq hl, integrand]

theorem split_leading {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i)
    (a g : ℕ) (w : Fin (d+2) → ℝ) :
    average (d+1) (leading a g x w) =
      (H a g x:ℂ) * (average (d+1) (gaussian a g x w) +
        average (d+1) (fun θ => gaussian a g x w θ * V x θ)) := by
  have h : (fun θ => gaussian a g x w θ * V x θ) =
      (fun θ => gaussian a g x w θ * perturb x (Fin.cons 0 θ) - gaussian a g x w θ) := by
    funext θ
    rw [V, mul_sub, mul_one]
  rw [h, average_sub (F := fun θ => gaussian a g x w θ * perturb x (Fin.cons 0 θ))
    ((gaussian_cont a g x w).mul (perturb_cont hx))
    (gaussian_cont a g x w), add_sub_cancel]
  exact average_const_mul _ _

theorem source_upper (d A : ℕ) {c : ℝ} (hc : 0 < c) (K : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → g ≤ A*a →
      ∀ (l : Shape (d+1)) (x : Fin (d+2) → ℝ), (∀ i, 0 < x i) → StrictAnti x →
      Regular a g x c K → ∀ ε : ℝ, 0 ≤ ε → ε ≤ 1 → Gap x (scale d a g) ε →
      value a g l x * scale d a g ^ (d+1) ≤ C * H a g x := by
  obtain ⟨D,hD,h⟩ := integrated_source d A (pairs (d+2)) hc K
  refine ⟨D*amp d, mul_pos hD (amp_pos d), ?_⟩
  intro a g ha hga l x hx ho hr ε he he1 hg
  exact (mul_le_mul_of_nonneg_right (Complex.re_le_norm (average (d+1) (integrand a g l x)))
    (pow_pos (scale_pos ha hr.degree) _).le).trans
      (h a g ha hga x hr _ (amp_pos d).le _ (controlled hx ho he he1 hg l).1)

end
end FixedRank.Separated

/-! The leading mass is uniformly positive when the calibration is
exact and the pairwise radius gaps are large on the Fourier scale. -/
namespace FixedRank.Separated
open Finset TiltIntegral Decay Weighted Conditioned
open Extraction (H average)
noncomputable section

theorem lower_arithmetic {S M Q R A B L : ℝ} {X Y Z : ℂ}
    (hs : 0 ≤ S) (hq : 0 ≤ Q) (hr : 0 < R)
    (hmain : M ≤ Y.re * S) (hdev : ‖Z‖ * S ≤ M/4)
    (herr : ‖X - (Q:ℂ)*(Y+Z)‖ * R * S ≤ A * Q)
    (hA : A ≤ M/4 * R) (hB : B = X.re) (hL : L = M/2) :
    L * Q ≤ B * S := by
  have h1 : ‖X - (Q:ℂ)*(Y+Z)‖ * S ≤ M/4 * Q := by
    apply le_of_mul_le_mul_right _ hr
    rw [mul_right_comm, mul_right_comm (M/4)]
    exact herr.trans (mul_le_mul_of_nonneg_right hA hq)
  have h2 := mul_le_mul_of_nonneg_right
    (Complex.re_le_norm ((Q:ℂ)*(Y+Z) - X)) hs
  rw [norm_sub_rev, Complex.sub_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero, Complex.add_re] at h2
  have h3 := mul_le_mul_of_nonneg_right (Complex.re_le_norm (-Z)) hs
  rw [norm_neg, Complex.neg_re] at h3
  rw [hB, hL]
  linarith only [h2.trans h1, mul_le_mul_of_nonneg_left (h3.trans hdev) hq,
    mul_le_mul_of_nonneg_left hmain hq]

theorem target_lower (d A : ℕ) {c : ℝ} (hc : 0 < c) (K : ℝ) :
    ∃ η : ℝ, 0 < η ∧ η ≤ 1 ∧ ∃ N : ℕ, ∀ a g : ℕ, N ≤ a → g ≤ A*a →
      ∀ (l : Shape (d+1)) (x w : Fin (d+2) → ℝ), (∀ i, 0 < x i) → StrictAnti x →
      Regular a g x c K → Calibrated g x w → (∀ i, (a:ℝ)*w i = (l i:ℝ)) →
      ∀ ε : ℝ, 0 ≤ ε → ε ≤ η → Gap x (scale d a g) ε →
      minimumMass d / 2 * H a g x ≤ value a g l x * scale d a g ^ (d+1) := by
  obtain ⟨C,hC,herr⟩ := integrated_error d A (pairs (d+2)) hc K
  obtain ⟨D,hD,hdev⟩ := gaussian_control d A (1+pairs (d+2)) hc
  have hm := min_pos d
  have hd := drift_nonneg d
  have ha0 := amp_pos d
  let η := min 1 (minimumMass d / 4 / (1 + drift d * D))
  have he0 : 0 < η := by unfold η; positivity
  have he1 : η ≤ 1 := min_le_left _ _
  obtain ⟨N,hN⟩ := exists_nat_gt ((C * amp d / (minimumMass d / 4))^2)
  refine ⟨η,he0,he1,N+1,?_⟩
  intro a g ha hga l x w hx ho h hw hl ε he heη hg
  have ha' : 1 ≤ a := by omega
  have hr : 0 < Real.sqrt a := Real.sqrt_pos.mpr (Nat.cast_pos.mpr ha')
  have hA : C * amp d ≤ minimumMass d / 4 * Real.sqrt a := by
    rw [mul_comm (minimumMass d / 4), ← div_le_iff₀ (by positivity)]
    exact Real.le_sqrt_of_sq_le (hN.le.trans (Nat.cast_le.mpr (by omega)))
  have hB : ε * drift d * D ≤ minimumMass d / 4 := by
    have h' := (le_div_iff₀ (by positivity : 0 < 1 + drift d * D)).mp
      (heη.trans (min_le_right _ _))
    linarith only [h', he]
  obtain ⟨hU,hV⟩ := controlled hx ho he (heη.trans he1) hg l
  have h₁ := herr a g ha' hga x w h hw _ ha0.le _ hU
  rw [split_error hx ho hl, split_leading hx] at h₁
  have h₂ := hdev a g ha' hga x w K h hw _ (mul_nonneg he hd) _ hV
  exact lower_arithmetic (pow_pos (scale_pos ha' h.degree) _).le (regular_nonneg hc h)
    hr (gaussian_mass hc ha' h hw) (h₂.trans hB) h₁ hA rfl rfl

end
end FixedRank.Separated
