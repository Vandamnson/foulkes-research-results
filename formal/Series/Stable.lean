import Series.TailKernel
import Series.Select
import Series.Slice
import Series.Branch
import Series.Convolution

/-! Long-strip extraction equals restriction to one fewer variable.
Use the determinant identity first with enough room to fit every
monomial. The exact Pieri rule lowers the bound to the second part. -/
namespace FixedRank.Series
open Finset
noncomputable section
variable {d n j : ℕ}

private theorem full_bound (l v : Shape (d+1)) (h : mass v ≤ l 0)
    (σ : Equiv.Perm (Fin (d+2))) :
    (∀ i, (v i : ℤ) ≤ shifted l i + (σ i).val) ↔
    ∀ i, (tail v i : ℤ) ≤ tailArg (shifted (tail l)) σ i := by
  constructor
  · intro hh i
    have hi := hh i.succ
    simp only [shifted,Fin.val_succ] at hi
    simp only [tail,tailArg,shifted]
    omega
  · intro hh i
    cases i using Fin.cases with
    | zero =>
      have hle := (slot_le_mass v 0).trans h
      simp only [shifted,Fin.val_zero]
      omega
    | succ i =>
      have hi := hh i
      simp only [tailArg,shifted,tail] at hi
      simp only [shifted,Fin.val_succ]
      omega

theorem slice_large {F : Exponent (d+1) → ℤ} (hn : Homogeneous n F)
    (l : Shape (d+1)) (ht : mass l = n + j) (h : n ≤ l 0) :
    timesH j (clear F) (shifted l) = clear (slice n F) (shifted (tail l)) := by
  have htotal (σ : Equiv.Perm (Fin (d+2))) :
      ∑ i, (shifted l i + (σ i).val) = (n : ℤ) + j := by
    rw [sum_add_distrib,shift_sum,Equiv.sum_comp σ (fun i : Fin (d+2) => (i.val : ℤ))]
    rw [sub_add_cancel,ht,Nat.cast_add]
  rw [← clear_timesH]
  unfold clear
  simp_rw [fun σ => timesH_select (j:=j) hn _ (htotal σ),slice_select hn,mul_sum]
  rw [sum_comm]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun v hv => ?_
  have hb := ((mem_monomials v).mp hv).le.trans h
  have he := congrArg (fun z : ℤ => z * F (fun i => v i))
    (tail_kernel (shifted (tail l)) (tail v))
  simpa only [sum_mul,ite_mul,mul_ite,mul_zero,zero_mul,full_bound l v hb] using he

theorem long_strip {F : Exponent (d+1) → ℤ} (hs : Symmetric F) (hn : Homogeneous n F)
    (l : Shape (d+1)) (hl : Antitone l) (ht : mass l = n + j) (h : tail l 0 ≤ j) :
    timesH j (clear F) (shifted l) = clear (slice n F) (shifted (tail l)) := by
  let m : Shape (d+1) := Fin.cons (l 0 + n) (tail l)
  have hm : Antitone m := by
    intro i k hik
    cases i using Fin.cases with
    | zero =>
      cases k using Fin.cases with
      | zero => exact le_rfl
      | succ k =>
        simp only [m,Fin.cons_succ,Fin.cons_zero,tail]
        exact (hl (Fin.zero_le k.succ)).trans (Nat.le_add_right _ _)
    | succ i =>
      cases k using Fin.cases with
      | zero => simp at hik
      | succ k =>
        simp only [m,Fin.cons_succ,tail]
        exact hl hik
  have he : tail m = tail l := by funext i; simp [tail,m]
  have hm0 : m 0 = l 0 + n := by simp [m]
  have hdeg : mass m = n + (j+n) := by
    rw [mass_tail,he,hm0]
    rw [mass_tail] at ht
    omega
  rw [first_part_stability j (j+n) l m hl hm he.symm h
    (by rw [he]; omega) (by omega) F hs hn,slice_large hn m hdeg (by omega),he]

end
end FixedRank.Series
