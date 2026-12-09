import FixedRank.WordLift

/-! Deleting one grid row removes exactly one occurrence of its histogram.
The pure row is characterized by the histogram concentrated at zero. -/

namespace FixedRank.Radial.Words
open Finset
variable {a b d : ℕ}

def pureRow (b d : ℕ) : Shape d := hist (fun _ : Fin b => (0 : Ix d))

theorem pureRow_apply (i : Ix d) : pureRow b d i = if i = 0 then b else 0 := by
  simp [pureRow,hist,Multiset.count_replicate,eq_comm (a := 0) (b := i)]

theorem pureAt_iff (q : Fin (a+1)) (w : Grid (a+1) b d) :
    pureAt q w ↔ row w q = pureRow b d := by
  constructor
  · intro h
    exact congrArg hist (funext h)
  · intro h t
    have hp : 0 < row w q (w (q,t)) := by
      unfold row hist
      exact Multiset.count_pos.mpr (Multiset.mem_map.mpr ⟨t,mem_univ_val _,rfl⟩)
    rw [h,pureRow_apply] at hp
    by_contra hn
    simp [hn] at hp

theorem pack_delete (q : Fin (a+1)) (w : Grid (a+1) b d) :
    pack w = row w q ::ₘ pack (delete q w) := by
  unfold pack
  rw [Fin.univ_succAbove a q,cons_val,map_val,Multiset.map_cons,Multiset.map_map]
  rfl

end FixedRank.Radial.Words
