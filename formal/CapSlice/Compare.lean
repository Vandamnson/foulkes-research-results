import CapSlice.Sum

/-! A sufficient inequality for the remaining low second-row regime.
The cap may be reset to the second part for every outer degree. Only
the loss on the target is needed, and a single outer increment suffices. -/
namespace FixedRank.CapSlice
open Finset
noncomputable section
variable {d a b c : ℕ}

theorem outer_tail {n k m : ℕ} {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ n*k) (hnm : n ≤ m) :
    coeff n k l ≤ coeff m k l := by
  have h := outer_mono (lift_shape hl ht) hnm
  rw [coeff_eq_of_tail n k (tail_completeSlot _ _),
    coeff_eq_of_tail m k (tail_completeSlot _ _)] at h
  exact h

theorem source_free {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*(a+2)) (hab : a+1 < b)
    (hc : tail l 0 ≤ c) : coeff (a+1) b l ≤ coeff (a+1) c l := by
  rcases le_total b c with h|h
  · exact (capped hl (ht.trans (Nat.mul_le_mul_left (a+1) hab)) h).1
  · exact le_of_eq (coeff_cap _ _ hl hc h)

theorem single_rank {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*(a+2))
    (hab : a+1 < b) (hc : tail l 0 ≤ c) (hac : a+1 ≤ c) :
    coeff (a+2) c l - coeff (a+1) c l - ∑ k ∈ Ioc (a+1) c, (loss (a+1) k l : ℤ)
      ≤ coeff b (a+1) l - coeff (a+1) b l := by
  rw [Nat.mul_comm] at ht
  have hs := source_free hl (ht.trans_eq (Nat.mul_comm _ _)) hab hc
  have hg := total_loss (a:=a+1) hl ht hac
  have hm := outer_tail hl ht hab
  rw [hg,add_sub_right_comm,add_sub_cancel_right]
  exact sub_le_sub hm hs

theorem one_layer {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*(a+2))
    (hab : a+1 < b) (hc : tail l 0 ≤ c) (hac : a+1 ≤ c) :
    coeff (a+2) c l - coeff (a+1) c l - ∑ k ∈ Ioc (a+1) c, (cost (a+1) k l : ℤ)
      ≤ coeff b (a+1) l - coeff (a+1) b l := by
  apply le_trans _ (single_rank hl ht hab hc hac)
  exact sub_le_sub_left (sum_le_sum fun k _ => Int.ofNat_le.mpr (loss_le (a+1) k l)) _

theorem sufficient {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*(a+2))
    (hab : a+1 < b) (hr : a+1 ≤ tail l 0)
    (h : ∑ k ∈ Ioc (a+1) (tail l 0), (cost (a+1) k l : ℤ) ≤
      coeff (a+2) (tail l 0) l - coeff (a+1) (tail l 0) l) :
    Compare (a+1) b l := by
  exact sub_nonneg.mp ((sub_nonneg.mpr h).trans (one_layer hl ht hab le_rfl hr))

end
end FixedRank.CapSlice
