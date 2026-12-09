import Allocation.Move

/-! The low heads used for extra factors never reach the shift.
Consequently the moved multiset remembers all surviving positive tags. -/
namespace FixedRank.Allocation
open Placement
variable {d k : ℕ} {L L' : List ℕ} {u v u' v' : Multiset (ℕ × ℕ)}

def recover (k : ℕ) (z : Multiset (ℕ × ℕ)) : Multiset (ℕ × ℕ) :=
  (z.filter fun e => k ≤ e.1).map fun e => (e.1 - k, e.2)

theorem recover_move (k : ℕ) (L : List ℕ) (u v : Multiset (ℕ × ℕ))
    (hk : L.length + v.card < k) :
    recover k (move k L u v) = u.filter (fun e => e.2 ≠ 0) := by
  have hlen : (extrasList L v).length < k := by simpa [extrasList] using hk
  have hlo : ((lowTags (extrasList L v)).filter fun e => k ≤ e.1) = 0 := by
    refine Multiset.filter_eq_nil.mpr fun e he => ?_
    exact ((low_mem he).2.1.trans_lt hlen).not_ge
  have hhi : ((shiftedTags k u).filter fun e => k ≤ e.1) = shiftedTags k u := by
    refine Multiset.filter_eq_self.mpr fun e he => ?_
    obtain ⟨x, _, rfl⟩ := Multiset.mem_map.mp he
    exact Nat.le_add_left _ _
  rw [recover, move, Multiset.filter_comm, Multiset.filter_add, hlo, hhi, zero_add,
    shiftedTags, Multiset.filter_map, Multiset.map_map]
  change (u.filter (fun e => e.2 ≠ 0)).map (fun e => (e.1 + k - k, e.2)) = _
  refine (Multiset.map_congr (g := fun e => e) rfl ?_).trans (Multiset.map_id' _)
  intro e _
  exact Prod.ext (Nat.add_sub_cancel e.1 k) rfl

theorem move_eq_positive (hk : L.length + v.card < k) (hk' : L'.length + v'.card < k)
    (he : move k L u v = move k L' u' v') :
    u.filter (fun e => e.2 ≠ 0) = u'.filter (fun e => e.2 ≠ 0) := by
  rw [← recover_move k L u v hk, ← recover_move k L' u' v' hk', he]

theorem tags_decompose (s : Multiset (Shape (d+1))) :
    tags s = tags ((scalars s).map (scalarRow (d+1))) +
      ((tags s).filter fun e => e.2 ≠ 0) := by
  have h := congrArg (tags (d := d)) (Placement.restore s)
  simp only [tags, Multiset.map_add] at h
  simp only [tags, Multiset.filter_map]
  exact h.symm

theorem tags_from_parts {s t : Multiset (Shape (d+1))}
    (hp : (tags s).filter (fun e => e.2 ≠ 0) = (tags t).filter (fun e => e.2 ≠ 0))
    (hs : scalars s = scalars t) : tags s = tags t := by
  rw [tags_decompose s, tags_decompose t, hs, hp]

theorem tags_from_move {s t : Multiset (Shape (d+1))}
    (hk : L.length + v.card < k) (hk' : L'.length + v'.card < k)
    (he : move k L (tags s) v = move k L' (tags t) v') (hs : scalars s = scalars t) :
    tags s = tags t :=
  tags_from_parts (move_eq_positive hk hk' he) hs

end FixedRank.Allocation
