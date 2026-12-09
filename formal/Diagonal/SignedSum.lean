import Proxy.Transform

/-! A uniform per-mode error loses at most one factorial after the two
permutation sums and their normalization. -/
namespace FixedRank.Diagonal
open Finset Extraction Coupling Conditioned
noncomputable section
variable {n r : ℕ}

def alternating (l : Fin n → ℕ) (A : (Fin n → ℤ) → ℂ) : ℂ :=
  (Fintype.card (Equiv.Perm (Fin n)) : ℂ)⁻¹ *
    ∑ π : Equiv.Perm (Fin n), ∑ σ : Equiv.Perm (Fin n),
      (((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)) *
        A (Proxy.atom l π σ)

theorem alternating_mul (l : Fin n → ℕ) (c : ℂ) (A : (Fin n → ℤ) → ℂ) :
    alternating l (fun k => c * A k) = c * alternating l A := by
  unfold alternating
  rw [mul_left_comm c]
  apply congrArg ((Fintype.card (Equiv.Perm (Fin n)) : ℂ)⁻¹ * ·)
  rw [mul_sum]
  refine sum_congr rfl fun π _ => ?_
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => mul_left_comm _ _ _

theorem alternating_gauss (l : Fin n → ℕ) (μ t : ℝ) :
    alternating l (fun k => (Proxy.gauss k μ t : ℂ)) =
      ((gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t : ℝ) : ℂ) := by
  have h := congrArg (fun x : ℝ => (x : ℂ)) (Proxy.double_gaussian_sum l μ t)
  simp only [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_intCast, Complex.ofReal_natCast] at h
  have hn : (Fintype.card (Equiv.Perm (Fin n)) : ℂ) ≠ 0 :=
    Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  rw [alternating, h, mul_assoc (Fintype.card (Equiv.Perm (Fin n)) : ℂ),
    inv_mul_cancel_left₀ hn, Complex.ofReal_mul]

theorem alternating_bound (l : Fin n → ℕ) (A B : (Fin n → ℤ) → ℂ) {E : ℝ}
    (h : ∀ π σ, ‖A (Proxy.atom l π σ) - B (Proxy.atom l π σ)‖ ≤ E) :
    ‖alternating l A - alternating l B‖ ≤ (Fintype.card (Equiv.Perm (Fin n)) : ℝ) * E := by
  let P := Equiv.Perm (Fin n)
  let N := (Fintype.card P : ℝ)
  have hn : 0 < N := Nat.cast_pos.mpr Fintype.card_pos
  have hsign (π : P) : ‖((Equiv.Perm.sign π : ℤ) : ℂ)‖ = 1 := by
    rcases Int.units_eq_one_or (Equiv.Perm.sign π) with hπ | hπ <;> simp [hπ]
  have hs (f : P → ℂ) (M : ℝ) (hf : ∀ i, ‖f i‖ ≤ M) : ‖∑ i, f i‖ ≤ N * M := by
    apply (norm_sum_le _ _).trans
    simpa only [sum_const, card_univ, nsmul_eq_mul, N] using
      (sum_le_sum (s := univ) (fun i _ => hf i))
  rw [alternating, alternating, ← mul_sub, norm_mul, norm_inv, Complex.norm_natCast,
    inv_mul_le_iff₀ hn, ← sum_sub_distrib]
  refine hs _ _ fun π => ?_
  rw [← sum_sub_distrib]
  refine hs _ _ fun σ => ?_
  rw [← mul_sub, norm_mul, norm_mul, hsign, hsign, one_mul, one_mul]
  exact h π σ

end
end FixedRank.Diagonal
