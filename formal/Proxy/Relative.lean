import Proxy.Error
import Proxy.Floor

/-! A sufficient weighted error estimate for a relative approximation of
the ordinary Schur coefficient, in the single equal-radius block.
All shifted row differences cancel from the required precision. -/
namespace FixedRank.Proxy
open Finset Extraction Conditioned Coupling Walls
noncomputable section
variable {d a g n : ℕ}

def model (S : Finset (Fin n → ℤ)) (C μ t : ℝ) (φ : Fin n → ℝ) : ℂ :=
  (C : ℂ) * kernel S (fun k => (gauss k μ t : ℂ)) φ

def mainTerm (l : Fin n → ℕ) (C μ t : ℝ) : ℝ :=
  C * (gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t)

theorem model_average {r : ℕ} (l : Fin (r+1) → ℕ) (S : Finset (Fin (r+1) → ℤ))
    (hs : ∀ k ∈ S, (∑ i, k i) = ((∑ i, l i : ℕ) : ℤ))
    (ha : ∀ π σ, atom l π σ ∈ S) (C μ t : ℝ) :
    average r (test l (model S C μ t)) = (mainTerm l C μ t : ℂ) := by
  have he (θ : Fin r → ℝ) : test l (model S C μ t) θ =
      (C : ℂ) * test l (kernel S (fun k => (gauss k μ t : ℂ))) θ := mul_assoc _ _ _
  rw [funext he, average_const_mul, gaussian_transform l S hs ha μ t, mainTerm, Complex.ofReal_mul C]

theorem ordinary_error {l : Shape (d+1)} (hl : IsShape a g l) (S : Finset (Fin (d+2) → ℤ))
    (hs : ∀ k ∈ S, (∑ i, k i) = ((∑ i, l i : ℕ) : ℤ))
    (ha : ∀ π σ, atom l π σ ∈ S) (C μ t : ℝ) :
    |(coeff a g l : ℝ) - mainTerm l C μ t| ≤
      (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ)⁻¹ * gaps (wallIndex l) *
        deviation (tiltedCharacter a g (fun _ => 1)) (model S C μ t) := by
  have hF : Continuous (tiltedCharacter a g (fun _ : Fin (d+2) => 1)) := by
    unfold tiltedCharacter phase
    fun_prop
  have hG : Continuous (model S C μ t) := continuous_const.mul (kernel_continuous _ _)
  have h := deviation_bound l hl.1 hF hG
  rw [ordinary_transform hl, model_average l S hs ha, ← Complex.ofReal_intCast,
    ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs] at h
  exact h

theorem ordinary_relative {l : Shape (d+1)} (hl : IsShape a g l) (S : Finset (Fin (d+2) → ℤ))
    (hs : ∀ k ∈ S, (∑ i, k i) = ((∑ i, l i : ℕ) : ℤ))
    (ha : ∀ π σ, atom l π σ ∈ S) {C μ t B ε : ℝ} (hC : 0 < C) (ht : 0 < t) (hε : 0 ≤ ε)
    (hg : ∀ i j, i < j → gaussianGap (fun i => (l i : ℝ)) i j ≤ B * t)
    (he : (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ)⁻¹ *
      deviation (tiltedCharacter a g (fun _ => 1)) (model S C μ t) ≤
        ε * C * gaussShift (fun i => (l i : ℝ)) μ t 1 * floorScale (d+2) t B) :
    |(coeff a g l : ℝ) - mainTerm l C μ t| ≤ ε * mainTerm l C μ t := by
  have hanti : Antitone (fun i => (l i : ℝ)) := fun _ _ hij => Nat.cast_le.mpr (hl.1 hij)
  have hprod := (gaussian_product_bounds hanti ht hg).1
  rw [floor_factor l hl.1] at hprod
  have hbase : 0 < gaussShift (fun i => (l i : ℝ)) μ t 1 := Real.exp_pos _
  refine (ordinary_error hl S hs ha C μ t).trans ?_
  rw [mul_right_comm, mul_comm _ (gaps (wallIndex l))]
  refine (mul_le_mul_of_nonneg_left he (gapScale_pos l hl.1).le).trans ?_
  unfold mainTerm
  calc
    _ = ε * (C * (gaussShift (fun i => (l i : ℝ)) μ t 1 *
        (gaps (wallIndex l) * floorScale (d+2) t B))) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left hprod hbase.le) hC.le) hε

end
end FixedRank.Proxy
