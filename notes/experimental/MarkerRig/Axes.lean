import ColumnGrid.Support

/-! Every positive letter must occur at an axis site in some column.
This determines a permutation of the axes, which extends by fixing zero. -/
namespace FixedRank.MarkerRig
open Radial.Words ColumnGrid
noncomputable section
variable {q d M : ℕ} {h : q+1 ≤ d+1} {a : Fin q → Fin q}
  {W : Fin M → Word (Fin (q+1)) d}

theorem axes_bijective (hw : ∀ c, wedge (Fin.castLE h) (W c) ≠ 0)
    (ha : ∀ c (i : Fin q), W c i.succ = 0 ∨ W c i.succ = Fin.castLE h (a i).succ)
    (hm : ∀ k : Fin q, ∃ c, W c 0 ≠ Fin.castLE h k.succ) :
    Function.Bijective a := by
  apply Finite.surjective_iff_bijective.mp
  intro k
  obtain ⟨c,hc⟩ := hm k
  obtain ⟨j,hj,_⟩ := wedge_unique (hw c) k.succ
  cases j using Fin.cases with
  | zero => exact (hc hj).elim
  | succ i =>
    rcases ha c i with hz | hi
    · have he : Fin.castLE h k.succ = Fin.castLE h 0 :=
        hj.symm.trans (hz.trans (Fin.castLE_zero h).symm)
      exact (Fin.succ_ne_zero k (Fin.castLE_injective h he)).elim
    · exact ⟨i,Fin.succ_injective q (Fin.castLE_injective h (hi.symm.trans hj))⟩

def reference (a : Fin q → Fin q) (ha : Function.Bijective a) :
    Equiv.Perm (Fin (q+1)) := by
  let f : Fin (q+1) → Fin (q+1) := Fin.cons 0 (fun i => (a i).succ)
  refine Equiv.ofBijective f (Finite.surjective_iff_bijective.mp ?_)
  intro j
  cases j using Fin.cases with
  | zero => exact ⟨0,by simp [f]⟩
  | succ k =>
    obtain ⟨i,hi⟩ := ha.2 k
    exact ⟨i.succ,by simp [f,hi]⟩

theorem reference_zero (ha : Function.Bijective a) : reference a ha 0 = 0 := by
  change (Fin.cons 0 (fun i => (a i).succ) : Fin (q+1) → Fin (q+1)) 0 = 0
  rw [Fin.cons_zero]

theorem reference_succ (ha : Function.Bijective a) (i : Fin q) :
    reference a ha i.succ = (a i).succ := by
  change (Fin.cons 0 (fun j => (a j).succ) : Fin (q+1) → Fin (q+1)) i.succ = (a i).succ
  rw [Fin.cons_succ]

theorem axes_perm (hw : ∀ c, wedge (Fin.castLE h) (W c) ≠ 0)
    (ha : ∀ c (i : Fin q), W c i.succ = 0 ∨ W c i.succ = Fin.castLE h (a i).succ)
    (hm : ∀ k : Fin q, ∃ c, W c 0 ≠ Fin.castLE h k.succ) :
    ∃ p : Equiv.Perm (Fin (q+1)), p 0 = 0 ∧ ∀ i : Fin q, p i.succ = (a i).succ := by
  have hb := axes_bijective hw ha hm
  exact ⟨reference a hb,reference_zero hb,reference_succ hb⟩

end
end FixedRank.MarkerRig
