import FixedRank.Pack
import FixedRank.WordBracket
import FixedRank.Restrict

/-! Within each fiber of the packing map, grids are related by a row
permutation and an independent column permutation in each row. This
implies the action on grid functions preserves the invariant functions. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a b d : ℕ}

def permGrid (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b)) :
    Equiv.Perm (Fin a × Fin b) where
  toFun z := (ρ z.1,τ z.1 z.2)
  invFun z := (ρ.symm z.1,(τ (ρ.symm z.1)).symm z.2)
  left_inv z := by simp
  right_inv z := by simp

theorem pack_perm (ρ : Equiv.Perm (Fin a)) (τ : Fin a → Equiv.Perm (Fin b))
    (w : Grid a b d) : pack (w ∘ permGrid ρ τ) = pack w := by
  have hr : row (w ∘ permGrid ρ τ) = row w ∘ ρ := by
    funext i j
    change (univ.val.map ((fun t => w (ρ i,t)) ∘ τ i)).count j =
      (univ.val.map (fun t => w (ρ i,t))).count j
    rw [← Multiset.map_map,Multiset.map_univ_val_equiv]
  unfold pack
  rw [hr,← Multiset.map_map,Multiset.map_univ_val_equiv]

def invariant (a b d : ℕ) : Submodule ℂ (GridFun a b d) where
  carrier := {f | ∀ u v, pack u = pack v → f u = f v}
  zero_mem' := by intro u v _; rfl
  add_mem' := by
    intro f g hf hg u v huv
    simp only [Pi.add_apply,hf u v huv,hg u v huv]
  smul_mem' := by
    intro c f hf u v huv
    simp only [Pi.smul_apply,hf u v huv]

theorem invariant_iff {f : GridFun a b d} :
    f ∈ invariant a b d ↔ ∀ u v, pack u = pack v → f u = f v := Iff.rfl

theorem E_invariant (i j : Ix d) (f : GridFun a b d) (hf : f ∈ invariant a b d) :
    E i j f ∈ invariant a b d := by
  intro w v hw
  obtain ⟨ρ,τ,hρ⟩ := pack_reindex hw
  let π := permGrid ρ τ
  have he (z : Fin a × Fin b) : w (π z) = v z := hρ z.1 z.2
  rw [E_apply,E_apply]
  symm
  apply Fintype.sum_equiv π
  intro z
  rw [he]
  split
  · apply invariant_iff.mp hf
    have hh : Function.update v z j = Function.update w (π z) j ∘ π := by
      funext u
      by_cases huz : u = z
      · subst u; simp
      · rw [Function.comp_apply,Function.update_of_ne huz,
          Function.update_of_ne (π.injective.ne huz),he]
    rw [hh]
    exact pack_perm ρ τ _
  · rfl

def gridAction (a b d : ℕ) : Action d (invariant a b d) :=
  (action (Fin a × Fin b) d).onSub (invariant a b d) E_invariant

theorem gridAction_apply (i j : Ix d) (f : invariant a b d) :
    ((gridAction a b d).E i j f : GridFun a b d) = E i j f.val := rfl

end
end FixedRank.Radial.Words
