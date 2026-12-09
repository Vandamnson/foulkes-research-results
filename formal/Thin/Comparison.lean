import Thin.Scalar

/-! Exact comparison of the two orientations in the short-row range.
The difficult remaining question is the sign of this finite expansion. -/
namespace FixedRank.Thin
open Finset
noncomputable section
variable {d : ℕ}

def signedSeries (n g : ℕ) (l : Shape (d+2)) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+3)), (Equiv.Perm.sign σ : ℤ) *
    PowerSeries.coeff (l 1 + (σ 1).val) (∑ p : Marked l σ g, scalarSeries n p)

theorem schur_gap {a b : ℕ} {l : Shape (d+2)} {S U : Finset (Shape (d+2))}
    {c e : Shape (d+2) → ℤ} (hc : SchurExpansion a b S c) (he : SchurExpansion b a U e)
    (hab : a ≤ b) (hl : IsShape a b l) (hs : mass (tail (tail l)) ≤ a) :
    e l - c l = signedSeries b a l - signedSeries a b l := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl',scalar_formula hl hs,
    scalar_formula hl' (hs.trans hab)]
  rfl

end
end FixedRank.Thin
