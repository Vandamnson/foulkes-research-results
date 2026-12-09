import FixedRank.Alternant
import FixedRank.Binary

/-! An unpadded multiset of degree-g rows splits into the rows using a
transverse letter and the remaining binary rows. Every row retains its
second exponent. Its first exponent is determined by the degree. -/
namespace FixedRank.Thin
open Multiset
noncomputable section
variable {d g : ℕ}

/-- A positive row records the second exponent and the transverse exponents. -/
abbrev Pos (d g : ℕ) :=
  {v : Shape (d+1) // 0 < mass (tail v) ∧ mass v ≤ g}

abbrev Rows (d g : ℕ) :=
  {s : Multiset (Shape (d+2)) // ∀ v ∈ s, mass v = g}

def posSum (p : Multiset (Pos d g)) : Shape (d+1) := (p.map Subtype.val).sum

private def binarySlot (d : ℕ) (i : Fin (g+1)) : Shape (d+1) :=
  Fin.cons i.val (0 : Shape d)

private theorem binarySlot_zero (d : ℕ) (i : Fin (g+1)) :
    binarySlot d i 0 = i.val := by simp [binarySlot]

private theorem binarySlot_tail (d : ℕ) (i : Fin (g+1)) :
    tail (binarySlot d i) = 0 := by
  funext j
  simp [tail, binarySlot]

private theorem binarySlot_injective (d g : ℕ) :
    Function.Injective (binarySlot (g := g) d) := by
  intro i j he
  apply Fin.ext
  rw [← binarySlot_zero d i, ← binarySlot_zero d j, he]

private def mergeSlots (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    Multiset (Shape (d+1)) :=
  p.map Subtype.val + q.map (binarySlot d)

private theorem mergeSlots_bound (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    ∀ v ∈ mergeSlots p q, mass v ≤ g := by
  intro v hv
  rcases mem_add.mp hv with h | h
  · obtain ⟨u, _, rfl⟩ := mem_map.mp h
    exact u.property.2
  · obtain ⟨i, _, rfl⟩ := mem_map.mp h
    rw [mass_tail, binarySlot_zero, binarySlot_tail]
    have hi : i.val ≤ g := Nat.le_of_lt_succ i.isLt
    simpa [mass] using hi

private theorem positive_part (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    (mergeSlots p q).filter (fun v => 0 < mass (tail v)) = p.map Subtype.val := by
  have hp : ∀ v ∈ p.map Subtype.val, 0 < mass (tail v) := by
    intro v hv
    obtain ⟨u, _, rfl⟩ := mem_map.mp hv
    exact u.property.1
  have hq : (q.map (binarySlot d)).filter (fun v => 0 < mass (tail v)) = 0 := by
    apply filter_eq_nil.mpr
    intro v hv
    obtain ⟨i, _, rfl⟩ := mem_map.mp hv
    simp [binarySlot_tail, mass]
  rw [mergeSlots, filter_add, filter_eq_self.mpr hp, hq, add_zero]

private theorem mergeSlots_exists (s : Multiset (Shape (d+1))) (hs : ∀ v ∈ s, mass v ≤ g) :
    ∃ (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))), mergeSlots p q = s := by
  induction s using Multiset.induction_on with
  | empty => exact ⟨0, 0, by simp [mergeSlots]⟩
  | cons v s ih =>
    obtain ⟨p, q, he⟩ := ih (fun u hu => hs u (mem_cons_of_mem hu))
    rw [mergeSlots] at he
    have hv := hs v (mem_cons_self _ _)
    by_cases hp : 0 < mass (tail v)
    · let u : Pos d g := ⟨v, hp, hv⟩
      refine ⟨u ::ₘ p, q, ?_⟩
      rw [mergeSlots, map_cons, cons_add]
      exact congrArg (fun t => v ::ₘ t) he
    · let i : Fin (g+1) := ⟨v 0, Nat.lt_succ_of_le ((slot_le_mass v 0).trans hv)⟩
      have hi : binarySlot d i = v := by
        funext j
        cases j using Fin.cases with
        | zero => exact binarySlot_zero d i
        | succ j =>
          have hu : v j.succ ≤ mass (tail v) := slot_le_mass (tail v) j
          rw [binarySlot, Fin.cons_succ, Pi.zero_apply]
          omega
      exact ⟨p, i ::ₘ q, by rw [mergeSlots, map_cons, add_cons, hi, he]⟩

def joinRows (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) : Rows d g :=
  ⟨(mergeSlots p q).map (completeSlot g), all_complete g (mergeSlots_bound p q)⟩

private theorem joinRows_drop (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    (joinRows p q).val.map tail = mergeSlots p q := by
  change ((mergeSlots p q).map (completeSlot g)).map tail = _
  rw [map_map]
  simp

private theorem joinRows_bijective (d g : ℕ) :
    Function.Bijective (fun t : Multiset (Pos d g) × Multiset (Fin (g+1)) =>
      joinRows t.1 t.2) := by
  constructor
  · rintro ⟨p, q⟩ ⟨r, t⟩ he
    have h : (joinRows p q).val.map tail = (joinRows r t).val.map tail :=
      congrArg (fun s : Rows d g => s.val.map tail) he
    rw [joinRows_drop, joinRows_drop] at h
    have hp := congrArg (Multiset.filter (fun v : Shape (d+1) => 0 < mass (tail v))) h
    rw [positive_part, positive_part] at hp
    rw [mergeSlots, mergeSlots, hp] at h
    exact Prod.ext (Multiset.map_injective Subtype.val_injective hp)
      (Multiset.map_injective (binarySlot_injective d g) (add_left_cancel h))
  · intro s
    have hs : ∀ v ∈ s.val.map tail, mass v ≤ g := by
      intro v hv
      obtain ⟨u, hu, rfl⟩ := mem_map.mp hv
      have hm := s.property u hu
      rw [mass_tail] at hm
      omega
    obtain ⟨p, q, he⟩ := mergeSlots_exists _ hs
    refine ⟨(p, q), Subtype.ext ?_⟩
    change (mergeSlots p q).map (completeSlot g) = s.val
    rw [he, map_map]
    exact (Multiset.map_congr rfl fun v hv => completeSlot_tail (s.property v hv)).trans
      (Multiset.map_id' _)

def splitEquiv (d g : ℕ) :
    Rows d g ≃ Multiset (Pos d g) × Multiset (Fin (g+1)) :=
  (Equiv.ofBijective _ (joinRows_bijective d g)).symm

@[simp] theorem split_joinRows (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    splitEquiv d g (joinRows p q) = (p, q) :=
  (splitEquiv d g).apply_symm_apply (p, q)

@[simp] theorem joinRows_split (s : Rows d g) :
    joinRows (splitEquiv d g s).1 (splitEquiv d g s).2 = s :=
  (splitEquiv d g).symm_apply_apply s

theorem joinRows_card (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    (joinRows p q).val.card = p.card + q.card := by
  change ((mergeSlots p q).map (completeSlot g)).card = _
  rw [card_map, mergeSlots, card_add, card_map, card_map]

private theorem joinRows_tail (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    tail (joinRows p q).val.sum = posSum p + (q.map (binarySlot d)).sum := by
  rw [← tail_sum, joinRows_drop, mergeSlots, Multiset.sum_add, posSum]

theorem joinRows_second (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) :
    (joinRows p q).val.sum 1 = posSum p 0 + (q.map Fin.val).sum := by
  have hb : (q.map (binarySlot d)).sum 0 = (q.map Fin.val).sum := by
    induction q using Multiset.induction_on with
    | empty => rfl
    | cons i q ih =>
      rw [map_cons, sum_cons, Pi.add_apply, binarySlot_zero, ih, map_cons, sum_cons]
  have h := congrFun (joinRows_tail p q) 0
  change (joinRows p q).val.sum 1 = posSum p 0 + (q.map (binarySlot d)).sum 0 at h
  rwa [hb] at h

theorem joinRows_later (p : Multiset (Pos d g)) (q : Multiset (Fin (g+1))) (i : Fin (d+1)) :
    (joinRows p q).val.sum i.succ.succ = posSum p i.succ := by
  have hb : (q.map (binarySlot d)).sum i.succ = 0 := by
    induction q using Multiset.induction_on with
    | empty => rfl
    | cons j q ih =>
      rw [map_cons, sum_cons, Pi.add_apply, ih, add_zero]
      exact congrFun (binarySlot_tail d j) i
  have h := congrFun (joinRows_tail p q) i.succ
  change (joinRows p q).val.sum i.succ.succ =
    posSum p i.succ + (q.map (binarySlot d)).sum i.succ at h
  rwa [hb, add_zero] at h

theorem split_card (s : Rows d g) :
    s.val.card = (splitEquiv d g s).1.card + (splitEquiv d g s).2.card :=
  (congrArg (fun r : Rows d g => r.val.card) (joinRows_split s).symm).trans
    (joinRows_card _ _)

theorem split_second (s : Rows d g) :
    s.val.sum 1 = posSum (splitEquiv d g s).1 0 + ((splitEquiv d g s).2.map Fin.val).sum :=
  (congrArg (fun r : Rows d g => r.val.sum 1) (joinRows_split s).symm).trans
    (joinRows_second _ _)

theorem split_later (s : Rows d g) (i : Fin (d+1)) :
    s.val.sum i.succ.succ = posSum (splitEquiv d g s).1 i.succ :=
  (congrArg (fun r : Rows d g => r.val.sum i.succ.succ) (joinRows_split s).symm).trans
    (joinRows_later _ _ i)

end
end FixedRank.Thin
