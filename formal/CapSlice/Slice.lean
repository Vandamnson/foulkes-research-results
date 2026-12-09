import FixedRank.GridInvariant

/-! A new first column of zeros adds one to the zero count of each row.
This gives precisely the packed grids with a zero in every row. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Finset
variable {a b d : ℕ}

def padGrid (u : Grid a b d) : Grid a (b+1) d :=
  fun z => Fin.cases 0 (fun k => u (z.1,k)) z.2

theorem row_pad (u : Grid a b d) (i : Fin a) (j : Ix d) :
    row (padGrid u) i j = row u i j + if j = 0 then 1 else 0 := by
  unfold row hist
  rw [Fin.univ_succ b,cons_val,map_val,Multiset.map_cons,Multiset.map_map,Multiset.count_cons]
  rfl

theorem pad_inv (u v : Grid a b d) (h : pack u = pack v) :
    pack (padGrid u) = pack (padGrid v) := by
  let f : Shape d → Shape d := fun p j => p j + if j = 0 then 1 else 0
  have hp (w : Grid a b d) : pack (padGrid w) = (pack w).map f := by
    have hr : row (padGrid w) = f ∘ row w := funext fun i => funext (row_pad w i)
    rw [pack,pack,Multiset.map_map,hr]
  rw [hp,hp,h]

theorem pad_onto (w : Grid a (b+1) d) (h : ∀ i, 0 < row w i 0) :
    ∃ u : Grid a b d, pack (padGrid u) = pack w := by
  let p : Fin a → Shape d := fun i j => row w i j - if j = 0 then 1 else 0
  have hp (i : Fin a) (j : Ix d) : p i j + (if j = 0 then 1 else 0) = row w i j := by
    apply Nat.sub_add_cancel
    split
    · subst j; exact h i
    · exact Nat.zero_le _
  have hm (i : Fin a) : mass (p i) = b := by
    have hw : mass (row w i) = b+1 := mass_hist _
    have he : mass (p i) + 1 = mass (row w i) := by
      have hs := sum_congr (s₁:=univ) rfl (fun j _ => hp i j)
      rw [sum_add_distrib] at hs
      simpa only [mass,sum_ite_eq',mem_univ,ite_true] using hs
    omega
  choose F hF using fun i => hist_onto _ (hm i)
  let u : Grid a b d := fun z => F z.1 z.2
  have hu : row u = p := funext hF
  have he : row (padGrid u) = row w := by
    funext i j
    rw [row_pad,hu,hp]
  exact ⟨u,by rw [pack,pack,he]⟩

end FixedRank.CapSlice
