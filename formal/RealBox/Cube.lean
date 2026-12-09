import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! Compare the integral on real space with its restriction to the
principal cube using a separate bound on the complement. -/
namespace FixedRank.RealBox
open MeasureTheory Set
noncomputable section

abbrev Space := ℝ × ℝ × ℝ
def band := Ioc (-Real.pi) Real.pi
def cube : Set Space := band ×ˢ band ×ˢ band

theorem cube_measurable : MeasurableSet cube :=
  measurableSet_Ioc.prod (measurableSet_Ioc.prod measurableSet_Ioc)

theorem full {F : Space → ℝ} (hF : Integrable F) :
    (∫ p, F p) = ∫ y : ℝ, ∫ w : ℝ, ∫ u : ℝ, F (y,w,u) := by
  change Integrable F (volume.prod volume) at hF
  rw [Measure.volume_eq_prod,integral_prod _ hF]
  refine integral_congr_ae ?_
  filter_upwards [hF.prod_right_ae] with y hy
  rw [Measure.volume_eq_prod,integral_prod _ hy]

theorem inside {F : Space → ℝ} (hF : Integrable F) :
    (∫ p in cube, F p) = ∫ y in -Real.pi..Real.pi, ∫ w in -Real.pi..Real.pi,
      ∫ u in -Real.pi..Real.pi, F (y,w,u) := by
  have h : -Real.pi ≤ Real.pi := neg_le_self Real.pi_pos.le
  simp_rw [intervalIntegral.integral_of_le h]
  change Integrable F (volume.prod volume) at hF
  unfold cube band
  rw [Measure.volume_eq_prod,setIntegral_prod _ hF.integrableOn]
  refine integral_congr_ae ?_
  filter_upwards [ae_restrict_of_ae hF.prod_right_ae] with y hy
  change Integrable (fun p : ℝ × ℝ => F (y,p)) (volume.prod volume) at hy
  rw [Measure.volume_eq_prod,setIntegral_prod _ hy.integrableOn]

theorem outside {F G : Space → ℝ} (hF : Integrable F) (hG : Integrable G)
    (hp : ∀ p, 0 ≤ G p) (hb : ∀ p ∉ cube, |F p| ≤ G p) :
    |(∫ y : ℝ, ∫ w : ℝ, ∫ u : ℝ, F (y,w,u)) -
    (∫ y in -Real.pi..Real.pi, ∫ w in -Real.pi..Real.pi,
      ∫ u in -Real.pi..Real.pi, F (y,w,u))| ≤ ∫ p, G p := by
  rw [← full hF,← inside hF,← integral_add_compl cube_measurable hF,add_sub_cancel_left]
  calc
    _ ≤ ∫ p in cubeᶜ, |F p| := by
      simpa only [Real.norm_eq_abs] using
        norm_integral_le_integral_norm (μ := volume.restrict cubeᶜ) F
    _ ≤ ∫ p in cubeᶜ, G p :=
      setIntegral_mono_on hF.abs.integrableOn hG.integrableOn cube_measurable.compl hb
    _ ≤ ∫ p, G p := setIntegral_le_integral hG (Filter.Eventually.of_forall hp)

end
end FixedRank.RealBox
