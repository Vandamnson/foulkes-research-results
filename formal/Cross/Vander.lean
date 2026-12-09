import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Peel the first variable from an alternant. Each subset records
the factors from which the first variable was chosen. -/
namespace FixedRank.Cross
open Finset
variable {n : ℕ} {R : Type*} [CommRing R]

private theorem det_sum (v : Fin n → R) :
    (Matrix.vandermonde v).det =
      ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : R) *
        ∏ i : Fin n, v i ^ (σ i).val :=
  (Matrix.det_transpose (Matrix.vandermonde v)).symm.trans (Matrix.det_apply' _)

private theorem det_cons (x : R) (v : Fin n → R) :
    (Matrix.vandermonde (Fin.cons x v : Fin (n+1) → R)).det =
      (∏ i : Fin n, (v i - x)) * (Matrix.vandermonde v).det := by
  rw [Matrix.det_vandermonde, Matrix.det_vandermonde, Fin.prod_univ_succ]
  simp only [Fin.prod_Ioi_zero, Fin.prod_Ioi_succ, Fin.cons_zero, Fin.cons_succ]

private theorem prod_remaining (v : Fin n → R) (s : Finset (Fin n)) :
    (∏ i : Fin n, v i ^ (if i ∈ s then (0 : ℕ) else 1)) = ∏ i ∈ univ \ s, v i := by
  rw [← Finset.prod_ite_mem_eq (univ \ s) v]
  refine prod_congr rfl fun i _ => ?_
  by_cases hi : i ∈ s <;> simp [hi]

theorem peel_det (x : R) (v : Fin n → R) :
    (∑ σ : Equiv.Perm (Fin (n+1)), ((Equiv.Perm.sign σ : ℤ) : R) *
      (x ^ (σ 0).val * ∏ i : Fin n, v i ^ (σ i.succ).val)) =
    ∑ s : Finset (Fin n), (-1 : R)^s.card * x^s.card *
      ∑ τ : Equiv.Perm (Fin n), ((Equiv.Perm.sign τ : ℤ) : R) *
        ∏ i : Fin n, v i ^ ((τ i).val + if i ∈ s then 0 else 1) := by
  calc
    _ = (Matrix.vandermonde (Fin.cons x v : Fin (n+1) → R)).det := by
      rw [det_sum]
      refine sum_congr rfl fun σ _ => ?_
      simp only [Fin.prod_univ_succ, Fin.cons_zero, Fin.cons_succ]
    _ = _ := by
      rw [det_cons, Finset.prod_sub v (fun _ => x) univ, powerset_univ, sum_mul, det_sum]
      refine sum_congr rfl fun s _ => ?_
      rw [prod_const, mul_sum, mul_sum]
      refine sum_congr rfl fun τ _ => ?_
      simp only [pow_add, prod_mul_distrib, prod_remaining]
      ac_rfl

end FixedRank.Cross
