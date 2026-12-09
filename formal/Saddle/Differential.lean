import Saddle.Minimum
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.LinearCombination

namespace FixedRank.Saddle

/-- A linear form evaluated along the coordinate line `t + s • e_i` is affine in `s`. -/
lemma sum_mul_add_smul_single {n : ℕ} (a t : Fin n → ℝ) (i : Fin n) (s : ℝ) :
    ∑ j, a j * (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) j = (∑ j, a j * t j) + s * a i := by
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, mul_add, Finset.sum_add_distrib]
  congr 1
  rw [Finset.sum_eq_single i]
  · rw [Pi.single_eq_same]
    ring
  · intro j _ hj
    rw [Pi.single_eq_of_ne hj]
    ring
  · intro h
    exact (h (Finset.mem_univ i)).elim

/-- The barrier along an affine line with positive intercept has the expected derivative at `0`. -/
lemma hasDerivAt_barrier_slice {a : ℝ} (ha : 0 < a) (b : ℝ) :
    HasDerivAt (fun s : ℝ => barrier (a + s * b)) (-(b / (Real.exp a - 1))) 0 := by
  have hf : HasDerivAt (fun s : ℝ => a + s * b) b 0 := (hasDerivAt_mul_const b).const_add a
  have hE : 1 < Real.exp a := Real.one_lt_exp_iff.mpr ha
  have hx : Real.exp (-a) < 1 := Real.exp_lt_one_iff.mpr (neg_neg_of_pos ha)
  have hprod : Real.exp (-a) * Real.exp a = 1 := by
    rw [← Real.exp_add]
    simp
  have hne : 1 - Real.exp (-(a + 0 * b)) ≠ 0 := by
    rw [zero_mul, add_zero]
    exact sub_ne_zero.mpr hx.ne'
  have h := HasDerivAt.neg (HasDerivAt.log ((hf.neg.exp).const_sub 1) hne)
  have h' : HasDerivAt (fun s : ℝ => barrier (a + s * b))
      (-(-(Real.exp (-(a + 0*b)) * -b) / (1 - Real.exp (-(a + 0*b))))) 0 := h
  refine h'.congr_deriv ?_
  symm
  simp only [zero_mul, add_zero]
  rw [neg_inj, div_eq_div_iff (sub_pos.mpr hE).ne' (sub_ne_zero.mpr hx.ne')]
  linear_combination (-b) * hprod

/-- Stationarity (mean) equations at a local minimum of the grand-canonical energy. -/
theorem mean_equations {K : Type*} [Fintype K] {n : ℕ} (c : K → Fin n → ℝ)
    (w t : Fin n → ℝ) (hmin : IsLocalMin (energy c w) t) (hpos : ∀ k, 0 < cost c t k) :
    ∀ i, ∑ k, c k i / (Real.exp (cost c t k) - 1) = w i := by
  intro i
  have hcost : ∀ (s : ℝ) (k : K),
      cost c (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) k = cost c t k + s * c k i :=
    fun s k => sum_mul_add_smul_single (c k) t i s
  have hg0 : t + (0 : ℝ) • (Pi.single i (1 : ℝ) : Fin n → ℝ) = t := by simp
  have hmin' : IsLocalMin (energy c w) (t + (0 : ℝ) • (Pi.single i (1 : ℝ) : Fin n → ℝ)) := by
    rw [hg0]
    exact hmin
  have hloc : IsLocalMin (fun s : ℝ => energy c w (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ))) 0 :=
    hmin'.comp_continuous (g := fun s : ℝ => t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) (b := 0)
      (by fun_prop)
  have hF : (fun s : ℝ => energy c w (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ))) =
      fun s => ((∑ j, w j * t j) + s * w i) + ∑ k, barrier (cost c t k + s * c k i) := by
    funext s
    show (∑ j, w j * (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) j)
        + ∑ k, barrier (cost c (t + s • (Pi.single i (1 : ℝ) : Fin n → ℝ)) k) = _
    rw [sum_mul_add_smul_single w t i s]
    simp only [hcost]
  rw [hF] at hloc
  have hlin : HasDerivAt (fun s : ℝ => (∑ j, w j * t j) + s * w i) (w i) 0 :=
    (hasDerivAt_mul_const (w i)).const_add _
  have hsum : HasDerivAt (fun s : ℝ => ∑ k, barrier (cost c t k + s * c k i))
      (∑ k, -(c k i / (Real.exp (cost c t k) - 1))) 0 :=
    HasDerivAt.fun_sum fun k _ => hasDerivAt_barrier_slice (hpos k) (c k i)
  have h0 := hloc.hasDerivAt_eq_zero (hlin.add hsum)
  rw [Finset.sum_neg_distrib] at h0
  linarith

end FixedRank.Saddle

