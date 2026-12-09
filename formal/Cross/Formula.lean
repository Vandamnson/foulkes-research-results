import Cross.Extract
import Cross.Strips

/-! The exact two-strip expansion of the ordinary Schur coefficient.
No approximation is made in the binary series or in the transverse
alternation. The only extra condition here is a strict second-row gap. -/
namespace FixedRank.Cross
open Thin Finset
noncomputable section
variable {d n g x r : ℕ} {l : Shape (d+2)}

def corrected (n g : ℕ) (t : Shape d) : PowerSeries ℤ := both (rawSeries n g) t

theorem branch_eq (u : Shape d) (h : x+r+mass u = n*g) :
    branch (Series.weights n g) x r u =
      PowerSeries.coeff (r+(d+1)) (inner (rawSeries n g) u) := by
  rw [branch,inner_coeff]
  refine sum_congr rfl fun v _ => ?_
  split_ifs with hv
  · have := mass_le_of_vertical_kernel hv
    rw [minor_eq v (by omega)]
  · rfl

theorem coefficient (hl : IsShape n g l) (hgap : l 2 < l 1) :
    coeff n g l = PowerSeries.coeff (l 1+(d+1))
      ((1-PowerSeries.X) * corrected n g (tail (tail l))) := by
  rw [coeff_eq_alternant hl, ← cleared_dominant]
  change Series.clear (Series.weights n g) (shifted l) = _
  rw [two_heads _ (Series.weights_symmetric _ _ _)
    (fun p hp => (Series.weights_homogeneous _ _ _ p hp).1) l hl.1 hgap,
    corrected, both_difference _ (by omega)]
  refine sum_congr rfl fun u _ => ?_
  split_ifs with hu
  · have hm : mass l = n*g := hl.2
    have ht : mass (tail l) = l 1 + mass (tail (tail l)) := mass_tail (tail l)
    rw [mass_tail,ht] at hm
    have := mass_le_of_vertical_kernel hu
    rw [branch_eq u (by omega),branch_eq u (by omega)]
  · rfl

def gapSeries (a b : ℕ) (t : Shape d) : PowerSeries ℤ :=
  (1 - PowerSeries.X) * (corrected b a t - corrected a b t)

theorem gap {a b : ℕ} (hl : IsShape a b l) (hgap : l 2 < l 1) :
    coeff b a l - coeff a b l = PowerSeries.coeff (l 1+(d+1))
      (gapSeries a b (tail (tail l))) := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [coefficient hl' hgap,coefficient hl hgap,gapSeries,mul_sub,map_sub]

theorem schur_gap {a b : ℕ} {S T : Finset (Shape (d+2))} {c e : Shape (d+2) → ℤ}
    (hc : SchurExpansion a b S c) (he : SchurExpansion b a T e)
    (hl : IsShape a b l) (hgap : l 2 < l 1) :
    e l - c l = PowerSeries.coeff (l 1+(d+1)) (gapSeries a b (tail (tail l))) := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl']
  exact gap hl hgap

end
end FixedRank.Cross
