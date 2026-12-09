import Layers.Core

/-! Removing one unit of first-coordinate charge from each nonunit slot.
Zero first coordinates contribute the negative-charge letters. Positive
first coordinates leave either a nonunit or a coordinate unit. -/
namespace FixedRank.Layers
open Multiset
variable {d : ℕ}

abbrev UnboundedCore (r : ℕ) :=
  {s : Multiset (Slot r) // ∀ v ∈ s, 2 ≤ mass v}

private def raiseZ (v : Slot (d+2)) : Slot (d+2) :=
  Fin.cons (v 0 + 1) (fun i => v i.succ)

private def lowerZ (v : Slot (d+2)) : Slot (d+2) :=
  Fin.cons (v 0 - 1) (fun i => v i.succ)

private def zeroZ (v : Slot (d+1)) : Slot (d+2) := Fin.cons 0 v

private theorem raise_lower {v : Slot (d+2)} (h : 0 < v 0) : raiseZ (lowerZ v) = v := by
  funext i
  cases i using Fin.cases with
  | zero => simp [raiseZ, lowerZ, Nat.sub_add_cancel h]
  | succ i => simp [raiseZ, lowerZ]

private theorem lower_raise (v : Slot (d+2)) : lowerZ (raiseZ v) = v := by
  funext i
  cases i using Fin.cases <;> simp [lowerZ, raiseZ]

private theorem zeroZ_tail {v : Slot (d+2)} (h : ¬ 0 < v 0) : zeroZ (tail v) = v := by
  funext i
  cases i using Fin.cases with
  | zero => simp [zeroZ, show v 0 = 0 by omega]
  | succ i => simp [zeroZ, tail]

private theorem tail_zeroZ (v : Slot (d+1)) : tail (zeroZ v) = v := by
  funext i
  simp [tail, zeroZ]

private theorem mass_raiseZ (v : Slot (d+2)) : mass (raiseZ v) = mass v + 1 := by
  have hm (u : Slot (d+2)) : mass u = u 0 + ∑ i : Fin (d+1), u i.succ :=
    Fin.sum_univ_succ u
  rw [hm, hm v]
  simp only [raiseZ, Fin.cons_zero, Fin.cons_succ]
  omega

private theorem mass_zeroZ (v : Slot (d+1)) : mass (zeroZ v) = mass v := by
  rw [mass, Fin.sum_univ_succ]
  simp [zeroZ, mass]

def unchargePos (s : Multiset (Slot (d+2))) : Multiset (Slot (d+2)) :=
  (s.filter (fun v => 0 < v 0)).map lowerZ

def unchargeB (s : Multiset (Slot (d+2))) : Multiset (Slot (d+1)) :=
  (s.filter (fun v => ¬ 0 < v 0)).map tail

def unchargeA (s : Multiset (Slot (d+2))) : Multiset (Slot (d+2)) :=
  big (unchargePos s)

/-- The scalar multiplicity is coordinate zero. Successor coordinates
record the multiplicities of the removed X-units. -/
def unchargeZ (s : Multiset (Slot (d+2))) : Slot (d+2) :=
  (small (unchargePos s)).sum

def recharge (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1))) (z : Slot (d+2)) :
    Multiset (Slot (d+2)) :=
  (A + units z).map raiseZ + B.map zeroZ

theorem unchargeA_bound (s : Multiset (Slot (d+2))) :
    ∀ v ∈ unchargeA s, 2 ≤ mass v :=
  fun _ hv => (mem_filter.mp hv).2

theorem unchargeB_bound {s : Multiset (Slot (d+2))} (hs : ∀ v ∈ s, 2 ≤ mass v) :
    ∀ v ∈ unchargeB s, 2 ≤ mass v := by
  intro v hv
  obtain ⟨u, hu, rfl⟩ := mem_map.mp hv
  obtain ⟨hum, hzero⟩ := mem_filter.mp hu
  rw [← mass_zeroZ (tail u), zeroZ_tail hzero]
  exact hs u hum

