import Layers.Restriction
import FixedRank.Schur

/-! State the interior comparison in ordinary Schur coordinates. The
two-row equality covers the case when the third coordinate vanishes. -/
namespace FixedRank
variable {d a b : ℕ} {l : Shape (d+2)}

theorem tail_third_compare (ha : 1 ≤ a) (hab : a ≤ b) (hl : Antitone l)
    (hu : mass (tail l) + l 2 ≤ 2*a+2) : Compare a b l := by
  rcases hab.eq_or_lt with he|hlt
  · subst b
    exact le_rfl
  by_cases hs : 0 < l 2
  · exact Layers.interior_compare ha hlt hl (by omega) hu
  apply le_of_eq
  apply two_rows_coeff
  intro i hi
  have hle : (2 : Fin (d+3)) ≤ i := by
    change (2 : Fin (d+3)).val ≤ i.val
    simpa [Nat.mod_eq_of_lt (show 2 < d+3 by omega)] using hi
  exact Nat.eq_zero_of_le_zero ((hl hle).trans (Nat.le_of_not_gt hs))

theorem schur_tail_third {S T : Finset (Shape (d+2))} {c e : Shape (d+2) → ℤ}
    (hc : SchurExpansion a b S c) (he : SchurExpansion b a T e)
    (ha : 1 ≤ a) (hab : a ≤ b) (hl : IsShape a b l)
    (hu : mass (tail l) + l 2 ≤ 2*a+2) : c l ≤ e l := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl']
  exact tail_third_compare ha hab hl.1 hu

end FixedRank
