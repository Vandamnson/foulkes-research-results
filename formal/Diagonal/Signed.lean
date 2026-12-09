import Diagonal.SignedSum
import Diagonal.Frequency
import Central.Signed

/-! Evaluation of the signed Gaussian integral with an explicit error
uniform in the frequencies. The diagonal mass is kept on the left. -/
namespace FixedRank.Diagonal
open Finset Extraction Coupling Conditioned Central Moments
noncomputable section
variable {r d a g : ℕ}

theorem alternating_projected (l : Fin (r+1) → ℕ) (t μ : ℝ) :
    alternating l (fun k => average r (projected t μ k)) =
      average r (Proxy.test l (kernel t μ)) := by
  let P := Equiv.Perm (Fin (r+1))
  let e (π σ : P) := ((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)
  let T (π σ : P) (θ : Fin r → ℝ) := e π σ * projected t μ (Proxy.atom l π σ) θ
  have hc (π σ) : Continuous (T π σ) := continuous_const.mul (projected_continuous _ _ _)
  have hr (π) : Continuous (fun θ => ∑ σ, T π σ θ) :=
    continuous_finsetSum _ fun σ _ => hc π σ
  have he (θ : Fin r → ℝ) : Proxy.test l (kernel t μ) θ =
      (Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ * ∑ π, ∑ σ, T π σ θ := by
    rw [Proxy.test, Proxy.wall_expansion, mul_left_comm, mul_sum]
    apply congrArg ((Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ * ·)
    refine sum_congr rfl fun π _ => ?_
    rw [mul_sum]
    exact sum_congr rfl fun σ _ => mul_left_comm _ _ _
  rw [funext he, average_const_mul, average_finsetSum univ _ hr, alternating]
  apply congrArg ((Fintype.card (Equiv.Perm (Fin (r+1))) : ℂ)⁻¹ * ·)
  refine sum_congr rfl fun π _ => ?_
  rw [average_finsetSum univ _ (hc π)]
  refine sum_congr rfl fun σ _ => ?_
  exact (average_const_mul (e π σ) (projected t μ (Proxy.atom l π σ))).symm

theorem signed_kernel {t μ : ℝ} (ht : 1 ≤ t) (l : Fin (r+1) → ℕ)
    (hl : ((∑ i, l i : ℕ) : ℝ) = ((r+1 : ℕ) : ℝ) * μ) :
    ‖(mass (((r+1 : ℕ) : ℝ)*t) : ℂ) * average r (Proxy.test l (kernel t μ)) -
        (mass t : ℂ) ^ (r+1) *
          ((gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t : ℝ) : ℂ)‖ ≤
      (Fintype.card (Equiv.Perm (Fin (r+1))) : ℝ) * diagonalError r t := by
  rw [← alternating_projected, ← alternating_gauss, ← alternating_mul, ← alternating_mul]
  apply alternating_bound
  intro π σ
  apply projected_frequency ht
  rw [← Int.cast_sum, Proxy.atom_sum, Int.cast_natCast]
  exact hl

theorem signed_integral {l : Shape (d+1)} (hl : IsShape a g l)
    (ht : 1 ≤ (a:ℝ)*variance (d+2) g) :
    let t := (a:ℝ)*variance (d+2) g
    let μ := (a:ℝ)*g/((d+2:ℕ):ℝ)
    ‖(mass (((d+2 : ℕ) : ℝ)*t) : ℂ) * gaussianIntegral a g l -
        (mass t : ℂ) ^ (d+2) *
          ((gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t : ℝ) : ℂ)‖ ≤
      (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ) * diagonalError (d+1) t := by
  intro t μ
  have he : ((∑ i, l i : ℕ) : ℝ) = ((d+2 : ℕ) : ℝ) * μ := by
    rw [hl.2, Nat.cast_mul]
    exact (mul_div_cancel₀ _ (by positivity : ((d+2 : ℕ) : ℝ) ≠ 0)).symm
  have h := signed_kernel ht l he
  have htst : Proxy.test l (kernel t μ) =
      (fun θ => gaussian a g θ * Proxy.wall l (Fin.cons 0 θ)) := by
    funext θ
    unfold Proxy.test t μ
    rw [kernel_gaussian]
  rw [htst] at h
  exact h

end
end FixedRank.Diagonal
