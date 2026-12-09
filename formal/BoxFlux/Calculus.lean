import Diagonal.Swap
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-! Integrating a partial derivative over the normalized box replaces
one coordinate by the difference of the two face values, divided by
the length of that coordinate interval. No differentiated integral is
needed in the induction. -/
namespace FixedRank.BoxFlux
open Extraction
noncomputable section
variable {r : ℕ}

def boundary (i : Fin r) (F : (Fin r → ℝ) → ℂ) (θ : Fin r → ℝ) : ℂ :=
  (F (Function.update θ i Real.pi) - F (Function.update θ i (-Real.pi))) /
    (2 * (Real.pi : ℂ))

theorem boundary_continuous (i : Fin r) {F : (Fin r → ℝ) → ℂ} (hF : Continuous F) :
    Continuous (boundary i F) := by
  have h (t : ℝ) : Continuous (fun θ : Fin r → ℝ => F (Function.update θ i t)) :=
    hF.comp (continuous_id.update i continuous_const)
  exact ((h Real.pi).sub (h (-Real.pi))).div_const _

private theorem cons_joint :
    Continuous (fun p : ℝ × (Fin r → ℝ) => (Fin.cons p.1 p.2 : Fin (r+1) → ℝ)) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun j => ?_) i
  · simpa only [Fin.cons_zero] using
      (continuous_fst : Continuous (fun p : ℝ × (Fin r → ℝ) => p.1))
  · simpa only [Fin.cons_succ, Function.comp_def] using (continuous_apply j).comp
      (continuous_snd : Continuous (fun p : ℝ × (Fin r → ℝ) => p.2))

private theorem average_head (F : (Fin (r+1) → ℝ) → ℂ) (hF : Continuous F) :
    average (r+1) F = mean (fun t => average r (fun θ => F (Fin.cons t θ))) :=
  Diagonal.swap_mean (fun t θ => F (Fin.cons t θ)) (hF.comp cons_joint)

private theorem mean_constant (z : ℂ) : mean (fun _ => z) = z := by
  simpa using mean_mode z 0 0

