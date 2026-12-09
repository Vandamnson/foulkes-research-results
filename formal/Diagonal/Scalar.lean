import Mathlib.Analysis.SpecialFunctions.Gaussian.FourierTransform
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! One real Gaussian factor with the same normalization as the torus average. -/
namespace FixedRank.Diagonal
open MeasureTheory
noncomputable section

def atom (t u x : ℝ) : ℂ :=
  Complex.exp (-(t : ℂ) / 2 * (x : ℂ)^2 - Complex.I * (u : ℂ) * (x : ℂ))

def mass (t : ℝ) : ℝ :=
  Real.sqrt (Real.pi / (t/2)) / (2 * Real.pi)

theorem atom_norm (t u x : ℝ) : ‖atom t u x‖ = Real.exp (-(t/2) * x^2) := by
  have he : -(t : ℂ) / 2 * (x : ℂ)^2 - Complex.I * (u : ℂ) * (x : ℂ) =
      ((-(t/2) * x^2 : ℝ) : ℂ) - Complex.I * ((u*x : ℝ) : ℂ) := by
    push_cast
    ring
  rw [atom, Complex.norm_exp, he]
  simp only [Complex.sub_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re,
    Complex.ofReal_im, zero_mul, mul_zero, sub_zero]

theorem atom_continuous (t u : ℝ) : Continuous (atom t u) := by
  unfold atom
  fun_prop

theorem mass_pos {t : ℝ} (ht : 0 < t) : 0 < mass t := by
  unfold mass
  positivity

theorem atom_integrable {t : ℝ} (ht : 0 < t) (u : ℝ) : Integrable (atom t u) := by
  have hb : 0 < ((t / 2 : ℝ) : ℂ).re := by rw [Complex.ofReal_re]; positivity
  change Integrable (fun x : ℝ => atom t u x)
  simpa only [atom, Complex.ofReal_div, Complex.ofReal_ofNat, neg_div, sub_eq_add_neg,
    neg_mul, add_zero] using integrable_cexp_quadratic hb (-(Complex.I * (u : ℂ))) 0

theorem atom_integral {t : ℝ} (ht : 0 < t) (u : ℝ) :
    (∫ x : ℝ, atom t u x) / (2 * (Real.pi : ℂ)) =
      (mass t : ℂ) * (Real.exp (-(u^2) / (2*t)) : ℂ) := by
  have hb : 0 < ((t / 2 : ℝ) : ℂ).re := by rw [Complex.ofReal_re]; positivity
  have hf : atom t u = fun x : ℝ =>
      Complex.exp (Complex.I * (-(u : ℂ)) * (x : ℂ)) *
        Complex.exp (-((t / 2 : ℝ) : ℂ) * (x : ℂ)^2) := by
    funext x
    rw [atom, ← Complex.exp_add, Complex.ofReal_div, Complex.ofReal_ofNat]
    congr 1
    ring
  have hroot : ((Real.pi : ℂ) / ((t / 2 : ℝ) : ℂ)) ^ (1 / 2 : ℂ) =
      (Real.sqrt (Real.pi / (t / 2)) : ℂ) := by
    rw [Real.sqrt_eq_rpow, Complex.ofReal_cpow (by positivity)]
    simp only [Complex.ofReal_div, Complex.ofReal_one, Complex.ofReal_ofNat]
  have hden : 4 * ((t / 2 : ℝ) : ℂ) = 2 * (t : ℂ) := by
    push_cast
    ring
  rw [hf, fourierIntegral_gaussian hb, hroot, neg_sq, hden]
  unfold mass
  simp only [Complex.ofReal_div, Complex.ofReal_mul, Complex.ofReal_ofNat,
    Complex.ofReal_exp, Complex.ofReal_neg, Complex.ofReal_pow]
  ring

end
end FixedRank.Diagonal
