import Thin.MarkedFormula
import Thin.Fractions

/-! In the thin range, the transverse count bound removes the outer
cutoff. Each Weyl summand is then an ordinary power-series coefficient.
Keeping the shift on the series avoids truncating a negative exponent. -/
namespace FixedRank.Thin
open Finset PowerSeries
noncomputable section
variable {d g n : ℕ} {l : Shape (d+2)} {σ : Equiv.Perm (Fin (d+3))}

def scalarSeries (n : ℕ) (p : Marked l σ g) : PowerSeries ℤ :=
  ∑ j ∈ range (g+1), (-1 : PowerSeries ℤ)^j *
    X^(posSum p.val 0 + 1 + (j*(n-p.val.card)+j*(j+1)/2)) *
      invD j * invD (g-j)

theorem scalar_eq (n : ℕ) (p : Marked l σ g) :
    scalarSeries n p = X^(posSum p.val 0 + 1) * gaussian (n-p.val.card) g := by
  rw [partial_fractions,mul_sum,scalarSeries]
  refine sum_congr rfl fun j _ => ?_
  rw [pow_add X (posSum p.val 0 + 1)]
  ac_rfl

theorem scalar_term (h : mass (tail (tail l)) ≤ n) (p : Marked l σ g) :
    rectangleTerm n p = PowerSeries.coeff (l 1 + (σ 1).val) (scalarSeries n p) := by
  rw [scalar_eq,coeff_X_pow_mul',rectangleTerm]
  simp only [(pos_card_le p.property).trans h,true_and]

theorem scalar_formula (hl : IsShape n g l) (h : mass (tail (tail l)) ≤ n) :
    FixedRank.coeff n g l =
      ∑ σ : Equiv.Perm (Fin (d+3)), (Equiv.Perm.sign σ : ℤ) *
        PowerSeries.coeff (l 1 + (σ 1).val) (∑ p : Marked l σ g, scalarSeries n p) := by
  rw [marked_formula hl]
  refine sum_congr rfl fun σ _ => ?_
  rw [map_sum]
  exact congrArg ((Equiv.Perm.sign σ : ℤ) * ·) (sum_congr rfl fun p _ => scalar_term h p)

end
end FixedRank.Thin
