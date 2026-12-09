import FixedRank.OuterStep

/-! An invariant function supported on grids with at least one pure
zero row is obtained by pushing a function on grids with one fewer row.
The count of indistinguishable pure rows normalizes the inverse. -/
namespace FixedRank.FreeLayer
open Radial Radial.Words Finset
noncomputable section
variable {a b d : ℕ}

def insertZero (u : Grid a b d) : Grid (a+1) b d :=
  fun z => Fin.cases 0 (fun k => u (k,z.2)) z.1

theorem pack_insertZero (u : Grid a b d) :
    pack (insertZero u) = pureRow b d ::ₘ pack u := by
  unfold pack
  rw [Fin.univ_succ a,cons_val,map_val,Multiset.map_cons,Multiset.map_map]
  rfl

theorem decompose (f : GridFun (a+1) b d) (hf : f ∈ invariant (a+1) b d)
    (hz : ∀ w, pureRow b d ∉ pack w → f w = 0) :
    ∃ g : GridFun a b d, g ∈ invariant a b d ∧ push g = f := by
  let g : GridFun a b d := fun u =>
    f (insertZero u) / ((pack (insertZero u)).count (pureRow b d) : ℂ)
  have hg : g ∈ invariant a b d := by
    intro u v huv
    have he : pack (insertZero u) = pack (insertZero v) := by
      rw [pack_insertZero,pack_insertZero,huv]
    unfold g
    rw [invariant_iff.mp hf _ _ he,he]
  refine ⟨g,hg,?_⟩
  funext w
  by_cases hw : pureRow b d ∈ pack w
  · obtain ⟨q,_,hq⟩ := Multiset.mem_map.mp hw
    have he := pack_delete q w
    rw [hq] at he
    have hp : pack (insertZero (delete q w)) = pack w := (pack_insertZero _).trans he.symm
    have hn : ((pack w).count (pureRow b d) : ℂ) ≠ 0 :=
      Nat.cast_ne_zero.mpr (Multiset.count_pos.mpr hw).ne'
    rw [push_formula g hg w (delete q w) he]
    unfold g
    rw [invariant_iff.mp hf _ _ hp,hp,mul_div_cancel₀ _ hn]
  · rw [hz w hw,push_apply]
    refine sum_eq_zero fun q _ => ite_eq_right (fun hq => hw ?_)
    rw [pack_delete q w,(pureAt_iff q w).mp hq]
    exact Multiset.mem_cons_self _ _

end
end FixedRank.FreeLayer
