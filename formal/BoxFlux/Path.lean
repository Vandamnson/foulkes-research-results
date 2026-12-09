import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Complex.RealDeriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Interpolate between a Gaussian and one of its Fourier modes.
The real offset keeps the modulus bounded by the Gaussian throughout
the path. -/
namespace FixedRank.BoxFlux
open Finset
noncomputable section
variable {r : ℕ}

def path (E K : (Fin r → ℝ) → ℝ) (κ u : ℝ) (θ : Fin r → ℝ) : ℂ :=
  Complex.exp (((-E θ + (u^2-1)*κ/2 : ℝ) : ℂ) + Complex.I * ((u * K θ:ℝ):ℂ))

def timeDeriv (E K : (Fin r → ℝ) → ℝ) (κ u : ℝ) (θ : Fin r → ℝ) : ℂ :=
  path E K κ u θ * (↑(u*κ) + Complex.I * ↑(K θ))

def spaceDeriv (E K : (Fin r → ℝ) → ℝ) (D : Fin r → (Fin r → ℝ) → ℝ)
    (k : Fin r → ℝ) (κ u : ℝ) (i : Fin r) (θ : Fin r → ℝ) : ℂ :=
  path E K κ u θ * (-↑(D i θ) + Complex.I * ↑(u * k i))

theorem time_deriv (E K : (Fin r → ℝ) → ℝ) (κ : ℝ) (θ : Fin r → ℝ) (u : ℝ) :
    HasDerivAt (fun t => path E K κ t θ) (timeDeriv E K κ u θ) u := by
  have h : HasDerivAt (fun t : ℝ => -E θ + (t^2-1)*κ/2) (u*κ) u := by
    have ht := (((((hasDerivAt_id' u).pow 2).sub_const 1).mul_const κ).div_const 2).const_add (-E θ)
    refine ht.congr_deriv ?_
    norm_num
    ring
  have hk : HasDerivAt (fun t : ℝ => t * K θ) (K θ) u := hasDerivAt_mul_const _
  exact (h.ofReal_comp.add (hk.ofReal_comp.const_mul Complex.I)).cexp

theorem space_deriv (E K : (Fin r → ℝ) → ℝ) (D : Fin r → (Fin r → ℝ) → ℝ)
    (k : Fin r → ℝ) (κ u : ℝ) (i : Fin r) (θ : Fin r → ℝ) (t : ℝ)
    (he : HasDerivAt (fun v => E (Function.update θ i v)) (D i (Function.update θ i t)) t)
    (hk : HasDerivAt (fun v => K (Function.update θ i v)) (k i) t) :
    HasDerivAt (fun v => path E K κ u (Function.update θ i v))
      (spaceDeriv E K D k κ u i (Function.update θ i t)) t := by
  have hh := (he.neg.add_const ((u^2-1)*κ/2)).ofReal_comp
  have h := (hh.add ((hk.const_mul u).ofReal_comp.const_mul Complex.I)).cexp
  refine h.congr_deriv ?_
  simp only [spaceDeriv, path, Complex.ofReal_neg]
  rfl

theorem path_norm (E K : (Fin r → ℝ) → ℝ) {κ u : ℝ} (hκ : 0 ≤ κ)
    (hu : u ∈ Set.Icc (0:ℝ) 1) (θ : Fin r → ℝ) :
    ‖path E K κ u θ‖ ≤ Real.exp (-E θ) := by
  rw [path, Complex.norm_exp, Complex.add_re, Complex.ofReal_re, Complex.mul_re,
    Complex.I_re, Complex.I_im, Complex.ofReal_im, zero_mul, one_mul, sub_self, add_zero]
  exact Real.exp_le_exp.mpr (add_le_of_nonpos_right
    (div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg
      (sub_nonpos.mpr (pow_le_one₀ hu.1 hu.2)) hκ) zero_le_two))

theorem flux_identity (E K : (Fin r → ℝ) → ℝ) (D : Fin r → (Fin r → ℝ) → ℝ)
    (k h : Fin r → ℝ) (κ u : ℝ) (θ : Fin r → ℝ)
    (hk : ∑ i, h i * k i = κ) (hd : ∑ i, h i * D i θ = K θ) :
    timeDeriv E K κ u θ =
      ∑ i, (-Complex.I * (h i:ℂ)) * spaceDeriv E K D k κ u i θ := by
  have he (i : Fin r) : (-Complex.I * (h i:ℂ)) * spaceDeriv E K D k κ u i θ =
      path E K κ u θ * ((u:ℂ) * ↑(h i * k i) + Complex.I * ↑(h i * D i θ)) := by
    unfold spaceDeriv
    push_cast
    linear_combination -path E K κ u θ * (h i:ℂ) * (u:ℂ) * (k i:ℂ) * Complex.I_sq
  simp_rw [he]
  rw [← mul_sum, sum_add_distrib, ← mul_sum, ← mul_sum, ← Complex.ofReal_sum,
    ← Complex.ofReal_sum, hk, hd, timeDeriv, Complex.ofReal_mul]

end
end FixedRank.BoxFlux
