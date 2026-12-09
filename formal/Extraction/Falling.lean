import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Vandermonde

/-! Replacing powers by monic falling factorials preserves the evaluation determinant. -/

namespace FixedRank.Extraction

open Polynomial

variable {n : ℕ}

theorem det_falling (x : Fin n → ℝ) :
    (Matrix.of (fun i j : Fin n => (descPochhammer ℝ j.val).eval (x i))).det =
      (Matrix.vandermonde x).det :=
  (Matrix.det_eval_matrixOfPolynomials_eq_det_vandermonde x
    (fun j : Fin n => descPochhammer ℝ j.val)
    (fun j => descPochhammer_natDegree ℝ j.val)
    (fun j => monic_descPochhammer ℝ j.val)).symm

theorem det_descFactorial (w : Fin n → ℕ) :
    (Matrix.of (fun i j : Fin n => ((w i).descFactorial j.val : ℝ))).det =
      (Matrix.vandermonde (fun i => (w i : ℝ))).det := by
  simpa only [descPochhammer_eval_eq_descFactorial] using
    (det_falling (fun i => (w i : ℝ)))

end FixedRank.Extraction
