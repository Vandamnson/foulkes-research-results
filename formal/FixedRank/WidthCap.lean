import FixedRank.AdamsSum
import FixedRank.SlotRecurrence
import FixedRank.SlotSymmetry
import FixedRank.SlotSplit
import FixedRank.Reduction

/-! The cap on positive tail slots can be reduced all the way to the
second row, for arbitrary outer degree. In particular, in the narrow
range the source excess over the square is zero. -/
namespace FixedRank
open Finset
variable {d a b k : ℕ}

/-- Every positive stratum of degree-b slots cancels separately,
including when the same monomial occurs more than once. -/
theorem oversized_stratum (l : Shape (d+1)) (hl : Antitone (tail l))
    (hb : tail l 0 < b) (hk : 0 < k) (hka : k ≤ a) :
    tailAlt (slotWeight a b k) (shifted (tail l)) = 0 := by
  have htop : shifted (tail l) 0 < (b : ℤ) := by simpa [shifted] using hb
  exact tailAlt_zero_of_recurrence _ (shifted_strict hl) htop hk _
    (fun m => slotWeight (a-m) b (k-m))
    (fun y => slot_recurrence a b k y (by omega) hka)
    (fun _ => slotWeight_perm _ _ _) (fun _ => slotWeight_lower _ _ _)

theorem coeff_cap_step (a b : ℕ) (l : Shape (d+1))
    (hl : Antitone (tail l)) (hb : tail l 0 ≤ b) :
    coeff a (b+1) l = coeff a b l := by
  rw [coeff_by_slot_count, coeff_zero_slot a b]
  rw [sum_eq_single 0]
  · rfl
  · intro k _ hk
    exact oversized_stratum (k := k.val) l hl (by omega) (Nat.pos_of_ne_zero (fun h => hk (Fin.ext h))) (Nat.le_of_lt_succ k.isLt)
  · simp

theorem coeff_cap (a : ℕ) (l : Shape (d+1))
    (hl : Antitone (tail l)) (hk : tail l 0 ≤ k) (hb : k ≤ b) :
    coeff a b l = coeff a k l := by
  induction b, hb using Nat.le_induction with
  | base => rfl
  | succ b h ih => exact (coeff_cap_step a b l hl (hk.trans h)).trans ih

theorem inner_increment_zero (l : Shape (d+1)) (hl : Antitone (tail l))
    (ha : tail l 0 ≤ a) (hab : a ≤ b) :
    increment a b a l = 0 := by
  have h := coeff_cap a l hl ha hab
  have hs := coeff_split le_rfl hab l
  omega

theorem Sample.narrow_iff (x : Sample d) (hx : x.Admissible) (hr : x.r ≤ x.a) :
    x.Gain ↔ 0 ≤ increment x.b x.a x.a x.l := by
  have ht : Antitone (tail x.l) := fun _ _ hij => hx.2.2.1.1 (Fin.succ_le_succ_iff.mpr hij)
  have hw : tail x.l 0 ≤ x.a := hr
  unfold Gain
  rw [inner_increment_zero x.l ht hw hx.2.1.le]

end FixedRank
