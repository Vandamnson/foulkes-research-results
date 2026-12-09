import Series.Expansion

/-! Specialize the first letter to 1. For fixed total degree the
omitted coordinate is forced, even for Laurent exponent queries. -/
namespace FixedRank.Series
open Finset
noncomputable section
variable {d n : ℕ}

def restore (n : ℕ) (p : Exponent d) : Exponent (d+1) :=
  Fin.cons ((n : ℤ) - ∑ i, p i) p

def slice (n : ℕ) (F : Exponent (d+1) → ℤ) (p : Exponent d) : ℤ :=
  F (restore n p)

theorem restore_sum (n : ℕ) (p : Exponent d) : ∑ i, restore n p i = (n : ℤ) := by
  rw [Fin.sum_univ_succ]
  simp [restore]

theorem restore_tail (v : Shape (d+1)) (hv : mass v = n) (p : Exponent d)
    (h : ∀ i, (tail v i : ℤ) = p i) : restore n p = (fun i => (v i : ℤ)) := by
  funext i
  cases i using Fin.cases with
  | zero =>
    have he : (mass (tail v) : ℤ) = ∑ i, p i := by
      unfold mass
      rw [Nat.cast_sum]
      exact sum_congr rfl fun i _ => h i
    rw [mass_tail] at hv
    simp only [restore,Fin.cons_zero]
    omega
  | succ i => simpa only [restore,Fin.cons_succ,tail] using (h i).symm

theorem slice_select {F : Exponent (d+1) → ℤ} (hn : Homogeneous n F) (p : Exponent d) :
    slice n F p = ∑ v ∈ monomials (d+1) n,
      if ∀ i, (tail v i : ℤ) = p i then F (fun i => v i) else 0 := by
  unfold slice
  by_cases hz : F (restore n p) = 0
  · rw [hz]
    symm
    refine sum_eq_zero fun v hv => ?_
    split
    next h => exact (congrArg F (restore_tail v ((mem_monomials _).mp hv) p h)).symm.trans hz
    next => rfl
  let w : Shape (d+1) := fun i => (restore n p i).toNat
  have he (i) : (w i : ℤ) = restore n p i := Int.toNat_of_nonneg ((hn _ hz).1 i)
  have hw : w ∈ monomials (d+1) n := by
    apply (mem_monomials _).mpr
    apply Nat.cast_injective (R := ℤ)
    unfold mass
    rw [Nat.cast_sum]
    exact (sum_congr rfl (fun i _ => he i)).trans (restore_sum n p)
  rw [sum_eq_single_of_mem w hw]
  · have ht (i) : (tail w i : ℤ) = p i := (he i.succ).trans (by simp [restore])
    rw [ite_eq_left ht,show (fun i => (w i : ℤ)) = restore n p from funext he]
  · intro v hv hne
    split
    next h =>
      have h' := restore_tail v ((mem_monomials _).mp hv) p h
      exact (hne (by funext i; simp [w,h'])).elim
    next => rfl

end
end FixedRank.Series
