import FixedRank.RadialBase
import Mathlib.Algebra.Order.Rearrangement
import Mathlib.Tactic.Linarith

/-! The shifted dominant label is the unique lowest Casimir value
among the exponents tested by the Weyl sum. -/
namespace FixedRank.Radial
open Finset
variable {d : ℕ}

def casInt (p : Exponent d) : ℤ :=
  ∑ i, ((p i)^2 + ((d : ℤ) - 2 * (i.val : ℤ)) * p i)

theorem cas_cast (p : Exponent d) : (casInt p : ℂ) = cas p := by
  unfold casInt cas
  push_cast
  rfl

theorem cas_gap (x : Exponent d) (hx : StrictAnti x) (σ : Perm d) (hs : σ ≠ 1) :
    casInt (point x 1) < casInt (point x σ) := by
  let g : Ix d → ℤ := fun i => i.val
  have hg : Monotone g := fun _ _ h => Int.ofNat_le.mpr h
  have hmin : ∑ i, x i * g i ≤ ∑ i, x i * g (σ i) :=
    (hx.antitone.antivary hg).sum_mul_le_sum_mul_comp_perm (σ := σ)
  have hsums := Equiv.sum_comp σ g
  have hsq : 0 < ∑ i, (g (σ i) - g i)^2 := by
    have hex : ∃ i, σ i ≠ i := by
      by_contra! hn
      exact hs (Equiv.ext hn)
    obtain ⟨i,hi⟩ := hex
    have hh : g (σ i) - g i ≠ 0 :=
      sub_ne_zero.mpr fun he => hi (Fin.ext (Int.ofNat_inj.mp he))
    exact sum_pos' (fun j _ => sq_nonneg _) ⟨i,mem_univ _,sq_pos_of_ne_zero hh⟩
  have he : casInt (point x σ) - casInt (point x 1) =
      (∑ i, (g (σ i) - g i)^2) +
      2*((∑ i, x i * g (σ i)) - ∑ i, x i * g i) +
      (d : ℤ) * ((∑ i, g (σ i)) - ∑ i, g i) := by
    unfold casInt
    rw [← sum_sub_distrib,← sum_sub_distrib,← sum_sub_distrib,mul_sum,mul_sum,
      ← sum_add_distrib,← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    simp only [point,Equiv.Perm.one_apply,g]
    ring
  rw [hsums,sub_self,mul_zero,add_zero] at he
  linarith

end FixedRank.Radial
