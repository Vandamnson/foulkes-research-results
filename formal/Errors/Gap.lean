import Errors.Uncapped
import Errors.Remainder
import Boundary.Pay

/-! Exact positive leading term plus two explicit signed remainders.
Only the third row needs a bound. In particular there is no upper bound
on the total mass below the first row. -/
namespace FixedRank.Errors
open Finset Layers Boundary
noncomputable section
variable {d a b : ℕ} {l : Shape (d+2)}

theorem main_sum (ha : 1 ≤ a) (hab : a ≤ b) (hl : Antitone l) (hu : l 2 ≤ a) :
    (∑ s : Core (2*mass (tail l)) (2*mass (tail l)) (d+2),
       (chargeSum a l s.val - chargeSum b l s.val -
        (((over a s.val).card : ℤ) - ((over b s.val).card : ℤ)) *
          weightTerm (tail l) s.val.sum)) =
      gainSum (mass (tail l)) a b (l 1) (tail (tail l)) := by
  have hl' : Antitone (tail l) := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
  rw [sum_sub_distrib,sum_sub_distrib,uncapped_charge,uncapped_charge,
    over_diff ha hab (tail l) hl' hu,← empty_window,← sum_sub_distrib,← sum_sub_distrib]
  refine sum_congr rfl fun p _ => ?_
  rw [pair_diff hab]
  by_cases hz : p.2.val.card = 0 <;> simp [hz,active,window]

theorem gap (ha : 1 ≤ a) (hab : a ≤ b) (hl : Antitone l) (hu : l 2 ≤ a) :
    coeff b a l - coeff a b l =
      gainSum (mass (tail l)) a b (l 1) (tail (tail l)) +
        (errorSum b a l - errorSum a b l) := by
  rw [enlarged_coeff b a ha, enlarged_coeff a b (ha.trans hab), ← main_sum ha hab hl hu,
    errorSum,errorSum,← sum_sub_distrib,← sum_sub_distrib,← sum_add_distrib]
  refine sum_congr rfl fun s _ => ?_
  unfold remainder
  ring

theorem schur_gap {S U : Finset (Shape (d+2))} {c e : Shape (d+2) → ℤ}
    (hc : SchurExpansion a b S c) (he : SchurExpansion b a U e)
    (ha : 1 ≤ a) (hab : a ≤ b) (hl : IsShape a b l) (hu : l 2 ≤ a) :
    e l - c l = gainSum (mass (tail l)) a b (l 1) (tail (tail l)) +
      (errorSum b a l - errorSum a b l) := by
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
  rw [← schur_extraction hc hl,← schur_extraction he hl']
  exact gap ha hab hl.1 hu

theorem comparison_iff (ha : 1 ≤ a) (hab : a ≤ b) (hl : Antitone l) (hu : l 2 ≤ a) :
    coeff a b l ≤ coeff b a l ↔
      errorSum a b l - errorSum b a l ≤ gainSum (mass (tail l)) a b (l 1) (tail (tail l)) := by
  have := gap ha hab hl hu
  omega

end
end FixedRank.Errors
