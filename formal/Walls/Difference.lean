import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Algebra.BigOperators.Fin

/-! Consecutive row differences reduce a determinant with first column one
to a determinant of one lower order. -/
namespace FixedRank.Walls

theorem difference_det {n : ℕ} (M : Matrix (Fin (n+1)) (Fin (n+1)) ℂ)
    (h : ∀ i, M i 0 = 1) :
    M.det = (Matrix.of (fun i j : Fin n => M i.succ j.succ - M i.castSucc j.succ)).det := by
  let D : Matrix (Fin (n+1)) (Fin (n+1)) ℂ :=
    Matrix.of (Fin.cons (M 0) (fun i : Fin n => fun j => M i.succ j - M i.castSucc j))
  have h0 (j : Fin (n+1)) : D 0 j = M 0 j := rfl
  have hs (i : Fin n) (j : Fin (n+1)) : D i.succ j = M i.succ j - M i.castSucc j := by
    simp only [D, Matrix.of_apply, Fin.cons_succ]
  have hd : M.det = D.det := by
    refine Matrix.det_eq_of_forall_row_eq_smul_add_pred (A := M) (B := D)
      (fun _ => 1) (fun j => (h0 j).symm) ?_
    intro i j
    rw [hs, one_mul, sub_add_cancel]
  have hz (i : Fin n) : D i.succ 0 = 0 := by rw [hs, h, h, sub_self]
  have hm : D.submatrix Fin.succ Fin.succ =
      Matrix.of (fun i j : Fin n => M i.succ j.succ - M i.castSucc j.succ) := by
    exact Matrix.ext fun i j => hs i j.succ
  rw [hd, Matrix.det_succ_column_zero, Fin.sum_univ_succ]
  simp only [hz, mul_zero, zero_mul, Finset.sum_const_zero, add_zero, h0, h,
    Fin.val_zero, pow_zero, one_mul, Fin.succAbove_zero, hm]

end FixedRank.Walls
