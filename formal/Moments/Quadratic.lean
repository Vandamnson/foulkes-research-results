import Moments.Covariance
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Evaluating the first and second moments on the hyperplane of angles
with coordinate sum zero removes the constant part of the moment matrix. -/
namespace FixedRank.Moments
open Finset Saddle
noncomputable section
variable {n g : ℕ}

def evaluation (k : Cell n g) (φ : Fin n → ℝ) : ℝ := ∑ i, (power k i : ℝ) * φ i

theorem evaluation_first (g : ℕ) (hn : 2 ≤ n) (φ : Fin n → ℝ) (hφ : ∑ i, φ i = 0) :
    (∑ k : Cell n g, evaluation k φ) = 0 := by
  calc
    _ = ∑ i, first g i * φ i := by
      unfold evaluation first
      rw [sum_comm]
      simp only [sum_mul]
    _ = _ := by simp only [first_formula g hn, ← mul_sum, hφ, mul_zero]

theorem evaluation_cross (g : ℕ) (hn : 2 ≤ n) (φ : Fin n → ℝ) (hφ : ∑ i, φ i = 0)
    (i : Fin n) :
    (∑ k : Cell n g, (power k i : ℝ) * evaluation k φ) =
      (Fintype.card (Cell n g) : ℝ) * (variance n g * φ i) := by
  let M := (Fintype.card (Cell n g) : ℝ)
  calc
    _ = ∑ j, second g i j * φ j := by
      unfold evaluation second
      simp only [mul_sum, sum_mul, mul_assoc]
      exact sum_comm
    _ = ∑ j, (M * common n g * φ j +
        (if i = j then M * variance n g * φ j else 0)) := by
      refine sum_congr rfl fun j _ => ?_
      rw [second_formula g hn i j, mul_add, add_mul]
      by_cases hij : i = j <;> simp [hij, M]
    _ = _ := by
      rw [sum_add_distrib, ← mul_sum, hφ, mul_zero, zero_add]
      simp [M, mul_assoc]

theorem evaluation_second (g : ℕ) (hn : 2 ≤ n) (φ : Fin n → ℝ) (hφ : ∑ i, φ i = 0) :
    (∑ k : Cell n g, (evaluation k φ)^2) =
      (Fintype.card (Cell n g) : ℝ) * (variance n g * ∑ i, (φ i)^2) := by
  calc
    _ = ∑ k : Cell n g, ∑ i, ((power k i : ℝ) * evaluation k φ) * φ i := by
      refine sum_congr rfl fun k _ => ?_
      rw [pow_two]
      conv_lhs => lhs; unfold evaluation
      rw [sum_mul]
      refine sum_congr rfl fun i _ => ?_
      ring
    _ = ∑ i, (∑ k : Cell n g, (power k i : ℝ) * evaluation k φ) * φ i := by
      rw [sum_comm]
      simp only [sum_mul]
    _ = _ := by simp only [evaluation_cross g hn φ hφ, mul_sum, pow_two, mul_assoc]

theorem eval_abs_le (k : Cell n g) (φ : Fin n → ℝ) {δ : ℝ} (hφ : ∀ i, |φ i| ≤ δ) :
    |evaluation k φ| ≤ (g : ℝ) * δ := by
  unfold evaluation
  calc
    _ ≤ ∑ i, |(power k i : ℝ) * φ i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, (power k i : ℝ) * δ := by
      refine sum_le_sum fun i _ => ?_
      rw [abs_mul, abs_of_nonneg (Nat.cast_nonneg _)]
      exact mul_le_mul_of_nonneg_left (hφ i) (Nat.cast_nonneg _)
    _ = _ := by rw [← sum_mul, ← Nat.cast_sum, power_sum]

end
end FixedRank.Moments
