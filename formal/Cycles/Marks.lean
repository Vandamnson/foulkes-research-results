import Conditioned.ComplexChar
import Mathlib.Tactic.Ring

/-! Mark one occurrence in a weighted multiset. Summing over marks counts
each multiset once per slot. Erasing a specified letter gives the recurrence
for the contribution of all occurrences of that letter. -/
namespace FixedRank.Cycles
open Finset Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def marked (w : ι → ℂ) (k : ℕ) (v : ι) : ℂ :=
  ∑ s : Sym ι k, (s.val.count v : ℂ) * cMass w s.val

theorem marked_zero (w : ι → ℂ) (v : ι) : marked w 0 v = 0 := by
  unfold marked
  rw [Fintype.sum_subsingleton _ Sym.nil]
  simp [Sym.nil]

theorem marked_sum (w : ι → ℂ) (k : ℕ) :
    (∑ v, marked w k v) = (k : ℂ) * cChar w k := by
  unfold marked cChar
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun s _ => ?_
  have hc : (∑ v, s.val.count v) = k :=
    (Multiset.sum_count_eq_card (fun v _ => mem_univ v)).trans s.property
  rw [← sum_mul, ← Nat.cast_sum, hc]

theorem marked_succ (w : ι → ℂ) (k : ℕ) (v : ι) :
    marked w (k+1) v = w v * (cChar w k + marked w k v) := by
  classical
  have he : (univ.filter (fun s : Sym ι (k+1) => v ∈ s.val)) =
      (univ : Finset (Sym ι k)).image (Sym.cons v) := by
    ext s
    constructor
    · intro hs
      have hv := (mem_filter.mp hs).2
      exact mem_image.mpr ⟨s.erase v hv, mem_univ _, Sym.cons_erase hv⟩
    · intro hs
      obtain ⟨t, _, rfl⟩ := mem_image.mp hs
      exact mem_filter.mpr ⟨mem_univ _, Sym.mem_cons_self v t⟩
  calc
    _ = ∑ s : Sym ι (k+1) with v ∈ s.val, (s.val.count v : ℂ) * cMass w s.val := by
      symm
      unfold marked
      apply sum_subset (filter_subset _ _)
      intro s hs hnot
      have hv : v ∉ s.val := fun h => hnot (mem_filter.mpr ⟨hs, h⟩)
      rw [Multiset.count_eq_zero_of_notMem hv, Nat.cast_zero, zero_mul]
    _ = _ := by
      rw [he, sum_image (fun x _ y _ h => (Sym.cons_inj_right v x y).mp h),
        cChar, marked, ← sum_add_distrib, mul_sum]
      refine sum_congr rfl fun s _ => ?_
      change ((v ::ₘ s.val).count v : ℂ) * cMass w (v ::ₘ s.val) =
        w v * (cMass w s.val + (s.val.count v : ℂ) * cMass w s.val)
      rw [Multiset.count_cons_self, cMass_cons]
      push_cast
      ring

end
end FixedRank.Cycles
