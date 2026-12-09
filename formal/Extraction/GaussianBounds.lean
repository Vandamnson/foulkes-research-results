import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Tactic.Linarith

/-! Two-sided finite bounds on the Gaussian Weyl product, including
a concrete tolerance for an additive approximation error. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
variable {n : ℕ}

def gaussianGap (l : Fin n → ℝ) (i j : Fin n) : ℝ :=
  (l i - l j) + ((j.val : ℝ) - (i.val : ℝ))

theorem gaussian_gap_pos {l : Fin n → ℝ} (hl : Antitone l) {i j : Fin n} (hij : i < j) :
    0 < gaussianGap l i j := by
  have h : (i.val : ℝ) < (j.val : ℝ) := by exact_mod_cast (show i.val < j.val from hij)
  exact add_pos_of_nonneg_of_pos (sub_nonneg.mpr (hl hij.le)) (sub_pos.mpr h)

theorem gaussian_factor_bounds {x B : ℝ} (hx : 0 ≤ x) (hB : x ≤ B) :
    Real.exp (-B) * x ≤ 1 - Real.exp (-x) ∧ 1 - Real.exp (-x) ≤ x := by
  have h := mul_le_mul_of_nonneg_right (Real.add_one_le_exp x) (Real.exp_pos (-x)).le
  rw [← Real.exp_add, add_neg_cancel, Real.exp_zero] at h
  constructor
  · apply (mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr (neg_le_neg hB)) hx).trans
    linarith only [h]
  · linarith only [Real.add_one_le_exp (-x)]

def gaussianProduct (l : Fin n → ℝ) (τ : ℝ) : ℝ :=
  ∏ j, ∏ i ∈ Iio j, (1 - Real.exp (-(gaussianGap l i j / τ)))

def gaussianFloor (l : Fin n → ℝ) (τ B : ℝ) : ℝ :=
  ∏ j, ∏ i ∈ Iio j, Real.exp (-B) * (gaussianGap l i j / τ)

private theorem pair_product_le {F G : Fin n → Fin n → ℝ}
    (h0 : ∀ i j, i < j → 0 ≤ F i j) (h : ∀ i j, i < j → F i j ≤ G i j) :
    (∏ j, ∏ i ∈ Iio j, F i j) ≤ ∏ j, ∏ i ∈ Iio j, G i j := by
  refine prod_le_prod₀ (fun j _ => prod_nonneg fun i hi => h0 i j (mem_Iio.mp hi)) ?_
  intro j _
  exact prod_le_prod₀ (fun i hi => h0 i j (mem_Iio.mp hi)) (fun i hi => h i j (mem_Iio.mp hi))

private theorem gaussian_factor_pos {l : Fin n → ℝ} (hl : Antitone l)
    {τ : ℝ} (hτ : 0 < τ) {i j : Fin n} (hij : i < j) :
    0 < 1 - Real.exp (-(gaussianGap l i j / τ)) :=
  sub_pos.mpr (Real.exp_lt_one_iff.mpr (neg_neg_of_pos (div_pos (gaussian_gap_pos hl hij) hτ)))

theorem gaussian_product_pos {l : Fin n → ℝ} (hl : Antitone l) {τ : ℝ} (hτ : 0 < τ) :
    0 < gaussianProduct l τ :=
  prod_pos fun _ _ => prod_pos fun _ hi => gaussian_factor_pos hl hτ (mem_Iio.mp hi)

theorem gaussian_floor_pos {l : Fin n → ℝ} (hl : Antitone l) {τ : ℝ} (hτ : 0 < τ) (B : ℝ) :
    0 < gaussianFloor l τ B :=
  prod_pos fun _ _ => prod_pos fun _ hi =>
    mul_pos (Real.exp_pos _) (div_pos (gaussian_gap_pos hl (mem_Iio.mp hi)) hτ)

theorem gaussian_product_bounds {l : Fin n → ℝ} (hl : Antitone l) {τ B : ℝ} (hτ : 0 < τ)
    (hg : ∀ i j, i < j → gaussianGap l i j ≤ B * τ) :
    gaussianFloor l τ B ≤ gaussianProduct l τ ∧
      gaussianProduct l τ ≤ ∏ j, ∏ i ∈ Iio j, gaussianGap l i j / τ := by
  have hs (i j : Fin n) (hij : i < j) :
      Real.exp (-B) * (gaussianGap l i j / τ) ≤ 1 - Real.exp (-(gaussianGap l i j / τ)) ∧
      1 - Real.exp (-(gaussianGap l i j / τ)) ≤ gaussianGap l i j / τ :=
    gaussian_factor_bounds (div_pos (gaussian_gap_pos hl hij) hτ).le ((div_le_iff₀ hτ).mpr (hg i j hij))
  constructor
  · exact pair_product_le
      (fun i j hij => mul_nonneg (Real.exp_pos _).le (div_pos (gaussian_gap_pos hl hij) hτ).le)
      (fun i j hij => (hs i j hij).1)
  · exact pair_product_le (fun i j hij => (gaussian_factor_pos hl hτ hij).le)
      (fun i j hij => (hs i j hij).2)

/-- This is a conditional error tolerance. It does not assert that a
particular approximation attains the tolerance. -/
theorem gaussian_pos_of_error {l : Fin n → ℝ} (hl : Antitone l) {τ B : ℝ} (hτ : 0 < τ)
    (hg : ∀ i j, i < j → gaussianGap l i j ≤ B * τ) {c : ℝ}
    (herr : |c - gaussianProduct l τ| < gaussianFloor l τ B) : 0 < c := by
  linarith only [neg_le_abs (c - gaussianProduct l τ), herr, (gaussian_product_bounds hl hτ hg).1]

end
end FixedRank.Extraction
