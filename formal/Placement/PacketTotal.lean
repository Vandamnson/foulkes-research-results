import Placement.Regroup
import Placement.PacketBound

/-! The three tests on the transverse functional bound the whole packet.
The tests selecting the four summands are constant on the packet. -/
namespace FixedRank.Placement
open Errors Layers Finset
noncomputable section
variable {d T : ℕ}

theorem packet_grouped (p : CoreSet T d) (l : Shape (d+2)) (n g : ℕ) :
    (∑ s ∈ packet p, grouped n g l s.val) =
      (if FitsCore g (mass (tail l)) p.val then
        ∑ s ∈ packet p, contribution n l s.val else 0) -
      (if occ g p.val = 1 then 0 else ∑ s ∈ packet p, weightTerm (tail l) s.val.sum) +
      (∑ s ∈ packet p, chargeSum n l s.val) +
      (if 1 ≤ occ g p.val ∧ g + mass p.val.sum < mass (tail l) then
        evaluate p l (numerator (0 : Shape d)) else 0) := by
  rw [evaluate, evalFamily_empty, ite_sum_zero, ite_zero_sum, ite_sum_zero,
    ← sum_sub_distrib, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun s hs => ?_
  have ht : tags s.val = tags p.val := (mem_filter.mp hs).2
  simp only [grouped, base, returned, tags_fits ht, tags_occ ht, tags_mass ht]

private theorem abs_gated {a b : ℤ} (P : Prop) [Decidable P] (h : |a| ≤ b) :
    |if P then a else 0| ≤ b := by
  split
  · exact h
  · rw [abs_zero]
    exact (abs_nonneg _).trans h

private theorem abs_skipped {a b : ℤ} (P : Prop) [Decidable P] (h : |a| ≤ b) :
    |if P then 0 else a| ≤ b := by
  split
  · rw [abs_zero]
    exact (abs_nonneg _).trans h
  · exact h

theorem packet_grouped_bound (p : CoreSet T d) (l : Shape (d+2)) (n g : ℕ)
    (U : ℤ) (hU : 0 ≤ U)
    (hc : ∀ (x : Fin (d+3)) (y : Fin (d+2)),
      |evaluate p l
        (timesH (mass (tail (tail l)) - mass (minorShape x y) - mass (tail p.val.sum))
          (numerator (minorShape x y)))| ≤ U)
    (hw : ∀ x : Fin (d+2), |evaluate p l (numerator (singleShape x))| ≤ U)
    (h0 : |evaluate p l (numerator (0 : Shape d))| ≤ U) :
    |∑ s ∈ packet p, grouped n g l s.val| ≤
      (2 * ((d+2 : ℕ) : ℤ) + ((d+3 : ℕ) : ℤ) * ((d+2 : ℕ) : ℤ) + 1) * U := by
  rw [packet_grouped]
  have h₁ := abs_gated (FitsCore g (mass (tail l)) p.val)
    (packet_contribution_bound p l n U hU hc)
  have h₂ := abs_skipped (occ g p.val = 1) (packet_weight_bound p l U hU hw)
  have h₃ := packet_charge_bound p l n U hU hw
  have h₄ := abs_gated (1 ≤ occ g p.val ∧ g + mass p.val.sum < mass (tail l)) h0
  calc
    _ ≤ ((d+3 : ℕ) : ℤ) * ((d+2 : ℕ) : ℤ) * U + ((d+2 : ℕ) : ℤ) * U +
          ((d+2 : ℕ) : ℤ) * U + U :=
      (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans
        (add_le_add ((abs_sub _ _).trans (add_le_add h₁ h₂)) h₃)) h₄)
    _ = _ := by ring

end
end FixedRank.Placement
