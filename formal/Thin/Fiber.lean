import Thin.Bounds

/-! Keep the positive transverse rows fixed. The remaining rows
are a binary rectangle, with degree forced by the second coordinate. -/
namespace FixedRank.Thin
open Finset
noncomputable section
variable {n g d : ℕ} {l : Shape (d+2)} {σ : Equiv.Perm (Fin (d+3))}

abbrev Marked (l : Shape (d+2)) (σ : Equiv.Perm (Fin (d+3))) (g : ℕ) :=
  {p : Multiset (Pos d g) // ∀ i : Fin (d+1), posSum p i.succ + i.succ.succ.val =
    l i.succ.succ + (σ i.succ.succ).val}

instance markedFinite (l : Shape (d+2)) (σ : Equiv.Perm (Fin (d+3))) (g : ℕ) :
    Finite (Marked l σ g) := by
  let f : Marked l σ g → {p : Multiset (Pos d g) // p.card ≤ mass (tail (tail l))} :=
    fun p => ⟨p.val,pos_card_le p.property⟩
  exact Finite.of_injective f (fun _ _ h => Subtype.ext (congrArg (fun z : {p : Multiset (Pos d g) // p.card ≤ mass (tail (tail l))} => z.val) h))

abbrev Remainder (n : ℕ) (p : Marked l σ g) :=
  {q : Multiset (Fin (g+1)) // p.val.card + q.card = n ∧
    posSum p.val 0 + (q.map Fin.val).sum + 1 = l 1 + (σ 1).val}

private theorem shift_full {s : Rows d g} (hl : IsShape n g l) (hc : s.val.card = n)
    (h1 : s.val.sum 1 + 1 = l 1 + (σ 1).val)
    (ht : ∀ i : Fin (d+1), s.val.sum i.succ.succ + i.succ.succ.val =
      l i.succ.succ + (σ i.succ.succ).val) :
    ∀ i, s.val.sum i + i.val = l i + (σ i).val := by
  have hh (i : Fin (d+2)) : s.val.sum i.succ + i.succ.val = l i.succ + (σ i.succ).val := by
    cases i using Fin.cases with
    | zero => exact h1
    | succ i => exact ht i
  intro i
  cases i using Fin.cases with
  | succ i => exact hh i
  | zero =>
    have ha := sum_congr (s₁ := univ) rfl (fun i _ => hh i)
    rw [sum_add_distrib,sum_add_distrib] at ha
    have hp := Equiv.sum_comp σ (fun i : Fin (d+3) => i.val)
    rw [Fin.sum_univ_succ,Fin.sum_univ_succ (fun i : Fin (d+3) => i.val)] at hp
    have hm := total_mass s.property
    have hlm := hl.2
    rw [hc,mass,Fin.sum_univ_succ] at hm
    rw [Fin.sum_univ_succ] at hlm
    omega

def mark (x : Full n g l σ) : Rows d g := ⟨x.val,x.property.2.1⟩

def fiberEquiv (hl : IsShape n g l) (σ : Equiv.Perm (Fin (d+3))) :
    Full n g l σ ≃ Σ p : Marked l σ g, Remainder n p where
  toFun x := by
    let s := mark x
    let p : Marked l σ g := ⟨(splitEquiv d g s).1,fun i => by
      rw [← split_later]
      exact x.property.2.2 i.succ.succ⟩
    refine ⟨p, (splitEquiv d g s).2, ?_, ?_⟩
    · exact (split_card s).symm.trans x.property.1
    · have h : s.val.sum 1 + 1 = l 1 + (σ 1).val := x.property.2.2 1
      rw [split_second] at h
      exact h
  invFun y := by
    let s := joinRows y.1.val y.2.val
    have hc : s.val.card = n := (joinRows_card _ _).trans y.2.property.1
    refine ⟨s.val,hc,s.property,shift_full (s:=s) hl hc ?_ ?_⟩
    · rw [show s.val.sum 1 = _ from joinRows_second _ _]
      exact y.2.property.2
    · intro i
      rw [show s.val.sum i.succ.succ = _ from joinRows_later _ _ i]
      exact y.1.property i
  left_inv x := Subtype.ext (congrArg (fun z : Rows d g => z.val) (joinRows_split (mark x)))
  right_inv y := by
    have ext {p p' : Marked l σ g} {q : Remainder n p} {q' : Remainder n p'}
        (hp : p.val = p'.val) (hq : q.val = q'.val) :
        (⟨p,q⟩ : Σ z : Marked l σ g, Remainder n z) = ⟨p',q'⟩ := by
      have h : p = p' := Subtype.ext hp
      subst p'
      exact congrArg (Sigma.mk p) (Subtype.ext hq)
    exact ext (congrArg Prod.fst (split_joinRows y.1.val y.2.val))
      (congrArg Prod.snd (split_joinRows y.1.val y.2.val))

end
end FixedRank.Thin
