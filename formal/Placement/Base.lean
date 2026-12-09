import Errors.Support
import Placement.Transverse

/-! Remove the distinct-value mark before summing over a profile. The
residual test depends only on the number of oversized occurrences. -/
namespace FixedRank.Placement
open Finset Errors Layers
noncomputable section
variable {d n g : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}

def base (n g : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) : ℤ :=
  (if FitsCore g (mass (tail l)) s then contribution n l s else 0) -
    (if occ g s = 1 then 0 else weightTerm (tail l) s.sum) + chargeSum n l s

def markedCount (g : ℕ) (s : Multiset (Slot d)) : ℤ :=
  ∑ w ∈ over g s, if 1 ≤ occ g (s.erase w) then (1 : ℤ) else 0

theorem split_base (n g : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) :
    remainder n g l s = base n g l s + markedCount g s * weightTerm (tail l) s.sum := by
  rw [remainder,base,markedCount,sum_erase_indicator]
  by_cases hz : occ g s = 0
  · rw [(over_card_eq_zero_iff g s).mpr hz,hz]
    norm_num
    ring
  by_cases ho : occ g s = 1
  · rw [over_card_eq_one_of_occ_eq_one ho,ho]
    norm_num
  · rw [ite_eq_right ho,ite_eq_left (show 2 ≤ occ g s by omega)]
    ring

theorem base_tail (he : base n g l s ≠ 0) :
    mass (tail s.sum) ≤ mass (tail (tail l)) := by
  by_contra hn
  have hc : contribution n l s = 0 := by
    by_contra h; exact hn (contribution_tail h)
  have hw : weightTerm (tail l) s.sum = 0 := by
    by_contra h; exact hn (weight_tail (l:=l) (s:=s) h)
  have hq : chargeSum n l s = 0 := by
    by_contra h; exact hn (charge_tail h)
  exact he (by simp [base,hc,hw,hq])

theorem base_support (hl : Antitone l) (h : base n g l s ≠ 0) :
    (occ g s = 0 ∧ crowded n (l 2) (mass (tail l)) s.card (mass s.sum)) ∨
    (1 ≤ occ g s ∧ mass s.sum + n + 1 ≤ mass (tail l) + s.card) ∨
    (2 ≤ occ g s ∧ mass s.sum = mass (tail l)) := by
  by_cases ho : occ g s = 0
  · apply support hl
    rw [split_base,markedCount,sum_erase_indicator,ho]
    simpa using h
  have hf : ¬ FitsCore g (mass (tail l)) s :=
    fun h' => ho ((occ_eq_zero_iff g s).mpr h'.2)
  rw [base,ite_eq_right hf] at h
  by_cases hq : chargeSum n l s = 0
  · refine Or.inr (Or.inr ⟨?_,?_⟩)
    · by_contra hn
      rw [ite_eq_left (show occ g s = 1 by omega),hq] at h
      simp at h
    · apply weightTerm_mass
      intro hw
      simp [hw,hq] at h
  · exact Or.inr (Or.inl ⟨by omega,charge_bound hq⟩)

end
end FixedRank.Placement
