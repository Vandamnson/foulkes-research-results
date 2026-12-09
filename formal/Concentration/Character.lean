import SourceMode.Basic
import Mathlib.Data.Sym.Card
import Mathlib.Data.Fintype.BigOperators

/-! The complete homogeneous coefficient is the total weight of all
multisets of the specified size. Adding a letter separates multisets
that omit it from those obtained by inserting one copy. -/
namespace FixedRank.Concentration
open Finset
noncomputable section

def mass {ι : Type*} (w : ι → ℝ) (s : Multiset ι) : ℝ := (s.map w).prod

def charSum {ι : Type*} [Fintype ι] [DecidableEq ι] (w : ι → ℝ) (a : ℕ) : ℝ :=
  ∑ s : Sym ι a, mass w s.val

def alphabet : (xs : List ℝ) → Fin (xs.length+1) → ℝ
  | [] => fun _ => 1
  | x :: xs => Fin.cons x (alphabet xs)

theorem mass_cons {ι : Type*} (w : ι → ℝ) (i : ι) (s : Multiset ι) :
    mass w (i ::ₘ s) = w i * mass w s := by
  simp only [mass, Multiset.map_cons, Multiset.prod_cons]

theorem charSum_equiv {ι κ : Type*} [Fintype ι] [Fintype κ]
    [DecidableEq ι] [DecidableEq κ] (e : ι ≃ κ) (w : κ → ℝ) (a : ℕ) :
    charSum (w ∘ e) a = charSum w a := by
  unfold charSum
  apply Fintype.sum_equiv (Sym.equivCongr e)
  intro s
  change (s.val.map (w ∘ e)).prod = ((s.val.map e).map w).prod
  rw [Multiset.map_map]

theorem charSum_zero {ι : Type*} [Fintype ι] [DecidableEq ι] (w : ι → ℝ) :
    charSum w 0 = 1 := by
  unfold charSum
  rw [Fintype.sum_subsingleton _ Sym.nil]
  simp [mass, Sym.nil]

theorem charSum_cons {n : ℕ} (x : ℝ) (w : Fin (n+1) → ℝ) (a : ℕ) :
    charSum (Fin.cons x w) (a+1) =
      charSum w (a+1) + x * charSum (Fin.cons x w) a := by
  let e : Sym (Fin (n+2)) a ⊕ Sym (Fin (n+1)) (a+1) ≃ Sym (Fin (n+2)) (a+1) :=
    (Sym.e1.symm.sumCongr Sym.e2.symm).trans (Equiv.sumCompl (fun s => (0 : Fin (n+2)) ∈ s))
  let F : Sym (Fin (n+2)) (a+1) → ℝ := fun s => mass (Fin.cons x w) s.val
  have h := e.sum_comp F
  rw [Fintype.sum_sum_type] at h
  refine h.symm.trans ?_
  unfold charSum
  conv_lhs => rw [add_comm]
  rw [mul_sum]
  apply congrArg₂ (· + ·)
  · refine sum_congr rfl fun s _ => ?_
    change (((s.val.map (Fin.succAbove 0)).map (Fin.cons x w)).prod) = (s.val.map w).prod
    rw [Multiset.map_map]
    have he : (Fin.cons x w : Fin (n+2) → ℝ) ∘ Fin.succAbove 0 = w := by
      funext i
      simp only [Function.comp_apply, Fin.zero_succAbove, Fin.cons_succ]
    rw [he]
  · refine sum_congr rfl fun s _ => ?_
    change mass (Fin.cons x w) ((0 : Fin (n+2)) ::ₘ s.val) = x * mass (Fin.cons x w) s.val
    rw [mass_cons, Fin.cons_zero]

theorem charSum_alphabet (xs : List ℝ) (a : ℕ) :
    charSum (alphabet xs) a = SourceMode.coeffs xs a := by
  induction xs generalizing a with
  | nil =>
    unfold charSum
    change (∑ s : Sym (Fin 1) a, mass (fun _ => 1) s.val) = 1
    rw [Fintype.sum_unique]
    exact Multiset.prod_map_one
  | cons x xs ih =>
    induction a with
    | zero =>
      change charSum (Fin.cons x (alphabet xs)) 0 = SourceMode.coeffs xs 0
      rw [charSum_zero, ← ih 0, charSum_zero]
    | succ a iha =>
      change charSum (Fin.cons x (alphabet xs)) (a+1) =
        SourceMode.coeffs xs (a+1) + x * SourceMode.coeffs (x :: xs) a
      rw [charSum_cons, ih (a+1)]
      exact congrArg (fun z => SourceMode.coeffs xs (a+1) + x * z) iha

end
end FixedRank.Concentration
