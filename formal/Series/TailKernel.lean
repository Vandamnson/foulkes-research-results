import Series.Threshold

/-! Adjoining a zero threshold converts the full-rank tail inequalities
to equalities. The equality at zero forces a permutation fixing zero,
so the resulting sum is over the smaller symmetric group. -/
namespace FixedRank.Series
open Equiv.Perm Finset

theorem tail_kernel {d : ℕ} (p : Exponent d) (y : Shape d) :
    (∑ σ : Equiv.Perm (Fin (d+2)),
      if ∀ i, (y i : ℤ) ≤ tailArg p σ i then (Equiv.Perm.sign σ : ℤ) else 0) =
    ∑ τ : Equiv.Perm (Fin (d+1)),
      if ∀ i, (y i : ℤ) = p i + (τ i).val then (Equiv.Perm.sign τ : ℤ) else 0 := by
  let x : Fin (d+2) → ℤ := Fin.cons (0 : ℤ) (fun i : Fin (d+1) => (y i : ℤ) - p i + 1)
  have hx₀ : x 0 = 0 := by simp [x]
  have hx (i : Fin (d+1)) : x i.succ = (y i : ℤ) - p i + 1 := by simp [x]
  have hle (σ : Equiv.Perm (Fin (d+2))) :
      (∀ i, (y i : ℤ) ≤ tailArg p σ i) ↔ ∀ i, x i ≤ ((σ i).val : ℤ) := by
    constructor
    · intro h i
      cases i using Fin.cases with
      | zero => rw [hx₀]; exact Int.natCast_nonneg _
      | succ i =>
        have hi := h i
        unfold tailArg at hi
        rw [hx]
        omega
    · intro h i
      have hi := h i.succ
      rw [hx] at hi
      unfold tailArg
      omega
  have heq (τ : Equiv.Perm (Fin (d+1))) :
      (∀ i, x i = ((decomposeFin'Symm 0 τ i).val : ℤ)) ↔
      ∀ i, (y i : ℤ) = p i + (τ i).val := by
    constructor
    · intro h i
      have hi := h i.succ
      rw [hx, decomposeFin'Symm_succ, Fin.zero_succAbove, Fin.val_succ] at hi
      omega
    · intro h i
      cases i using Fin.cases with
      | zero => simp [hx₀]
      | succ i =>
        have hi := h i
        rw [hx, decomposeFin'Symm_succ, Fin.zero_succAbove, Fin.val_succ]
        omega
  simp only [hle]
  rw [threshold_det x hx₀, ← Equiv.sum_comp (decomposeFin' (n := d)).symm,
    Fintype.sum_prod_type, sum_eq_single 0]
  · apply sum_congr rfl
    intro τ _
    simp only [decomposeFin'_symm, heq, sign_decomposeFin'Symm, Fin.val_zero, pow_zero, one_mul]
  · intro k _ hk
    apply sum_eq_zero
    intro τ _
    rw [decomposeFin'_symm]
    apply ite_eq_right
    intro h
    have hz := h 0
    rw [hx₀, decomposeFin'Symm_zero] at hz
    have hkz : k.val = 0 := by omega
    exact hk (Fin.ext hkz)
  · simp

end FixedRank.Series
