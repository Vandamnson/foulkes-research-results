import Errors.ScalarBudget
import Layers.Formula

/-! Split a core into the partition of purely scalar rows and the
rows with positive transverse degree. Both parts retain multiplicities. -/
namespace FixedRank.Placement
open Layers Errors Multiset
variable {d : ℕ} {s t : Multiset (Shape d)} {v : Shape d} {n : ℕ}

def scalars (s : Multiset (Shape d)) : Multiset ℕ :=
  (s.filter fun v => mass (tail v) = 0).map fun v => v 0

def positives (s : Multiset (Shape d)) : Multiset (Shape d) :=
  s.filter fun v => mass (tail v) ≠ 0

def heads (s : Multiset (Shape d)) : ℕ := s.sum 0

def scalarRow (d n : ℕ) : Shape d := Fin.cons n (0 : Slot d)

@[simp] theorem scalarRow_zero (d n : ℕ) : scalarRow d n 0 = n := by
  simp [scalarRow]

@[simp] theorem scalarRow_succ (n : ℕ) (i : Fin d) : scalarRow d n i.succ = 0 := by
  simp [scalarRow]

@[simp] theorem tail_scalarRow (d n : ℕ) : tail (scalarRow d n) = 0 := by
  funext i
  exact scalarRow_succ n i

@[simp] theorem mass_scalarRow (d n : ℕ) : mass (scalarRow d n) = n := by
  rw [mass_tail, scalarRow_zero, tail_scalarRow]
  simp [mass]

theorem scalarRow_eq (hv : mass (tail v) = 0) : scalarRow d (v 0) = v := by
  funext i
  cases i using Fin.cases with
  | zero => exact scalarRow_zero _ _
  | succ i =>
    rw [scalarRow_succ]
    exact (Nat.eq_zero_of_le_zero ((slot_le_mass (tail v) i).trans_eq hv)).symm

theorem mem_scalars_iff : n ∈ scalars s ↔ scalarRow d n ∈ s := by
  unfold scalars
  constructor
  · intro hn
    obtain ⟨w, hw, rfl⟩ := mem_map.mp hn
    obtain ⟨hm, hz⟩ := mem_filter.mp hw
    rwa [scalarRow_eq hz]
  · intro hn
    exact mem_map.mpr ⟨scalarRow d n, mem_filter.mpr ⟨hn, by simp [mass]⟩, scalarRow_zero d n⟩

theorem mem_positives_iff : v ∈ positives s ↔ v ∈ s ∧ 0 < mass (tail v) := by
  rw [positives, mem_filter, Nat.pos_iff_ne_zero]

theorem scalars_lower (hs : ∀ w ∈ s, 2 ≤ mass w) : ∀ i ∈ scalars s, 2 ≤ i := by
  intro i hi
  have h := hs _ (mem_scalars_iff.mp hi)
  rwa [mass_scalarRow] at h

theorem restore (s : Multiset (Shape d)) :
    (scalars s).map (scalarRow d) + positives s = s := by
  have he : (scalars s).map (scalarRow d) = s.filter (fun w => mass (tail w) = 0) := by
    rw [scalars, map_map]
    refine (Multiset.map_congr (g := fun w => w) rfl ?_).trans (map_id' _)
    intro w hw
    exact scalarRow_eq (mem_filter.mp hw).2
  rw [he]
  exact filter_add_not (fun w => mass (tail w) = 0) s

theorem decompose_inj (hsc : scalars s = scalars t) (hp : positives s = positives t) :
    s = t := by
  have h := restore s
  rw [hsc, hp] at h
  exact h.symm.trans (restore t)

theorem decompose_card (s : Multiset (Shape d)) :
    s.card = (scalars s).card + (positives s).card := by
  have h := congrArg Multiset.card (restore s)
  rw [card_add, card_map] at h
  exact h.symm

theorem scalarRow_sum (d : ℕ) (u : Multiset ℕ) :
    (u.map (scalarRow d)).sum = scalarRow d u.sum := by
  induction u using Multiset.induction_on with
  | empty =>
    funext i
    cases i using Fin.cases <;> simp
  | cons k u ih =>
    rw [map_cons, sum_cons, ih, sum_cons]
    funext i
    cases i using Fin.cases <;> simp

theorem decompose_sum (s : Multiset (Shape d)) :
    s.sum = scalarRow d (scalars s).sum + (positives s).sum := by
  have h := congrArg Multiset.sum (restore s)
  rw [Multiset.sum_add, scalarRow_sum] at h
  exact h.symm

theorem decompose_heads (s : Multiset (Shape d)) :
    heads s = (scalars s).sum + heads (positives s) := by
  unfold heads
  rw [decompose_sum s, Pi.add_apply, scalarRow_zero]

theorem decompose_mass (s : Multiset (Shape d)) :
    mass s.sum = (scalars s).sum + (positives s).sum 0 + mass (tail s.sum) := by
  rw [mass_tail s.sum]
  exact congrArg (fun k => k + mass (tail s.sum)) (decompose_heads s)

theorem tail_positives (s : Multiset (Shape d)) : tail (positives s).sum = tail s.sum := by
  funext i
  have he := congrFun (decompose_sum s) i.succ
  rw [Pi.add_apply, scalarRow_succ, zero_add] at he
  exact he.symm

theorem mass_tail_positives (s : Multiset (Shape d)) :
    mass (tail (positives s).sum) = mass (tail s.sum) :=
  congrArg mass (tail_positives s)

theorem positives_card_le (s : Multiset (Shape d)) :
    (positives s).card ≤ mass (tail s.sum) := by
  have hv : ∀ w ∈ (positives s).map tail, 0 < mass w := by
    intro w hw
    obtain ⟨u, hu, rfl⟩ := mem_map.mp hw
    exact (mem_positives_iff.mp hu).2
  have hc := size_le_mass hv
  rw [card_map, tail_sum, tail_positives] at hc
  exact hc

end FixedRank.Placement
