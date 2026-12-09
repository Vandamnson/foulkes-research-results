import EdgeProfile.Marginal
import EdgeProfile.Fourier

/-! Integrate the exact signed pair against the full three-variable
Gaussian in the original coordinates, with the row contrast integrated last. -/
namespace FixedRank.EdgeProfile
open MeasureTheory EdgeNormal
noncomputable section

def mass (a : ℕ) (z t : ℝ) :=
  ∫ v : ℝ, ∫ u : ℝ, Real.exp (-quad a z 1 t u 0 v/2)

def model (a : ℕ) (z t L : ℝ) :=
  ∫ y : ℝ, ∫ w : ℝ, ∫ α : ℝ,
    2 * Real.sin (y/2) * Real.sin (L*y/2) * Real.exp (-quad a z 1 t α y w/2)

theorem slice (a : ℕ) (z t y : ℝ) :
    (∫ w : ℝ, ∫ α : ℝ, Real.exp (-quad a z 1 t α y w/2)) =
      mass a z t * Real.exp (-(contrast a z t/2)*y^2) := by
  rw [← integral_add_right_eq_self
    (fun w : ℝ => ∫ α : ℝ, Real.exp (-quad a z 1 t α y w/2)) (y/2)]
  have he (v : ℝ) : (∫ α : ℝ, Real.exp (-quad a z 1 t α y (v+y/2)/2)) =
      (∫ u : ℝ, Real.exp (-quad a z 1 t u 0 v/2)) *
        Real.exp (-(contrast a z t/2)*y^2) := by
    rw [← integral_add_right_eq_self
      (fun α : ℝ => Real.exp (-quad a z 1 t α y (v+y/2)/2)) (-(a*y/2))]
    simp_rw [← sub_eq_add_neg,split_exp]
    rw [integral_mul_const]
  simp_rw [he]
  rw [integral_mul_const,mass]

theorem model_eq (a : ℕ) (z t L : ℝ) :
    model a z t L = mass a z t *
      ∫ y : ℝ, 2 * Real.sin (y/2) * Real.sin (L*y/2) * Real.exp (-(contrast a z t/2)*y^2) := by
  unfold model
  simp_rw [integral_const_mul, slice]
  rw [← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun y => ?_)
  ring

theorem model_lower {a : ℕ} (ha : 2 ≤ a) {z t ε : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) (L : ℝ) :
    let b := contrast a z t / 2
    mass a z t * (Real.sqrt (Real.pi/b) * Real.exp (-(L+1)^2/(16*b)) * (L/(4*b))) ≤
      model a z t L := by
  have ha' : 0 < a := by omega
  have hh : 0 < contrast a z t :=
    lt_of_lt_of_le (by positivity) (contrast_lower ha hz hz1 ht ht1 hε hzt)
  rw [model_eq]
  exact mul_le_mul_of_nonneg_left (sine_lower (half_pos hh) L)
    (plane_pos ha hz hz1 ht ht1 hε hzt).le

theorem model_pos {a : ℕ} (ha : 2 ≤ a) {z t ε L : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) (hL : 0 < L) : 0 < model a z t L := by
  have ha' : 0 < a := by omega
  have hh : 0 < contrast a z t :=
    lt_of_lt_of_le (by positivity) (contrast_lower ha hz hz1 ht ht1 hε hzt)
  rw [model_eq]
  exact mul_pos (plane_pos ha hz hz1 ht ht1 hε hzt) (sine_pos (half_pos hh) hL)

end
end FixedRank.EdgeProfile