theorem recharge_bound {A : Multiset (Slot (d+2))} {B : Multiset (Slot (d+1))}
    (hA : ∀ v ∈ A, 2 ≤ mass v) (hB : ∀ v ∈ B, 2 ≤ mass v) (z : Slot (d+2)) :
    ∀ v ∈ recharge A B z, 2 ≤ mass v := by
  intro v hv
  rcases mem_add.mp hv with hv | hv
  · obtain ⟨u, hu, rfl⟩ := mem_map.mp hv
    rw [mass_raiseZ]
    rcases mem_add.mp hu with hu | hu
    · have := hA u hu
      omega
    · have := units_mem_one z u hu
      omega
  · obtain ⟨u, hu, rfl⟩ := mem_map.mp hv
    rw [mass_zeroZ]
    exact hB u hu

theorem uncharge_units {s : Multiset (Slot (d+2))} (hs : ∀ v ∈ s, 2 ≤ mass v) :
    units (unchargeZ s) = small (unchargePos s) := by
  apply units_multiset_sum
  intro v hv
  obtain ⟨hm, hn⟩ := mem_filter.mp hv
  obtain ⟨u, hu, rfl⟩ := mem_map.mp hm
  obtain ⟨hum, hpos⟩ := mem_filter.mp hu
  have hm := mass_raiseZ (lowerZ u)
  rw [raise_lower hpos] at hm
  have := hs u hum
  omega

