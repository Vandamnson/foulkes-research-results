import Blocks.Model
import TiltIntegral.Quadratic
import Extraction.RareBlock
import Separated.Bounds

/-! Each row in the double alternating sum is the same Gaussian determinant.
The resulting factor of the subgroup cardinality cancels the average in
the exact torus correction. -/
namespace FixedRank.Blocks
open Finset Contrast
noncomputable section
variable {n : ℕ}

theorem subgroup_mul {x : Fin n → ℝ} {π σ : Equiv.Perm (Fin n)}
    (hπ : π ∈ subgroup x) (hσ : σ ∈ subgroup x) : π * σ ∈ subgroup x := by
  exact mem_subgroup.mpr fun i => (mem_subgroup.mp hπ (σ i)).trans (mem_subgroup.mp hσ i)

theorem subgroup_inv {x : Fin n → ℝ} {π : Equiv.Perm (Fin n)}
    (hπ : π ∈ subgroup x) : π⁻¹ ∈ subgroup x := by
  exact mem_subgroup.mpr fun i => by
    simpa only [Equiv.Perm.inv_def, Equiv.apply_symm_apply] using
      (mem_subgroup.mp hπ (π.symm i)).symm

theorem centered_weight {x m t : Fin n → ℝ} (l : Fin n → ℕ)
    (hm : ∀ i j, x i = x j → m i = m j) (ht : ∀ i j, x i = x j → t i = t j)
    {π : Equiv.Perm (Fin n)} (hπ : π ∈ subgroup x) (σ : Equiv.Perm (Fin n)) :
    Real.exp (-normSq (centered l m π σ) t / 2) =
      ∏ i, entry (fun j => (l j : ℝ)) m t ((σ * π⁻¹) i) i := by
  rw [normSq, ← sum_neg_distrib, sum_div, Real.exp_sum]
  apply Fintype.prod_equiv π
  intro i
  simp only [entry, centered, Proxy.atom, Int.cast_add, Int.cast_sub, Int.cast_natCast,
    Equiv.Perm.mul_apply, Equiv.Perm.inv_def, Equiv.symm_apply_apply,
    hm _ _ (mem_subgroup.mp hπ i), ht _ _ (mem_subgroup.mp hπ i)]
  apply congrArg Real.exp
  ring

theorem gaussian_row {x m t : Fin n → ℝ} (l : Fin n → ℕ) (hx : Antitone x)
    (hm : ∀ i j, x i = x j → m i = m j) (ht : ∀ i j, x i = x j → t i = t j)
    {π : Equiv.Perm (Fin n)} (hπ : π ∈ subgroup x) :
    (∑ σ ∈ subgroup x, ((Equiv.Perm.sign π : ℤ) : ℝ) * ((Equiv.Perm.sign σ : ℤ) : ℝ) *
      Real.exp (-normSq (centered l m π σ) t / 2)) =
      mainTerm x (fun i => (l i:ℝ)) m t := by
  rw [← gaussian_det hx hm ht]
  refine sum_bij (fun σ _ => σ * π⁻¹) (fun _ hσ => subgroup_mul hσ (subgroup_inv hπ))
    (fun _ _ _ _ he => mul_right_cancel he) ?_ ?_
  · exact fun τ hτ => ⟨τ * π, subgroup_mul hτ hπ, mul_inv_cancel_right _ _⟩
  · intro σ _
    rw [centered_weight l hm ht hπ σ, Equiv.Perm.sign_mul, Equiv.Perm.sign_inv,
      Units.val_mul, Int.cast_mul]
    ac_rfl

theorem signed_gaussian {x m t : Fin n → ℝ} (l : Fin n → ℕ) (hx : Antitone x)
    (hm : ∀ i j, x i = x j → m i = m j) (ht : ∀ i j, x i = x j → t i = t j) :
    (∑ π ∈ subgroup x, ∑ σ ∈ subgroup x,
      ((Equiv.Perm.sign π : ℤ) : ℝ) * ((Equiv.Perm.sign σ : ℤ) : ℝ) *
        Real.exp (-normSq (centered l m π σ) t / 2)) =
      ((subgroup x).card:ℝ) * mainTerm x (fun i => (l i:ℝ)) m t := by
  refine Eq.trans (sum_congr rfl fun π hπ => gaussian_row l hx hm ht hπ) ?_
  rw [sum_const, nsmul_eq_mul]

end
end FixedRank.Blocks

/-! Multiplication by a Fourier mode subtracts its integer frequency
from the mean exponent of the Gaussian model. The anchored coordinate
then drops out of the linear form. -/
namespace FixedRank.Blocks
open Finset Conditioned Contrast
open Extraction (shiftMode H)
open TiltGaussian (coord)
noncomputable section
variable {d : ℕ}

theorem lin_anchor {n : ℕ} (k : Fin (n+1) → ℝ) (θ : Fin n → ℝ) :
    lin k (Fin.cons 0 θ) = lin (free k) θ := by
  rw [lin, Fin.sum_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, mul_zero, zero_add, lin, free]

theorem model_phase (a : ℕ) (l : Fin (d+2) → ℕ) (w : Fin (d+2) → ℝ)
    (π σ : Equiv.Perm (Fin (d+2))) (θ : Fin (d+1) → ℝ) :
    wave (coord w (Fin.cons 0 θ)) ^ a * shiftMode (Proxy.atom l π σ) (Fin.cons 0 θ) =
      wave (lin (free (centered l (fun i => (a:ℝ) * w i) π σ)) θ) := by
  rw [← lin_anchor]
  unfold wave shiftMode coord lin
  rw [← Complex.exp_nat_mul, ← Complex.exp_sum, ← Complex.exp_add]
  apply congrArg Complex.exp
  simp only [Complex.ofReal_sum, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  unfold centered
  push_cast
  ring

theorem model_shift (a g : ℕ) (l : Fin (d+2) → ℕ) (x w : Fin (d+2) → ℝ)
    (π σ : Equiv.Perm (Fin (d+2))) (θ : Fin (d+1) → ℝ) :
    TiltIntegral.model a g x w θ * shiftMode (Proxy.atom l π σ) (Fin.cons 0 θ) =
      (H a g x : ℂ) * (Separated.gaussian a g x w θ *
        wave (lin (free (centered l (fun i => (a:ℝ) * w i) π σ)) θ)) := by
  rw [TiltIntegral.model, Separated.gaussian, ← model_phase]
  ac_rfl

end
end FixedRank.Blocks
