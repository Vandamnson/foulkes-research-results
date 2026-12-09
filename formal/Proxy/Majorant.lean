import Extraction.AverageBounds

/-! Dominate iterated Fourier averages by the integral of a variable real
majorant on the actual box. Only the majorant needs to be continuous. -/
namespace FixedRank.Proxy
open Extraction
noncomputable section

theorem mean_ofReal (G : ℝ → ℝ) :
    mean (fun x => (G x : ℂ)) =
      (((∫ x in -Real.pi..Real.pi, G x) / (2 * Real.pi) : ℝ) : ℂ) := by
  rw [mean, intervalIntegral.integral_ofReal, Complex.ofReal_div]
  simp

theorem mean_majorant (F : ℝ → ℂ) (G : ℝ → ℝ) (hG : Continuous G)
    (h : ∀ x ∈ Set.Icc (-Real.pi) Real.pi, ‖F x‖ ≤ G x) :
    ‖mean F‖ ≤ (mean (fun x => (G x : ℂ))).re := by
  have hp : 0 < 2 * Real.pi := mul_pos zero_lt_two Real.pi_pos
  have hn : ‖2 * (Real.pi : ℂ)‖ = 2 * Real.pi := by
    have he : 2 * (Real.pi : ℂ) = ((2 * Real.pi : ℝ) : ℂ) := by simp
    rw [he, Complex.norm_of_nonneg hp.le]
  rw [mean_ofReal, Complex.ofReal_re, mean, norm_div, hn]
  apply div_le_div_of_nonneg_right _ hp.le
  apply intervalIntegral.norm_integral_le_of_norm_le (neg_le_self Real.pi_pos.le)
    _ (hG.intervalIntegrable _ _)
  exact Filter.Eventually.of_forall fun x hx => h x ⟨hx.1.le, hx.2⟩

private theorem cons_continuous {r : ℕ} (θ : Fin r → ℝ) :
    Continuous (fun x : ℝ => (Fin.cons x θ : Fin (r+1) → ℝ)) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun j => ?_) i
  · simp only [Fin.cons_zero]
    exact continuous_id
  · simpa only [Fin.cons_succ] using (continuous_const : Continuous (fun _ : ℝ => θ j))

theorem average_majorant {r : ℕ} (F : (Fin r → ℝ) → ℂ) (G : (Fin r → ℝ) → ℝ)
    (hG : Continuous G)
    (h : ∀ θ, (∀ i, θ i ∈ Set.Icc (-Real.pi) Real.pi) → ‖F θ‖ ≤ G θ) :
    ‖average r F‖ ≤ (average r (fun θ => (G θ : ℂ))).re := by
  induction r with
  | zero => exact h _ fun i => Fin.elim0 i
  | succ r ih =>
    let H (θ : Fin r → ℝ) := (slice (fun φ => (G φ : ℂ)) θ).re
    have hc : Continuous H :=
      Complex.continuous_re.comp (slice_continuous (Complex.continuous_ofReal.comp hG))
    have he : slice (fun φ => (G φ : ℂ)) = fun θ => (H θ : ℂ) := by
      funext θ
      dsimp only [H, slice]
      rw [mean_ofReal, Complex.ofReal_re]
    change ‖average r (slice F)‖ ≤ (average r (slice (fun φ => (G φ : ℂ)))).re
    rw [he]
    apply ih (slice F) H hc
    intro θ hθ
    apply mean_majorant (fun x => F (Fin.cons x θ)) (fun x => G (Fin.cons x θ))
      (hG.comp (cons_continuous θ))
    intro x hx
    apply h
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [Fin.cons_zero] using hx
    · simpa only [Fin.cons_succ] using hθ j

end
end FixedRank.Proxy
