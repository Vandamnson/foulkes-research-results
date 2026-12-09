import Hooks.Rotate
import Hooks.BinaryTail

/-! Peel the first two rows of a hook tail. Only ordinary column
coefficients in the auxiliary alphabet need to be symmetric in a,b. -/
namespace FixedRank.Hooks
open Equiv.Perm Finset
noncomputable section
variable {k a b : ℕ}

def column (a b k : ℕ) (x y : ℤ) : ℤ :=
  ∑ σ : Equiv.Perm (Fin k), (sign σ : ℤ) *
    wt a b x y (fun i => 1 + ((σ i).val : ℤ) - i.val)

def aux (a b : ℕ) (x y : ℤ) (ρ : Equiv.Perm (Fin (k+1))) : ℤ :=
  wt a b x (y + (ρ 0).val) (fun i : Fin k => ((ρ i.succ).val : ℤ) - i.val)

def peel (a b k : ℕ) (x y : ℤ) : ℤ :=
  ∑ ρ : Equiv.Perm (Fin (k+1)), (sign ρ : ℤ) * aux a b x y ρ

theorem peel_base (a b : ℕ) (x y : ℤ) : peel a b 0 x y = column a b 0 x y := by
  unfold peel column
  rw [sum_eq_single_of_mem (1 : Equiv.Perm (Fin (0+1))) (mem_univ _),
    sum_eq_single_of_mem (1 : Equiv.Perm (Fin 0)) (mem_univ _)]
  · simp only [aux,one_apply,Fin.val_zero,Nat.cast_zero,add_zero,sign_one]
    exact congrArg (fun p : Fin 0 → ℤ => ((1 : ℤˣ) : ℤ) * wt a b x y p) (Subsingleton.elim _ _)
  · exact fun ρ _ hn => (hn (Subsingleton.elim _ _)).elim
  · exact fun ρ _ hn => (hn (Equiv.ext fun i => Fin.ext (by omega))).elim

theorem peel_next (a b k : ℕ) (x y : ℤ) :
    peel a b (k+1) x y = column a b (k+1) x y - peel a b k x (y+1) := by
  unfold peel column
  rw [rotate_of_lower (aux a b x y)]
  · congr 1
    · apply sum_congr rfl
      intro ρ _
      simp only [aux,decomposeFin'Symm_zero,decomposeFin'Symm_succ,Fin.zero_succAbove,
        Fin.val_succ,Fin.val_zero,Nat.cast_zero,add_zero]
      have he : (fun i : Fin (k+1) => (((ρ i).val+1 : ℕ) : ℤ) - i.val) =
          (fun i => 1 + ((ρ i).val : ℤ) - i.val) := by funext i; omega
      rw [he]
    · apply sum_congr rfl
      intro ρ _
      unfold aux
      rw [cross_zero,Fin.val_succ]
      have he : (fun i : Fin (k+1) => ((cross ρ i.succ).val : ℤ) - i.val) =
          (Fin.cons 0 (fun i : Fin k => ((ρ i.succ).val : ℤ) - i.val) : Fin (k+1) → ℤ) := by
        funext i
        cases i using Fin.cases with
        | zero => rw [Fin.succ_zero_eq_one,cross_one,Fin.cons_zero]; simp
        | succ i => rw [cross_later,Fin.cons_succ,Fin.val_succ,Fin.val_succ]; omega
      rw [he,wt_zero,show y + (((ρ 0).val+1 : ℕ) : ℤ) = y+1+(ρ 0).val by omega]
  · intro σ hn i
    by_contra h
    apply hn
    unfold aux
    exact wt_neg _ _ _ _ _ i.succ (by omega)

theorem peel_swap (h : ∀ k x y, column a b k x y = column b a k x y)
    (k : ℕ) (x y : ℤ) : peel a b k x y = peel b a k x y := by
  induction k generalizing y with
  | zero => rw [peel_base,peel_base,h]
  | succ k ih => rw [peel_next,peel_next,h,ih]

end
end FixedRank.Hooks
