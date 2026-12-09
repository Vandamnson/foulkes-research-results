import Hooks.Peel

/-! A two-letter specialization plus ordinary column coefficients suffice
for all partitions whose third part is at most one. -/
namespace FixedRank.Hooks
open Equiv.Perm Finset
noncomputable section
variable {k a b : ℕ} {l : Shape (k+1)}

def hookTerm (a b : ℕ) (l : Shape (k+1)) (σ : Equiv.Perm (Fin (k+2))) : ℤ :=
  weightCount a b (fun i => shifted l i + (σ i).val)

theorem hookTerm_wt (a b : ℕ) (l : Shape (k+1)) (σ : Equiv.Perm (Fin (k+2)))
    (hl : ∀ i : Fin k, l i.succ.succ = 1) :
    hookTerm a b l σ =
      wt a b ((l 0 : ℤ) + (σ 0).val) ((l 1 : ℤ) - 1 + (σ 1).val)
        (fun i : Fin k => ((σ i.succ.succ).val : ℤ) - i.succ.val) := by
  unfold hookTerm wt
  congr 2
  funext i
  cases i using Fin.cases with
  | zero => simp [shifted]
  | succ i =>
    cases i using Fin.cases with
    | zero => simp only [shifted,Fin.succ_zero_eq_one,Fin.val_one]; simp
    | succ i =>
      simp only [shifted,hl,Fin.cons_succ,Fin.val_succ]
      omega

theorem hook_formula (h : IsShape a b l) (hl : ∀ i : Fin k, l i.succ.succ = 1) :
    coeff a b l = peel a b k (l 0) (l 1) - peel a b k ((l 1 : ℤ)-1) ((l 0 : ℤ)+1) := by
  rw [coeff_eq_alternant h,← cleared_dominant]
  change (∑ σ, (sign σ : ℤ) * hookTerm a b l σ) = _
  rw [rotate_of_lower (hookTerm a b l)]
  · unfold peel
    congr 1
    · apply sum_congr rfl
      intro ρ _
      rw [hookTerm_wt _ _ _ _ hl,aux]
      simp only [decomposeFin'Symm_zero,← Fin.succ_zero_eq_one,decomposeFin'Symm_succ,
        Fin.zero_succAbove,Fin.val_succ,Fin.val_zero,Nat.cast_zero,add_zero,Nat.cast_add,Nat.cast_one]
      congr 2
      · omega
      · funext i; omega
    · apply sum_congr rfl
      intro ρ _
      rw [hookTerm_wt _ _ _ _ hl,aux,wt_swap]
      simp only [cross_zero,cross_one,cross_later,Fin.val_succ,Fin.val_zero,
        Nat.cast_zero,add_zero,Nat.cast_add,Nat.cast_one]
      congr 2
      · omega
      · funext i; omega
  · intro σ hn i
    by_contra hi
    apply hn
    rw [hookTerm_wt _ _ _ _ hl]
    exact wt_neg _ _ _ _ _ i (by omega)

theorem hook_swap (hc : ∀ j x y, column a b j x y = column b a j x y)
    (h : IsShape a b l) (hl : ∀ i : Fin k, l i.succ.succ = 1) :
    coeff a b l = coeff b a l := by
  have h' : IsShape b a l := ⟨h.1,h.2.trans (Nat.mul_comm _ _)⟩
  rw [hook_formula h hl,hook_formula h' hl,peel_swap hc,peel_swap hc]

end
end FixedRank.Hooks
