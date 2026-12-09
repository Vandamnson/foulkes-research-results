import Extraction.Perturb
import Extraction.Factor
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-! External angle cost of a monomial near the rare marginal.

An external phase `exp (I t) * phase φ c` differs from `1` by at most
`|t| + ∑ j, c j * |φ j|`. Inserting such phases into the rare factors of a finite
family of marked cells changes the product by at most the mass-weighted sum of
these costs. -/
namespace FixedRank.Coupling
open Finset
noncomputable section

/-- Unit-circle chord bound: `‖exp (I x) - 1‖ ≤ |x|`. -/
private theorem exp_I_sub_one_le (x : ℝ) :
    ‖Complex.exp (Complex.I * (x : ℂ)) - 1‖ ≤ |x| := by
  simpa only [Real.norm_eq_abs] using Real.norm_exp_I_mul_ofReal_sub_one_le (x := x)

/-- A point of the form `exp (I x)` has norm one. -/
private theorem norm_exp_I_real (x : ℝ) : ‖Complex.exp (Complex.I * (x : ℂ))‖ = 1 := by
  exact Complex.norm_exp_I_mul_ofReal x

/-- The external phase is a single exponential of the total external angle. -/
theorem external_phase_eq {n : ℕ} (t : ℝ) (φ : Fin n → ℝ) (c : Fin n → ℕ) :
    Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ c =
      Complex.exp (Complex.I * ((t + ∑ j, (c j : ℝ) * φ j : ℝ) : ℂ)) := by
  simp only [Extraction.phase, ← Complex.exp_nat_mul, ← Complex.exp_sum, ← Complex.exp_add]
  apply congrArg Complex.exp
  push_cast
  rw [mul_add, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

/-- The external phase lies on the unit circle. -/
theorem external_phase_norm {n : ℕ} (t : ℝ) (φ : Fin n → ℝ) (c : Fin n → ℕ) :
    ‖Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ c‖ = 1 := by
  rw [external_phase_eq, norm_exp_I_real]

/-- External angle cost of one monomial. -/
theorem external_phase_sub_one_le {n : ℕ} (t : ℝ) (φ : Fin n → ℝ) (c : Fin n → ℕ) :
    ‖Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ c - 1‖ ≤
      |t| + ∑ j, (c j : ℝ) * |φ j| := by
  rw [external_phase_eq]
  refine (exp_I_sub_one_le _).trans ?_
  refine (abs_add_le _ _).trans (add_le_add le_rfl ?_)
  refine (Finset.abs_sum_le_sum_abs _ _).trans
    (le_of_eq (Finset.sum_congr rfl fun j _ => ?_))
  rw [abs_mul, Nat.abs_cast]

/-- Multiplying a phase of norm at most one by an external phase moves it by at most
the external angle cost. -/
theorem external_cell_le {n : ℕ} (t : ℝ) (φ : Fin n → ℝ) (c : Fin n → ℕ) (z : ℂ)
    (hz : ‖z‖ ≤ 1) :
    ‖Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ c * z - z‖ ≤
      |t| + ∑ j, (c j : ℝ) * |φ j| := by
  have hfac : Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ c * z - z =
      (Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ c - 1) * z := by ring
  rw [hfac, norm_mul]
  exact ((mul_le_mul_of_nonneg_left hz (norm_nonneg _)).trans_eq (mul_one _)).trans
    (external_phase_sub_one_le t φ c)

/-- Exact regrouping of the mass-weighted external costs. -/
theorem external_sum_alg {ι : Type*} {n : ℕ} (S : Finset ι) (m : ι → ℝ)
    (c : ι → Fin n → ℕ) (t : ℝ) (φ : Fin n → ℝ) :
    ∑ i ∈ S, m i * (|t| + ∑ j, (c i j : ℝ) * |φ j|) =
      (∑ i ∈ S, m i) * |t| + ∑ j, (∑ i ∈ S, (c i j : ℝ) * m i) * |φ j| := by
  simp only [mul_add, Finset.sum_add_distrib, Finset.mul_sum, Finset.sum_mul]
  congr 1
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  ring

/-- Product error from inserting external phases into the rare factors of finitely
many marked cells, with arbitrary nonnegative masses and internal phases of norm at
most one. -/
theorem external_product_error {ι : Type*} [DecidableEq ι] {n : ℕ} (S : Finset ι)
    (m : ι → ℝ) (c : ι → Fin n → ℕ) (t : ℝ) (φ : Fin n → ℝ) (b : ι → ℂ)
    (hm : ∀ i ∈ S, 0 ≤ m i) (hb : ∀ i ∈ S, ‖b i‖ ≤ 1) :
    ‖(∏ i ∈ S, Extraction.rarePhi (m i)
          (Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ (c i) * b i)) -
        ∏ i ∈ S, Extraction.rarePhi (m i) (b i)‖ ≤
      (∑ i ∈ S, m i) * |t| + ∑ j, (∑ i ∈ S, (c i j : ℝ) * m i) * |φ j| := by
  have hz : ∀ i ∈ S,
      ‖Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ (c i) * b i‖ ≤ 1 := by
    intro i hi
    rw [norm_mul, external_phase_norm, one_mul]
    exact hb i hi
  have h := Extraction.mixed_phase_error S S (Finset.Subset.refl S) m
    (fun i => Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ (c i) * b i) b
    hm hz hb
  have h0 : ∑ i ∈ S \ S, m i = 0 := by simp
  rw [h0, mul_zero, add_zero] at h
  refine h.trans (le_of_le_of_eq ?_ (external_sum_alg S m c t φ))
  exact Finset.sum_le_sum fun i hi =>
    mul_le_mul_of_nonneg_left (external_cell_le t φ (c i) (b i) (hb i hi)) (hm i hi)

/-- The same bound, uniformly in the internal angles `θ`. -/
theorem external_product_error_angles {ι : Type*} [DecidableEq ι] {n r : ℕ}
    (S : Finset ι) (m : ι → ℝ) (c : ι → Fin n → ℕ) (t : ℝ) (φ : Fin n → ℝ)
    (b : ι → (Fin r → ℝ) → ℂ) (hm : ∀ i ∈ S, 0 ≤ m i)
    (hb : ∀ θ : Fin r → ℝ, ∀ i ∈ S, ‖b i θ‖ ≤ 1) (θ : Fin r → ℝ) :
    ‖(∏ i ∈ S, Extraction.rarePhi (m i)
          (Complex.exp (Complex.I * (t : ℂ)) * Extraction.phase φ (c i) * b i θ)) -
        ∏ i ∈ S, Extraction.rarePhi (m i) (b i θ)‖ ≤
      (∑ i ∈ S, m i) * |t| + ∑ j, (∑ i ∈ S, (c i j : ℝ) * m i) * |φ j| :=
  external_product_error S m c t φ (fun i => b i θ) hm (hb θ)

end
end FixedRank.Coupling

