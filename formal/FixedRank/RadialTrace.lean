import FixedRank.RadialAlgebra
import FixedRank.RadialString
import FixedRank.RadialInterior

/-! The trace of the shifted Casimir has zero Weyl sum. This identity is
finite. It has no hypotheses on convergence, support or irreducibility. -/
namespace FixedRank.Radial
open Finset
variable {d : ℕ}

theorem term_cancel (t : Traces d) (x : Exponent d) (a b : Ix d) (hab : a < b) :
    (∑ σ : Perm d, sign σ * term t x a b σ) = 0 := by
  let ρ : Perm d := Equiv.swap a b
  have hs (σ : Perm d) : sign (ρ * σ) = -sign σ := by
    simp [sign,ρ,Equiv.Perm.sign_mul,Equiv.Perm.sign_swap hab.ne]
  have hshift : (∑ σ : Perm d, sign σ * term t x a b (ρ * σ)) =
      -(∑ σ : Perm d, sign σ * term t x a b σ) := by
    rw [← sum_neg_distrib]
    apply Fintype.sum_equiv (Equiv.mulLeft ρ)
    intro σ
    change sign σ * term t x a b (ρ * σ) = -(sign (ρ * σ) * term t x a b (ρ * σ))
    rw [hs,neg_mul,neg_neg]
  have hzero : (∑ σ : Perm d, sign σ *
      (term t x a b σ - term t x a b (ρ * σ))) = 0 := by
    unfold ρ
    simp_rw [string_diff t x a b hab,mul_sum]
    rw [sum_comm]
    apply sum_eq_zero
    intro k hk
    have hc := interior_cancel x a b k (mem_Ico.mp hk).1 (mem_Ico.mp hk).2
      (fun p i => (p i : ℂ) * t.T p)
    simp only [sub_mul,mul_sub,sum_sub_distrib]
    exact sub_eq_zero.mpr (hc.1.trans hc.2.symm)
  simp only [mul_sub,sum_sub_distrib,hshift] at hzero
  exact (mul_eq_zero.mp (show (2:ℂ) * (∑ σ : Perm d, sign σ * term t x a b σ) = 0 by
    rw [two_mul,← sub_neg_eq_add]; exact hzero)).resolve_left (by norm_num)

theorem radial_trace (t : Traces d) (x : Exponent d) :
    (∑ σ : Perm d, sign σ * (total t (point x σ) -
      cas (point x 1) * t.T (point x σ))) = 0 := by
  simp_rw [total_split, mul_left_comm (sign _) (2:ℂ), ← mul_sum]
  suffices (∑ σ : Perm d, sign σ *
      ∑ a : Ix d, ∑ b : Ix d, if a < b then term t x a b σ else 0) = 0 by
    rw [this,mul_zero]
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun a _ => ?_
  rw [sum_comm]
  refine sum_eq_zero fun b _ => ?_
  by_cases hab : a < b
  · simpa only [ite_eq_left hab] using term_cancel t x a b hab
  · simp [hab]

end FixedRank.Radial
