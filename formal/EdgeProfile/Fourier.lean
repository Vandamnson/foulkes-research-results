import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform

/-! Real cosine transform with a normalization at frequency zero. -/
namespace FixedRank.EdgeProfile
open MeasureTheory

theorem cos_integrable {b : ℝ} (hb : 0 < b) (c : ℝ) :
    Integrable (fun x : ℝ => Real.cos (c*x) * Real.exp (-b*x^2)) := by
  refine (integrable_exp_neg_mul_sq hb).mono
    (Continuous.aestronglyMeasurable (by fun_prop)) (ae_of_all _ fun x => ?_)
  rw [norm_mul]
  exact mul_le_of_le_one_left (norm_nonneg _) (by rw [Real.norm_eq_abs]; exact Real.abs_cos_le_one _)

theorem cos_transform {b : ℝ} (hb : 0 < b) (c : ℝ) :
    (∫ x : ℝ, Real.cos (c*x) * Real.exp (-b*x^2)) =
    Real.sqrt (Real.pi/b) * Real.exp (-c^2/(4*b)) := by
  have hb' : 0 < (b:ℂ).re := hb
  have h0 := fourierIntegral_gaussian hb' 0
  simp only [mul_zero,zero_mul,Complex.exp_zero,one_mul,zero_pow (by decide : 2 ≠ 0),
    neg_zero,zero_div,mul_one] at h0
  have hreal (x : ℝ) : Complex.exp (-(b:ℂ)*x^2) = (Real.exp (-b*x^2) : ℂ) := by
    rw [Complex.ofReal_exp]
    push_cast
    rfl
  simp_rw [hreal] at h0
  rw [integral_complex_ofReal,integral_gaussian] at h0
  have ht := fourierIntegral_gaussian hb' c
  rw [← h0,show -(c:ℂ)^2/(4*b) = ((-c^2/(4*b):ℝ):ℂ) by push_cast; rfl,
    ← Complex.ofReal_exp,← Complex.ofReal_mul] at ht
  let F := fun x : ℝ => Complex.exp (Complex.I * (c:ℂ) * x) * Complex.exp (-(b:ℂ)*x^2)
  have hi : Integrable F := by
    refine (integrable_exp_neg_mul_sq hb).mono' ?_ (ae_of_all _ fun x => ?_)
    · unfold F
      exact Continuous.aestronglyMeasurable (by fun_prop)
    · unfold F
      rw [norm_mul,mul_assoc,← Complex.ofReal_mul,Complex.norm_exp_I_mul_ofReal,one_mul,
        hreal,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (Real.exp_pos _)]
  have hre (x : ℝ) : RCLike.re (F x) = Real.cos (c*x) * Real.exp (-b*x^2) := by
    change (F x).re = _
    unfold F
    rw [hreal,Complex.mul_re,Complex.ofReal_im,mul_zero,sub_zero,Complex.ofReal_re,
      mul_assoc,← Complex.ofReal_mul,Complex.exp_re]
    simp
  simp_rw [← hre]
  rw [integral_re hi]
  change (∫ x : ℝ, Complex.exp (Complex.I * (c:ℂ) * x) * Complex.exp (-(b:ℂ)*x^2)).re = _
  rw [ht,Complex.ofReal_re]


theorem sine_transform {b : ℝ} (hb : 0 < b) (L : ℝ) :
    (∫ x : ℝ, 2 * Real.sin (x/2) * Real.sin (L*x/2) * Real.exp (-b*x^2)) =
      Real.sqrt (Real.pi/b) * Real.exp (-(L+1)^2/(16*b)) * (Real.exp (L/(4*b))-1) := by
  have he (x : ℝ) : 2 * Real.sin (x/2) * Real.sin (L*x/2) * Real.exp (-b*x^2) =
      Real.cos (((L-1)/2)*x) * Real.exp (-b*x^2) -
      Real.cos (((L+1)/2)*x) * Real.exp (-b*x^2) := by
    rw [show (L-1)/2*x = L*x/2-x/2 by ring,show (L+1)/2*x = L*x/2+x/2 by ring,
      Real.cos_sub,Real.cos_add]
    ring
  simp_rw [he]
  rw [integral_sub (cos_integrable hb _) (cos_integrable hb _),
    cos_transform hb, cos_transform hb,
    show -((L-1)/2)^2/(4*b) = -(L+1)^2/(16*b)+L/(4*b) by field_simp; ring,
    show -((L+1)/2)^2/(4*b) = -(L+1)^2/(16*b) by ring, Real.exp_add]
  ring

theorem sine_lower {b : ℝ} (hb : 0 < b) (L : ℝ) :
    Real.sqrt (Real.pi/b) * Real.exp (-(L+1)^2/(16*b)) * (L/(4*b)) ≤
      ∫ x : ℝ, 2 * Real.sin (x/2) * Real.sin (L*x/2) * Real.exp (-b*x^2) := by
  rw [sine_transform hb]
  exact mul_le_mul_of_nonneg_left (le_sub_iff_add_le.mpr (Real.add_one_le_exp _)) (by positivity)

theorem sine_pos {b L : ℝ} (hb : 0 < b) (hL : 0 < L) :
    0 < ∫ x : ℝ, 2 * Real.sin (x/2) * Real.sin (L*x/2) * Real.exp (-b*x^2) :=
  lt_of_lt_of_le (by positivity) (sine_lower hb L)

end FixedRank.EdgeProfile
