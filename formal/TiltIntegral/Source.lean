import TiltIntegral.Error

/-! The source character needs only a uniform upper bound. The weighted
one-letter mean has the same angular deficit as in the Gaussian estimate,
without any choice of a target mean. -/
namespace FixedRank.TiltIntegral
open Finset WeightedCycles Decay Weighted
open Concentration (Letters)
open Cycles (letterWave single)
open Extraction (basisWeight tiltedCharacter H average)
noncomputable section
variable {d a g : ℕ}

private theorem source_scale (ha : 1 ≤ a) (hg : d+2 ≤ g) {t : ℝ} (ht : 0 ≤ t) :
    2 * ((g : ℝ) * t) ≤ 2 * (factor d : ℝ) * poly 1 (scale d a g * t) := by
  have hs : 1 ≤ Real.sqrt a := by
    simpa only [Real.sqrt_one] using Real.sqrt_le_sqrt (Nat.one_le_cast.mpr ha : (1:ℝ) ≤ a)
  have hg' : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover hg)
  have hw : (width d g : ℝ) ≤ scale d a g :=
    le_mul_of_one_le_right (Nat.cast_nonneg _) hs
  calc
    _ ≤ 2 * (((factor d:ℝ) * scale d a g) * t) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right
        (hg'.trans (mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg _))) ht) zero_le_two
    _ = 2 * (factor d:ℝ) * (scale d a g * t) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (poly_one _) (by positivity)

theorem source_le {x : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c) (ha : 1 ≤ a)
    (h : Regular a g x c K) (θ : Fin (d+1) → ℝ) (hθ : ∀ i, |θ i| ≤ Real.pi) :
    ‖tiltedCharacter a g x (Fin.cons 0 θ)‖ ≤
      (1 + 2 * (factor d:ℝ) * Real.exp K) * H a g x * poly 1 (scale d a g * radius θ) *
        Real.exp (-((a:ℝ) * (c * loss d g (radius θ)))) := by
  let φ := (Fin.cons 0 θ : Fin (d+2) → ℝ)
  let r := @basisWeight d g x
  let f := letterWave g φ
  let z := mean r f
  let L := c * loss d g (radius θ)
  let V := Real.exp (-((a:ℝ) * L))
  let Y := scale d a g * radius θ
  let _ : Nonempty (Letters d g) := ⟨⟨fun _ => 0, by simp⟩⟩
  have hp : 0 < total r := sum_pos (fun v _ => hc.trans_le (h.weights v).1) univ_nonempty
  have hf : ∀ v, ‖f v‖ ≤ 1 := fun v => (Cycles.norm_letterWave g φ v).le
  obtain ⟨j,hj⟩ := radius_attained θ
  have hl : ‖single f‖ ≤ 1 - loss d g (radius θ) := by
    rw [hj, loss, abs_abs]
    exact letter_deficit h.degree θ j (hθ j)
  have h0 : 0 ≤ loss d g (radius θ) := mul_nonneg (rate_pos _).le (sq_nonneg _)
  have hs : ‖z‖ ≤ 1 - L := deficit hc.le h.weights hp hf h0 hl
  have hz : ‖z‖ ≤ Real.exp (-L) := hs.trans (by linarith only [Real.add_one_le_exp (-L)])
  have hH := regular_nonneg hc h
  have hV : 0 ≤ V := (Real.exp_pos _).le
  have hzH : ‖z^a * (H a g x:ℂ)‖ ≤ V * H a g x := by
    rw [norm_mul, norm_pow, Complex.norm_of_nonneg hH]
    apply mul_le_mul_of_nonneg_right _ hH
    unfold V
    rw [← mul_neg, Real.exp_nat_mul]
    exact pow_le_pow_left₀ (norm_nonneg _) hz a
  have hI := WeightedCycles.ordinary_iid hc h.weights h.degree h.first h.second θ hθ
  have hB := source_scale ha h.degree (radius_nonneg θ)
  have hP : 1 ≤ poly 1 Y := by rw [poly, pow_one]; exact le_add_of_nonneg_right (sq_nonneg _)
  calc
    _ ≤ ‖tiltedCharacter a g x φ - z^a * (H a g x:ℂ)‖ + ‖z^a * (H a g x:ℂ)‖ :=
      norm_le_norm_sub_add _ _
    _ ≤ 2 * ((g:ℝ) * radius θ) * (Real.exp K * V) * H a g x + V * H a g x :=
      add_le_add hI hzH
    _ ≤ (2 * (factor d:ℝ) * poly 1 Y) * (Real.exp K * V) * H a g x +
        poly 1 Y * (V * H a g x) :=
      add_le_add (mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right hB (by positivity)) hH)
        (le_mul_of_one_le_left (mul_nonneg hV hH) hP)
    _ = _ := by unfold Y V L; ring

theorem integrated_source (d A m : ℕ) {c : ℝ} (hc : 0 < c) (K : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → g ≤ A*a →
      ∀ x : Fin (d+2) → ℝ, Regular a g x c K →
      ∀ W : ℝ, 0 ≤ W → ∀ U : (Fin (d+1) → ℝ) → ℂ, Controlled a g m W U →
        ‖average (d+1) (fun θ => tiltedCharacter a g x (Fin.cons 0 θ) * U θ)‖ *
          scale d a g ^ (d+1) ≤ C * W * H a g x := by
  obtain ⟨D,hD,hint⟩ := integrate d A (1+m) hc
  let B := 1 + 2 * (factor d:ℝ) * Real.exp K
  have hB : 0 < B := by unfold B; positivity
  refine ⟨B * D, mul_pos hB hD, ?_⟩
  intro a g ha hga x h W hW U hU
  have hH := regular_nonneg hc h
  have hh := hint a g ha h.degree hga (B * H a g x * W) 1 (by positivity) zero_lt_one
    (fun θ => tiltedCharacter a g x (Fin.cons 0 θ) * U θ) (by
      intro θ hθ
      rw [mul_one, norm_mul, poly_add]
      have hs := source_le hc ha h θ hθ
      refine (mul_le_mul hs (hU θ hθ) (norm_nonneg _) ((norm_nonneg _).trans hs)).trans ?_
      exact le_of_eq (by unfold B; ring))
  rw [mul_one] at hh
  exact hh.trans_eq (by ring)

end
end FixedRank.TiltIntegral
