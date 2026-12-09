import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Pi
import Mathlib.Algebra.BigOperators.Fin

/-! An additive functional reads an arbitrary function of the complete
exponent vector from a monomial. This lets a polynomial identity act on
weight counts without any division or support assumptions. -/
namespace FixedRank.Cross
open Finset AddMonoidAlgebra
noncomputable section
variable {n : ℕ}

abbrev Poly (n : ℕ) := AddMonoidAlgebra ℤ (Fin n → ℕ)

def letter (i : Fin n) : Poly n := single (Pi.single i 1) 1

def readExp (f : (Fin n → ℕ) → ℤ) : Poly n →+ ℤ :=
  (Finsupp.liftAddHom (fun p => AddMonoidHom.mulRight (f p))).comp
    AddMonoidAlgebra.coeffAddEquiv.toAddMonoidHom

theorem read_single (f : (Fin n → ℕ) → ℤ) (p : Fin n → ℕ) :
    readExp f (single p 1) = f p := by
  simp [readExp]

theorem read_mul (f : (Fin n → ℕ) → ℤ) (c : ℤ) (P : Poly n) :
    readExp f ((c : Poly n) * P) = c * readExp f P := by
  rw [← zsmul_eq_mul, map_zsmul, zsmul_eq_mul, Int.cast_id]

private theorem product_single (s : Finset (Fin n)) (p : Fin n → Fin n → ℕ) :
    (∏ i ∈ s, (single (p i) 1 : Poly n)) = single (∑ i ∈ s, p i) 1 := by
  induction s using Finset.induction_on with
  | empty => rw [prod_empty,sum_empty]; rfl
  | @insert i s hi ih =>
    rw [prod_insert hi, sum_insert hi, ih, single_mul_single, one_mul]

theorem monomial (p : Fin n → ℕ) :
    (∏ i : Fin n, letter i ^ p i) = single p 1 := by
  simp only [letter,single_pow,one_pow]
  rw [product_single]
  congr 1
  funext i
  rw [sum_apply]
  simp [Pi.single_apply]

theorem read_cons (f : (Fin (n+1) → ℕ) → ℤ) (k : ℕ) (p : Fin n → ℕ) :
    readExp f (letter 0 ^ k * ∏ i : Fin n, letter i.succ ^ p i) =
      f (Fin.cons k p) := by
  have h := monomial (Fin.cons k p : Fin (n+1) → ℕ)
  rw [Fin.prod_univ_succ] at h
  simp only [Fin.cons_zero,Fin.cons_succ] at h
  rw [h,read_single]

end
end FixedRank.Cross
