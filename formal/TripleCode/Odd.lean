import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic.Ring

/-! For an even exponent, the two terms agree at zero. The lowest
possible coefficient of a product is the product of the linear terms. -/
namespace FixedRank.TripleCode
open Polynomial Finset
noncomputable section

def odd (y : ℂ) (j : ℕ) : ℂ[X] := (C y - X)^j - (C (-y) - X)^j

theorem odd_eval (y t : ℂ) (j : ℕ) :
    (odd y j).eval t = (y-t)^j - (-y-t)^j := by
  simp only [odd,eval_sub,eval_pow,eval_C,eval_X]

theorem odd_linear (y : ℂ) (j : ℕ) (he : Even j) (hp : 0 < j) :
    (odd y j).coeff 1 = -2 * (j:ℂ) * y^(j-1) := by
  have ho : Odd (j-1) := Nat.Even.sub_odd hp he odd_one
  have hd : (odd y j).coeff 1 = (derivative (odd y j)).coeff 0 := by
    simp [coeff_derivative]
  rw [hd,coeff_zero_eq_eval_zero,odd,map_sub,derivative_pow,derivative_pow]
  simp [ho.neg_pow]
  ring

theorem odd_product {ι : Type} [Fintype ι] (y : ι → ℂ) (j : ι → ℕ)
    (he : ∀ i, Even (j i)) (hp : ∀ i, 0 < j i) :
    (∏ i, odd (y i) (j i)).coeff (Fintype.card ι) =
      ∏ i, (-2 * (j i : ℂ) * y i^(j i-1)) := by
  have hd (i : ι) : X ∣ odd (y i) (j i) := by
    rw [X_dvd_iff,coeff_zero_eq_eval_zero,odd_eval,sub_zero,sub_zero,(he i).neg_pow,sub_self]
  choose f hf using hd
  have h₁ (i : ι) : (f i).coeff 0 = -2 * (j i : ℂ) * y i^(j i-1) := by
    rw [← odd_linear _ _ (he i) (hp i),hf]
    simp
  have hall : (∏ i, odd (y i) (j i)) = X^(Fintype.card ι) * ∏ i, f i := by
    simp only [hf,prod_mul_distrib,prod_const,card_univ]
  rw [hall,coeff_X_pow_mul',ite_eq_left le_rfl,Nat.sub_self,coeff_zero_prod]
  exact prod_congr rfl fun i _ => h₁ i

end
end FixedRank.TripleCode
