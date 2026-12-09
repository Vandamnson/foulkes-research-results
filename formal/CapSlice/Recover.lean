import CapSlice.Slice

/-! Recover a packing after padding, and preserve a missing zero
under any single-site update by a nonzero letter. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
variable {a b d : ℕ}

theorem pad_reflect (u v : Grid a b d)
    (h : pack (padGrid u) = pack (padGrid v)) : pack u = pack v := by
  obtain ⟨ρ,hρ⟩ := multiset_reindex (row (padGrid u)) (row (padGrid v)) h
  have hr : row v = row u ∘ ρ := by
    funext i j
    have he := congrFun (hρ i) j
    rw [row_pad,row_pad] at he
    exact (Nat.add_right_cancel he).symm
  rw [pack,pack,hr,← Multiset.map_map,Multiset.map_univ_val_equiv]

theorem pad_positive (w : Grid a b d) (i : Fin a) : 0 < row (padGrid w) i 0 := by
  rw [row_pad,ite_eq_left rfl]
  exact Nat.succ_pos _

theorem missing_update (w : Grid a b d) (i : Fin a) (hi : row w i 0 = 0)
    (z : Fin a × Fin b) (j : Ix d) (hj : j ≠ 0) :
    row (Function.update w z j) i 0 = 0 := by
  unfold row hist at hi ⊢
  rw [Multiset.count_eq_zero] at hi ⊢
  intro h
  obtain ⟨c,hc,he⟩ := Multiset.mem_map.mp h
  change Function.update w z j (i,c) = 0 at he
  by_cases hs : (i,c) = z
  · rw [hs,Function.update_self] at he
    exact hj he
  · rw [Function.update_of_ne hs] at he
    exact hi (Multiset.mem_map.mpr ⟨c,hc,he⟩)

end FixedRank.CapSlice
