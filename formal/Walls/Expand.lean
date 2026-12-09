import Walls.Difference
import Walls.Select
import Mathlib.Algebra.Ring.GeomSum

/-! Rotate a unit point to one and expand the resulting alternant into
lower-order alternants. Each new exponent lies in its own half-open
interval between consecutive old exponents. -/

namespace FixedRank.Walls
open Finset
noncomputable section
variable {n : ℕ}

def alternant (L : Fin n → ℕ) (z : Fin n → ℂ) : ℂ :=
  (Matrix.of fun i j => z j ^ L i).det

theorem norm_alternant_div (L : Fin n → ℕ) (z : Fin n → ℂ) (u : ℂ) (hu : ‖u‖ = 1) :
    ‖alternant L (fun i => z i / u)‖ = ‖alternant L z‖ := by
  have he : alternant L (fun i => z i / u) = (∏ i, u⁻¹ ^ L i) * alternant L z := by
    unfold alternant
    rw [← Matrix.det_mul_column]
    apply congrArg Matrix.det
    apply Matrix.ext
    intro i j
    simp only [Matrix.of_apply, div_eq_mul_inv, mul_pow]
    rw [mul_comm]
  rw [he, norm_mul, norm_prod]
  simp only [norm_pow, norm_inv, hu, inv_one, one_pow, prod_const_one, one_mul]

theorem alternant_expand (L : Fin (n+1) → ℕ) (y : Fin (n+1) → ℂ)
    (hL : StrictMono L) (hy : y 0 = 1) :
    alternant L y = (∏ j : Fin n, (y j.succ - 1)) *
      ∑ t ∈ Fintype.piFinset (fun i : Fin n => Finset.Ico (L i.castSucc) (L i.succ)),
        alternant t (fun j : Fin n => y j.succ) := by
  let A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := Matrix.of fun i j => y j ^ L i
  let S (i : Fin n) := Finset.Ico (L i.castSucc) (L i.succ)
  let M : Matrix (Fin n) (Fin n) ℂ := Matrix.of fun i j => ∑ k ∈ S i, y j.succ ^ k
  have hone (i : Fin (n+1)) : A i 0 = 1 := by simp only [A, Matrix.of_apply, hy, one_pow]
  have hd : Matrix.of (fun i j : Fin n => A i.succ j.succ - A i.castSucc j.succ) =
      Matrix.of (fun i j : Fin n => (y j.succ - 1) * M i j) := by
    apply Matrix.ext
    intro i j
    change y j.succ ^ L i.succ - y j.succ ^ L i.castSucc =
      (y j.succ - 1) * ∑ k ∈ Finset.Ico (L i.castSucc) (L i.succ), y j.succ ^ k
    rw [mul_comm, geom_sum_Ico_mul _ (hL i.castSucc_lt_succ).le]
  have hM : M.det = ∑ t ∈ Fintype.piFinset S, alternant t (fun j : Fin n => y j.succ) :=
    det_row_sums S (fun _ k j => y j.succ ^ k)
  change A.det = _
  rw [difference_det A hone, hd, Matrix.det_mul_row, hM]

end
end FixedRank.Walls
