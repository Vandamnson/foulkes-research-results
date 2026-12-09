import Extraction.AverageBounds
import Mathlib.MeasureTheory.Integral.Prod

/-! On a compact box, the normalized one-dimensional average can
be moved through the iterated average in all the other variables. -/
namespace FixedRank.Diagonal
open Extraction

private theorem swap_two (F : ℝ → ℝ → ℂ) (hF : Continuous (Function.uncurry F)) :
    mean (fun x => mean (fun t => F t x)) = mean (fun t => mean (F t)) := by
  have hk : IsCompact (Set.uIcc (-Real.pi) Real.pi) := isCompact_uIcc
  have hi : MeasureTheory.IntegrableOn (Function.uncurry F)
      (Set.uIoc (-Real.pi) Real.pi ×ˢ Set.uIoc (-Real.pi) Real.pi) :=
    (hF.continuousOn.integrableOn_compact (hk.prod hk)).mono_set
      (Set.prod_mono Set.uIoc_subset_uIcc Set.uIoc_subset_uIcc)
  unfold mean
  rw [intervalIntegral.integral_div, intervalIntegral.integral_div,
    MeasureTheory.intervalIntegral_intervalIntegral_swap hi]

private theorem cons_cont {X : Type*} [TopologicalSpace X] {r : ℕ}
    {f : X → ℝ} {g : X → Fin r → ℝ} (hf : Continuous f) (hg : Continuous g) :
    Continuous (fun x => (Fin.cons (f x) (g x) : Fin (r+1) → ℝ)) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun j => ?_) i
  · simpa only [Fin.cons_zero] using hf
  · simpa only [Fin.cons_succ, Function.comp_def] using (continuous_apply j).comp hg

theorem swap_mean {r : ℕ} (F : ℝ → (Fin r → ℝ) → ℂ) (hF : Continuous (Function.uncurry F)) :
    average r (fun θ => mean (fun t => F t θ)) = mean (fun t => average r (F t)) := by
  induction r with
  | zero => rfl
  | succ r ih =>
    let G : ℝ → (Fin r → ℝ) → ℂ := fun t => slice (F t)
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
    have hs : slice (fun θ => mean (fun t => F t θ)) = fun θ => mean (fun t => G t θ) := by
      funext θ
      apply swap_two (fun t x => F t (Fin.cons x θ))
      have hmap : Continuous (fun p : ℝ × ℝ => (p.1, (Fin.cons p.2 θ : Fin (r+1) → ℝ))) :=
        continuous_fst.prodMk (cons_cont continuous_snd continuous_const)
      exact hF.comp hmap
    change average r (slice (fun θ => mean (fun t => F t θ))) =
      mean (fun t => average r (G t))
    rw [hs]
    exact ih G hG

end FixedRank.Diagonal
