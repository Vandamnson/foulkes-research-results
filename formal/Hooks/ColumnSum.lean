import Hooks.ColumnRec

namespace FixedRank.Hooks
open Equiv.Perm Finset
noncomputable section
variable {F : Family}

def headPerm {k : ℕ} (σ : Equiv.Perm (Fin k)) : Equiv.Perm (Fin (k+1)) :=
  decomposeFin.symm (0,σ)

theorem head_comp {k : ℕ} (σ : Equiv.Perm (Fin k)) (x : ℤ) (p : Fin k → ℤ) :
    (Fin.cons x p : Fin (k+1) → ℤ) ∘ headPerm σ = Fin.cons x (p ∘ σ) := by
  funext i
  cases i using Fin.cases with
  | zero => simp [headPerm]
  | succ i => simp [headPerm]

theorem Regular.fix_reg (hr : Regular F) (h : ℕ) : Regular (fix F h) where
  neg p i hi := hr.neg _ i.succ (by rwa [Fin.cons_succ])
  symm p σ := by
    unfold fix
    rw [← head_comp,hr.symm]
  zero p := hr.remove _ p

def binaryFamily (a b : ℕ) (x y : ℤ) : Family := fun _ p => wt a b x y p

theorem binary_regular (a b : ℕ) (x y : ℤ) : Regular (binaryFamily a b x y) where
  neg p i hi := wt_neg _ _ _ _ p i hi
  symm p σ := by
    unfold binaryFamily wt
    rw [← head_comp,← head_comp,weightCount_perm]
  zero p := wt_zero _ _ _ _ p

theorem run_range (hf : Regular F) (h s : ℕ) :
    runCol F h s = ∑ i ∈ range (s+1), (-1 : ℤ)^i * col (fix F (h+i)) (s-i) := by
  induction s generalizing h with
  | zero => simp [run_zero]
  | succ s ih =>
    rw [run_next hf,ih]
    conv_rhs => rw [sum_range_succ']
    simp only [pow_zero,one_mul,add_zero,Nat.sub_zero,Nat.succ_sub_succ_eq_sub,
      pow_succ,mul_neg_one,neg_mul,sum_neg_distrib]
    rw [sub_eq_add_neg,add_comm]
    congr 2
    apply sum_congr rfl
    intro i _
    rw [show h+1+i = h+(i+1) by omega]

theorem col_sum (hf : Regular F) (k : ℕ) :
    col F (k+1) = ∑ i ∈ Icc 1 (k+1), (-1 : ℤ)^(i-1) * col (fix F i) (k+1-i) := by
  rw [col_succ,run_range hf]
  refine sum_bij (fun i _ => i+1) ?_ ?_ ?_ ?_
  · intro i hi
    rw [mem_range] at hi
    exact mem_Icc.mpr (by omega)
  · exact fun _ _ _ _ he => Nat.add_right_cancel he
  · intro j hj
    rw [mem_Icc] at hj
    exact ⟨j-1,mem_range.mpr (by omega),by omega⟩
  · intro i _
    rw [Nat.succ_sub_one,Nat.succ_sub_succ_eq_sub,add_comm 1 i]

end
end FixedRank.Hooks
