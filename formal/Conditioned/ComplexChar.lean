import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Sym.Card
import Mathlib.Data.Fintype.BigOperators

/-! The complete homogeneous coefficient is the total weight of all
multisets of the specified size. Adding a letter separates multisets
that omit it from those obtained by inserting one copy. -/
namespace FixedRank.Conditioned
open Finset
noncomputable section

def cMass {ι : Type*} (w : ι → ℂ) (s : Multiset ι) : ℂ := (s.map w).prod

def cChar {ι : Type*} [Fintype ι] [DecidableEq ι] (w : ι → ℂ) (a : ℕ) : ℂ :=
  ∑ s : Sym ι a, cMass w s.val

theorem cMass_cons {ι : Type*} (w : ι → ℂ) (i : ι) (s : Multiset ι) :
    cMass w (i ::ₘ s) = w i * cMass w s := by
  simp only [cMass, Multiset.map_cons, Multiset.prod_cons]

theorem cChar_equiv {ι κ : Type*} [Fintype ι] [Fintype κ]
    [DecidableEq ι] [DecidableEq κ] (e : ι ≃ κ) (w : κ → ℂ) (a : ℕ) :
    cChar (w ∘ e) a = cChar w a := by
  unfold cChar
  apply Fintype.sum_equiv (Sym.equivCongr e)
  intro s
  change (s.val.map (w ∘ e)).prod = ((s.val.map e).map w).prod
  rw [Multiset.map_map]

theorem cChar_zero {ι : Type*} [Fintype ι] [DecidableEq ι] (w : ι → ℂ) :
    cChar w 0 = 1 := by
  unfold cChar
  rw [Fintype.sum_subsingleton _ Sym.nil]
  simp [cMass, Sym.nil]

theorem cChar_cons {n : ℕ} (x : ℂ) (w : Fin (n+1) → ℂ) (a : ℕ) :
    cChar (Fin.cons x w) (a+1) =
      cChar w (a+1) + x * cChar (Fin.cons x w) a := by
  let e : Sym (Fin (n+2)) a ⊕ Sym (Fin (n+1)) (a+1) ≃ Sym (Fin (n+2)) (a+1) :=
    (Sym.e1.symm.sumCongr Sym.e2.symm).trans (Equiv.sumCompl (fun s => (0 : Fin (n+2)) ∈ s))
  let F : Sym (Fin (n+2)) (a+1) → ℂ := fun s => cMass (Fin.cons x w) s.val
  have h := e.sum_comp F
  rw [Fintype.sum_sum_type] at h
  refine h.symm.trans ?_
  unfold cChar
  conv_lhs => rw [add_comm]
  rw [mul_sum]
  apply congrArg₂ (· + ·)
  · refine sum_congr rfl fun s _ => ?_
    change (((s.val.map (Fin.succAbove 0)).map (Fin.cons x w)).prod) = (s.val.map w).prod
    rw [Multiset.map_map]
    have he : (Fin.cons x w : Fin (n+2) → ℂ) ∘ Fin.succAbove 0 = w := by
      funext i
      simp only [Function.comp_apply, Fin.zero_succAbove, Fin.cons_succ]
    rw [he]
  · refine sum_congr rfl fun s _ => ?_
    change cMass (Fin.cons x w) ((0 : Fin (n+2)) ::ₘ s.val) = x * cMass (Fin.cons x w) s.val
    rw [cMass_cons, Fin.cons_zero]

theorem cChar_one (w : Fin 1 → ℂ) (a : ℕ) : cChar w a = w 0 ^ a := by
  unfold cChar
  rw [Fintype.sum_subsingleton _ (Sym.replicate a 0)]
  change ((Multiset.replicate a (0 : Fin 1)).map w).prod = w 0 ^ a
  rw [Multiset.map_replicate, Multiset.prod_replicate]

end
end FixedRank.Conditioned
