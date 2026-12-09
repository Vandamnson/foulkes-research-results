import Extraction.Torus
import Mathlib.MeasureTheory.Integral.DominatedConvergence

/-! Continuity, product separation and uniform error bounds for the normalized
iterated average. The norm estimates use only the actual integration box. -/

namespace FixedRank.Extraction
open Finset
noncomputable section

theorem mean_norm_le_on {M : ℝ} (F : ℝ → ℂ)
    (h : ∀ x ∈ Set.Icc (-Real.pi) Real.pi, ‖F x‖ ≤ M) : ‖mean F‖ ≤ M := by
  have hπ : 0 < 2 * Real.pi := mul_pos zero_lt_two Real.pi_pos
  have hn : ‖2 * (Real.pi : ℂ)‖ = 2 * Real.pi := by
    have hc : 2 * (Real.pi : ℂ) = ((2 * Real.pi : ℝ) : ℂ) := by simp
    rw [hc, Complex.norm_of_nonneg hπ.le]
  rw [mean, Complex.norm_div, hn]
  apply (div_le_iff₀ hπ).mpr
  calc
    _ ≤ M * |Real.pi - -Real.pi| := by
      apply intervalIntegral.norm_integral_le_of_norm_le_const
      intro t ht
      rw [Set.uIoc_of_le (neg_le_self Real.pi_pos.le)] at ht
      exact h t ⟨ht.1.le, ht.2⟩
    _ = _ := by rw [sub_neg_eq_add, ← two_mul, abs_of_pos hπ]

theorem mean_norm_le {M : ℝ} (F : ℝ → ℂ) (h : ∀ t, ‖F t‖ ≤ M) : ‖mean F‖ ≤ M :=
  mean_norm_le_on F fun t _ => h t

def slice {r : ℕ} (F : (Fin (r+1) → ℝ) → ℂ) (θ : Fin r → ℝ) : ℂ :=
  mean fun x => F (Fin.cons x θ)

private theorem continuous_cons_data {r : ℕ} :
    Continuous (fun u : (Fin r → ℝ) × ℝ => (Fin.cons u.2 u.1 : Fin (r+1) → ℝ)) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun j => ?_) i
  · simpa only [Fin.cons_zero] using (continuous_snd : Continuous (fun u : (Fin r → ℝ) × ℝ => u.2))
  · simpa only [Fin.cons_succ, Function.comp_def] using
      ((continuous_apply j).comp (continuous_fst : Continuous (fun u : (Fin r → ℝ) × ℝ => u.1)))

theorem slice_continuous {r : ℕ} {F : (Fin (r+1) → ℝ) → ℂ} (hF : Continuous F) :
    Continuous (slice F) := by
  have h : Continuous (Function.uncurry (fun (θ : Fin r → ℝ) (x : ℝ) => F (Fin.cons x θ))) :=
    hF.comp continuous_cons_data
  exact (intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (μ := MeasureTheory.volume) h (-Real.pi) Real.pi).div_const _

theorem slice_sub {r : ℕ} {F G : (Fin (r+1) → ℝ) → ℂ}
    (hF : Continuous F) (hG : Continuous G) :
    slice (fun x => F x - G x) = fun θ => slice F θ - slice G θ := by
  funext θ
  have hc : Continuous (fun x : ℝ => (Fin.cons x θ : Fin (r+1) → ℝ)) :=
    continuous_cons_data.comp (Continuous.prodMk_right θ)
  unfold slice mean
  rw [← sub_div]
  apply congrArg (· / (2 * (Real.pi : ℂ)))
  simpa only [Function.comp_apply] using intervalIntegral.integral_sub
    ((hF.comp hc).intervalIntegrable (-Real.pi) Real.pi) ((hG.comp hc).intervalIntegrable _ _)

theorem average_sub {r : ℕ} {F G : (Fin r → ℝ) → ℂ} (hF : Continuous F) (hG : Continuous G) :
    average r (fun x => F x - G x) = average r F - average r G := by
  induction r with
  | zero => rfl
  | succ r ih =>
    change average r (slice (fun x => F x - G x)) = average r (slice F) - average r (slice G)
    rw [slice_sub hF hG]
    exact ih (slice_continuous hF) (slice_continuous hG)

theorem average_norm_le_on {r : ℕ} {M : ℝ} (F : (Fin r → ℝ) → ℂ)
    (h : ∀ θ, (∀ i, θ i ∈ Set.Icc (-Real.pi) Real.pi) → ‖F θ‖ ≤ M) :
    ‖average r F‖ ≤ M := by
  induction r with
  | zero => exact h _ fun i => Fin.elim0 i
  | succ r ih =>
    change ‖average r (slice F)‖ ≤ M
    apply ih
    intro θ hθ
    apply mean_norm_le_on
    intro x hx
    apply h
    intro i
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [Fin.cons_zero] using hx
    · simpa only [Fin.cons_succ] using hθ j

theorem average_norm_le {r : ℕ} {M : ℝ} (F : (Fin r → ℝ) → ℂ)
    (h : ∀ θ, ‖F θ‖ ≤ M) : ‖average r F‖ ≤ M :=
  average_norm_le_on F fun θ _ => h θ

theorem average_dist_le_on {r : ℕ} {M : ℝ} {F G : (Fin r → ℝ) → ℂ}
    (hF : Continuous F) (hG : Continuous G)
    (h : ∀ θ, (∀ i, θ i ∈ Set.Icc (-Real.pi) Real.pi) → ‖F θ - G θ‖ ≤ M) :
    ‖average r F - average r G‖ ≤ M := by
  rw [← average_sub hF hG]
  exact average_norm_le_on _ h

theorem average_dist_le {r : ℕ} {M : ℝ} {F G : (Fin r → ℝ) → ℂ}
    (hF : Continuous F) (hG : Continuous G) (h : ∀ θ, ‖F θ - G θ‖ ≤ M) :
    ‖average r F - average r G‖ ≤ M := average_dist_le_on hF hG fun θ _ => h θ

theorem average_const_mul {r : ℕ} (c : ℂ) (F : (Fin r → ℝ) → ℂ) :
    average r (fun θ => c * F θ) = c * average r F := by
  induction r with
  | zero => rfl
  | succ r ih =>
    change average r (slice (fun θ => c * F θ)) = c * average r (slice F)
    have hs : slice (fun θ => c * F θ) = fun θ => c * slice F θ := by
      funext θ
      unfold slice mean
      rw [intervalIntegral.integral_const_mul, mul_div_assoc]
    rw [hs, ih]

theorem average_prod_separated {n : ℕ} (F : Fin n → ℝ → ℂ) (hF : ∀ i, Continuous (F i)) :
    average n (fun θ => ∏ i, F i (θ i)) = ∏ i, mean (F i) := by
  induction n with
  | zero => simp [average]
  | succ n ih =>
    rw [Fin.prod_univ_succ (fun i => mean (F i))]
    change average n (slice (fun θ => ∏ i, F i (θ i))) = _
    have hs : slice (fun θ => ∏ i, F i (θ i)) =
        fun θ => mean (F 0) * ∏ i : Fin n, F i.succ (θ i) := by
      funext θ
      unfold slice mean
      simp only [Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ]
      rw [intervalIntegral.integral_mul_const]
      ring
    rw [hs, average_const_mul, ih (fun i => F i.succ) (fun i => hF i.succ)]

end

end FixedRank.Extraction
