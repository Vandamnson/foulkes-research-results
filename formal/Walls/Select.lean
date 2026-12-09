import Mathlib.Analysis.Complex.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-! Multilinearity of the determinant in the rows, in the form needed for
expanding a determinant whose rows are finite sums. -/
namespace FixedRank.Walls
open Finset

private theorem det_eq_row_expansion {n : ℕ} (M : Matrix (Fin n) (Fin n) ℂ) :
    M.det = ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℂ) * ∏ i, M i (σ i) := by
  rw [← Matrix.det_transpose, Matrix.det_apply']
  rfl

theorem det_row_sums {n : ℕ} (S : Fin n → Finset ℕ) (f : Fin n → ℕ → Fin n → ℂ) :
    (Matrix.of fun i j => ∑ k ∈ S i, f i k j).det =
      ∑ t ∈ Fintype.piFinset S, (Matrix.of fun i j => f i (t i) j).det := by
  rw [det_eq_row_expansion]
  simp only [Matrix.of_apply, Finset.prod_univ_sum, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun t _ => ?_
  exact (det_eq_row_expansion _).symm

end FixedRank.Walls

