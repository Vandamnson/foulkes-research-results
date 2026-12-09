import Conditioned.Symmetry

/-! A finite Fourier polynomial on a fixed total-degree hyperplane.
Its anchored coefficients are exact even at signed integer frequencies.
The support can be enlarged freely within the hyperplane. -/
namespace FixedRank.Proxy
open Finset Extraction Conditioned
noncomputable section
variable {r : ℕ}

def kernel (S : Finset (Fin r → ℤ)) (A : (Fin r → ℤ) → ℂ) (φ : Fin r → ℝ) : ℂ :=
  ∑ k ∈ S, A k * mode k 0 φ

theorem kernel_continuous (S : Finset (Fin r → ℤ)) (A : (Fin r → ℤ) → ℂ) :
    Continuous (kernel S A) := by
  unfold kernel
  refine continuous_finsetSum _ fun k _ => continuous_const.mul ?_
  unfold mode
  fun_prop

theorem kernel_mode (S : Finset (Fin r → ℤ)) (A : (Fin r → ℤ) → ℂ)
    (k : Fin r → ℤ) (φ : Fin r → ℝ) :
    kernel S A φ * shiftMode k φ = ∑ j ∈ S, A j * mode j k φ := by
  rw [kernel, sum_mul]
  refine sum_congr rfl fun j _ => ?_
  rw [mul_assoc]
  refine congrArg (A j * ·) ?_
  unfold mode shiftMode
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  rw [← Complex.exp_add]
  apply congrArg Complex.exp
  simp only [Pi.zero_apply, sub_zero, Int.cast_sub]
  ring

theorem kernel_extract (S : Finset (Fin (r+1) → ℤ)) (A : (Fin (r+1) → ℤ) → ℂ)
    (k : Fin (r+1) → ℤ) (hk : k ∈ S) (hs : ∀ j ∈ S, (∑ i, j i) = ∑ i, k i) :
    average r (fun θ => kernel S A (Fin.cons 0 θ) * shiftMode k (Fin.cons 0 θ)) = A k := by
  simp_rw [kernel_mode]
  rw [anchored_average S A (fun j => j) k hs, average_extract]
  rw [sum_filter, sum_ite_eq', ite_eq_left hk]

end
end FixedRank.Proxy
