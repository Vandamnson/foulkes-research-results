import Thin.Residual
import Thin.Gaussian
import FixedRank.Schur

/-! A finite form of the two-letter expansion. The remaining slots
give the Gaussian polynomial, including its exact shift and truncation.
All identities here hold before taking any asymptotic limit. -/
namespace FixedRank.Thin
open Finset
noncomputable section
variable {d g n : ℕ} {l : Shape (d+2)} {σ : Equiv.Perm (Fin (d+3))}

instance markedFintype (l : Shape (d+2)) (σ : Equiv.Perm (Fin (d+3))) (g : ℕ) :
    Fintype (Marked l σ g) := Fintype.ofFinite _

def rectangleTerm (n : ℕ) (p : Marked l σ g) : ℤ :=
  if p.val.card ≤ n ∧ posSum p.val 0 + 1 ≤ l 1 + (σ 1).val then
    PowerSeries.coeff (l 1 + (σ 1).val - (posSum p.val 0 + 1)) (gaussian (n-p.val.card) g)
  else 0

theorem marked_weight (hl : IsShape n g l) (σ : Equiv.Perm (Fin (d+3))) :
    (Nat.card (Full n g l σ) : ℤ) = ∑ p : Marked l σ g, rectangleTerm n p := by
  rw [Nat.card_congr (fiberEquiv hl σ),Nat.card_sigma,Nat.cast_sum]
  refine sum_congr rfl fun p _ => ?_
  rw [card_remainder,rectangleTerm,gaussian_coeff]
  split <;> simp

theorem marked_formula (hl : IsShape n g l) :
    coeff n g l = ∑ σ : Equiv.Perm (Fin (d+3)), (Equiv.Perm.sign σ : ℤ) *
      ∑ p : Marked l σ g, rectangleTerm n p := by
  rw [coeff_eq_alternant hl,alternant]
  exact sum_congr rfl fun σ _ => congrArg ((Equiv.Perm.sign σ : ℤ) * ·) (marked_weight hl σ)

theorem marked_schur {S : Finset (Shape (d+2))} {c : Shape (d+2) → ℤ}
    (hc : SchurExpansion n g S c) (hl : IsShape n g l) :
    c l = ∑ σ : Equiv.Perm (Fin (d+3)), (Equiv.Perm.sign σ : ℤ) *
      ∑ p : Marked l σ g, rectangleTerm n p := by
  rw [← schur_extraction hc hl,marked_formula hl]

end
end FixedRank.Thin