theorem average_deriv_eq_boundary (i : Fin r) (F G : (Fin r → ℝ) → ℂ)
    (hF : Continuous F) (hG : Continuous G)
    (hd : ∀ θ t, HasDerivAt (fun u => F (Function.update θ i u))
      (G (Function.update θ i t)) t) :
    average r G = average r (boundary i F) := by
  induction r with
  | zero => exact Fin.elim0 i
  | succ r ih =>
    cases i using Fin.cases with
    | zero =>
      change average r (slice G) = average r (slice (boundary 0 F))
      apply congrArg (average r)
      funext θ
      have hd' (t : ℝ) : HasDerivAt (fun u => F (Fin.cons u θ)) (G (Fin.cons t θ)) t := by
        simpa only [Fin.update_cons_zero] using hd (Fin.cons 0 θ) t
      have hc : Continuous (fun t : ℝ => G (Fin.cons t θ)) :=
        hG.comp (cons_joint.comp (Continuous.prodMk_left θ))
      have he : (∫ t in -Real.pi..Real.pi, G (Fin.cons t θ)) =
          F (Fin.cons Real.pi θ) - F (Fin.cons (-Real.pi) θ) :=
        intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hd' t)
          (hc.intervalIntegrable _ _)
      simp only [slice, boundary, Fin.update_cons_zero, mean_constant]
      rw [mean, he]
    | succ i =>
      rw [average_head G hG, average_head _ (boundary_continuous _ hF)]
      apply congrArg mean
      funext x
      let Fx : (Fin r → ℝ) → ℂ := fun θ => F (Fin.cons x θ)
      let Gx : (Fin r → ℝ) → ℂ := fun θ => G (Fin.cons x θ)
      have hc : Continuous (fun θ : Fin r → ℝ => (Fin.cons x θ : Fin (r+1) → ℝ)) :=
        cons_joint.comp (Continuous.prodMk_right x)
      have hd' (θ : Fin r → ℝ) (t : ℝ) :
          HasDerivAt (fun u => Fx (Function.update θ i u)) (Gx (Function.update θ i t)) t := by
        simpa only [Fx, Gx, Fin.cons_update] using hd (Fin.cons x θ) t
      refine (ih i Fx Gx (hF.comp hc) (hG.comp hc) hd').trans ?_
      apply congrArg (average r)
      funext θ
      simp only [boundary, Fx, Fin.cons_update]

theorem average_deriv_le (i : Fin r) (F G : (Fin r → ℝ) → ℂ)
    (hF : Continuous F) (hG : Continuous G)
    (hd : ∀ θ t, HasDerivAt (fun u => F (Function.update θ i u))
      (G (Function.update θ i t)) t)
    {M : ℝ} (hM : 0 ≤ M)
    (hb : ∀ θ, (∀ j, |θ j| ≤ Real.pi) → |θ i| = Real.pi → ‖F θ‖ ≤ M) :
    ‖average r G‖ ≤ M := by
  rw [average_deriv_eq_boundary i F G hF hG hd]
  apply average_norm_le_on
  intro θ hθ
  have face (t : ℝ) (ht : |t| = Real.pi) : ‖F (Function.update θ i t)‖ ≤ M := by
    refine hb _ (fun j => ?_) (by simpa only [Function.update_self] using ht)
    by_cases hj : j = i
    · subst j
      simpa only [Function.update_self] using ht.le
    · rw [Function.update_of_ne hj]
      exact abs_le.mpr (hθ j)
  have hπ : 0 < 2 * Real.pi := mul_pos zero_lt_two Real.pi_pos
  have hn : ‖2 * (Real.pi : ℂ)‖ = 2 * Real.pi := by
    rw [show 2 * (Real.pi : ℂ) = ((2 * Real.pi : ℝ) : ℂ) by simp,
      Complex.norm_of_nonneg hπ.le]
  rw [boundary, norm_div, hn, div_le_iff₀ hπ]
  calc
    _ ≤ M + M := (norm_sub_le _ _).trans (add_le_add
      (face Real.pi (abs_of_pos Real.pi_pos))
      (face (-Real.pi) (by rw [abs_neg, abs_of_pos Real.pi_pos])))
    _ = M * 2 := (mul_two M).symm
    _ ≤ M * (2 * Real.pi) := mul_le_mul_of_nonneg_left
      (le_mul_of_one_le_right zero_le_two (one_le_two.trans Real.two_le_pi)) hM

end
end FixedRank.BoxFlux

/-! A parameter integral commutes with the compact torus average.
An estimate on the averaged derivative then controls the change of the
averaged function, retaining cancellation in the angular variables. -/
namespace FixedRank.BoxFlux
open Extraction

private theorem swap_two (a b : ℝ) (F : ℝ → ℝ → ℂ) (hF : Continuous (Function.uncurry F)) :
    mean (fun x => ∫ u in a..b, F u x) = ∫ u in a..b, mean (F u) := by
  have hu : IsCompact (Set.uIcc a b) := isCompact_uIcc
  have hx : IsCompact (Set.uIcc (-Real.pi) Real.pi) := isCompact_uIcc
  have hi : MeasureTheory.IntegrableOn (Function.uncurry F)
      (Set.uIoc a b ×ˢ Set.uIoc (-Real.pi) Real.pi) :=
    (hF.continuousOn.integrableOn_compact (hu.prod hx)).mono_set
      (Set.prod_mono Set.uIoc_subset_uIcc Set.uIoc_subset_uIcc)
  unfold mean
  rw [intervalIntegral.integral_div, MeasureTheory.intervalIntegral_intervalIntegral_swap hi]

private theorem cons_cont {X : Type*} [TopologicalSpace X] {r : ℕ}
    {f : X → ℝ} {g : X → Fin r → ℝ} (hf : Continuous f) (hg : Continuous g) :
    Continuous (fun x => (Fin.cons (f x) (g x) : Fin (r+1) → ℝ)) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun j => ?_) i
  · simpa only [Fin.cons_zero] using hf
  · simpa only [Fin.cons_succ, Function.comp_def] using (continuous_apply j).comp hg

