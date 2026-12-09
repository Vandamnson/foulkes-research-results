import RealBox.Estimate
import ScaleBox.Profile

namespace FixedRank.ScaleWeyl
open MeasureTheory RealBox
noncomputable section

def radius (a J : ℝ) (p : Space) := a*(p.2.2^2+(a*p.1)^2+(J*p.2.1)^2)
def radial (a J c : ℝ) (p : Space) := Real.exp (-c*radius a J p)

theorem radial_factor {a : ℝ} (ha : 0 < a) (J c : ℝ) (p : Space) :
    radial a J c p = line c (a*Real.sqrt a) p.1 *
      (line c (J*Real.sqrt a) p.2.1 * line c (Real.sqrt a) p.2.2) := by
  unfold radial radius line
  rw [← Real.exp_add,← Real.exp_add]
  apply congrArg Real.exp
  simp only [mul_pow,Real.sq_sqrt ha.le]
  ring

theorem radial_integrable {a J c : ℝ} (ha : 0 < a) (hj : 0 < J) (hc : 0 < c) :
    Integrable (radial a J c) := by
  have h := line_integrable hc (Real.sqrt_pos.mpr ha)
  have he : radial a J c = fun p : Space => line c (a*Real.sqrt a) p.1 *
      (line c (J*Real.sqrt a) p.2.1 * line c (Real.sqrt a) p.2.2) := funext (radial_factor ha J c)
  rw [he]
  exact (line_integrable hc (mul_pos ha (Real.sqrt_pos.mpr ha))).mul_prod ((line_integrable hc (mul_pos hj (Real.sqrt_pos.mpr ha))).mul_prod h)

theorem radial_integral {a J : ℝ} (ha : 0 < a) (hj : 0 < J) (c : ℝ) :
    (∫ p, radial a J c p) = constant c/(a^2*Real.sqrt a*J) := by
  have hs := Real.sqrt_pos.mpr ha
  simp_rw [radial_factor ha J c]
  rw [Measure.volume_eq_prod,integral_prod_mul (line c (a*Real.sqrt a))
    (fun p : ℝ × ℝ => line c (J*Real.sqrt a) p.1 * line c (Real.sqrt a) p.2),
    Measure.volume_eq_prod,integral_prod_mul,line_integral _ (mul_pos ha hs),line_integral _ (mul_pos hj hs),line_integral _ hs]
  unfold constant
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha.le]
  ring

end
end FixedRank.ScaleWeyl


/-! Elementary comparisons with the scaled product Gaussian. -/
namespace FixedRank.ScaleWeyl
open RealBox
noncomputable section

theorem radius_nonneg {a : ℝ} (J : ℝ) (ha : 0 ≤ a) (p : Space) : 0 ≤ radius a J p := by
  unfold radius
  positivity

theorem vertical_le {a : ℝ} (J : ℝ) (ha : 0 ≤ a) (p : Space) :
    a^3*p.1^2 ≤ radius a J p := by
  unfold radius
  rw [show a^3*p.1^2 = a*(a*p.1)^2 by ring]
  exact mul_le_mul_of_nonneg_left ((le_add_of_nonneg_left (sq_nonneg _)).trans
    (le_add_of_nonneg_right (sq_nonneg _))) ha

theorem exterior {a J : ℝ} (ha : 1 ≤ a) (hj : 1 ≤ J) {p : Space} (hp : p ∉ cube) :
    a ≤ radius a J p := by
  refine (outside_energy ha hp).trans ?_
  unfold RealBox.energy radius
  rw [mul_pow J]
  exact mul_le_mul_of_nonneg_left (add_le_add le_rfl
    (le_mul_of_one_le_left (sq_nonneg _) (one_le_pow₀ hj))) (zero_le_one.trans ha)

end
end FixedRank.ScaleWeyl
