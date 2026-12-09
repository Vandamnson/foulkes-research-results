import TiltGaussian.Center
import TiltGaussian.Bounds

/-! The true weighted character at a calibrated mean differs from its
Gaussian by a decaying error. The energy is exactly half the variance
of the phase of one tilted degree-g monomial. -/
namespace FixedRank.TiltGaussian
open Finset Conditioned WeightedCycles Concentration Decay
open Cycles (letterWave single)
open Extraction (basisWeight tiltedCharacter H)
noncomputable section
variable {d a g : ℕ}

theorem ordinary_gaussian {x w : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (hx : ∀ v : Letters d g, c ≤ basisWeight x v ∧ basisWeight x v ≤ 1)
    (hw : ∀ i, 0 ≤ w i) (htot : ∑ i, w i = g)
    (hm : ∀ i, TiltGain.marked x g i = w i * charSum x g)
    (hg : d+2 ≤ g) (hM : 4*(a:ℝ) ≤ total (@basisWeight d g x))
    (hK : 9*(a:ℝ)^2 ≤ K * total (@basisWeight d g x))
    (θ : Fin (d+1) → ℝ) (hθ : ∀ i, |θ i| ≤ Real.pi) :
    let φ := (Fin.cons 0 θ : Fin (d+2) → ℝ)
    let E := energy (@basisWeight d g x) (residual w φ)
    let B := 2 * ((g:ℝ) * radius θ)
    let L := c * loss d g (radius θ)
    L ≤ E ∧
      ‖tiltedCharacter a g x φ -
        wave (coord w φ)^a * (Real.exp (-((a:ℝ)*E)):ℂ) * (H a g x:ℂ)‖ ≤
        (B * Real.exp K + (a:ℝ) * (6 * B^3) * Real.exp 1) * Real.exp (-((a:ℝ)*L)) * H a g x := by
  intro φ E B L
  let r := @basisWeight d g x
  let f := letterWave g φ
  let z := oscillation r (residual w φ)
  let v₀ : Letters d g := ⟨fun _ => 0, by simp⟩
  let _ : Nonempty (Letters d g) := ⟨v₀⟩
  have hr : ∀ v, 0 ≤ r v := fun v => hc.le.trans (hx v).1
  have hp : 0 < total r := sum_pos (fun v _ => hc.trans_le (hx v).1) univ_nonempty
  have hf : ∀ v, ‖f v‖ ≤ 1 := fun v => (Cycles.norm_letterWave g φ v).le
  have hφ (i : Fin (d+2)) : |φ i| ≤ radius θ := by
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [φ, Fin.cons_zero, abs_zero] using radius_nonneg θ
    · simpa only [φ, Fin.cons_succ] using radius_le θ j
  obtain ⟨j,hj⟩ := radius_attained θ
  have hl : ‖single f‖ ≤ 1 - loss d g (radius θ) := by
    rw [hj, loss, abs_abs]
    exact letter_deficit hg θ j (hθ j)
  have h0 : 0 ≤ loss d g (radius θ) := mul_nonneg (rate_pos _).le (sq_nonneg _)
  have hs := deficit hc.le hx hp hf h0 hl
  change ‖mean (basisWeight x) (letterWave g φ)‖ ≤ 1 - L at hs
  rw [factor_wave x w, norm_mul, wave_norm, one_mul] at hs
  have hB : 0 ≤ B := mul_nonneg zero_le_two (mul_nonneg (Nat.cast_nonneg _) (radius_nonneg _))
  refine ⟨energy_lower hr hp hs, ?_⟩
  have he := gaussian_error hr hp hB (small_residual hw htot hφ) (centered φ hm) hs a
  have hI := ordinary_iid hc hx hg hM hK θ hθ
  dsimp only at hI
  rw [factor_wave x w, mul_pow] at hI
  have hH : 0 ≤ H a g x := TiltGain.char_nonneg hr a
  apply (norm_sub_le_norm_sub_add_norm_sub _ (wave (coord w φ)^a * z^a * (H a g x:ℂ)) _).trans
  rw [add_mul, add_mul, mul_assoc B, ← sub_mul, ← mul_sub,
    norm_mul, norm_mul, norm_pow, wave_norm, one_pow, one_mul, Complex.norm_of_nonneg hH]
  exact add_le_add hI (mul_le_mul_of_nonneg_right he hH)

end
end FixedRank.TiltGaussian