theorem swap_interval {r : ℕ} (a b : ℝ) (F : ℝ → (Fin r → ℝ) → ℂ)
    (hF : Continuous (Function.uncurry F)) :
    average r (fun θ => ∫ u in a..b, F u θ) = ∫ u in a..b, average r (F u) := by
  induction r with
  | zero => rfl
  | succ r ih =>
    let G : ℝ → (Fin r → ℝ) → ℂ := fun u => slice (F u)
    have hG : Continuous (Function.uncurry G) := by
      have hc : Continuous (Function.uncurry
          (fun z : ℝ × (Fin r → ℝ) => fun x : ℝ => F z.1 (Fin.cons x z.2))) := by
        have hmap : Continuous (fun p : (ℝ × (Fin r → ℝ)) × ℝ =>
            (p.1.1, (Fin.cons p.2 p.1.2 : Fin (r+1) → ℝ))) :=
          (continuous_fst.comp continuous_fst).prodMk
            (cons_cont continuous_snd (continuous_snd.comp continuous_fst))
        exact hF.comp hmap
      exact (intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
        (μ := MeasureTheory.volume) hc (-Real.pi) Real.pi).div_const _
    have hs : slice (fun θ => ∫ u in a..b, F u θ) = fun θ => ∫ u in a..b, G u θ := by
      funext θ
      apply swap_two a b (fun u x => F u (Fin.cons x θ))
      have hmap : Continuous (fun p : ℝ × ℝ => (p.1, (Fin.cons p.2 θ : Fin (r+1) → ℝ))) :=
        continuous_fst.prodMk (cons_cont continuous_snd continuous_const)
      exact hF.comp hmap
    change average r (slice (fun θ => ∫ u in a..b, F u θ)) = ∫ u in a..b, average r (G u)
    rw [hs]
    exact ih G hG

theorem line {r : ℕ} {B : ℝ} (F G : ℝ → (Fin r → ℝ) → ℂ)
    (hF : Continuous (Function.uncurry F)) (hG : Continuous (Function.uncurry G))
    (hd : ∀ θ u, HasDerivAt (fun t => F t θ) (G u θ) u)
    (hb : ∀ u ∈ Set.Icc (0 : ℝ) 1, ‖average r (G u)‖ ≤ B) :
    ‖average r (F 1) - average r (F 0)‖ ≤ B := by
  have hc (u : ℝ) : Continuous (F u) :=
    hF.comp (show Continuous (fun θ : Fin r → ℝ => (u, θ)) from continuous_const.prodMk continuous_id)
  have hft : (fun θ => F 1 θ - F 0 θ) = fun θ => ∫ u in (0:ℝ)..1, G u θ := by
    funext θ
    have hu : Continuous (fun u : ℝ => G u θ) :=
      hG.comp (show Continuous (fun u : ℝ => (u, θ)) from continuous_id.prodMk continuous_const)
    exact (intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun u => F u θ)
      (f' := fun u => G u θ) (fun u _ => hd θ u) (hu.intervalIntegrable 0 1)).symm
  rw [← average_sub (hc 1) (hc 0), hft, swap_interval 0 1 G hG]
  calc
    _ ≤ B * |(1:ℝ) - 0| := by
      apply intervalIntegral.norm_integral_le_of_norm_le_const
      intro u hu
      rw [Set.uIoc_of_le zero_le_one] at hu
      exact hb u ⟨hu.1.le, hu.2⟩
    _ = B := by simp

end FixedRank.BoxFlux
