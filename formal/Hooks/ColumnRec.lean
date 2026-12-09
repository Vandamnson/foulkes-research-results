import Hooks.Peel
import Mathlib.Order.Interval.Finset.Nat

/-! A finite column determinant on an arbitrary family of weights.
Expanding by the first positive color gives a signed recurrence. -/
namespace FixedRank.Hooks
open Equiv.Perm Finset
noncomputable section

abbrev Family := (k : ℕ) → (Fin k → ℤ) → ℤ

structure Regular (F : Family) : Prop where
  neg : ∀ {k} (p : Fin k → ℤ) (i : Fin k), p i < 0 → F k p = 0
  symm : ∀ {k} (p : Fin k → ℤ) (σ : Equiv.Perm (Fin k)), F k (p ∘ σ) = F k p
  zero : ∀ {k} (p : Fin k → ℤ), F (k+1) (Fin.cons 0 p) = F k p

def fix (F : Family) (h : ℕ) : Family := fun k p => F (k+1) (Fin.cons (h : ℤ) p)

def col (F : Family) (k : ℕ) : ℤ :=
  ∑ σ : Equiv.Perm (Fin k), (sign σ : ℤ) * F k (fun i => 1 + ((σ i).val : ℤ) - i.val)

def runTerm (F : Family) (h : ℕ) {s : ℕ} (σ : Equiv.Perm (Fin (s+1))) : ℤ :=
  F (s+1) (Fin.cons ((h : ℤ) + (σ 0).val) (fun i : Fin s => ((σ i.succ).val : ℤ) - i.val))

def runCol (F : Family) (h s : ℕ) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (s+1)), (sign σ : ℤ) * runTerm F h σ

theorem col_succ (F : Family) (s : ℕ) : col F (s+1) = runCol F 1 s := by
  apply sum_congr rfl
  intro σ _
  unfold runTerm
  congr 2
  funext i
  cases i using Fin.cases with
  | zero => simp
  | succ i => rw [Fin.cons_succ,Fin.val_succ]; omega

theorem run_zero (F : Family) (h : ℕ) : runCol F h 0 = col (fix F h) 0 := by
  unfold runCol col
  rw [sum_eq_single_of_mem (1 : Equiv.Perm (Fin (0+1))) (mem_univ _),
    sum_eq_single_of_mem (1 : Equiv.Perm (Fin 0)) (mem_univ _)]
  · simp only [runTerm,fix,one_apply,Fin.val_zero,Nat.cast_zero,add_zero,sign_one]
    congr 3
    exact Subsingleton.elim _ _
  · exact fun ρ _ hn => (hn (Subsingleton.elim _ _)).elim
  · exact fun ρ _ hn => (hn (Equiv.ext fun i => Fin.ext (by omega))).elim

theorem Regular.remove {F : Family} (hf : Regular F) {k : ℕ} (x : ℤ) (p : Fin k → ℤ) :
    F (k+2) (Fin.cons x (Fin.cons (0:ℤ) p)) = F (k+1) (Fin.cons x p) := by
  let v : Fin (k+2) → ℤ := Fin.cons x (Fin.cons 0 p)
  have he : v ∘ Equiv.swap 0 1 = (Fin.cons 0 (Fin.cons x p) : Fin (k+2) → ℤ) := by
    funext i
    cases i using Fin.cases with
    | zero => rw [Function.comp_apply,Equiv.swap_apply_left]; rfl
    | succ i =>
      cases i using Fin.cases with
      | zero => rw [Function.comp_apply,Fin.succ_zero_eq_one,Equiv.swap_apply_right]; rfl
      | succ i =>
        have hn : i.succ.succ ≠ (1 : Fin (k+2)) := (Fin.succ_injective _).ne (Fin.succ_ne_zero i)
        rw [Function.comp_apply,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _) hn]
        simp [v]
  exact (hf.symm v (Equiv.swap 0 1)).symm.trans ((congrArg (F _) he).trans (hf.zero _))

theorem run_next {F : Family} (hf : Regular F) (h s : ℕ) :
    runCol F h (s+1) = col (fix F h) (s+1) - runCol F (h+1) s := by
  unfold runCol col
  rw [rotate_of_lower (runTerm F h)]
  · congr 1
    · apply sum_congr rfl
      intro ρ _
      simp only [runTerm,fix,decomposeFin'Symm_zero,decomposeFin'Symm_succ,
        Fin.zero_succAbove,Fin.val_succ,Fin.val_zero,Nat.cast_zero,add_zero]
      have he : (fun i : Fin (s+1) => (((ρ i).val+1 : ℕ) : ℤ) - i.val) =
          (fun i => 1 + ((ρ i).val : ℤ) - i.val) := by funext i; omega
      rw [he]
    · apply sum_congr rfl
      intro ρ _
      unfold runTerm
      rw [cross_zero,Fin.val_succ]
      have he : (fun i : Fin (s+1) => ((cross ρ i.succ).val : ℤ) - i.val) =
          (Fin.cons 0 (fun i : Fin s => ((ρ i.succ).val : ℤ) - i.val) : Fin (s+1) → ℤ) := by
        funext i
        cases i using Fin.cases with
        | zero => rw [Fin.succ_zero_eq_one,cross_one,Fin.cons_zero]; simp
        | succ i => rw [cross_later,Fin.cons_succ,Fin.val_succ,Fin.val_succ]; omega
      rw [he,hf.remove,show (h : ℤ) + (((ρ 0).val+1 : ℕ) : ℤ) = ((h+1 : ℕ) : ℤ)+(ρ 0).val by omega]
  · intro σ hn i
    by_contra hi
    apply hn
    unfold runTerm
    exact hf.neg _ i.succ.succ (by rw [Fin.cons_succ]; omega)

end
end FixedRank.Hooks
