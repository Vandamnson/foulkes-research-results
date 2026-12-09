import Allocation.LowTags
import Allocation.Relabel
import Placement.PacketSaving

/-! Create fresh low charges for the missing rows and the complete
factors of the minor. Grouping equal transverse degrees at distinct
charges is avoided by shifting every surviving positive charge. -/
namespace FixedRank.Allocation
open Placement Errors Layers
noncomputable section
variable {d T : ℕ}

def detached (v : Multiset (ℕ × ℕ)) := v.map fun e => ((1 : ℕ),e.2)

theorem detach_all (B u v : Multiset (ℕ × ℕ)) {t : Shape d} (ht : Antitone t) :
    value (B + tagRects (v+u)) t ≤ value ((B + detached v) + tagRects u) t := by
  induction v using Multiset.induction_on generalizing B with
  | empty => simp [detached]
  | cons e v ih =>
    rw [Multiset.cons_add]
    refine (value_detach B e (v+u) ht).trans ?_
    have hh := ih ((1,e.2) ::ₘ B)
    simpa only [detached,Multiset.map_cons,Multiset.cons_add,Multiset.add_cons] using hh

def extrasList (L : List ℕ) (v : Multiset (ℕ × ℕ)) := L ++ (v.map Prod.snd).toList

theorem extrasList_rects (L : List ℕ) (v : Multiset (ℕ × ℕ)) :
    singlesList (extrasList L v) = singlesList L + detached v := by
  unfold extrasList singlesList detached
  rw [List.map_append,← Multiset.coe_add]
  apply congrArg (_ + ·)
  rw [← Multiset.map_coe,Multiset.coe_toList,Multiset.map_map]
  rfl

def shiftedTags (k : ℕ) (u : Multiset (ℕ × ℕ)) := u.map fun e => (e.1+k,e.2)

def move (k : ℕ) (L : List ℕ) (u v : Multiset (ℕ × ℕ)) :=
  (lowTags (extrasList L v) + shiftedTags k u).filter fun e => e.2 ≠ 0

theorem move_value (k : ℕ) (L : List ℕ) (u v : Multiset (ℕ × ℕ))
    (hk : L.length + v.card < k) {t : Shape d} (ht : Antitone t) :
    value (singlesList L + tagRects (v+u)) t ≤ value (tagRects (move k L u v)) t := by
  have hlen : (extrasList L v).length < k := by simpa [extrasList] using hk
  have hs := tagRects_ignore_scalar 0 (lowTags (extrasList L v) + shiftedTags k u) t
  rw [zero_add,zero_add] at hs
  unfold move
  rw [← hs]
  unfold shiftedTags
  rw [tagRects_add_disjoint (low_disjoint _ u hlen),tagRects_low,tagRects_shift,extrasList_rects]
  exact detach_all _ _ _ ht

end
end FixedRank.Allocation
