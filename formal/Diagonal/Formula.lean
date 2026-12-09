import Diagonal.Scalar
import Diagonal.Squares
import Central.Gaussian
import Extraction.RareBlock

/-! The diagonal kernel: a product of shifted Gaussian atoms splits into a
centered Gaussian kernel, a pure frequency mode, and one Gaussian atom in the
diagonal direction. -/
namespace FixedRank.Diagonal
open Finset Extraction Moments Conditioned Central

noncomputable def kernel {n : ℕ} (t μ : ℝ) (φ : Fin n → ℝ) : ℂ :=
  wave ((n : ℝ) * μ * avg φ) * (Real.exp (-(t/2) * ∑ i, (center φ i)^2) : ℂ)

theorem split_atom {n : ℕ} [NeZero n] (t μ : ℝ) (k : Fin n → ℤ)
    (hk : (∑ i, (k i : ℝ)) = (n : ℝ) * μ) (φ : Fin n → ℝ) (s : ℝ) :
    (∏ i, atom t ((k i : ℝ) - μ) (φ i + s)) =
      kernel t μ φ * shiftMode k φ * atom ((n : ℝ)*t) 0 (s + avg φ) := by
  have hP := congrArg Complex.ofReal (squares_center φ s)
  have hQ := congrArg Complex.ofReal (linear_phase k μ hk φ s)
  have hA : (∑ i, (-(t : ℂ) / 2 * ((φ i + s : ℝ) : ℂ)^2
        - Complex.I * (((k i : ℝ) - μ : ℝ) : ℂ) * ((φ i + s : ℝ) : ℂ))) =
      -(t : ℂ) / 2 * ((∑ i, (φ i + s)^2 : ℝ) : ℂ)
        - Complex.I * ((∑ i, ((k i : ℝ) - μ) * (φ i + s) : ℝ) : ℂ) := by
    rw [Complex.ofReal_sum, Complex.ofReal_sum, mul_sum, mul_sum, ← sum_sub_distrib]
    refine sum_congr rfl fun i _ => ?_
    push_cast
    ring
  have hS : (∑ j, -((k j : ℤ) : ℂ) * Complex.I * ((φ j : ℝ) : ℂ)) =
      -Complex.I * ((∑ j, (k j : ℝ) * φ j : ℝ) : ℂ) := by
    rw [Complex.ofReal_sum, mul_sum]
    refine sum_congr rfl fun j _ => ?_
    push_cast
    ring
  unfold kernel shiftMode atom wave
  simp only [Complex.ofReal_exp, ← Complex.exp_sum, ← Complex.exp_add]
  congr 1
  push_cast at hA hS hP hQ ⊢
  linear_combination hA - hS - ((t : ℂ) / 2) * hP - Complex.I * hQ

theorem kernel_gaussian {d : ℕ} (a g : ℕ) (θ : Fin (d+1) → ℝ) :
    kernel ((a:ℝ)*variance (d+2) g) ((a:ℝ)*g/((d+2:ℕ):ℝ)) (Fin.cons 0 θ : Fin (d+2) → ℝ) =
      gaussian a g θ := by
  have hn : ((d+2:ℕ):ℝ) ≠ 0 := by positivity
  have h : ((d+2:ℕ):ℝ) * ((a:ℝ)*g/((d+2:ℕ):ℝ)) = (a:ℝ)*g :=
    (mul_comm _ _).trans (div_mul_cancel₀ _ hn)
  unfold kernel
  rw [h]
  unfold gaussian gaussianLetter energy wave
  simp only [Complex.ofReal_exp, ← Complex.exp_nat_mul, ← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem kernel_norm {n : ℕ} {t : ℝ} (ht : 0 < t) (μ : ℝ) (φ : Fin n → ℝ) :
    ‖kernel t μ φ‖ ≤ 1 := by
  have hs : 0 ≤ ∑ i, (center φ i)^2 := sum_nonneg fun i _ => sq_nonneg _
  have hy : -(t/2) * ∑ i, (center φ i)^2 ≤ 0 := by
    have : 0 ≤ t/2 * ∑ i, (center φ i)^2 := mul_nonneg (by linarith) hs
    linarith
  unfold kernel
  rw [norm_mul, wave_norm, one_mul, Complex.ofReal_exp, Complex.norm_exp, Complex.ofReal_re]
  exact (Real.exp_le_exp.mpr hy).trans_eq Real.exp_zero

end FixedRank.Diagonal

