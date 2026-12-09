import TiltMean.Minimum
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

namespace FixedRank.TiltMean

open FixedRank.Saddle

noncomputable section

variable {K : Type*} [Fintype K] {n : ℕ}

/-- Stationarity (balance) equations at a local minimum of the tilted potential. -/
theorem balance (c : K → Fin n → ℝ) (w t : Fin n → ℝ) (hmin : IsLocalMin (potential c w) t)
    (i : Fin n) :
    (∑ k, c k i * Real.exp (-cost c t k)) = w i * ∑ k, Real.exp (-cost c t k) := by
  have hcost : ∀ (s : ℝ) (k : K),
      cost c (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) k = cost c t k + s * c k i :=
    fun s k => sum_mul_add_smul_single (c k) t i s
  have hg0 : t + (0 : ℝ) • (Pi.single i (1 : ℝ) : Fin n → ℝ) = t := by simp
  have hmin' : IsLocalMin (potential c w)
      (t + (0 : ℝ) • (Pi.single i (1 : ℝ) : Fin n → ℝ)) := by
    rw [hg0]
    exact hmin
  have hloc : IsLocalMin
      (fun s : ℝ => potential c w (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ))) 0 :=
    hmin'.comp_continuous (g := fun s : ℝ => t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ))
      (b := 0) (by fun_prop)
  have hF : (fun s : ℝ => potential c w (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ))) =
      fun s => ∑ k, Real.exp (((∑ j, w j * t j) + s * w i) - (cost c t k + s * c k i)) := by
    funext s
    show ∑ k, Real.exp ((∑ j, w j * (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) j)
        - cost c (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) k) = _
    rw [sum_mul_add_smul_single w t i s]
    simp only [hcost]
  rw [hF] at hloc
  have hd : ∀ k : K, HasDerivAt
      (fun s : ℝ => Real.exp (((∑ j, w j * t j) + s * w i) - (cost c t k + s * c k i)))
      (Real.exp (∑ j, w j * t j) * Real.exp (-cost c t k) * (w i - c k i)) 0 := by
    intro k
    have h1 : HasDerivAt
        (fun s : ℝ => ((∑ j, w j * t j) + s * w i) - (cost c t k + s * c k i))
        (w i - c k i) 0 :=
      ((hasDerivAt_mul_const (w i)).const_add (∑ j, w j * t j)).sub
        ((hasDerivAt_mul_const (c k i)).const_add (cost c t k))
    refine h1.exp.congr_deriv ?_
    simp only [zero_mul, add_zero]
    rw [Real.exp_sub, Real.exp_neg]
    ring
  have hsum : HasDerivAt
      (fun s : ℝ => ∑ k, Real.exp (((∑ j, w j * t j) + s * w i) - (cost c t k + s * c k i)))
      (∑ k, Real.exp (∑ j, w j * t j) * Real.exp (-cost c t k) * (w i - c k i)) 0 :=
    HasDerivAt.fun_sum fun k _ => hd k
  have h0 := hloc.hasDerivAt_eq_zero hsum
  have h2 : ∑ k, Real.exp (∑ j, w j * t j) * Real.exp (-cost c t k) * (w i - c k i) =
      Real.exp (∑ j, w j * t j) *
        (w i * ∑ k, Real.exp (-cost c t k) - ∑ k, c k i * Real.exp (-cost c t k)) := by
    rw [mul_sub, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun k _ => by ring
  rw [h2] at h0
  rcases mul_eq_zero.mp h0 with h | h
  · exact absurd h (Real.exp_pos _).ne'
  · linarith

end

end FixedRank.TiltMean

