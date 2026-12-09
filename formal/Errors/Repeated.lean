import Errors.Distinct

/-! A mark chooses a distinct oversize row, but erasing the mark
removes just one occurrence. This distinction includes repeated rows. -/
namespace FixedRank.Errors
open Finset

variable {d g : ℕ} {s : Multiset (Slot d)} {v : Slot d}

def occ (g : ℕ) (s : Multiset (Slot d)) : ℕ :=
  (s.filter fun w => g < mass w).card

theorem over_card_le_occ (g : ℕ) (s : Multiset (Slot d)) :
    (over g s).card ≤ occ g s := by
  rw [over, ← Multiset.toFinset_filter, occ]
  exact Multiset.toFinset_card_le _

theorem over_card_eq_zero_iff (g : ℕ) (s : Multiset (Slot d)) :
    (over g s).card = 0 ↔ occ g s = 0 := by
  rw [over, ← Multiset.toFinset_filter, Finset.card_eq_zero, Multiset.toFinset_eq_empty,
    occ, Multiset.card_eq_zero]

theorem occ_eq_zero_iff (g : ℕ) (s : Multiset (Slot d)) :
    occ g s = 0 ↔ ∀ w ∈ s, mass w ≤ g := by
  simp only [occ, Multiset.card_eq_zero, Multiset.filter_eq_nil, not_lt]

theorem over_card_eq_one_of_occ_eq_one (h : occ g s = 1) : (over g s).card = 1 := by
  have hle := over_card_le_occ g s
  have hn := over_card_eq_zero_iff g s
  omega

theorem occ_cons_of_lt (s : Multiset (Slot d)) (hv : g < mass v) :
    occ g (v ::ₘ s) = occ g s + 1 := by
  unfold occ
  rw [Multiset.filter_cons_of_pos (p := fun w : Slot d => g < mass w) _ hv,
    Multiset.card_cons]

theorem occ_erase_add_one (hv : v ∈ over g s) :
    occ g (s.erase v) + 1 = occ g s := by
  obtain ⟨hm, hl⟩ := mem_over.mp hv
  rw [← occ_cons_of_lt (s.erase v) hl, Multiset.cons_erase hm]

theorem occ_erase_pos_iff (hv : v ∈ over g s) :
    1 ≤ occ g (s.erase v) ↔ 2 ≤ occ g s := by
  have := occ_erase_add_one hv
  omega

theorem sum_erase_indicator (g : ℕ) (s : Multiset (Slot d)) :
    (∑ w ∈ over g s, if 1 ≤ occ g (s.erase w) then (1 : ℤ) else 0) =
      if 2 ≤ occ g s then ((over g s).card : ℤ) else 0 := by
  by_cases h : 2 ≤ occ g s
  · rw [ite_eq_left h]
    calc
      _ = ∑ _w ∈ over g s, (1 : ℤ) := sum_congr rfl fun _ hw =>
        ite_eq_left ((occ_erase_pos_iff hw).mpr h)
      _ = _ := by rw [sum_const, nsmul_eq_mul, mul_one]
  · rw [ite_eq_right h]
    exact sum_eq_zero fun _ hw => ite_eq_right (mt (occ_erase_pos_iff hw).mp h)

theorem repeated_of_two (h : 2 ≤ occ g s) :
    ((over g s).card : ℤ) - 1 =
      (∑ w ∈ over g s, if 1 ≤ occ g (s.erase w) then (1 : ℤ) else 0) - 1 := by
  rw [sum_erase_indicator, ite_eq_left h]

/-- The extra distinct choices after the first are a marked count
minus the indicator of at least two oversize occurrences. -/
theorem repeated (g : ℕ) (s : Multiset (Slot d)) :
    (if occ g s = 0 then 0 else ((over g s).card : ℤ) - 1) =
      (∑ w ∈ over g s, if 1 ≤ occ g (s.erase w) then (1 : ℤ) else 0) -
        (if 2 ≤ occ g s then (1 : ℤ) else 0) := by
  rw [sum_erase_indicator]
  by_cases h : 2 ≤ occ g s
  · have hz : occ g s ≠ 0 := by omega
    simp only [ite_eq_left h, ite_eq_right hz]
  · simp only [ite_eq_right h, sub_zero]
    by_cases hz : occ g s = 0
    · exact ite_eq_left hz
    · rw [ite_eq_right hz, over_card_eq_one_of_occ_eq_one (show occ g s = 1 by omega)]
      simp

end FixedRank.Errors
