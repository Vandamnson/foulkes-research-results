import Proxy.Kernel
import Proxy.Factor

/-! Exact extraction against the two alternating factors. Only a finite
list of shifted frequencies matters. On these frequencies a Gaussian
weight gives an explicit positive determinant product. -/
namespace FixedRank.Proxy
open Finset Extraction Conditioned Coupling
noncomputable section
variable {r : ℕ}

def test (l : Fin (r+1) → ℕ) (F : (Fin (r+1) → ℝ) → ℂ) (θ : Fin r → ℝ) : ℂ :=
  F (Fin.cons 0 θ) * wall l (Fin.cons 0 θ)

theorem test_continuous (l : Fin (r+1) → ℕ) {F : (Fin (r+1) → ℝ) → ℂ}
    (hF : Continuous F) : Continuous (test l F) :=
  (hF.comp continuous_anchor).mul ((wall_continuous l).comp continuous_anchor)

theorem test_kernel (l : Fin (r+1) → ℕ) (S : Finset (Fin (r+1) → ℤ))
    (A : (Fin (r+1) → ℤ) → ℂ)
    (hs : ∀ k ∈ S, (∑ i, k i) = ((∑ i, l i : ℕ) : ℤ))
    (ha : ∀ π σ, atom l π σ ∈ S) :
    average r (test l (kernel S A)) = (Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ *
      ∑ π : Equiv.Perm (Fin (r+1)), ∑ σ : Equiv.Perm (Fin (r+1)),
        (((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)) * A (atom l π σ) := by
  let P := Equiv.Perm (Fin (r+1))
  let e (π σ : P) := ((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)
  let T (π σ : P) (θ : Fin r → ℝ) :=
    e π σ * (kernel S A (Fin.cons 0 θ) * shiftMode (atom l π σ) (Fin.cons 0 θ))
  have hc (π σ) : Continuous (T π σ) := continuous_const.mul
    (((kernel_continuous S A).comp continuous_anchor).mul
      ((shiftMode_continuous (atom l π σ)).comp continuous_anchor))
  have hr (π) : Continuous (fun θ => ∑ σ, T π σ θ) :=
    continuous_finsetSum _ fun σ _ => hc π σ
  have he (θ : Fin r → ℝ) : test l (kernel S A) θ =
      (Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ * ∑ π, ∑ σ, T π σ θ := by
    rw [test, wall_expansion, mul_left_comm, mul_sum]
    apply congrArg ((Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ * ·)
    refine sum_congr rfl fun π _ => ?_
    rw [mul_sum]
    exact sum_congr rfl fun σ _ => mul_left_comm _ _ _
  rw [funext he, average_const_mul, average_finsetSum univ _ hr]
  apply congrArg ((Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ * ·)
  refine sum_congr rfl fun π _ => ?_
  rw [average_finsetSum univ _ (hc π)]
  refine sum_congr rfl fun σ _ => ?_
  unfold T e
  rw [average_const_mul, kernel_extract S A _ (ha π σ) (fun j hj => (hs j hj).trans (atom_sum l π σ).symm)]

theorem gaussian_transform (l : Fin (r+1) → ℕ) (S : Finset (Fin (r+1) → ℤ))
    (hs : ∀ k ∈ S, (∑ i, k i) = ((∑ i, l i : ℕ) : ℤ))
    (ha : ∀ π σ, atom l π σ ∈ S) (μ t : ℝ) :
    average r (test l (kernel S (fun k => (gauss k μ t : ℂ)))) =
      ((gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t : ℝ) : ℂ) := by
  have h := congrArg (fun x : ℝ => (x : ℂ)) (double_gaussian_sum l μ t)
  simp only [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_intCast, Complex.ofReal_natCast] at h
  have hn : (Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ) ≠ 0 :=
    Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  rw [test_kernel l S _ hs ha, h, mul_assoc (Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ),
    inv_mul_cancel_left₀ hn, Complex.ofReal_mul]

end
end FixedRank.Proxy
