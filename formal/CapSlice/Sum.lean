import CapSlice.Exact
import Mathlib.Algebra.BigOperators.Intervals

/-! The entire cost of imposing the cap is a sum of ranks. Bounding
each rank by one weight space suffices for saddle estimates. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Module Finset
noncomputable section
variable {d a b c : ℕ}

def top (n k : ℕ) (l : Shape (d+1)) : Exponent (d+1) :=
  fun i => if i = 0 then (n:ℤ)*k - (mass (tail l):ℤ) else (l i:ℤ)

def loss (a k : ℕ) (l : Shape (d+1)) : ℕ :=
  finrank ℂ (LinearMap.range (probe a k (top (a+1) k l)))

def cost (a k : ℕ) (l : Shape (d+1)) : ℕ :=
  weightCount a k (residual k (top (a+1) k l))

theorem loss_le (a k : ℕ) (l : Shape (d+1)) : loss a k l ≤ cost a k l := by
  unfold loss cost
  rw [← grid_weight_count]
  exact Submodule.finrank_le _

theorem lift_shape {n k : ℕ} {l : Shape (d+1)}
    (hl : Antitone (tail l)) (ht : mass (tail l) + tail l 0 ≤ n*k) :
    IsShape n k (completeSlot (n*k) (tail l)) := by
  refine ⟨?_,mass_completeSlot (by omega)⟩
  intro i j hij
  cases i using Fin.cases with
  | zero =>
    cases j using Fin.cases with
    | zero => exact le_rfl
    | succ j =>
      simp only [completeSlot,Fin.cons_succ,Fin.cons_zero]
      have h := hl (Fin.zero_le j)
      omega
  | succ i =>
    cases j using Fin.cases with
    | zero => simp at hij
    | succ j =>
      simp only [completeSlot,Fin.cons_succ]
      exact hl (Fin.succ_le_succ_iff.mp hij)

theorem step_loss {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*b) :
    coeff (a+1) (b+1) l = coeff (a+1) b l + (loss a (b+1) l : ℤ) := by
  have he := cap_step (lift_shape hl ht)
  have hp : shift (a+1) (fun i => (completeSlot ((a+1)*b) (tail l) i : ℤ)) =
      top (a+1) (b+1) l := by
    funext i
    cases i using Fin.cases with
    | zero =>
      simp only [shift,completeSlot,Fin.cons_zero,ite_true,top,
        Nat.cast_sub (by omega : mass (tail l) ≤ (a+1)*b),Nat.cast_mul,Nat.cast_add,Nat.cast_one]
      ring
    | succ i => simp [shift,completeSlot,top,tail]
  rw [hp,coeff_eq_of_tail _ _ (tail_completeSlot _ _),
    coeff_eq_of_tail _ b (tail_completeSlot _ _)] at he
  exact he

theorem total_loss {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*b) (hbc : b ≤ c) :
    coeff (a+1) c l = coeff (a+1) b l + ∑ k ∈ Ioc b c, (loss a k l : ℤ) := by
  induction c, hbc using Nat.le_induction with
  | base => simp
  | succ c hbc ih =>
    rw [step_loss hl (ht.trans (Nat.mul_le_mul_left _ hbc)),ih,
      Finset.sum_Ioc_succ_top hbc,add_assoc]

theorem capped {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ (a+1)*b) (hbc : b ≤ c) :
    coeff (a+1) b l ≤ coeff (a+1) c l ∧
      coeff (a+1) c l ≤ coeff (a+1) b l + ∑ k ∈ Ioc b c, (cost a k l : ℤ) := by
  rw [total_loss hl ht hbc]
  exact ⟨le_add_of_nonneg_right (sum_nonneg fun _ _ => Int.natCast_nonneg _),
    add_le_add_right (sum_le_sum fun k _ => Int.ofNat_le.mpr (loss_le a k l)) _⟩

end
end FixedRank.CapSlice
