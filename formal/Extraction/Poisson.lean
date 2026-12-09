import Extraction.Falling
import Mathlib.Data.Fin.Rev

/-! Evaluation and strict positivity of the reciprocal-factorial determinant
from the finite Poisson coordinates. Both the empty determinant and zero
parts are allowed. -/

namespace FixedRank.Extraction

open Finset

noncomputable section

/-- A reciprocal factorial with a negative argument contributes zero. -/
def poissonMatrix {n : ℕ} (ω : Fin n → ℕ) : Matrix (Fin n) (Fin n) ℝ :=
  fun i j => if i.val ≤ ω i + j.val then 1 / ((ω i + j.val - i.val).factorial : ℝ) else 0

/-- The factorial arguments in reverse row order, so they increase strictly
for a weakly decreasing sequence of parts. -/
def poissonNode {n : ℕ} (ω : Fin n → ℕ) (i : Fin n) : ℕ := ω i.rev + i.val

private theorem poisson_scale {n : ℕ} (ω : Fin n → ℕ) (i j : Fin n) :
    ((poissonNode ω i).factorial : ℝ) * poissonMatrix ω i.rev j.rev =
      ((poissonNode ω i).descFactorial j.val : ℝ) := by
  have hi : i.rev.val = n - (i.val + 1) := rfl
  have hj : j.rev.val = n - (j.val + 1) := rfl
  have hin := i.isLt
  have hjn := j.isLt
  have hiff : j.val ≤ poissonNode ω i ↔ i.rev.val ≤ ω i.rev + j.rev.val := by
    unfold poissonNode
    omega
  have hd : ω i.rev + j.rev.val - i.rev.val = poissonNode ω i - j.val := by
    unfold poissonNode
    omega
  unfold poissonMatrix
  by_cases h : j.val ≤ poissonNode ω i
  · rw [ite_eq_left (hiff.mp h), hd, mul_one_div]
    apply (div_eq_iff (Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero _))).mpr
    exact_mod_cast ((Nat.factorial_mul_descFactorial h).symm.trans (Nat.mul_comm _ _))
  · rw [ite_eq_right (fun H => h (hiff.mpr H)), mul_zero,
      Nat.descFactorial_eq_zero_iff_lt.mpr (lt_of_not_ge h), Nat.cast_zero]

theorem poissonNode_strictMono {n : ℕ} (ω : Fin n → ℕ) (hω : Antitone ω) :
    StrictMono (poissonNode ω) := by
  intro i j h
  have hω' := hω (Fin.rev_le_rev.mpr h.le)
  exact Nat.add_lt_add_of_le_of_lt hω' (show i.val < j.val from h)

/-- Exact product formula, with no ordering assumption on the parts. -/
theorem poisson_det {n : ℕ} (ω : Fin n → ℕ) :
    (poissonMatrix ω).det =
      (∏ i : Fin n, ∏ j ∈ Ioi i, ((poissonNode ω j : ℝ) - (poissonNode ω i : ℝ))) /
        (∏ i : Fin n, ((poissonNode ω i).factorial : ℝ)) := by
  classical
  let A := (poissonMatrix ω).submatrix Fin.revPerm Fin.revPerm
  have hmatrix :
      Matrix.of (fun i j : Fin n => ((poissonNode ω i).factorial : ℝ) * A i j) =
      Matrix.of (fun i j : Fin n => ((poissonNode ω i).descFactorial j.val : ℝ)) := by
    ext i j
    exact poisson_scale ω i j
  have H := congrArg Matrix.det hmatrix
  rw [Matrix.det_mul_column, det_descFactorial, Matrix.det_vandermonde] at H
  have hdet : A.det = (poissonMatrix ω).det :=
    Matrix.det_submatrix_equiv_self Fin.revPerm (poissonMatrix ω)
  rw [hdet] at H
  have hpos : 0 < ∏ i : Fin n, ((poissonNode ω i).factorial : ℝ) :=
    prod_pos fun i _ => by exact_mod_cast (poissonNode ω i).factorial_pos
  exact (eq_div_iff hpos.ne').mpr (by rwa [mul_comm])

theorem poisson_det_pos {n : ℕ} (ω : Fin n → ℕ) (hω : Antitone ω) :
    0 < (poissonMatrix ω).det := by
  rw [poisson_det]
  apply div_pos
  · apply prod_pos
    intro i _
    apply prod_pos
    intro j hj
    apply sub_pos.mpr
    exact_mod_cast (poissonNode_strictMono ω hω (mem_Ioi.mp hj))
  · exact prod_pos fun i _ => by exact_mod_cast (poissonNode ω i).factorial_pos

end

end FixedRank.Extraction
