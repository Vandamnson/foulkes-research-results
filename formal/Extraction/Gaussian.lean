import Extraction.RealDenom
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Ring

/-! The alternating sum of shifted Gaussian values has an exact product
formula. This identifies the size of cancellations in a Gaussian model. -/

namespace FixedRank.Extraction

open Finset

variable {n : ℕ}

/-- The product Gaussian density evaluated at the Weyl shift by `σ`. -/
noncomputable def gaussShift (l : Fin n → ℝ) (μ t : ℝ) (σ : Equiv.Perm (Fin n)) : ℝ :=
  Real.exp (-(∑ i : Fin n, (l i - (i.val : ℝ) + ((σ i).val : ℝ) - μ) ^ 2) / (2 * t))

/-- The exponential variables `z i = exp ((l i - i - μ) / t)`. -/
noncomputable def weylZ (l : Fin n → ℝ) (μ t : ℝ) (i : Fin n) : ℝ :=
  Real.exp ((l i - (i.val : ℝ) - μ) / t)

theorem weylZ_ne_zero (l : Fin n → ℝ) (μ t : ℝ) (i : Fin n) : weylZ l μ t i ≠ 0 := by
  unfold weylZ
  exact Real.exp_ne_zero _

/-- A product of natural powers of exponentials is the exponential of a sum. -/
private theorem prod_exp_pow (a : Fin n → ℝ) (k : Fin n → ℕ) :
    ∏ i : Fin n, Real.exp (a i) ^ k i = Real.exp (∑ i : Fin n, (k i : ℝ) * a i) := by
  rw [Real.exp_sum]
  refine prod_congr rfl fun i _ => ?_
  rw [Real.exp_nat_mul]

/-- Expansion of the Gaussian exponent: the `σ`-dependence is linear. -/
private theorem exponent_eq (l : Fin n → ℝ) (μ t : ℝ) (σ : Equiv.Perm (Fin n)) :
    -(∑ i : Fin n, (l i - (i.val : ℝ) + ((σ i).val : ℝ) - μ) ^ 2) / (2 * t) =
      -((∑ i : Fin n, (l i - (i.val : ℝ) - μ) ^ 2) + (∑ i : Fin n, (i.val : ℝ) ^ 2)) /
          (2 * t) -
        ∑ i : Fin n, ((σ i).val : ℝ) * ((l i - (i.val : ℝ) - μ) / t) := by
  have hsq : (∑ i : Fin n, ((σ i).val : ℝ) ^ 2) = ∑ i : Fin n, (i.val : ℝ) ^ 2 :=
    Equiv.sum_comp σ (fun i : Fin n => (i.val : ℝ) ^ 2)
  have hexp : (∑ i : Fin n, (l i - (i.val : ℝ) + ((σ i).val : ℝ) - μ) ^ 2) =
      (∑ i : Fin n, (l i - (i.val : ℝ) - μ) ^ 2) +
        2 * (∑ i : Fin n, (l i - (i.val : ℝ) - μ) * ((σ i).val : ℝ)) +
        (∑ i : Fin n, ((σ i).val : ℝ) ^ 2) := by
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    ring
  have hlin : (∑ i : Fin n, ((σ i).val : ℝ) * ((l i - (i.val : ℝ) - μ) / t)) =
      (∑ i : Fin n, (l i - (i.val : ℝ) - μ) * ((σ i).val : ℝ)) / t := by
    rw [div_eq_mul_inv _ t, sum_mul]
    refine sum_congr rfl fun i _ => ?_
    ring
  rw [hexp, hsq, hlin]
  by_cases ht : t = 0
  · simp [ht]
  · field_simp
    ring

