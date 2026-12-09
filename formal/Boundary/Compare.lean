import Boundary.Pay
import Boundary.Parameters
import Boundary.Gap

/-! In the frontier of the fixed-rank problem the second part is
at least b. This removes the two exceptional cases of short strips
in the unrestricted boundary calculation. -/
namespace FixedRank.Boundary
open Layers Square
variable {d a b : ℕ} {l : Shape (d+2)}

theorem boundary_compare (ha : 3 ≤ a) (hab : a < b) (hw : b ≤ l 1)
    (hl : Antitone l) (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2) :
    Compare a b l := by
  have hτ : Antitone (tail (tail l)) := fun _ _ h =>
    hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))
  unfold Compare
  rw [← sub_nonneg,corrected_gap (by omega) hab hl ht hu,
    square_coeff _ _ (edge_isShape hl ht),sub_nonneg]
  change (if AllEven (edgeShape l) then (1 : ℤ) else 0) ≤
    gainSum (mass (tail l)) a b (l 1) (tail (tail l))
  split
  next he =>
    have ho : Even (l 1 + 1) := by simpa only [edgeShape_zero] using he 0
    have hh (i : Fin d) : Even (l i.succ.succ.succ) := by
      simpa only [edgeShape_succ] using he i.succ
    obtain ⟨c,j,m,hac,hlo,hhi,hm,hex⟩ := parameters ha hab hw hl ht hu ho hh
    exact gain_one hac hlo hhi hm hτ hex
  next => exact gain_nonneg _ _ _ _ hτ

theorem schur_boundary {S U : Finset (Shape (d+2))} {c e : Shape (d+2) → ℤ}
    (hc : SchurExpansion a b S c) (he : SchurExpansion b a U e)
    (ha : 3 ≤ a) (hab : a < b) (hw : b ≤ l 1) (hl : IsShape a b l)
    (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2) :
    c l ≤ e l := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl']
  exact boundary_compare ha hab hw hl.1 ht hu

end FixedRank.Boundary
