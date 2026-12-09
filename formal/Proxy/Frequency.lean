import Extraction.GaussianModel

/-! The two alternating factors in the Gaussian model have frequencies
indexed by two permutations. Reindexing the coordinates by the first
permutation leaves one Weyl shift and a constant multiplicity. -/
namespace FixedRank.Proxy
open Finset Extraction
noncomputable section
variable {n : ℕ}

def atom (l : Fin n → ℕ) (π σ : Equiv.Perm (Fin n)) (i : Fin n) : ℤ :=
  (l (π i) : ℤ) - (π i).val + (σ i).val

def gauss (k : Fin n → ℤ) (μ t : ℝ) : ℝ :=
  Real.exp (-(∑ i, ((k i : ℝ) - μ)^2) / (2*t))

theorem atom_sum (l : Fin n → ℕ) (π σ : Equiv.Perm (Fin n)) :
    (∑ i, atom l π σ i) = ((∑ i, l i : ℕ) : ℤ) := by
  have hl := Equiv.sum_comp π (fun i : Fin n => (l i : ℤ))
  have hπ := Equiv.sum_comp π (fun i : Fin n => (i.val : ℤ))
  have hσ := Equiv.sum_comp σ (fun i : Fin n => (i.val : ℤ))
  unfold atom
  rw [sum_add_distrib, sum_sub_distrib, hl, hπ, hσ, sub_add_cancel, Nat.cast_sum]

theorem gauss_atom (l : Fin n → ℕ) (π σ : Equiv.Perm (Fin n)) (μ t : ℝ) :
    gauss (atom l π σ) μ t = gaussShift (fun i => (l i : ℝ)) μ t (σ * π⁻¹) := by
  have he : (∑ i, ((atom l π σ i : ℝ) - μ)^2) =
      ∑ i, ((l i : ℝ) - (i.val : ℝ) + (((σ * π⁻¹) i).val : ℝ) - μ)^2 := by
    apply Fintype.sum_equiv π
    intro i
    simp only [atom, Int.cast_add, Int.cast_sub, Int.cast_natCast, Equiv.Perm.mul_apply,
      Equiv.Perm.inv_def, Equiv.symm_apply_apply]
  unfold gauss gaussShift
  rw [he]

theorem gaussian_row (l : Fin n → ℕ) (π : Equiv.Perm (Fin n)) (μ t : ℝ) :
    (∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign π : ℤ) : ℝ) *
      ((Equiv.Perm.sign σ : ℤ) : ℝ) * gauss (atom l π σ) μ t) =
    gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t := by
  rw [← gaussian_model]
  apply Fintype.sum_equiv (Equiv.mulRight π⁻¹)
  intro σ
  change _ = ((Equiv.Perm.sign (σ * π⁻¹) : ℤ) : ℝ) *
    gaussShift (fun i => (l i : ℝ)) μ t (σ * π⁻¹)
  rw [gauss_atom, Equiv.Perm.sign_mul, Equiv.Perm.sign_inv, Units.val_mul, Int.cast_mul]
  ac_rfl

theorem double_gaussian_sum (l : Fin n → ℕ) (μ t : ℝ) :
    (∑ π : Equiv.Perm (Fin n), ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign π : ℤ) : ℝ) *
      ((Equiv.Perm.sign σ : ℤ) : ℝ) * gauss (atom l π σ) μ t) =
    (Fintype.card (Equiv.Perm (Fin n)) : ℝ) * gaussShift (fun i => (l i : ℝ)) μ t 1 *
      gaussianProduct (fun i => (l i : ℝ)) t := by
  simp_rw [gaussian_row]
  rw [sum_const, card_univ, nsmul_eq_mul, mul_assoc]

end
end FixedRank.Proxy
