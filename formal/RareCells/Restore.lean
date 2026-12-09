import RareCells.Deletion

/-! Restoring a coordinate of a monomial whose total degree is strictly below
`g`. The map `restore j` is total. When the total degree is already `g`, it
returns its argument unchanged. On the region of total degree `< g` it is a
two-sided inverse of `drop j`. -/
namespace FixedRank.RareCells
open Finset
open Concentration (Letters)
noncomputable section
variable {d g : ℕ}

/-- The total degree of a monomial. -/
def total (v : Letters d g) : ℕ := ∑ i, occ v i

theorem total_le (v : Letters d g) : total v ≤ g := v.property

theorem occ_le_total (v : Letters d g) (i : Fin (d+1)) : occ v i ≤ total v :=
  single_le_sum (f := fun k => occ v k) (fun _ _ => Nat.zero_le _) (mem_univ i)

theorem ext_occ {v w : Letters d g} (h : ∀ i, occ v i = occ w i) : v = w :=
  Subtype.ext (funext fun i => Fin.ext (h i))

theorem total_eq_rareDegree (v : Letters d g) : total v = rareDegree univ v := rfl

private theorem sum_indicator (j : Fin (d+1)) :
    (∑ i : Fin (d+1), (if i = j then 1 else 0 : ℕ)) = 1 := by
  simp

private def raised (j : Fin (d+1)) (v : Letters d g) (h : total v < g)
    (i : Fin (d+1)) : Fin (g+1) :=
  ⟨occ v i + (if i = j then 1 else 0), by
    have h2 := occ_le_total v i
    split <;> omega⟩

private theorem raised_sum (j : Fin (d+1)) (v : Letters d g) (h : total v < g) :
    (∑ i, (raised j v h i).val) = total v + 1 := by
  calc (∑ i, (raised j v h i).val) = ∑ i, (occ v i + (if i = j then 1 else 0)) := rfl
    _ = (∑ i, occ v i) + ∑ i, (if i = j then 1 else 0) := sum_add_distrib
    _ = total v + 1 := by rw [sum_indicator j, total]

/-- Raise coordinate `j` by one if the total degree is below `g`. Otherwise
return `v` unchanged. -/
def restore (j : Fin (d+1)) (v : Letters d g) : Letters d g :=
  if h : total v < g then
    ⟨raised j v h, by
      show (∑ i, (raised j v h i).val) ≤ g
      rw [raised_sum j v h]
      omega⟩
  else v

theorem restore_of_not (j : Fin (d+1)) {v : Letters d g} (h : ¬ total v < g) :
    restore j v = v := by
  unfold restore
  split
  · contradiction
  · rfl

theorem occ_restore (j : Fin (d+1)) (v : Letters d g) (h : total v < g) (i : Fin (d+1)) :
    occ (restore j v) i = occ v i + (if i = j then 1 else 0) := by
  unfold restore
  split
  · rfl
  · contradiction

theorem occ_restore_self (j : Fin (d+1)) (v : Letters d g) (h : total v < g) :
    occ (restore j v) j = occ v j + 1 := by
  simp [occ_restore j v h]

theorem occ_restore_of_ne (v : Letters d g) (h : total v < g) {i j : Fin (d+1)}
    (hij : i ≠ j) : occ (restore j v) i = occ v i := by
  simp [occ_restore j v h, hij]

theorem occ_restore_pos (j : Fin (d+1)) (v : Letters d g) (h : total v < g) :
    0 < occ (restore j v) j := by
  have := occ_restore_self j v h
  omega

theorem drop_restore (j : Fin (d+1)) {v : Letters d g} (h : total v < g) :
    drop j (restore j v) = v := by
  apply ext_occ
  intro i
  rw [occ_drop, occ_restore j v h]
  exact Nat.add_sub_cancel _ _

theorem total_drop {j : Fin (d+1)} {v : Letters d g} (hv : 0 < occ v j) :
    total (drop j v) + 1 = total v :=
  rareDegree_drop (R := univ) (mem_univ j) hv

theorem total_drop_lt {j : Fin (d+1)} {v : Letters d g} (hv : 0 < occ v j) :
    total (drop j v) < g := by
  have h1 := total_drop hv
  have h2 := total_le v
  omega

theorem restore_drop {j : Fin (d+1)} {v : Letters d g} (hv : 0 < occ v j) :
    restore j (drop j v) = v := by
  apply ext_occ
  intro i
  rw [occ_restore j (drop j v) (total_drop_lt hv) i]
  exact (occ_split hv i).symm

theorem rareDegree_restore {R : Finset (Fin (d+1))} {j : Fin (d+1)} {v : Letters d g}
    (hj : j ∈ R) (h : total v < g) :
    rareDegree R (restore j v) = rareDegree R v + 1 := by
  have key := rareDegree_drop hj (occ_restore_pos j v h)
  rw [drop_restore j h] at key
  exact key.symm

theorem total_restore (j : Fin (d+1)) {v : Letters d g} (h : total v < g) :
    total (restore j v) = total v + 1 :=
  rareDegree_restore (R := univ) (mem_univ j) h

theorem restore_inj {j : Fin (d+1)} {v w : Letters d g} (hv : total v < g)
    (hw : total w < g) (h : restore j v = restore j w) : v = w :=
  (drop_restore j hv).symm.trans ((congrArg (drop j) h).trans (drop_restore j hw))

theorem restore_injOn (j : Fin (d+1)) :
    Set.InjOn (restore (g := g) j) {v | total v < g} :=
  fun _ hv _ hw h => restore_inj hv hw h

end
end FixedRank.RareCells