theorem recharge_uncharge {s : Multiset (Slot (d+2))} (hs : ∀ v ∈ s, 2 ≤ mass v) :
    recharge (unchargeA s) (unchargeB s) (unchargeZ s) = s := by
  have hp : (unchargePos s).map raiseZ = s.filter (fun v => 0 < v 0) := by
    rw [unchargePos, map_map]
    refine (Multiset.map_congr (g := fun v => v) rfl ?_).trans (Multiset.map_id' _)
    exact fun v hv => raise_lower (mem_filter.mp hv).2
  have hn : (unchargeB s).map zeroZ = s.filter (fun v => ¬ 0 < v 0) := by
    rw [unchargeB, map_map]
    refine (Multiset.map_congr (g := fun v => v) rfl ?_).trans (Multiset.map_id' _)
    exact fun v hv => zeroZ_tail (mem_filter.mp hv).2
  rw [recharge, unchargeA, uncharge_units hs, split_slots, hp, hn]
  exact filter_add_not _ _

private theorem recharge_split (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1)))
    (z : Slot (d+2)) :
    unchargePos (recharge A B z) = A + units z ∧ unchargeB (recharge A B z) = B := by
  have hp : ∀ v ∈ (A + units z).map raiseZ, 0 < v 0 := by
    intro v hv
    obtain ⟨u, _, rfl⟩ := mem_map.mp hv
    simp [raiseZ]
  have hn : ∀ v ∈ B.map zeroZ, ¬ 0 < v 0 := by
    intro v hv
    obtain ⟨u, _, rfl⟩ := mem_map.mp hv
    simp [zeroZ]
  have hnp : ∀ v ∈ (A + units z).map raiseZ, ¬ ¬ 0 < v 0 :=
    fun v hv h => h (hp v hv)
  constructor
  · rw [unchargePos, recharge, filter_add, filter_eq_self.mpr hp, filter_eq_nil.mpr hn,
      add_zero, map_map]
    exact (Multiset.map_congr rfl (fun v _ => lower_raise v)).trans (Multiset.map_id' _)
  · rw [unchargeB, recharge, filter_add, filter_eq_nil.mpr hnp, filter_eq_self.mpr hn,
      zero_add, map_map]
    exact (Multiset.map_congr rfl (fun v _ => tail_zeroZ v)).trans (Multiset.map_id' _)

theorem uncharge_recharge {A : Multiset (Slot (d+2))} (hA : ∀ v ∈ A, 2 ≤ mass v)
    (B : Multiset (Slot (d+1))) (z : Slot (d+2)) :
    unchargeA (recharge A B z) = A ∧ unchargeB (recharge A B z) = B ∧
      unchargeZ (recharge A B z) = z := by
  obtain ⟨hp, hn⟩ := recharge_split A B z
  have he : big (A + units z) = A := by
    have hz : (units z).filter (fun v => 2 ≤ mass v) = 0 := by
      apply filter_eq_nil.mpr
      intro v hv
      rw [units_mem_one z v hv]
      decide
    rw [big, filter_add, filter_eq_self.mpr hA, hz, add_zero]
  have hu : small (A + units z) = units z := by
    have h := split_slots (A + units z)
    rw [he] at h
    exact add_left_cancel h
  rw [unchargeA, unchargeZ, hp, he, hu, units_sum]
  exact ⟨rfl, hn, rfl⟩

def unchargeEquiv (d : ℕ) :
    UnboundedCore (d+2) ≃ UnboundedCore (d+2) × UnboundedCore (d+1) × Slot (d+2) where
  toFun s := (⟨unchargeA s.val, unchargeA_bound _⟩,
    ⟨unchargeB s.val, unchargeB_bound s.property⟩, unchargeZ s.val)
  invFun t := ⟨recharge t.1.val t.2.1.val t.2.2,
    recharge_bound t.1.property t.2.1.property t.2.2⟩
  left_inv s := Subtype.ext (recharge_uncharge s.property)
  right_inv t := by
    obtain ⟨ha, hb, hz⟩ := uncharge_recharge t.1.property t.2.1.val t.2.2
    exact Prod.ext (Subtype.ext ha) (Prod.ext (Subtype.ext hb) hz)

private theorem raise_sum_zero (s : Multiset (Slot (d+2))) :
    (s.map raiseZ).sum 0 = s.sum 0 + s.card := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons v s ih =>
    rw [map_cons, sum_cons, sum_cons, Pi.add_apply, Pi.add_apply, ih, card_cons]
    simp only [raiseZ, Fin.cons_zero]
    omega

private theorem zero_sum_zero (s : Multiset (Slot (d+1))) : (s.map zeroZ).sum 0 = 0 := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons v s ih =>
    rw [map_cons, sum_cons, Pi.add_apply, ih, zeroZ, Fin.cons_zero, add_zero]

private theorem raise_sum_succ (s : Multiset (Slot (d+2))) (i : Fin (d+1)) :
    (s.map raiseZ).sum i.succ = s.sum i.succ := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [map_cons, sum_cons, sum_cons, Pi.add_apply, Pi.add_apply, ih, raiseZ, Fin.cons_succ]

private theorem zero_sum_succ (s : Multiset (Slot (d+1))) (i : Fin (d+1)) :
    (s.map zeroZ).sum i.succ = s.sum i := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [map_cons, sum_cons, sum_cons, Pi.add_apply, Pi.add_apply, ih, zeroZ, Fin.cons_succ]

theorem recharge_charge (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1)))
    (z : Slot (d+2)) :
    ((recharge A B z).sum 0 : ℤ) - (recharge A B z).card =
      (A.sum 0 : ℤ) + z 0 - B.card := by
  rw [recharge, card_add, card_map, card_map, Multiset.sum_add, Pi.add_apply,
    raise_sum_zero, zero_sum_zero, Multiset.sum_add, units_sum, Pi.add_apply]
  omega

theorem recharge_X (A : Multiset (Slot (d+2))) (B : Multiset (Slot (d+1)))
    (z : Slot (d+2)) (i : Fin (d+1)) :
    (recharge A B z).sum i.succ = A.sum i.succ + B.sum i + z i.succ := by
  rw [recharge, Multiset.sum_add, Pi.add_apply, raise_sum_succ, zero_sum_succ,
    Multiset.sum_add, units_sum, Pi.add_apply]
  omega

end FixedRank.Layers
