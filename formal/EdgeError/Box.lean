import EdgeError.Average
import EdgeProfile.Main

/-! Express the Gaussian part of the torus average as an ordinary box
integral in the order used by the real-space calculation. -/
namespace FixedRank.EdgeError
open MeasureTheory EdgeNormal EdgeTransfer Extraction CompactEdge
noncomputable section

def density (a : ℕ) (z t L y w u : ℝ) :=
  2 * Real.sin (y/2) * Real.sin (L*y/2) * Real.exp (-quad a z 1 t u y w/2)

def box (a : ℕ) (z t L : ℝ) :=
  ∫ y in -Real.pi..Real.pi, ∫ w in -Real.pi..Real.pi,
    ∫ u in -Real.pi..Real.pi, density a z t L y w u

theorem continuous_density (a : ℕ) (z t L : ℝ) :
    Continuous (Function.uncurry (fun p : ℝ × ℝ => fun u : ℝ => density a z t L p.1 p.2 u)) := by
  unfold Function.uncurry density quad tri angle
  fun_prop

theorem swap_box (a : ℕ) (z t L : ℝ) :
    (∫ w in -Real.pi..Real.pi, ∫ y in -Real.pi..Real.pi,
      ∫ u in -Real.pi..Real.pi, density a z t L y w u) = box a z t L := by
  let F := fun y w => ∫ u in -Real.pi..Real.pi, density a z t L y w u
  have hF : Continuous (Function.uncurry F) :=
    intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
      (μ := volume) (continuous_density a z t L) (-Real.pi) Real.pi
  have hx : IsCompact (Set.uIcc (-Real.pi) Real.pi) := isCompact_uIcc
  have hi : IntegrableOn (Function.uncurry F)
      (Set.uIoc (-Real.pi) Real.pi ×ˢ Set.uIoc (-Real.pi) Real.pi) :=
    (hF.continuousOn.integrableOn_compact (hx.prod hx)).mono_set
      (Set.prod_mono Set.uIoc_subset_uIcc Set.uIoc_subset_uIcc)
  exact (intervalIntegral_intervalIntegral_swap hi).symm

theorem proxy_re (a : ℕ) (z t L : ℝ) :
    (average 3 (proxy a z t L)).re = box a z t L * (1-t)^2 / (2*Real.pi)^3 := by
  change (mean (fun w => mean (fun y => mean (fun u =>
    (leading a z t L u y w : ℂ))))).re = _
  have he (u y w : ℝ) : leading a z t L u y w = density a z t L y w u * (1-t)^2 := by
    unfold leading density
    ring
  unfold mean
  simp_rw [he,intervalIntegral.integral_div,intervalIntegral.integral_ofReal,
    intervalIntegral.integral_mul_const,swap_box]
  have hr : (((box a z t L * (1-t)^2 / (2*Real.pi)^3 : ℝ):ℂ)) =
      ((box a z t L * (1-t)^2:ℝ):ℂ) / (2*Real.pi) / (2*Real.pi) / (2*Real.pi) := by
    push_cast
    ring
  rw [← hr,Complex.ofReal_re]

end
end FixedRank.EdgeError
