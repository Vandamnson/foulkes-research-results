import Errors.Distinct
import Errors.Universe
import Errors.Local

/-! Put the two orientations on a common finite set. The first correction
uses the number of distinct oversized values, including repeated rows once. -/
namespace FixedRank.Errors
open Finset Layers
noncomputable section
variable {d n g : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}

def remainder (n g : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) : ℤ :=
  (if FitsCore g (mass (tail l)) s then contribution n l s else 0) -
    ((1 - ((over g s).card : ℤ)) * weightTerm (tail l) s.sum - chargeSum n l s)

def errorSum (n g : ℕ) (l : Shape (d+2)) : ℤ :=
  ∑ s : Core (2*mass (tail l)) (2*mass (tail l)) (d+2), remainder n g l s.val

theorem charge_bound (h : chargeSum n l s ≠ 0) :
    mass s.sum + n + 1 ≤ mass (tail l) + s.card := by
  obtain ⟨ρ,_,hp⟩ := exists_ne_zero_of_sum_ne_zero h
  have hc : Charged n l s ρ := by
    by_contra hn
    exact hp (ite_eq_right hn)
  have := hc.total
  omega

theorem over_zero : (over g s).card = 0 ↔ ∀ v ∈ s, mass v ≤ g := by
  rw [card_eq_zero,eq_empty_iff_forall_notMem]
  simp only [mem_over,not_and,not_lt]

theorem few_exact (hl : Antitone l) (hc : s.card + l 2 ≤ n+1) (hk : s.card ≤ n)
    (ho : (over g s).card = 0) : remainder n g l s = 0 := by
  rw [remainder,ho,Nat.cast_zero,sub_zero,one_mul]
  split
  · exact sub_eq_zero.mpr (local_exact hl hc hk)
  · next hf =>
    have ht : mass (tail l) < mass s.sum :=
      lt_of_not_ge fun h => hf ⟨h,over_zero.mp ho⟩
    have hq : chargeSum n l s = 0 := by
      by_contra hn
      have := charge_bound hn
      omega
    rw [hq, weightTerm_zero _ _ ht.ne']
    omega

end
end FixedRank.Errors