/-- The Gaussian at a shifted point, relative to the unshifted one. -/
theorem gaussShift_eq (l : Fin n → ℝ) (μ t : ℝ) (σ : Equiv.Perm (Fin n)) :
    gaussShift l μ t σ = gaussShift l μ t 1 *
      ((∏ i : Fin n, weylZ l μ t i ^ i.val) / (∏ i : Fin n, weylZ l μ t i ^ (σ i).val)) := by
  have hnum : (∏ i : Fin n, weylZ l μ t i ^ i.val) =
      Real.exp (∑ i : Fin n, (i.val : ℝ) * ((l i - (i.val : ℝ) - μ) / t)) := by
    unfold weylZ
    exact prod_exp_pow (fun i => (l i - (i.val : ℝ) - μ) / t) (fun i => i.val)
  have hden : (∏ i : Fin n, weylZ l μ t i ^ (σ i).val) =
      Real.exp (∑ i : Fin n, ((σ i).val : ℝ) * ((l i - (i.val : ℝ) - μ) / t)) := by
    unfold weylZ
    exact prod_exp_pow (fun i => (l i - (i.val : ℝ) - μ) / t) (fun i => (σ i).val)
  have hσ : gaussShift l μ t σ = Real.exp
      (-((∑ i : Fin n, (l i - (i.val : ℝ) - μ) ^ 2) + (∑ i : Fin n, (i.val : ℝ) ^ 2)) /
          (2 * t) -
        ∑ i : Fin n, ((σ i).val : ℝ) * ((l i - (i.val : ℝ) - μ) / t)) := by
    unfold gaussShift
    rw [exponent_eq l μ t σ]
  have h1 : gaussShift l μ t 1 = Real.exp
      (-((∑ i : Fin n, (l i - (i.val : ℝ) - μ) ^ 2) + (∑ i : Fin n, (i.val : ℝ) ^ 2)) /
          (2 * t) -
        ∑ i : Fin n, (i.val : ℝ) * ((l i - (i.val : ℝ) - μ) / t)) := by
    unfold gaussShift
    have h := exponent_eq l μ t 1
    simp only [Equiv.Perm.one_apply] at h ⊢
    rw [h]
  rw [hσ, h1, hnum, hden, ← Real.exp_sub, ← Real.exp_add]
  congr 1
  ring

/-- Exact alternating sum of the product Gaussian over the Weyl shifts.
Valid for every real `t`. -/
theorem alternating_gaussian_sum (l : Fin n → ℝ) (μ t : ℝ) :
    ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) * gaussShift l μ t σ =
      gaussShift l μ t 1 * ∏ j : Fin n, ∏ i ∈ univ.filter (· < j),
        (1 - Real.exp (-((l i - l j) + ((j.val : ℝ) - (i.val : ℝ))) / t)) := by
  have hW := weyl_denominator_real (weylZ l μ t) (weylZ_ne_zero l μ t)
  calc
    ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) * gaussShift l μ t σ
        = ∑ σ : Equiv.Perm (Fin n), gaussShift l μ t 1 *
            (((Equiv.Perm.sign σ : ℤ) : ℝ) * (∏ i : Fin n, weylZ l μ t i ^ i.val) /
              (∏ i : Fin n, weylZ l μ t i ^ (σ i).val)) := by
          refine sum_congr rfl fun σ _ => ?_
          rw [gaussShift_eq l μ t σ]
          ring
    _ = gaussShift l μ t 1 * ∑ σ : Equiv.Perm (Fin n),
            (((Equiv.Perm.sign σ : ℤ) : ℝ) * (∏ i : Fin n, weylZ l μ t i ^ i.val) /
              (∏ i : Fin n, weylZ l μ t i ^ (σ i).val)) := by
          rw [mul_sum]
    _ = gaussShift l μ t 1 * ∏ j : Fin n, ∏ i ∈ univ.filter (· < j),
            (1 - weylZ l μ t j / weylZ l μ t i) := by
          rw [hW]
    _ = _ := by
          congr 1
          refine prod_congr rfl fun j _ => prod_congr rfl fun i _ => ?_
          unfold weylZ
          rw [← Real.exp_sub]
          congr 2
          ring

end FixedRank.Extraction
