import FixedRank.GridWeight

/-! The highest-weight space lies inside its weight space. These
bounds compare the Schur and monomial coefficients at the same shape. -/
namespace FixedRank.Extraction
open Radial.Words
variable {d a b : ℕ} {l : Shape d}

theorem coeff_nonneg (hl : IsShape a b l) : 0 ≤ coeff a b l := by
  rw [grid_highest_coeff a b l hl]
  exact Int.natCast_nonneg _

theorem coeff_le_weightCount (hl : IsShape a b l) :
    coeff a b l ≤ (weightCount a b (fun i => (l i : ℤ)) : ℤ) := by
  rw [grid_highest_coeff a b l hl, ← grid_weight_count]
  exact_mod_cast (Submodule.finrank_le ((gridAction a b d).highest (fun i => l i)))

end FixedRank.Extraction
