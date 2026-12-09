import EdgeNormal.Joint
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

noncomputable section

namespace FixedRank.EdgeWall
open Conditioned

/-- `sin x` written through `exp (I * x)` and its inverse, derived from `exp_mul_I`. -/
lemma sin_eq (x : ℂ) :
    Complex.sin x =
      ((Complex.exp (Complex.I * x))⁻¹ - Complex.exp (Complex.I * x)) * Complex.I / 2 := by
  have h1 : Complex.exp (Complex.I * x) = Complex.cos x + Complex.sin x * Complex.I := by
    rw [mul_comm Complex.I x, Complex.exp_mul_I]
  have h2 : (Complex.exp (Complex.I * x))⁻¹ = Complex.cos x - Complex.sin x * Complex.I := by
    rw [← Complex.exp_neg, show -(Complex.I * x) = (-x) * Complex.I by ring,
      Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg]
    ring
  rw [h2, h1]
  linear_combination (Complex.sin x) * Complex.I_mul_I

theorem wave_identity (L t : ℝ) :
    wave ((L - 1) * t / 2) * (1 - wave t) * ((1 - wave (-L * t)) / 2)
      = ((2 * Real.sin (t / 2) * Real.sin (L * t / 2) : ℝ) : ℂ) := by
  have h1 : wave t = Complex.exp (Complex.I * ((t : ℂ) / 2))
      * Complex.exp (Complex.I * ((t : ℂ) / 2)) := by
    rw [wave, ← Complex.exp_add]
    congr 1
    ring
  have h2 : wave (-L * t) = (Complex.exp (Complex.I * ((L : ℂ) * t / 2)))⁻¹
      * (Complex.exp (Complex.I * ((L : ℂ) * t / 2)))⁻¹ := by
    rw [wave, ← Complex.exp_neg, ← Complex.exp_add]
    congr 1
    push_cast
    ring
  have h3 : wave ((L - 1) * t / 2) = Complex.exp (Complex.I * ((L : ℂ) * t / 2))
      * (Complex.exp (Complex.I * ((t : ℂ) / 2)))⁻¹ := by
    rw [wave, ← Complex.exp_neg, ← Complex.exp_add]
    congr 1
    push_cast
    ring
  have hR : ((2 * Real.sin (t / 2) * Real.sin (L * t / 2) : ℝ) : ℂ)
      = 2 * Complex.sin ((t : ℂ) / 2) * Complex.sin ((L : ℂ) * t / 2) := by
    push_cast
    ring
  rw [h1, h2, h3, hR, sin_eq, sin_eq]
  set u := Complex.exp (Complex.I * ((t : ℂ) / 2)) with hu_def
  set v := Complex.exp (Complex.I * ((L : ℂ) * t / 2)) with hv_def
  have hu : u ≠ 0 := Complex.exp_ne_zero _
  have hv : v ≠ 0 := Complex.exp_ne_zero _
  field_simp
  ring_nf
  simp [Complex.I_sq]
  ring

theorem sin_pair_bound (L t : ℝ) (hL : 0 ≤ L) :
    |2 * Real.sin (t / 2) * Real.sin (L * t / 2)| ≤ L * t ^ 2 / 2 := by
  have h1 := (Real.abs_sin_le_abs (x := t / 2))
  have h2 := (Real.abs_sin_le_abs (x := L * t / 2))
  rw [abs_mul, abs_mul, abs_two]
  calc 2 * |Real.sin (t / 2)| * |Real.sin (L * t / 2)|
      ≤ 2 * |t / 2| * |L * t / 2| := by gcongr
    _ = L * t ^ 2 / 2 := by
      rw [abs_div, abs_div, abs_mul, abs_of_nonneg hL, abs_two]
      linear_combination (L / 2) * sq_abs t

end FixedRank.EdgeWall

end
