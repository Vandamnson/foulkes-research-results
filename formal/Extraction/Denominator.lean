import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Order.Interval.Finset.Fin

/-! Write the normalized signed permutation sum as a product by applying
the Vandermonde determinant to the reciprocals of the coordinates. -/
namespace FixedRank.Extraction
open Finset
variable {r : ℕ}

private theorem reciprocal_det (z : Fin r → ℂ) :
    (Matrix.vandermonde (fun i => (z i)⁻¹)).det =
      ∑ σ : Equiv.Perm (Fin r), ((Equiv.Perm.sign σ : ℤ) : ℂ) *
        ∏ i : Fin r, (z i)⁻¹ ^ (σ i).val :=
  (Matrix.det_transpose (Matrix.vandermonde (fun i => (z i)⁻¹))).symm.trans
    (Matrix.det_apply' _)

private theorem reciprocal_factors (z : Fin r → ℂ) :
    (Matrix.vandermonde (fun i => (z i)⁻¹)).det =
      ∏ j : Fin r, ∏ i ∈ univ.filter (· < j), ((z j)⁻¹ - (z i)⁻¹) := by
  rw [Matrix.det_vandermonde]
  simp only [← filter_lt_eq_Ioi, prod_filter]
  rw [prod_comm]

theorem weyl_denominator (z : Fin r → ℂ) (hz : ∀ i, z i ≠ 0) :
    (∑ σ : Equiv.Perm (Fin r), ((Equiv.Perm.sign σ : ℤ) : ℂ) *
        (∏ i : Fin r, z i ^ i.val) / (∏ i : Fin r, z i ^ (σ i).val)) =
      ∏ j : Fin r, ∏ i ∈ univ.filter (· < j), (1 - z j / z i) := by
  calc
    _ = (∏ i : Fin r, z i ^ i.val) * (Matrix.vandermonde (fun i => (z i)⁻¹)).det := by
      rw [reciprocal_det, mul_sum]
      refine sum_congr rfl fun σ _ => ?_
      simp only [div_eq_mul_inv, inv_pow, prod_inv_distrib]
      ac_rfl
    _ = _ := by
      rw [reciprocal_factors, ← prod_mul_distrib]
      refine prod_congr rfl fun j _ => ?_
      have hp : (∏ _i ∈ univ.filter (· < j), z j) = z j ^ j.val := by
        rw [prod_const, filter_gt_eq_Iio, Fin.card_Iio]
      rw [← hp, ← prod_mul_distrib]
      refine prod_congr rfl fun i _ => ?_
      rw [mul_sub, mul_inv_cancel₀ (hz j), div_eq_mul_inv]

end FixedRank.Extraction
