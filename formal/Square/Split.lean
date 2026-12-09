import Layers.Core

/-! Slice a multiset of quadratic monomials at the first variable.
Deleting that variable leaves zero slots, coordinate units and quadratic
slots. Padding restores the zero slots, and the sum of all coordinate
units determines their multiset. -/

namespace FixedRank.Square
open Multiset Layers
noncomputable section
variable {k d : ℕ}

abbrev PairRows (k d : ℕ) :=
  {s : Multiset (Shape (d+1)) // s.card = k ∧ ∀ v ∈ s, mass v = 2}

abbrev SplitRows (k d : ℕ) :=
  {z : Multiset (Shape d) × Shape d //
    (∀ v ∈ z.1, mass v = 2) ∧ z.1.card + mass z.2 ≤ k}

private abbrev PositiveRows (k d : ℕ) :=
  {s : Multiset (Shape d) // Fits k 2 s}

private theorem trim_fits (s : PairRows k d) : Fits k 2 (trim (s.val.map tail)) := by
  refine ⟨(Multiset.card_le_card (Multiset.filter_le _ _)).trans_eq
    ((Multiset.card_map _ _).trans s.property.1), ?_⟩
  intro v hv
  obtain ⟨hm, hn⟩ := Multiset.mem_filter.mp hv
  constructor
  · apply Nat.pos_of_ne_zero
    intro hz
    apply hn
    funext i
    exact Nat.eq_zero_of_le_zero ((slot_le_mass v i).trans_eq hz)
  · obtain ⟨w, hw, rfl⟩ := Multiset.mem_map.mp hm
    have he := s.property.2 w hw
    rw [mass_tail] at he
    omega

private def trimEquiv (k d : ℕ) : PairRows k d ≃ PositiveRows k d where
  toFun s := ⟨trim (s.val.map tail), trim_fits s⟩
  invFun t := ⟨(pad k t.val).map (completeSlot 2), by
    constructor
    · rw [card_map, pad, card_add, card_replicate, Nat.add_sub_of_le t.property.1]
    · apply all_complete
      intro v hv
      rcases mem_add.mp hv with hv | hv
      · exact (t.property.2 v hv).2
      · rw [eq_of_mem_replicate hv]
        simp [mass]⟩
  left_inv s := by
    apply Subtype.ext
    change (pad k (trim (s.val.map tail))).map (completeSlot 2) = s.val
    have hp : pad k (trim (s.val.map tail)) = s.val.map tail := by
      have he := pad_trim (s.val.map tail)
      rw [card_map, s.property.1] at he
      exact he
    rw [hp, map_map]
    exact (Multiset.map_congr rfl (fun v hv => completeSlot_tail (s.property.2 v hv))).trans
      (Multiset.map_id' _)
  right_inv t := by
    apply Subtype.ext
    change trim (((pad k t.val).map (completeSlot 2)).map tail) = t.val
    rw [map_map]
    have he : tail ∘ (completeSlot 2 : Shape d → Shape (d+1)) = id :=
      funext fun v => tail_completeSlot 2 v
    rw [he, Multiset.map_id, trim_pad t.property]

private theorem split_bound (s : PositiveRows k d) :
    (big s.val).card + mass (small s.val).sum ≤ k := by
  have h := congrArg Multiset.card (restore_slots s.property)
  rw [card_add, card_units] at h
  exact h.le.trans s.property.1

private theorem combine_fits (z : SplitRows k d) : Fits k 2 (z.val.1 + units z.val.2) := by
  refine ⟨by rw [card_add, card_units]; exact z.property.2, ?_⟩
  intro v hv
  rcases mem_add.mp hv with hv | hv
  · rw [z.property.1 v hv]
    decide
  · rw [units_mem_one z.val.2 v hv]
    decide

private def unitsEquiv (k d : ℕ) : PositiveRows k d ≃ SplitRows k d where
  toFun s := ⟨(big s.val, (small s.val).sum), by
    refine ⟨?_, split_bound s⟩
    intro v hv
    obtain ⟨hm, hle⟩ := mem_filter.mp hv
    exact Nat.le_antisymm (s.property.2 v hm).2 hle⟩
  invFun z := ⟨z.val.1 + units z.val.2, combine_fits z⟩
  left_inv s := Subtype.ext (restore_slots s.property)
  right_inv z := by
    let c : Core 2 (mass z.val.1.sum) (d+1) :=
      ⟨z.val.1, le_rfl, fun v hv => ⟨(z.property.1 v hv).ge, (z.property.1 v hv).le⟩⟩
    have hb : big (z.val.1 + units z.val.2) = z.val.1 := big_core c z.val.2
    have hs := split_slots (z.val.1 + units z.val.2)
    rw [hb] at hs
    apply Subtype.ext
    exact Prod.ext hb ((congrArg Multiset.sum (add_left_cancel hs)).trans (units_sum z.val.2))

/-- Separate the quadratic tail slots and the sum of the linear tail slots.
The inverse also restores the missing pure first-variable squares. -/
def splitEquiv (k d : ℕ) : PairRows k d ≃ SplitRows k d :=
  (trimEquiv k d).trans (unitsEquiv k d)

theorem splitEquiv_weight (s : PairRows k d) :
    tail s.val.sum = (splitEquiv k d s).val.1.sum + (splitEquiv k d s).val.2 := by
  let t := trim (s.val.map tail)
  change tail s.val.sum = (big t).sum + (small t).sum
  rw [← Multiset.sum_add, split_slots]
  exact ((trim_sum (s.val.map tail)).trans (tail_sum s.val)).symm

end
end FixedRank.Square
